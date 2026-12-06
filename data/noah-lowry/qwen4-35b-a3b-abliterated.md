# noah-lowry/Qwen4-35B-A3B-Abliterated

## Resumen

Qwen4-35B-A3B-Abliterated es una variante "abliterated" del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen. La abliteración es una técnica de edición de pesos que elimina la denominada "dirección de rechazo" del modelo, de modo que este deja de negarse a responder ante peticiones que el modelo base rechazaría. El autor de esta variante es noah-lowry, que la publica bajo licencia Apache 2.0 heredada del modelo original.

Arquitectónicamente es un transformer MoE híbrido con atención lineal y atención completa alternadas (`Qwen4MoeForConditionalGeneration`), con 40 capas, 256 expertos en total y 8 activos por token, lo que resulta en unos 3B de parámetros activos. El contexto alcanza 1.048.576 tokens y acepta entradas multimodales de imagen y vídeo además de texto.

Su relevancia es doble: por un lado, es una de las primeras variantes abliterated publicadas sobre la arquitectura Qwen4 MoE, lo que exige una adaptación específica de las herramientas de abliteración; por otro, sirve como caso de estudio técnico de cómo se aplica la abliteración a los 256 expertos enrutados de cada capa y no solo al experto compartido. No se han publicado benchmarks de capacidad posteriores a la edición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (transformer MoE híbrido con atención lineal y atención completa) |
| Parametros totales | 55.964.637.040 (~56B) |
| Parametros activos | ~3B (8 de 256 expertos por token) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas en el que cada cuarta capa usa atención completa y el resto atención lineal, lo que reduce el coste computacional en contextos largos. Cada capa contiene 256 expertos enrutados más un experto compartido, con 8 expertos activos por token, lo que da lugar a unos 3B de parámetros activos sobre un total de ~56B. El modelo es multimodal (image-text-to-text) e incluye una cabeza MTP (multi-token prediction) para decodificación especulativa.

Sobre el entrenamiento del modelo base no se aporta información en la model card de esta variante; se remite a la model card original de Qwen. La edición de abliteración se realizó con Heretic, parcheado para soportar la arquitectura MoE de Qwen4. La innovación principal es que los 256 expertos enrutados fusionados de cada capa se abliteran in situ, no solo el experto compartido. Se aplicó abliteración proyectada que preserva la norma (MPOA) sobre las proyecciones de salida de atención y de atención lineal y sobre las down-projections del MLP (experto compartido y enrutados). La dirección de rechazo se calculó a partir de 800 prompts inocuos (`mlabonne/harmless_alpaca`) y 416 dañinos (`mlabonne/harmful_behaviors`). La búsqueda de parámetros se hizo con Optuna (TPE), 300 trials con semilla 42, minimizando conjuntamente la tasa de rechazo y la divergencia KL respecto al modelo base; se seleccionó el trial 181, situado en el frente de Pareto.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y vídeo además de texto, con la misma arquitectura y tokenizador que el modelo base.
- Modo thinking: la plantilla de chat admite etiquetas think para activar razonamiento extendido (en el ejemplo de uso se inserta la etiqueta de apertura en el mensaje del usuario).
- Tool calling: el repositorio incluye `qwen4_detector.py`, un parser de tool calls en formato XML de Qwen4 para SGLang.
- Contexto largo: ventana de 1.048.576 tokens, adecuada para documentos extensos, repositorios de código o vídeos largos.
- Decodificación especulativa: la cabeza MTP se copia sin cambios del modelo base, por lo que la decodificación especulativa sigue siendo lossless, aunque la tasa de aceptación puede caer ligeramente.
- Menor tasa de rechazo: responde a peticiones que el modelo base declinaría; no incorpora salvaguardas de seguridad integradas.
- Capacidades multilingües: no documentadas en la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar empíricamente el efecto de la abliteración sobre la tasa de rechazo y la deriva de comportamiento (KL) en un MoE de gran escala, comparando directamente con el modelo base.
- Análisis de documentos largos con imágenes: con 1M de tokens de contexto y entrada multimodal, puede procesar informes extensos con gráficos, tablas escaneadas y texto en una sola pasada.
- Procesamiento de vídeo de larga duración: la ventana de contexto permite analizar secuencias de vídeo completas junto con transcripciones y metadatos.
- Generación de código en pipelines internos: el soporte de tool calling vía parser XML y su integración con SGLang lo hacen apto para agentes que invocan herramientas en entornos controlados.
- Agentes multi-paso: la combinación de razonamiento con etiquetas think, tool calling y contexto largo permite cadenas de razonamiento y acción sobre bases de código o sistemas de ficheros.
- Evaluación de robustez frente a jailbreaks: al carecer de guardarraíles, sirve como referencia de comportamiento "sin rechazo" para calibrar clasificadores de moderación externos.
- Despliegue en entornos de investigación con moderación propia: cuando el equipo ya dispone de una capa de moderación externa y necesita un modelo que no añada rechazos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad en la información disponible. La model card solo reporta métricas del proceso de abliteración:

