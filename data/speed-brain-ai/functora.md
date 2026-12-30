# speed-brain-ai/functora

## Resumen

Functora es una aplicacion de escritorio para Windows publicada por speed-brain-ai que funciona como herramienta de planificacion y simulacion de soluciones de TI sobre Azure. La model card describe una herramienta, no un modelo generativo propio: el repositorio de Hugging Face actua como punto de distribucion de la ficha, la demo web y el "modelo de busqueda" asociado, con un tamano de repositorio de 0,0 GB en el momento de la consulta.

La aplicacion mantiene un modelo unico de la solucion y lo representa en tres niveles enlazados: arquitectura arc42, mapa logico con contenedores y conexiones, y nivel tecnico con un flujo de trabajo por caso de uso. Sobre ese modelo ejecuta simulaciones de seguridad (rutas de ataque, animacion de brechas, hallazgos con correcciones en un clic y modo caos para error humano) y simulaciones de pedidos de cliente (instancia GPU del catalogo de servicios, chatbot con datos corporativos, entrenamiento de ML con puertas de calidad).

Es relevante en el contexto actual porque combina planificacion arquitectonica, generacion de infraestructura como codigo en Bicep y un "AI desk" que delega en modelos de terceros (Anthropic, OpenAI o Azure OpenAI con Entra ID). No obstante, no se publica ninguna informacion arquitectonica ni de entrenamiento sobre un modelo propio de Functora: el unico modelo local documentado es una copia ONNX int8 de BAAI/bge-m3 para busqueda semantica multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card describe una aplicacion Electron para Windows, no la arquitectura de un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para Functora; el modelo de busqueda asociado se distribuye en ONNX int8 |
| Idiomas soportados | ingles y aleman (interfaz de la aplicacion); el modelo de busqueda bge-m3 es multilingue |
| Licencia | Apache 2.0 (componentes y modelos de terceros con sus propias licencias) |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB; la distribucion es un zip portable de Windows y una demo en Hugging Face Spaces) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura de red, numero de parametros, volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card no documenta ningun modelo propio entrenado por speed-brain-ai bajo el nombre Functora: lo que describe es una aplicacion de escritorio (Electron, Node.js 22.12+, ejecutable x64 portable) con tres niveles de modelado enlazados (arc42, mapa logico, nivel tecnico) y un motor de simulacion.

El unico componente de inferencia local documentado es `speed-brain-ai/bge-m3-onnx`, una copia de BAAI/bge-m3 convertida a ONNX int8 y usada para busqueda semantica multilingue. El resto del razonamiento de la "AI desk" se delega en modelos externos (Anthropic, OpenAI o un despliegue propio de Azure OpenAI autenticado con Entra ID, sin almacenar claves). Las funciones de simulacion, generacion de Bicep, ordenacion del mapa y exportaciones (PowerPoint, mapa mental, infografia) se ejecutan en la propia aplicacion.

## Capacidades

- Modelado de arquitectura en tres niveles enlazados: arc42 con capitulos obligatorios, mapa logico con contenedores y conexiones, y nivel tecnico con un flujo por caso de uso.
- Simulacion de seguridad: recorridos de trafico y rutas de ataque sobre el mapa, animacion de brechas, hallazgos con correcciones en un clic y modo caos para modelar error humano.
- Simulaciones de pedidos de cliente: instancia GPU del catalogo de servicios, chatbot con datos de empresa y entrenamiento de ML con puertas de calidad.
- "AI desk" con enrutado por recepcion hacia cuatro roles: guia de la aplicacion, agente de proyecto, consultor de arquitectura y juez de simulacion.
- Vista "Organize": ordena el mapa en un flujo logico de izquierda a derecha y reduce conexiones cruzadas.
- Infraestructura como codigo: generacion de pilas de despliegue en Bicep a partir del mapa, con ejecucion simulada o real mediante Azure CLI y comprobacion de conexion a Azure.
- Gestion de proyectos: KPI, stakeholders, ADR, casos de uso, pestanas, repositorios Git y GitHub, exportaciones a PowerPoint, mapa mental e infografia.
- Busqueda semantica multilingue local mediante bge-m3 en ONNX int8.
- Interfaz en ingles y aleman con cuatro temas visuales.
- Soporte de tool calling, agentes multi-paso o modo de razonamiento propio: no disponible como capacidad documentada del modelo.

## Casos de uso

