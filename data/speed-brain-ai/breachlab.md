# speed-brain-ai/BreachLab

## Resumen

BreachLab es una aplicacion de escritorio para Windows desarrollada por speedbrain.ai (autor: Loschnig, John) que permite disenar arquitecturas de Azure e hibridas, simular ataques sobre ellas y presentar los resultados. No es un modelo de lenguaje en sentido estricto: el repositorio de Hugging Face aloja la model card, una demo web y el "search model" asociado a la aplicacion, con un tamano de repositorio de 0,1 GB y sin pipeline definido.

La aplicacion combina tres niveles enlazados (arquitectura arc42, mapa logico con contenedores y conexiones, y nivel tecnico con flujos por caso de uso), simulacion de seguridad con rutas de ataque y hallazgos con correcciones de un clic, generacion de infraestructura como codigo en Bicep y un "AI desk" que delega en modelos de Anthropic, OpenAI o Azure OpenAI configurados por el usuario. La busqueda semantica local se apoya en una copia ONNX int8 de BAAI/bge-m3 publicada por el mismo autor.

Su relevancia radica en el enfoque de simulacion de seguridad sobre arquitecturas cloud con generacion de IaC y soporte multi-proveedor de LLM sin almacenar claves, distribuido como binario portable y con licencia Apache 2.0. La version referenciada en la model card es la 2.8.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicacion de escritorio Electron; no es un modelo de lenguaje) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo de busqueda asociado, bge-m3-onnx, se distribuye en ONNX int8) |
| Idiomas soportados | Ingles y aleman (interfaz de la aplicacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (distribucion como zip portable para Windows x64; modelo de busqueda en ONNX) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal ni sobre datos de entrenamiento, ya que el repositorio no contiene un modelo generativo propio. La aplicacion esta construida con Electron y Node.js 20+ (el propio README indica `npm ci` y `npm start` para compilar desde fuentes) y se distribuye como ejecutable portable `BreachLab-2.8.1-portable.exe` sin firma de codigo.

El componente de IA se compone de dos piezas: un modelo de busqueda semantica local basado en una copia ONNX int8 de BAAI/bge-m3 (licencia MIT) y, de forma opcional, modelos externos de Anthropic, OpenAI o despliegues propios de Azure OpenAI para el AI desk, el agente de proyecto y la validacion por IA. La integracion con Azure OpenAI usa Entra ID sin almacenar claves. La generacion de infraestructura como codigo se realiza en Bicep, con posibilidad de simular o ejecutar mediante Azure CLI.

## Capacidades

- Diseno de arquitecturas Azure e hibridas en tres niveles enlazados: arc42 (con capitulos obligatorios), mapa logico con contenedores y conexiones, y nivel tecnico con un flujo por caso de uso.
- Simulacion de seguridad: trafico y rutas de ataque sobre el mapa, animacion de brechas, hallazgos con correcciones de un clic y modo caos (error humano).
- Simulaciones de pedidos de cliente: instancia GPU del catalogo de servicios, chatbot con datos de la empresa y entrenamiento ML con quality gates.
- AI desk centralizado que enruta consultas entre guia de la aplicacion, agente de proyecto, consultor de arquitectura y juez de simulacion.
- Vista de organizacion que ordena el mapa en flujo logico izquierda-derecha y reduce conexiones cruzadas.
- Infraestructura como codigo: pilas de despliegue Bicep generadas desde el mapa, simuladas o ejecutadas con Azure CLI, mas comprobacion de conexion a Azure.
- Gestion de proyectos: KPIs, stakeholders, ADRs, casos de uso, pestanas, integracion con Git y GitHub, y exportacion a PowerPoint, mapa mental e infografia.
- Interfaz en ingles y aleman con cuatro temas visuales.
- Soporte de proveedores LLM externos (Anthropic, OpenAI, Azure OpenAI) para las funciones de asistencia.

## Casos de uso

- Revision de arquitectura cloud antes de desplegar: el usuario construye el mapa logico y el nivel tecnico, y la aplicacion valida la arquitectura generando Bicep que puede simularse o ejecutarse con Azure CLI, reduciendo errores de configuracion en entornos Azure e hibridos.
- Simulacion de rutas de ataque sobre arquitecturas Azure: el motor de simulacion recorre el mapa, anima brechas y produce hallazgos con correcciones de un clic, util para formacion en seguridad y para justificar controles ante stakeholders.
- Formacion y concienciacion en seguridad con modo caos: la simulacion introduce error humano para mostrar como fallos operativos abren rutas de ataque, adecuado en talleres y sesiones de tabletop.
- Presentacion ejecutiva de arquitecturas: las exportaciones a PowerPoint, mapa mental e infografia permiten convertir el diseno y los resultados de simulacion en material de presentacion sin trabajo manual adicional.
- Documentacion arquitectonica trazable con arc42 y ADRs: el proyecto mantiene KPIs, stakeholders, decisiones y casos de uso junto al mapa, lo que facilita auditorias y revisiones de cumplimiento.
- Validacion de escenarios de IA en Azure: las simulaciones de pedidos de cliente (instancia GPU, chatbot con datos corporativos, entrenamiento ML con quality gates) permiten evaluar costes y riesgos antes de aprovisionar recursos reales.
- Asistencia durante el diseno con AI desk: el enrutado entre guia, agente de proyecto, consultor de arquitectura y juez de simulacion permite resolver dudas tecnicas en contexto usando el proveedor LLM que elija el usuario, con Entra ID en Azure OpenAI.
- Integracion en flujos de trabajo con Git y GitHub: los proyectos pueden versionarse y compartirse mediante repositorios, lo que encaja en equipos que ya trabajan con control de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al ser una aplicacion de escritorio; el modelo de busqueda local (bge-m3-onnx int8) se ejecuta en CPU.
- GPU recomendadas: no disponible; la aplicacion no requiere GPU para su funcionamiento base.
- Cabe en consumer GPU: no aplica.
- Sistema operativo: Windows x64 (binario portable `BreachLab-2.8.1-win-x64.zip`, version 2.8.1); para compilar desde fuentes se requiere Git y Node.js 20+.
- Opciones de despliegue: ejecutable portable sin instalacion, demo web en Hugging Face Spaces (solo simulaciones) y compilacion propia con `npm ci` / `npm start` / `npm run dist`.
- Latencia y throughput: no disponible.
- Verificacion de integridad del zip: hash SHA-256 `370cd18b88c5677f9b83f4ede7b8c6015564ddbfcfbfae92095eb4e28941dbda`.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o herramientas comparables de la misma categoria (simulacion de seguridad sobre arquitecturas Azure con generacion de IaC y asistente LLM integrado).

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene un modelo generativo propio; aloja la model card, la demo web y el modelo de busqueda. No debe interpretarse como un modelo de lenguaje evaluable con benchmarks habituales.
- El ejecutable de Windows no esta firmado digitalmente, por lo que SmartScreen mostrara "Windows protected your PC" en el primer arranque; el README indica "More info -> Run anyway" o compilar desde fuentes.
- Las funciones de AI desk, agente de proyecto y validacion por IA dependen de proveedores externos (Anthropic, OpenAI o Azure OpenAI) y de las claves o despliegues que configure el usuario; sin ellos, esas capacidades no estan disponibles.
- La demo web en Hugging Face Spaces solo permite simulaciones, no la funcionalidad completa de la aplicacion de escritorio.
- La interfaz solo esta disponible en ingles y aleman.
- El proyecto se distribuye bajo Apache 2.0, pero los componentes y modelos de terceros conservan sus propias licencias (NOTICE y THIRD_PARTY_LICENSES.md dentro del zip en GitHub).
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad de las respuestas generadas por los LLM externos, ya que dependen del proveedor configurado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/speed-brain-ai/BreachLab
- Repositorio GitHub: https://github.com/speed-brain-ai/breachlab
- Release v2.8.1: https://github.com/speed-brain-ai/breachlab/releases/tag/v2.8.1
- Descarga directa: https://github.com/speed-brain-ai/breachlab/releases/download/v2.8.1/BreachLab-2.8.1-win-x64.zip
- Ultima release: https://github.com/speed-brain-ai/breachlab/releases/latest
- Demo web en Hugging Face Spaces: https://huggingface.co/spaces/speed-brain-ai/breachlab-demo
- Video de 2 minutos en YouTube: https://www.youtube.com/watch?v=TWJRpbCNwjA
- Sitio web: https://speedbrain.ai
- Modelo de busqueda asociado: https://huggingface.co/speed-brain-ai/bge-m3-onnx
