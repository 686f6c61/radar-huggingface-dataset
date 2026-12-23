# orqan137/URLGate-Init-0.1-0.5M

## Resumen

URLGate-Init-0.1-0.5M es un clasificador binario de URLs desarrollado por el usuario orqan137 (bajo la marca OR137 / Guard, serie G02) que asigna una puntuación de riesgo de phishing a partir exclusivamente de la cadena de la URL, sin realizar ninguna petición de red. El modelo está entrenado desde cero sobre la vista URL-only del conjunto de datos PhreshPhish y se distribuye como un artefacto ONNX de 1,99 MB con 490.945 parámetros, lo que lo hace apto para ejecutarse en CPU junto a un agente existente sin cargar un LLM de seguridad.

Su relevancia radica en el enfoque "preflight" para agentes: inspecciona un enlace antes de la primera petición HTTP, de modo que la URL puede evaluarse antes de contactarla o exponerla a servicios externos. No es un verificador de sitios en vivo: no observa redirecciones, DNS, TLS, contenido de página, antigüedad de dominio ni inteligencia de amenazas actual, solo patrones estadísticos de bytes aprendidos de URLs etiquetadas como phishing o benignas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN temporal dilatada residual a nivel de byte (custom byte-level residual dilated temporal CNN) |
| Parametros totales | 490.945 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo opera sobre bytes de URL, no sobre texto en un idioma concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 1,99 MB) |

## Arquitectura y entrenamiento

El modelo es una CNN temporal dilatada residual que opera a nivel de byte sobre la cadena de la URL, con 490.945 parámetros entrenables. Según la model card, se entrenó desde cero sobre la vista URL-only de entrenamiento de PhreshPhish (`phreshphish/phreshphish`); el autor indica explícitamente que no es un checkpoint renombrado de URLBERT ni de PhishScout. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (en un clasificador de este tipo no serían el mecanismo habitual).

Como innovaciones destacables, la model card menciona un contrato de decisión en dos capas (la puntuación neuronal produce `model_policy` y unas guardas transparentes pueden elevar un destino ambiguo a `warn`), una capa opcional de calibración por tasa base cuando se proporciona una tasa de phishing medida en el despliegue, y la inclusión de un arnés de política y una skill (`SKILL.md`) para agentes compatibles. El modelo se acompaña de otros componentes (URLBERT, PhishScout y un modelo lineal con hashing) que se usan únicamente como líneas base de evaluación, no como parte del artefacto principal.

## Capacidades

- Clasificación binaria de riesgo de phishing a partir de una única cadena de URL, con salida de `risk_score`, `model_policy`, `policy`, `reasons` y estado de truncamiento.
- Inspección completamente offline: cero peticiones de red, sin DNS, HTTP, API de reputación ni telemetría.
- Ejecución en CPU sin necesidad de GPU.
- Integración como primera etapa ("preflight") delante de un navegador, descargador, fetcher de citas, ingesta RAG o cliente HTTP de un agente.
- Soporte de enrutamiento `allow` / `warn` / `block` mediante el arnés de política incluido.
- Calibración opcional por tasa base de phishing del despliegue para devolver `{benign, phish}` bajo esa prior.
- Skill para agentes compatibles con `SKILL.md` que indica cuándo comprobar y cómo actuar sobre cada decisión.
- No soporta tool calling, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtro previo en agentes con acceso a red: antes de que un agente ejecute una petición HTTP sobre un enlace procedente de un mensaje, documento o resultado de búsqueda, URLGate puntúa la URL y enruta a `allow`, `warn` o `block`, evitando contactar dominios sospechosos.
- Ingesta de RAG y pipelines de citas: al procesar documentos con enlaces, el modelo descarta o marca URLs sospechosas antes de que el sistema intente descargar su contenido, reduciendo el riesgo de incorporar contenido malicioso al índice.
- Navegadores y descargadores automatizados: como primera etapa de una cadena de seguridad existente (sandbox, análisis de contenido, autenticación), el modelo añade una comprobación rápida y local sin sustituir los controles posteriores.
- Protección de clientes de correo y mensajería: al recibir un mensaje con enlaces, el clasificador puntúa cada URL en local antes de mostrarla o abrirla, sin enviar la URL a servicios externos de reputación.
- Entornos con recursos restringidos o compartidos: al ocupar 1,99 MB en ONNX y ejecutarse en CPU, puede mantenerse siempre activo en contenedores pequeños, dispositivos edge o máquinas sin GPU.
- Evaluación de enlaces en flujos de cumplimiento y auditoría: el modelo devuelve `reasons` y estado de truncamiento, lo que permite registrar decisiones trazables sobre enlaces sospechosos sin depender de inteligencia de amenazas en tiempo real.
- Integración en herramientas de desarrollo: como paso previo en scripts de CI/CD o en clientes HTTP internos que consumen URLs de fuentes no confiables (por ejemplo, metadatos de paquetes o resultados de búsqueda).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PhreshPhish official full AP | 0,9700 |
| PhreshPhish official full P@R=0,9 | 0,9383 |
| Peticiones de red durante la inspección | 0 |

