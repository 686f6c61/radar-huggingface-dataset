# TheUnderscore/Swift-Qwen4-35B-A3B-LiberShift-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-NVFP4 es una cuantización NVFP4 del modelo akumaburn/Swift-Qwen4-35B-A3B-LiberShift, un fine-tune de la familia Qwen4-35B-A3B con arquitectura MoE (Mezcla de Expertos) y capacidad multimodal de imagen-texto a texto. El modelo original parte de una arquitectura qwen4_moe con aproximadamente 42.730 millones de parámetros totales y 3.000 millones de parámetros activos por token, según los metadatos del Hub y la nomenclatura A3B del identificador.

La relevancia de esta versión radica en la cuantización NVFP4 realizada con nvidia-modelopt 0.48.0, que reduce el checkpoint original de 114,1 GB en BF16 a 47,4 GB en NVFP4 (el repositorio ocupa 46,9 GB). El esquema de cuantización es byte a byte equivalente al utilizado por RadixArk/Venus en sus releases de Qwen4-35B-A3B, lo que garantiza interoperabilidad numérica. Además, el modelo incorpora características de la variante LiberShift: está abliterado (sin rechazos) y sin censura, con soporte de MTP (multi-token prediction) y una tabla n-gram (PLE/Engram) de aproximadamente 20 GB.

Está orientado a despliegue en GPUs Volta (SM70) mediante 1Cat-vLLM, lo que lo convierte en una opción específica para hardware profesional más antiguo que no dispone de las rutas de cuantización nativas de las arquitecturas más recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con MTP y tabla n-gram (PLE/Engram) |
| Parametros totales | 42.730.400.403 (~42,7 mil millones) |
| Parametros activos | ~3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea max_model_len=8192) |
| Tipos de cuantizacion | NVFP4 (expertos MoE, grupo 16), FP8 E4M3 per-tensor (tabla n-gram), BF16 (atención, embeddings, normas, lm_head, MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización NVFP4/FP8/BF16 mixta) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 42.730 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Incluye componentes específicos como MTP (multi-token prediction) con sus propios expertos, hyper-connections y una tabla n-gram (PLE/Engram) que representa unos 20 GB del payload total. La cuantización NVFP4 se aplicó con nvidia-modelopt 0.48.0 usando cuantizadores de tensor (NVFP4QTensor.quantize y FP8QTensor.quantize), con escalado basado en amax y sin datos (data-free), en streaming por CPU y procesando un experto cada vez.

El esquema de cuantización aplica NVFP4 con grupo de tamaño 16 a los expertos MoE (gate_proj y up_proj fusionados, y down_proj), FP8 E4M3 por tensor a la tabla n-gram, y mantiene en BF16 la atención, embeddings, normas, lm_head, MTP (incluidos sus expertos) y hyper-connections. El factor de escala de pesos se deriva de amax / (6 * 448) y el input_scale se fija en 1.0. No fue necesario fusionar LoRA porque la fuente ya era un checkpoint BF16 de Hugging Face. El modelo base es un fine-tune de Qwen4-35B-A3B con la variante LiberShift, que añade abliteración (eliminación de mecanismos de rechazo) y ausencia de censura.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Procesamiento multimodal de imagen-texto a texto (pipeline image-text-to-text).
- Capacidad de predicción multi-token (MTP) para acelerar la decodificación.
- Modelo abliterado y sin censura (uncensored): no aplica rechazos por defecto en contenido sensible.
- Soporte de tabla n-gram (PLE/Engram) para memoria asociativa de secuencias.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs Volta (SM70): el modelo está específicamente optimizado para rutas MoE fusionadas en SM70 mediante 1Cat-vLLM, lo que permite ejecutar un MoE de 42,7 mil millones de parámetros en hardware profesional más antiguo (por ejemplo, V100) con cuantización NVFP4.
- Inferencia multimodal en producción: al ser un modelo image-text-to-text, puede procesar imágenes junto con texto para tareas de descripción, extracción de información o respuesta a preguntas visuales.
- Generación de contenido sin restricciones: la variante LiberShift abliterada y uncensored es adecuada para aplicaciones de investigación que requieren respuestas sin filtros de rechazo, como estudios de seguridad o generación creativa sin restricciones.
- Aceleración mediante MTP: la predicción multi-token permite reducir la latencia en generación autoregresiva, útil en aplicaciones interactivas donde el tiempo de respuesta es crítico.
- Despliegue con memoria limitada: la tabla n-gram de ~20 GB puede descargarse a CPU con -lzm on (lazy mmap) o -ot per_layer_token_embd=CPU, permitiendo ejecutar el modelo en configuraciones de 2x16 GB con tensor_parallel_size=2.
- Investigación sobre cuantización NVFP4: el repositorio incluye el script quantize-nvfp4-qwen4.py, que sirve como referencia reproducible para cuantizar modelos Qwen4 MoE con nvidia-modelopt en esquemas compatibles con RadixArk/Venus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 47,4 GB en NVFP4 (repositorio de 46,9 GB). La tabla n-gram (PLE) representa ~20 GB del payload y puede descargarse a CPU.
- GPU recomendadas: GPUs Volta (SM70), como V100, con la build de 1Cat-vLLM para rutas MoE fusionadas.
- Configuración mínima documentada: 2x16 GB con tensor_parallel_size=2, descargando la tabla n-gram a CPU.
- Opciones de despliegue: 1Cat-vLLM (build Volta/SM70) es el runtime probado; el modelo usa la librería transformers y es compatible con vLLM.
- Estrategias de memoria: -lzm on (lazy mmap) o -ot per_layer_token_embd=CPU para la tabla n-gram; nunca combinar ambas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-NVFP4 | 42,7B totales / ~3B activos | no disponible | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face, vía 1Cat-vLLM |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift (base) | 42,7B totales / ~3B activos | no disponible | BF16 (114,1 GB) | Apache 2.0 | Hugging Face |
| RadixArk/Venus Qwen4-35B-A3B (referencia de esquema) | ~35B clase A3B | no disponible | NVFP4 equivalente | no disponible | Hugging Face |

La diferencia principal frente al modelo base es el tamaño (47,4 GB frente a 114,1 GB) y la compatibilidad con SM70. Frente a los packs de RadixArk/Venus, el esquema de cuantización es numéricamente intercambiable, diferenciándose solo en los pesos de partida.

## Limitaciones y advertencias

- Modelo abliterado y uncensored: no aplica rechazos por defecto, lo que puede producir contenido sensible o inapropiado sin filtros; requiere moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo de lenguaje, puede generar información incorrecta.
- Dependencia de runtime específico: requiere 1Cat-vLLM (build Volta/SM70) para las rutas MoE fusionadas; no se garantiza funcionamiento en otros runtimes sin validación.
- Restricción de memoria: la tabla n-gram de ~20 GB exige estrategias de descarga a CPU; no deben combinarse -lzm on y -ot per_layer_token_embd=CPU.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Contexto máximo no documentado: el ejemplo usa max_model_len=8192, pero no se confirma el límite real.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan comparar objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Swift-Qwen4-35B-A3B-LiberShift-NVFP4
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Runtime 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
