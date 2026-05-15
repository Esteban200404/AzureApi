import requests
import streamlit as st
from requests.auth import HTTPBasicAuth


st.set_page_config(
    page_title="Azure DevOps Parent-Child",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');
    .stApp {
        background:
            radial-gradient(circle at 15% 15%, rgba(34, 211, 238, 0.16), transparent 24%),
            radial-gradient(circle at 85% 10%, rgba(59, 130, 246, 0.18), transparent 22%),
            radial-gradient(circle at 80% 85%, rgba(16, 185, 129, 0.14), transparent 20%),
            linear-gradient(180deg, #07111f 0%, #0b1728 52%, #050b14 100%);
        color: #d7e3f4;
    }
    .hero-card, .panel-card {
        background: linear-gradient(180deg, rgba(12, 22, 38, 0.92), rgba(7, 15, 27, 0.9));
        border: 1px solid rgba(103, 232, 249, 0.16);
        border-radius: 22px;
        box-shadow:
            0 0 0 1px rgba(148, 163, 184, 0.06),
            0 18px 45px rgba(0, 0, 0, 0.35),
            inset 0 1px 0 rgba(255, 255, 255, 0.04);
        padding: 1.25rem 1.4rem;
        backdrop-filter: blur(10px);
    }
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.45rem;
        line-height: 1.05;
        font-weight: 700;
        color: #ecfeff;
        margin-bottom: 0.35rem;
        letter-spacing: -0.03em;
    }
    .hero-copy {
        color: #a7bdd6;
        font-size: 1rem;
        margin-bottom: 0;
    }
    .chip-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-top: 0.85rem;
    }
    .chip {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.35rem 0.7rem;
        border-radius: 999px;
        background: rgba(15, 118, 110, 0.12);
        color: #b6f7ea;
        border: 1px solid rgba(45, 212, 191, 0.18);
        font-size: 0.85rem;
        font-weight: 600;
        font-family: 'IBM Plex Mono', monospace;
    }
    .metric-card {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.86), rgba(10, 18, 31, 0.92));
        border: 1px solid rgba(96, 165, 250, 0.18);
        border-radius: 18px;
        padding: 1rem 1rem 0.9rem;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.22);
    }
    .metric-label {
        color: #8aa4c1;
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.3rem;
        font-family: 'IBM Plex Mono', monospace;
    }
    .metric-value {
        color: #f8fbff;
        font-size: 1.15rem;
        font-weight: 700;
    }
    .section-title {
        font-size: 1.05rem;
        font-weight: 800;
        color: #ecfeff;
        margin-bottom: 0.25rem;
        font-family: 'Space Grotesk', sans-serif;
    }
    .section-subtitle {
        color: #9eb2cc;
        font-size: 0.92rem;
        margin-bottom: 0.9rem;
    }
    .step-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.85rem;
        margin-top: 1rem;
    }
    .step-card {
        background: linear-gradient(180deg, rgba(7, 15, 27, 0.88), rgba(9, 18, 31, 0.98));
        border: 1px solid rgba(59, 130, 246, 0.18);
        border-radius: 18px;
        padding: 0.95rem 1rem;
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.03);
    }
    .step-number {
        width: 2rem;
        height: 2rem;
        border-radius: 999px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background: linear-gradient(135deg, #22d3ee, #3b82f6);
        color: #04111f;
        font-weight: 800;
        margin-bottom: 0.65rem;
        font-family: 'IBM Plex Mono', monospace;
    }
    .step-heading {
        font-weight: 700;
        color: #eef7ff;
        margin-bottom: 0.2rem;
    }
    .step-copy {
        color: #9eb2cc;
        font-size: 0.92rem;
        line-height: 1.45;
    }
    .helper-banner {
        margin-top: 1rem;
        background: linear-gradient(135deg, rgba(34, 211, 238, 0.12), rgba(59, 130, 246, 0.12));
        border: 1px solid rgba(125, 211, 252, 0.18);
        border-radius: 18px;
        padding: 0.95rem 1rem;
        color: #e5f4ff;
    }
    .helper-banner strong {
        display: block;
        margin-bottom: 0.2rem;
    }
    div[data-testid="stTabs"] button {
        font-weight: 700;
    }
    div[data-testid="stTabs"] button p {
        font-family: 'Space Grotesk', sans-serif;
    }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #050b14 0%, #0b1423 100%);
        border-right: 1px solid rgba(96, 165, 250, 0.14);
    }
    section[data-testid="stSidebar"] .stTextInput label,
    section[data-testid="stSidebar"] .stMarkdown,
    section[data-testid="stSidebar"] .stSelectbox label {
        color: #e2e8f0 !important;
    }
    section[data-testid="stSidebar"] .stCaption,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] div {
        color: #a7bdd6 !important;
    }
    .stTextInput input,
    .stSelectbox div[data-baseweb="select"],
    .stTextArea textarea {
        background-color: rgba(5, 11, 20, 0.95) !important;
        color: #eff6ff !important;
        border: 1px solid rgba(96, 165, 250, 0.22) !important;
        border-radius: 14px !important;
    }
    .stButton button {
        background: linear-gradient(135deg, #22d3ee 0%, #3b82f6 100%) !important;
        color: #03111d !important;
        border: none !important;
        border-radius: 14px !important;
        font-weight: 800 !important;
        box-shadow: 0 12px 25px rgba(59, 130, 246, 0.28);
    }
    .stButton button:hover {
        filter: brightness(1.05);
        transform: translateY(-1px);
    }
    .stCheckbox label,
    .stRadio label {
        color: #e5effa !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

field_options = {
    "Título": "/fields/System.Title",
    "Descripción": "/fields/System.Description",
    
}

org = "analistafuncional20571"
project = "ERP - GIN 360 - EPC"


def build_work_item_url(item_type: str) -> str:
    return f"https://dev.azure.com/{org}/{project}/_apis/wit/workitems/{item_type}?api-version=7.1"


def build_item_url(item_id: str) -> str:
    return f"https://dev.azure.com/{org}/{project}/_apis/wit/workitems/{item_id}?api-version=7.1"


st.sidebar.markdown("## Configuración")
st.sidebar.caption("Empieza por el acceso; el resto del flujo se habilita a partir de ahí.")
pat = st.sidebar.text_input("Personal Access Token (PAT)", type="password", help="Token de Azure DevOps con permisos sobre Work Items.")
if pat:
    st.sidebar.success("Acceso listo para operar")
else:
    st.sidebar.warning("Falta el PAT para continuar")
st.sidebar.markdown("---")
st.sidebar.markdown("### Contexto")
st.sidebar.write(f"**Organización:** {org}")
st.sidebar.write(f"**Proyecto:** {project}")
st.sidebar.markdown("### Flujo")
st.sidebar.write("1. Completa el PAT")
st.sidebar.write("2. Elige Crear o Editar")
st.sidebar.write("3. Llena los campos mínimos")
st.sidebar.write("4. Envía y revisa el resultado")


st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">Azure DevOps Control Panel</div>
        <p class="hero-copy">Interfaz tipo panel técnico para crear y actualizar work items con jerarquía, responsable y trazabilidad visual.</p>
        <div class="chip-row">
            <span class="chip">🌳 Jerarquías padre-hijo</span>
            <span class="chip">✏️ Edición rápida</span>
            <span class="chip">🔐 PAT en sidebar</span>
        </div>
        <div class="helper-banner">
            <strong>Empieza aquí</strong>
            Primero configura el PAT, luego usa Crear para nuevos elementos o Editar para actualizar un item existente.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

tab1, tab2 = st.tabs(["🆕 Crear", "✏️ Editar"])


with tab1:
    left, right = st.columns([1.1, 0.9])
    with left:
        st.markdown('<div class="panel-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Crear nuevo registro</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Define primero el tipo y el texto principal. El resto son opciones.</div>', unsafe_allow_html=True)
        tipo_item = st.selectbox("Tipo de elemento", ["$Task", "$Bug", "$User Story"], help="Selecciona el tipo de work item.")
        campo = st.selectbox("Campo principal", list(field_options.keys()), key="c1")
        valor = st.text_input("Valor del campo", placeholder="Escribe el título o la descripción")
        col_a, col_b = st.columns(2)
        with col_a:
            es_hijo = st.checkbox("Vincular como hijo", help="Relaciona este item con un padre existente.")
        with col_b:
            asignar_usuario = st.checkbox("Asignar usuario", help="Define el responsable desde la creación.")
        with col_b:
            asignar_estado = st.checkbox("Asignar estado", help="Define el estado desde la creación.")

        parent_id = ""
        usuario_email = ""
        if es_hijo:
            parent_id = st.text_input("ID del padre", placeholder="Ej: 12345")
        if asignar_usuario:
            usuario_email = st.text_input("Correo del usuario", placeholder="ej: user@domain.com")
        if asignar_estado:
            estado = st.selectbox("Estado", ["New", "Active", "Closed","Removed"], help="Selecciona el estado del work item.")

        submit_create = st.button("Crear registro", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        if submit_create:
            if not pat:
                st.error("Falta el PAT")
            else:
                url = build_work_item_url(tipo_item)
                payload = [
                    {
                        "op": "add",
                        "path": field_options[campo],
                        "value": valor,
                    }
                ]

                if es_hijo and parent_id:
                    payload.append(
                        {
                            "op": "add",
                            "path": "/relations/-",
                            "value": {
                                "rel": "System.LinkTypes.Hierarchy-Reverse",
                                "url": build_item_url(parent_id),
                            },
                        }
                    )

                if asignar_usuario and usuario_email:
                    payload.append(
                        {
                            "op": "add",
                            "path": "/fields/System.AssignedTo",
                            "value": usuario_email,
                        }
                    )
                if asignar_estado and estado:
                    payload.append(
                        {
                            "op": "add",
                            "path": "/fields/System.State",
                            "value": estado,
                        }
                    )

                headers = {"Content-Type": "application/json-patch+json"}
                res = requests.post(url, json=payload, headers=headers, auth=HTTPBasicAuth("", pat))

                if res.status_code in [200, 201]:
                    st.success(f"Creado con éxito. ID nuevo: {res.json()['id']}")
                    if es_hijo and parent_id:
                        st.info(f"Vinculado como hijo del ID: {parent_id}")
                    if asignar_usuario and usuario_email:
                        st.info(f"Asignado a: {usuario_email}")
                else:
                    st.error(f"Error: {res.text}")

    with right:
        st.markdown(
            """
            <div class="panel-card">
                <div class="section-title">Qué está creando este bloque</div>
                <div class="section-subtitle">Un formulario compacto para registrar un work item con relación y responsable opcionales.</div>
                <div style="display:grid; gap:0.65rem;">
                    <div style="padding:0.8rem 0.9rem; border-radius:14px; background:#f8fafc; border:1px solid rgba(148,163,184,0.15);"><strong>Base</strong><br><span style="color:#64748b;">Título o descripción del elemento.</span></div>
                    <div style="padding:0.8rem 0.9rem; border-radius:14px; background:#f8fafc; border:1px solid rgba(148,163,184,0.15);"><strong>Opcional</strong><br><span style="color:#64748b;">Vínculo con padre y asignación de usuario.</span></div>
                    <div style="padding:0.8rem 0.9rem; border-radius:14px; background:#f8fafc; border:1px solid rgba(148,163,184,0.15);"><strong>Resultado</strong><br><span style="color:#64748b;">Se crea en Azure DevOps con el JSON Patch correspondiente.</span></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


with tab2:
    left, right = st.columns([1.1, 0.9])
    with left:
        st.markdown('<div class="panel-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Editar registro existente</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-subtitle">Escribe el ID, cambia el valor y revisa si también vas a reasignar el item.</div>', unsafe_allow_html=True)
        item_id = st.text_input("ID a editar", placeholder="Ej: 12345")
        campo_edit = st.selectbox("Campo a modificar", list(field_options.keys()), key="e1")
        valor_edit = st.text_input("Nuevo valor", placeholder="Ingresa el nuevo contenido")

        cambiar_asignacion = st.checkbox("Cambiar asignación de usuario", help="Reasigna el work item en la misma operación.")
        cambiar_estado = st.checkbox("Cambiar estado", help="Cambia el estado del work item en la misma operación.")
        usuario_email_edit = ""
        if cambiar_asignacion:
            usuario_email_edit = st.text_input("Nuevo correo del usuario", placeholder="ej: user@domain.com")
        if cambiar_estado:
            estado_edit = st.selectbox("Nuevo estado", ["New", "Active", "Closed", "Removed"], help="Selecciona el nuevo estado del work item.")

        submit_edit = st.button("Actualizar", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        if submit_edit:
            if not pat or not item_id:
                st.error("Falta el PAT o el ID del item")
            else:
                url = build_item_url(item_id)
                payload = [{"op": "replace", "path": field_options[campo_edit], "value": valor_edit}]

                if cambiar_asignacion and usuario_email_edit:
                    payload.append(
                        {
                            "op": "replace",
                            "path": "/fields/System.AssignedTo",
                            "value": usuario_email_edit,
                        }
                    )

                if cambiar_estado and estado_edit:
                    payload.append(
                        {
                            "op": "replace",
                            "path": "/fields/System.State",
                            "value": estado_edit,
                        }
                    )

                headers = {"Content-Type": "application/json-patch+json"}
                res = requests.patch(url, json=payload, headers=headers, auth=HTTPBasicAuth("", pat))

                if res.status_code == 200:
                    st.success("Actualizado")
                    if cambiar_asignacion and usuario_email_edit:
                        st.info(f"Asignación cambiada a: {usuario_email_edit}")
                    if cambiar_estado and estado_edit:
                        st.info(f"Estado cambiado a: {estado_edit}")
                else:
                    st.error(f"Error: {res.text}")

    with right:
        st.markdown(
            """
            <div class="panel-card">
                <div class="section-title">Antes de actualizar</div>
                <div class="section-subtitle">Este bloque te ayuda a validar rápido qué cambiarás.</div>
                <div style="display:grid; gap:0.6rem;">
                    <div style="padding:0.75rem 0.85rem; border-radius:14px; background:#eff6ff; color:#1e3a8a; font-weight:600;">1. Identifica el work item</div>
                    <div style="padding:0.75rem 0.85rem; border-radius:14px; background:#ecfdf5; color:#065f46; font-weight:600;">2. Cambia el campo o la asignación</div>
                    <div style="padding:0.75rem 0.85rem; border-radius:14px; background:#fff7ed; color:#9a3412; font-weight:600;">3. Guarda y valida el resultado</div>
                    <div style="padding:0.8rem 0.9rem; border-radius:14px; background:#f8fafc; border:1px solid rgba(148,163,184,0.15); color:#475569;">Si solo quieres cambiar el texto, deja desactivada la reasignación.</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )