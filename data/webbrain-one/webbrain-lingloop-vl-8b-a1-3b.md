# webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B

## Resumen

WebBrain-LingLoop-VL-8B-A1.3B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por webbrain-one, construido a partir de dos modelos base de inclusionAI: Ling-3.0-tiny (para el tronco de lenguaje) y Ling-3.0-flash-VL (para la torre de vision). El modelo combina una arquitectura MoE hibrida con atencion KDA y MLA, e incorpora una tecnica de profundidad repetida (looped transformer) al estilo de Inkling-2-Mini, en la que las capas centrales se ejecutan dos veces con pesos compartidos.

La propuesta principal es anadir vision con licencia MIT a un modelo de lenguaje ya optimizado para tool calling, preservando intacta la capacidad de texto y matematicas del modelo original. Segun la model card, el rendimiento combinado en el conjunto de evaluacion interno dev_80 alcanza el 90,00% frente al 88,75% del modelo solo texto, lo que sugiere que la incorporacion multimodal no degrada las capacidades previas.

Con 7.906 millones de parametros totales y aproximadamente 1.300 millones de parametros activos por token (de ahi el sufijo A1.3B), el modelo se posiciona como una opcion compacta y eficiente para despliegues con requisitos moderados de hardware. Su licencia MIT y su compatibilidad con endpoints lo hacen atractivo para integraciones comerciales sin las restricciones habituales de otros modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas KDA y MLA, profundidad repetida (looped transformer) |
| Parametros totales | 7.906.024.864 (7,9B) |
| Parametros activos | Aproximadamente 1,3B (indicado en el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Ling-3.0-tiny, un transformer hibrido MoE de 24 capas organizadas en 6 bloques de [3 KDA + 1 MLA]. Sobre esta base, WebBrain aplica una modificacion de profundidad repetida: las capas prelude 0 a 3 se ejecutan una vez, las capas centrales 4 a 19 se ejecutan dos veces (la segunda pasada ocupa slots virtuales 24 a 39), y las capas coda 20 a 23 se ejecutan una vez. Esta repeticion utiliza pesos compartidos y anade 12,63M de parametros FP32 en un adaptador entre pasadas (loop_adapter), ademas de mantener estados separados para KDA y MLA en cada pasada.

La incorporacion de vision se realiza mediante la torre de Ling-3.0-flash-VL, un proyector multimodal (mm_projector) de 18,88M de parametros y 144 LoRAs de rango 32 sobre las capas MLA y KDA. Segun la model card, esta configuracion preserva el 100% de la capacidad de texto y matematicas del modelo base. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text), incluyendo descripcion y respuesta a preguntas sobre imagenes.
- Tool calling y function calling, con un rendimiento destacado en las suites BFCL.
- Razonamiento matematico, preservado del modelo base segun la model card.
- Capacidades de agente y razonamiento multi-paso, orientadas a la automatizacion de navegador de WebBrain.
- Soporte multilingue: no confirmado en la informacion disponible.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas de pantalla o documentos escaneados) y responder de forma contextualizada, gracias a su naturaleza multimodal y su entrenamiento conversacional.
- Automatizacion de navegador: integrado en el agente WebBrain, el modelo puede interpretar el estado visual de una pagina web y decidir acciones mediante tool calling, lo que lo hace adecuado para tareas de navegacion autonoma.
- Extraccion de informacion de documentos: al combinar vision y texto, puede procesar PDFs e imagenes para extraer datos estructurados y responder preguntas sobre su contenido.
- Asistencia en programacion: su soporte de tool calling y su capacidad de razonamiento lo hacen util para pipelines de CI/CD en los que el modelo invoca herramientas externas, ejecuta comandos y valida resultados.
- Razonamiento matematico asistido: con la capacidad de matematicas preservada del modelo base, puede resolver problemas paso a paso y explicar el procedimiento en entornos educativos o de analisis.
- Despliegue local en estaciones de trabajo: con 7,9B de parametros totales y aproximadamente 1,3B activos, es viable en GPU de consumo para prototipos y aplicaciones de escritorio con requisitos de privacidad.
- Agentes de investigacion: puede combinar busqueda web, lectura de paginas y sintesis de resultados en flujos multi-paso con llamadas a herramientas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a las suites BFCL de tool calling y a una evaluacion interna combinada.

| Modelo | Media BFCL (dos suites) |
|---|---:|
| Qwen3.8-27B | 67,50% |
| WebBrain-LingLoop-8B-A1.3B | 61,25% |
| Qwen3.6-35B-A3B | 53,13% |
| Ling-3.0-tiny | 50,63% |
| Inkling-2-Mini | 40,63% |
| SenseNova-Loop-9B | 11,88% |

En la evaluacion interna dev_80, el modelo alcanza un 90,00% combinado frente al 88,75% del modelo solo texto (WebBrain-LingLoop-8B-A1.3B). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 7,9B parametros en FP16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones genericas y no han sido confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar compatibilidad con A100, H100, L40S y RTX 4090.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) en FP16 o cuantizado, y en GPUs de 12-16 GB con cuantizacion agresiva, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura bailing_hybrid). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain-LingLoop-VL-8B-A1.3B | 7,9B totales / ~1,3B activos | No disponible | 61,25% | MIT | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 67,50% | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35B totales / ~3B activos | No disponible | 53,13% | No disponible | No disponible |
| Ling-3.0-tiny | No disponible | No disponible | 50,63% | No disponible | Hugging Face (inclusionAI) |

El modelo destaca por ofrecer un rendimiento en tool calling superior al de modelos de mayor tamano como Qwen3.6-35B-A3B, con un coste computacional mucho menor gracias a su proporcion de parametros activos. Frente a Qwen3.8-27B queda por debajo, pero con una fraccion de los parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de modelos base de inclusionAI, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no evaluado ni documentado por el autor; como todo modelo generativo, puede producir contenido factualmente incorrecto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan especificados, lo que impide garantizar un comportamiento fiable en idiomas distintos del ingles o el chino sin validacion previa.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial sin restricciones adicionales, aunque conviene verificar las licencias de los modelos base (Ling-3.0-tiny y Ling-3.0-flash-VL).
- Dependencia de codigo personalizado: requiere transformers con custom_code y la arquitectura bailing_hybrid, lo que puede limitar la compatibilidad con herramientas de inferencia estandar.
- Madurez: el modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado en diciembre de 2026, por lo que carece de validacion independiente por parte de la comunidad.
- Rendimiento multimodal: los benchmarks publicados se centran en tool calling y en una evaluacion interna combinada; no hay datos independientes sobre calidad de vision, OCR o comprension de imagenes complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B
- Modelo base de texto: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Modelo base de vision: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Modelo base de lenguaje: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Sitio web de WebBrain: https://webbrain.one/
- Repositorio de WebBrain en GitHub: https://github.com/webbrain-one/webbrain
