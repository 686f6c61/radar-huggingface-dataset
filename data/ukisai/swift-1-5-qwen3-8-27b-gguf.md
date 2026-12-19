# ukisai/Swift-1.5-Qwen3.8-27B-GGUF

## Resumen

Swift 1.5 Qwen3.8-27B-GGUF es la distribucion cuantizada en formato GGUF de Swift 1.5 Qwen3.8-27B, un modelo derivado de Qwen3.8-27B desarrollado por UkisAI mediante post-entrenamiento (RL y OPD) orientado a reducir el consumo de tokens de razonamiento. El modelo conserva la arquitectura y el tamano del base (27.320.697.856 parametros) y se distribuye como cuantizaciones generadas con llama.cpp, con soporte de entrada de imagen y texto segun el pipeline declarado (image-text-to-text).

Su propuesta principal es la eficiencia en el modo de razonamiento: segun la model card, utiliza un 58,5 % menos de tokens de pensamiento que el modelo base manteniendo una puntuacion un 0,35 % superior, lo que se traduce en una aceleracion de hasta 9,18x en determinadas tareas. La version 1.5 escala el post-entrenamiento respecto a Swift 1.0, con foco en tareas agenticas de horizonte largo y generacion de codigo, y reporta mejoras en LiveCodeBench y Terminal Bench 2.1.

El repositorio acumula 59.629 descargas y 286 likes, con un tamano total de 358,8 GB, lo que indica la presencia de multiples niveles de cuantizacion. La licencia es propietaria (swift-open-license-1.0), con un regimen de licenciamiento empresarial mencionado en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; se menciona el uso de imatrix y existe una variante GSQ-RCO GGUF) |
| Idiomas soportados | No disponible |
| Licencia | swift-open-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en otro formato no especificado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se obtiene mediante post-entrenamiento en dos fases sobre Swift 1.0: primero se identifican los tokens asociados a "sobrepensamiento patologico" y se penalizan sin atacar directamente la longitud del razonamiento, y despues se recupera la precision con RL y OPD (on-policy distillation). El resultado es un uso comprimido de tokens con precision mantenida. La version 1.5 amplia la escala de estos metodos respecto a Swift 1.0, con enfasis en tareas agenticas de horizonte largo y codigo.

Los datos de entrenamiento empleados estan publicados parcialmente en el dataset ukisai/Qwen3.8-27B-multi-turn-agent-sft, aunque la model card aclara que no se usan tal cual: se remuestrean y se convierten en entornos de RL. No se especifica el numero total de tokens de entrenamiento ni la composicion del dataset. La cuantizacion GGUF se genera directamente desde el modelo base con llama.cpp, e incluye una variante con imatrix y otra denominada GSQ-RCO.

## Capacidades

- Razonamiento con modo de pensamiento eficiente: reduce el numero de tokens de razonamiento (etiquetas think) en un 58,5 % respecto al base segun el autor.
- Generacion de codigo, incluyendo proyectos completos: la demo publicada muestra la generacion de un juego 3D jugable en 11,39 minutos frente a 104,6 minutos del modelo base.
- Tareas agenticas y de terminal: mejoras reportadas en Terminal Bench 2.1 y LiveCodeBench.
- Entrada multimodal imagen-texto: el pipeline declarado en el Hub es image-text-to-text.
- Conversacion multi-turno: etiqueta "conversational" y dataset de SFT multi-turno agentico.
- Compatibilidad con endpoints y con runtimes de llama.cpp (llama-server).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Agentes de terminal y automatizacion de sistemas: el modelo esta entrenado especificamente para tareas agenticas de horizonte largo y reporta mejoras en Terminal Bench 2.1, por lo que encaja en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Generacion de codigo en produccion: puede integrarse en flujos de CI/CD o asistentes de IDE; la reduccion de tokens de razonamiento baja el coste por peticion y la latencia frente al modelo base.
- Desarrollo de prototipos y videojuegos a partir de prompts largos: la demo del planeta 3D generado en 11,39 minutos ilustra su uso para generar aplicaciones interactivas completas en una sola sesion.
- Asistentes conversacionales multi-turno: el modelo esta ajustado con datos de SFT multi-turno agentico, lo que lo hace adecuado para dialogos con historial y contexto acumulado.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama-server o runtimes compatibles en equipos con GPU consumer de gama alta, sin depender de infraestructura cloud.
- Evaluacion comparativa de eficiencia de razonamiento: util como referencia en investigacion sobre compresion de cadenas de pensamiento, ya que publica metricas de tokens de pensamiento y tiempo de ejecucion frente al base.
- Procesamiento de imagenes con instrucciones textuales: el pipeline image-text-to-text permite tareas de descripcion, extraccion de informacion o analisis visual combinadas con razonamiento.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparativa entre Qwen3.8-27B y Swift 1.5, pero los valores numericos concretos no estan disponibles en la informacion proporcionada (solo se citan los agregados: 58,5 % menos de tokens de pensamiento, +0,35 % de puntuacion y 9,18x de aceleracion). Los benchmarks mencionados por nombre son:

| Benchmark | Swift 1.5 vs Qwen3.8-27B | Notas |
|---|---|---|
| LiveCodeBench | Mejora reportada | Sin cifras disponibles |
| Terminal Bench 2.1 | Mejora reportada | Sin cifras disponibles |
| Agregado de evaluacion | +0,35 % de puntuacion | 58,5 % menos tokens de pensamiento |
| Tiempo de generacion (demo) | 11,39 min frente a 104,6 min | Juego 3D generado desde el mismo prompt |

No se han publicado resultados numericos detallados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano (27,3 B de parametros), las cuantizaciones GGUF de 4 bits suelen requerir del orden de 16-18 GB de VRAM, y las de 8 bits en torno a 28-30 GB; estos valores son estimaciones basadas en el tamano del modelo, no datos del autor.
- GPU recomendadas: no disponibles. Por tamano, el modelo requiere GPU de gama alta o profesional para cuantizaciones bajas, y multiples GPU para cuantizaciones altas.
- GPU consumer: no se confirma compatibilidad; el modelo de 27,3 B no cabe en GPUs consumer de 8-12 GB ni en 16 GB con cuantizaciones altas, y solo seria viable en 24 GB con cuantizaciones de 4 bits o inferiores.
- Opciones de despliegue: llama.cpp (llama-server), runtimes compatibles con GGUF; el Hub indica compatibilidad con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La unica referencia es la aceleracion de 9,18x en varias tareas frente al modelo base, atribuida a la reduccion de tokens de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B (GGUF) | 27,3 B | No disponible | +0,35 % sobre el base; 58,5 % menos tokens de pensamiento | swift-open-license-1.0 | GGUF en Hugging Face; 59.629 descargas |
| Qwen3.8-27B (base) | 27,3 B | No disponible | Referencia de comparacion | No disponible | Hugging Face (Qwen) |
| Swift 1.0 Qwen3.8-27b | No disponible | No disponible | Inferior a Swift 1.5 en codigo y tareas agenticas segun el autor | No disponible | Hugging Face; 350k+ descargas segun el autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3.8-27B hereda los sesgos del modelo base, no caracterizados aqui.
- Riesgo de alucinacion: no se reporta evaluacion especifica de factualidad; la compresion del razonamiento podria afectar a tareas que requieren cadenas de pensamiento largas, aunque el autor afirma mantener la precision.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar su uso en escenarios multilingues o de contexto muy largo.
- Licencia: swift-open-license-1.0 es una licencia propietaria ("other" en el Hub) con regimen de licenciamiento empresarial; es imprescindible revisar el texto de la licencia antes de cualquier uso comercial.
- Cuantizacion: los pesos GGUF introducen perdida de precision respecto al modelo original; el rendimiento puede variar segun el nivel de cuantizacion elegido.
- Dependencia de runtime: requiere una version actual de llama.cpp o un runtime compatible con GGUF; no se garantiza compatibilidad con otros motores.
- Repositorio de gran tamano (358,8 GB): la descarga completa de todos los niveles de cuantizacion no es practica; conviene seleccionar un unico archivo.
- Datos de evaluacion incompletos: la tabla de benchmarks de la model card no ofrece cifras verificables en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GGUF
- Modelo base (Swift 1.5): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Swift 1.0: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Demo interactiva: https://ukisai.com/swift-games/27b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Apoyo al autor: https://buymeacoffee.com/ukisai
