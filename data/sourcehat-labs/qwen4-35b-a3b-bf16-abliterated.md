# SourceHat-Labs/Qwen4-35B-A3B-BF16-abliterated

## Resumen

Qwen4-35B-A3B-BF16-abliterated es una variante "abliterated" del modelo MoE Qwen4-35B-A3B de Qwen, publicada por SourceHat-Labs. Se trata de un fine-tune derivado del checkpoint original (revisión `849378c8...`) en el que se han modificado los pesos para reducir la tasa de rechazos del modelo mediante la tecnica ARA (Adaptive Refusal Abliteration) implementada en la herramienta Heretic. El resultado es un checkpoint BF16 independiente, no una cuantizacion, con los deltas de pesos de la ablacion fusionados sobre los pesos originales.

La relevancia de esta ficha radica en que documenta una practica creciente en la comunidad open source: eliminar o atenuar los mecanismos de rechazo de modelos alineados para obtener respuestas menos restrictivas, manteniendo la arquitectura y capacidades del modelo base. El modelo conserva la estructura MoE de Qwen4 con 33 capas, 384 expertos enrutados por capa y una capa de embedding n-gram (PLE), con un total de 35B parametros segun la nomenclatura del modelo base. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) con 33 capas, 384 expertos enrutados por capa y capa de embedding n-gram (PLE) |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura "A3B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards `model-*.safetensors` con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 33 capas y 384 expertos enrutados por capa, complementado con una capa de embedding n-gram (PLE, probablemente "Position-Learning Embedding" o similar en la nomenclatura de Qwen). El checkpoint se distribuye en BF16 sin cuantizar, lo que explica el tamano del repositorio (111,9 GB).

El proceso de abliteration se aplico sobre las proyecciones de salida de atencion (`o_b_proj`) y las down-projections de los expertos compartidos (`shared_experts.down_proj`) en las capas 9 a 36. Se selecciono el trial 4 de un estudio de 100 trials, con una tasa de rechazo del 3% frente a la linea base y una divergencia KL de 0,1018. Los deltas de pesos resultantes se fusionaron en los pesos BF16 originales. No se documentan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad de codigo y matematicas, segun las capacidades del modelo base (no documentadas en la model card).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Reduccion de rechazos: la ablacion reduce la tasa de rechazo al 3% frente a la linea base, segun el autor.
- Capacidades especiales (thinking mode, vision, audio): no documentadas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: este checkpoint permite estudiar el efecto de la abliteration sobre el comportamiento del modelo, comparando tasas de rechazo y divergencia KL con el modelo base en tareas de evaluacion de seguridad.
- Generacion de contenido creativo sin restricciones excesivas: el modelo puede emplearse en entornos controlados para generar ficcion o guiones donde el modelo base rechazaria peticiones legitimas.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido, ya que un modelo con menor tasa de rechazo ayuda a generar casos adversarios para validar clasificadores.
- Analisis de sesgos y comportamientos: al reducir los mecanismos de rechazo, facilita la observacion de las tendencias subyacentes del modelo base en estudios academicos.
- Desarrollo de asistentes con politicas de contenido personalizadas: en aplicaciones donde el operador quiere aplicar sus propios filtros en lugar de los del modelo, esta variante permite un control mas granular.
- Experimentacion con arquitecturas MoE: al ser un checkpoint BF16 completo, sirve como referencia para estudiar el efecto de la modificacion de expertos compartidos y proyecciones de atencion en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la tasa de rechazo del 3% frente a la linea base y la divergencia KL de 0,1018 del trial 4.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos (35B parametros x 2 bytes), mas overhead de activaciones y KV cache. No se dispone de estimaciones oficiales.
- GPU recomendadas: no disponibles. Por el tamano del checkpoint en BF16, se requeririan GPUs de clase A100 80GB, H100 80GB o configuraciones multi-GPU.
- Cabe en GPU consumer: no en BF16; seria necesario cuantizar (no se documentan cuantizaciones publicadas).
- Opciones de despliegue: no documentadas en la model card. El formato safetensors es compatible con frameworks habituales (vLLM, TGI, transformers), pero no se confirma soporte para `qwen4_moe`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BF16-abliterated | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Variante abliterated del modelo base |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 (segun el autor) | Hugging Face | Modelo base original con alineacion estandar |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido que el modelo base filtraria; debe usarse con politicas de contenido propias en produccion.
- La divergencia KL de 0,1018 indica que la distribucion de salida se ha desplazado respecto al modelo base; no se documenta el impacto sobre tareas de razonamiento o codigo.
- No se documentan idiomas soportados ni longitud de contexto; no es posible confirmar el rendimiento multilingue ni en contextos largos.
- El recuento de parametros (35B) procede de la nomenclatura del modelo base y esta marcado como "sin verificar" en la informacion de Hugging Face; no debe inferirse VRAM a partir de el sin comprobacion.
- El checkpoint en BF16 ocupa 111,9 GB, lo que limita su despliegue a infraestructura con GPUs de alta capacidad o requiere cuantizacion no documentada.
- No se han publicado benchmarks ni evaluaciones de seguridad especificas para esta variante.
- La licencia Apache 2.0 se declara en la model card, pero el modelo base y los terminos de uso de Qwen deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-BF16-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteration): https://github.com/mlfoundations/heretic