- Planificacion de arquitectura de soluciones Azure: el equipo modela la solucion en su campus y la despliega en arc42, mapa logico y nivel tecnico, manteniendo una unica fuente de verdad frente a los documentos desconectados habituales.
- Revision de seguridad previa al despliegue: la simulacion de rutas de ataque y los hallazgos con correccion en un clic permiten detectar brechas de segmentacion o de identidad antes de provisionar recursos en Azure.
- Generacion de Bicep para despliegue: el mapa se traduce a pilas de despliegue de Bicep que se pueden simular o ejecutar con Azure CLI, reduciendo el trabajo manual de transcripcion de la arquitectura a codigo.
- Formacion y simulacion de error humano: el modo caos permite reproducir fallos operativos en el mapa y observar su propagacion, util en sesiones de formacion de equipos de operaciones.
- Dimensionamiento de cargas de IA: la simulacion de instancia GPU del catalogo de servicios ayuda a comparar opciones de computo y costes antes de comprometer presupuesto.
- Evaluacion de chatbots corporativos: la simulacion de un chatbot con datos de empresa permite validar el diseno de la solucion de IA generativa y sus dependencias antes de construirla.
- Documentacion y gobierno: los ADR, KPI, stakeholders y exportaciones a PowerPoint, mapa mental e infografia sirven para revisiones de arquitectura y comites de aprobacion.
- Asistencia durante el diseno: la AI desk responde preguntas y actua como consultor de arquitectura o juez de simulacion usando el proveedor configurado (Anthropic, OpenAI o Azure OpenAI con Entra ID).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica a un modelo de pesos propios; el repositorio de Hugging Face ocupa 0,0 GB en el momento de la consulta.
- Inferencia de la busqueda semantica: el unico componente local es bge-m3 en ONNX int8, ejecutable en CPU sin GPU dedicada.
- Cliente de escritorio: aplicacion Electron para Windows x64, distribuida como zip portable (`Functora-3.1.0-win-x64.zip`) sin instalacion; requisitos concretos de CPU, RAM y disco no disponibles.
- Requisitos para compilar: Git y Node.js 22.12 o superior; compilacion mediante `npm ci` y `npm start` o `npm run dist`.
- GPU recomendadas: no disponible. El razonamiento generativo se delega en la API de un proveedor externo (Anthropic, OpenAI o un despliegue propio de Azure OpenAI), cuyas necesidades de computo no se detallan.
- Opciones de despliegue: ejecutable portable de Windows, compilacion local con npm y demo web en Hugging Face Spaces (solo simulaciones). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Functora es una herramienta de planificacion de arquitectura Azure, no un modelo de lenguaje con parametros publicados, por lo que no existe una comparativa directa en terminos de parametros, contexto o rendimiento. Como referencia de su componente de busqueda, se distribuye una copia ONNX int8 de BAAI/bge-m3 (licencia MIT), cuyo rendimiento es el del modelo original de BAAI.

## Limitaciones y advertencias

- La ficha de Hugging Face no documenta ningun modelo propio de speed-brain-ai: no hay parametros, arquitectura, contexto ni datos de entrenamiento verificables.
- El ejecutable de Windows (`Functora-3.1.0-portable.exe`) no esta firmado con codigo, por lo que SmartScreen muestra "Windows protected your PC" en el primer arranque. El autor indica que se puede verificar el hash SHA-256 del zip o compilar desde el codigo fuente.
- Las funciones de IA dependen de proveedores externos (Anthropic, OpenAI o Azure OpenAI): sin conectividad o sin credenciales, la AI desk no funciona; las simulaciones si estan disponibles en local.
- La demo web en Hugging Face Spaces admite solo simulaciones, no la totalidad de las funciones del cliente.
- El modelo de busqueda local es una copia de BAAI/bge-m3; sus licencias y advertencias son las de BAAI, no las de Functora.
- Licencia Apache 2.0 para Functora: permite uso comercial, pero los componentes y modelos de terceros conservan sus propias licencias (NOTICE y THIRD_PARTY_LICENSES.md estan dentro del zip en GitHub).
- La interfaz solo admite ingles y aleman; no se documenta soporte de castellano.
- Riesgo de alucinacion de los modelos generativos subyacentes: cualquier sugerencia de la AI desk (arquitectura, Bicep, hallazgos) debe validarse antes de aplicarla sobre recursos reales de Azure.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni evidencia independiente de calidad.
- No se documentan sesgos, evaluaciones de seguridad del modelo de busqueda ni politica de retencion de datos para las consultas enviadas a proveedores externos.

## Enlaces

- Hugging Face: https://huggingface.co/speed-brain-ai/functora
- Demo web (Hugging Face Spaces): https://huggingface.co/spaces/speed-brain-ai/functora
- Repositorio GitHub: https://github.com/speed-brain-ai/functora
- Release v3.1.0: https://github.com/speed-brain-ai/functora/releases/tag/v3.1.0
- Descarga directa: https://github.com/speed-brain-ai/functora/releases/download/v3.1.0/Functora-3.1.0-win-x64.zip
- Ultima release: https://github.com/speed-brain-ai/functora/releases/latest
- Sitio web: https://speedbrain.ai
- Modelo de busqueda ONNX: https://huggingface.co/speed-brain-ai/bge-m3-onnx
- Video de presentacion: https://huggingface.co/speed-brain-ai/functora/resolve/main/media/functora-motion.mp4