La model card indica que se reportan de forma destacada resultados a una tasa base de phishing del 0,05 %, aunque en la información disponible no se incluyen las cifras concretas de esa evaluación. Tampoco se proporcionan resultados comparativos detallados frente a las líneas base (URLBERT, PhishScout y el modelo lineal con hashing) más allá de su mención como baselines.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo se ejecuta en CPU; el artefacto ONNX ocupa 1,99 MB).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU, incluidos contenedores pequeños y dispositivos edge.
- Opciones de despliegue: ONNX Runtime (librería declarada en la model card), con el arnés de política y la skill `skills/url-gate-preflight/` incluidos en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| URLGate-Init-0.1-0.5M | 490.945 | no disponible | AP 0,9700 y P@R=0,9 0,9383 en PhreshPhish | Apache 2.0 | ONNX en Hugging Face |
| URLBERT (línea base citada) | no disponible | no disponible | no disponible | no disponible | citado como baseline en la model card |
| PhishScout (línea base citada) | no disponible | no disponible | no disponible | no disponible | citado como baseline en la model card |
| Modelo lineal con hashing (línea base citada) | no disponible | no disponible | no disponible | no disponible | citado como baseline en la model card |

Los tres modelos de la tabla se mencionan en la model card únicamente como líneas base de evaluación; no se dispone de sus especificaciones ni de sus resultados numéricos en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de riesgo sobre la cadena de URL, no un verificador de sitios en vivo: no puede observar redirecciones, DNS, TLS, contenido de página, antigüedad del dominio, compromiso de un sitio legítimo ni inteligencia de amenazas actual.
- La puntuación es una clasificación estadística de patrones de bytes; puede producir falsos positivos y falsos negativos, y no debe tratarse como una probabilidad universal de phishing sin aplicar la calibración por tasa base.
- La salida `risk_score` no verifica un sitio en vivo; el autor recomienda mantener el enrutamiento `warn`/`block` y una política de ejecución independiente.
- No sustituye el manejo de redirecciones, el sandboxing, la autenticación ni la inspección de contenido de los sistemas existentes.
- No se documentan sesgos conocidos, cobertura idiomática ni comportamiento fuera de la distribución de PhreshPhish.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales específicas del proyecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se indica como 0,0 GB; la validación comunitaria es inexistente.
- Existen varias ramas del repositorio (`main`, `static`, `kanana-decide`, `legacy`) con contratos de entrada distintos; es necesario elegir la rama adecuada al tipo de entrada para evitar un uso incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- README en coreano: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M/blob/main/README_KO.md
- Rama `static`: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M/blob/static/README.md
- Rama `kanana-decide`: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M/blob/kanana-decide/README.md
- Rama `legacy`: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M/blob/legacy/README.md
- Perfil del autor: https://huggingface.co/orqan137
- G01 AgentGuard: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- G03 Name Mask: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B
- Agent tools: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- Desk / inspect_link: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/blob/main/DESK.md
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- Articulo arXiv referenciado: https://arxiv.org/abs/2507.10854