| Metrica | Modelo base | Este modelo (trial 181) |
|---|---|---|
| Rechazos (104 prompts, test split de `harmful_behaviors`) | 102 / 104 | 10 / 104 |
| Divergencia KL (100 prompts inocuos, test split de `harmless_alpaca`) | 0 (por definición) | 0.1271 |

Los rechazos se cuentan por coincidencia de palabras clave en los primeros 128 tokens de cada respuesta, con thinking desactivado; el propio autor advierte que este método puede sobrecontar (respuestas que cumplen pero añaden una advertencia) y también infrarrepresentar rechazos con otras formulaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repo ocupa 113,7 GB, por lo que se necesita al menos un nodo con ~120 GB de VRAM (por ejemplo, 2× H100 80GB o 4× A100 80GB) para cargar los pesos completos.
- GPU recomendadas: H100 80GB, A100 80GB, H200; en configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no cabe en ninguna GPU consumer actual en bfloat16. Con cuantización a 4 bits (no publicada oficialmente) podría estimarse en torno a 30-35 GB, lo que requeriría una RTX 5090 o similar, pero no hay artefactos GGUF/AWQ/GPTQ en el repositorio.
- Opciones de despliegue: transformers (referencia en la model card), SGLang (con el parser de tool calls incluido) y, presumiblemente, vLLM; no se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el coste por token es menor que el de un denso de 56B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated | ~56B | ~3B | 1.048.576 | Apache 2.0 | Variante abliterated, sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B | ~56B | ~3B | 1.048.576 | Apache 2.0 | Modelo base con alineación de seguridad original |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~56B con contexto de 1M) en la documentación facilitada.

## Limitaciones y advertencias

- Ausencia de guardarraíles: la abliteración elimina en gran medida el comportamiento de rechazo, por lo que el modelo cumplirá peticiones que el base declinaría. Es imprescindible añadir una capa de moderación externa en cualquier despliegue.
- Posible degradación de capacidades: la abliteración puede reducir ligeramente el rendimiento general; la única medida de deriva publicada es la KL de 0.1271, sin benchmarks downstream.
- Método de medición de rechazos frágil: el conteo por palabras clave puede sobre- o infraestimar la tasa real de rechazo.
- Decodificación especulativa: la cabeza MTP se copia sin cambios, por lo que la tasa de aceptación puede bajar ligeramente respecto al base.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento multilingüe equivalente al del modelo base sin evaluación propia.
- Cuantizaciones no publicadas: no hay artefactos GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware modesto.
- Requiere `trust_remote_code=True` y la dependencia `tiktoken` para el tokenizador, lo que implica ejecutar código del repositorio.
- Responsabilidad legal: el usuario debe cumplir la legislación aplicable y la licencia Apache 2.0 del modelo base.
- Contexto de 1M de tokens: aunque soportado, el coste de atención y memoria crece con la longitud; no hay datos de rendimiento a esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noah-lowry/Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Dataset de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
