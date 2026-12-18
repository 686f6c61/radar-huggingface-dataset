# ThalisAI/solstice-t5gemma-2b-encoder-fp8

## Resumen

ThalisAI/solstice-t5gemma-2b-encoder-fp8 es una cuantización weight-only en fp8 del codificador (encoder) del modelo google/t5gemma-2b-2b-ul2, publicada por ThalisAI. No es un modelo generativo completo: es únicamente la mitad codificadora de un T5Gemma-2b, pensada para usarse como text encoder del modelo de generación de pixel art Solstice 62M (ThalisAI/solstice-62m-pixel-art). El decodificador no está incluido.

La relevancia práctica está en el tamaño: el repositorio original de google/t5gemma-2b-2b-ul2 ocupa 11,2 GB (encoder y decoder en fp32), mientras que este archivo `model_fp8.safetensors` ocupa 2,62 GB y requiere 2,44 GB de VRAM para el encoder, frente a 4,87 GB en bf16 y 9,82 GB en fp32. La cuantización es solo de pesos: las activaciones se calculan en bf16 (CUDA) o fp32 (CPU), por lo que no hay ganancia de velocidad, únicamente menos memoria y una descarga más pequeña.

El modelo se distribuye bajo los términos de uso de Gemma y está etiquetado en Hugging Face con el pipeline `feature-extraction`, con 55 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder T5Gemma-2b, solo codificador; derivado de google/t5gemma-2b-2b-ul2) |
| Parametros totales | no disponible (modelo base de 2B; el archivo fp8 pesa 2,62 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only fp8 (`float8_e4m3fn`) con una escala bf16 por fila de salida; activaciones en bf16/fp32 |
| Idiomas soportados | no disponibles (tokenizer de Gemma sin modificar) |
| Licencia | Gemma Terms of Use (Model Derivative de Gemma; sujeto a Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (`model_fp8.safetensors`, 2,62 GB; metadatos `solstice-fp8-rows`) |

## Arquitectura y entrenamiento

El modelo es un codificador T5Gemma-2b, derivado de google/t5gemma-2b-2b-ul2. T5Gemma es una familia de modelos encoder-decoder que adapta la arquitectura Gemma a un esquema T5 (encoder-decoder), combinando bloques transformer con atención y componentes propios de Gemma. En este repositorio solo se incluye el encoder; el decoder del modelo base no se distribuye.

No hay información sobre el entrenamiento realizado por ThalisAI: no se indica número de tokens, composición del dataset ni si hubo RLHF, DPO o entrenamiento adicional. Lo único documentado es la cuantización: cada capa lineal y de embedding almacena `<module>.weight` como `float8_e4m3fn` y `<module>.weight_scale` como una escala bf16 por fila de salida, de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (norms, biases) conserva su dtype original. Las claves son los nombres estándar del state-dict del modelo y los metadatos del archivo registran el formato como `solstice-fp8-rows`. La carga requiere PyTorch 2.1 o superior y una versión de safetensors compatible con `F8_E4M3`.

## Capacidades

- Codificación de texto (feature extraction): produce representaciones del texto de entrada para condicionar modelos generativos, en concreto el modelo de pixel art Solstice 62M.
- Uso como text encoder en pipelines de generación de imágenes: el modelo card lo presenta como el encoder de Solstice 62M, con integración directa en `generate.py` y en ComfyUI mediante Pixel Art Nodes.
- Ejecución en CUDA (cómputo en bf16) y en CPU (cómputo en fp32).
- Carga directa sin paso de conversión: el archivo fp8 se carga tal cual, con un tiempo de carga de 1,8 s frente a 8,7 s si la conversión se hace en el momento de la carga.
- No es un modelo generativo: no genera texto, no hace razonamiento, no soporta tool calling ni agentes, y no se documentan capacidades multilingües ni de visión.

## Casos de uso

- Generación de pixel art condicionada por texto: usar este encoder como text encoder de Solstice 62M para convertir prompts como "a knight in silver armour holding a sword, facing left" en representaciones que guían la difusión; es el caso de uso principal documentado.
- Despliegue en entornos con VRAM limitada: al necesitar 2,44 GB de VRAM frente a 9,82 GB en fp32, permite ejecutar el pipeline de Solstice en GPUs donde el encoder fp32 no cabría.
- Integración en ComfyUI: Pixel Art Nodes expone este modelo como `Solstice T5Gemma-2b fp8` en el Pixel Art Text Encoder Loader, con descarga automática al activar `allow_download`.
- Reducción de tamaño de descarga en pipelines reproducibles: el repositorio pesa 2,62 GB frente a 11,2 GB del upstream, lo que facilita distribuir el pipeline en imágenes de contenedor o entornos con ancho de banda limitado.
- Experimentación con cuantización fp8 en encoders de texto: el modelo card documenta métricas de fidelidad (solapamiento de silueta del 96,9 % y diferencia de color de 7,4 sobre 255 respecto a fp32), lo que lo hace útil como referencia para evaluar el impacto de fp8 en encoders.
- Evaluación de compromisos memoria-fidelidad: permite comparar sprites generados con encoder fp32, bf16 y fp8 bajo el mismo ruido para decidir qué precisión usar en producción.
- Uso como encoder de características en tareas de extracción: el pipeline declarado es `feature-extraction`, por lo que puede emplearse para obtener embeddings de texto, aunque no se documentan evaluaciones en esa tarea.

## Benchmarks y rendimiento

El modelo card incluye una comparativa de fidelidad medida en una RTX PRO 5000 Blackwell con el modelo Regular de Solstice (30 pasos Heun, guidance 4), con 16 captions y dos bloques de semillas, comparando cada sprite con el del encoder fp32 bajo el mismo ruido:

| Encoder | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| T5Gemma-2b fp32 | 9,82 GB | 5,5 s | referencia | referencia |
| T5Gemma-2b bf16 | 4,87 GB | 2,3 s | 98,4 % | 4,0 |
| T5Gemma-2b fp8, convertido al cargar | 2,44 GB | 8,7 s | 96,9 % | 7,4 |
| Este archivo | 2,44 GB | 1,8 s | 96,9 % | 7,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el encoder: 2,44 GB en fp8, frente a 4,87 GB en bf16 y 9,82 GB en fp32.
- GPU recomendadas: el modelo card cita mediciones en una RTX PRO 5000 Blackwell; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, con 2,44 GB de VRAM para el encoder (más la memoria del modelo de imagen Solstice 62M que lo acompaña).
- Opciones de despliegue: `generate.py` del repositorio Solstice 62M (con `--text-encoder t5gemma-fp8` o ruta local con `--text-encoder-dtype fp8`), ComfyUI mediante Pixel Art Nodes, y carga directa con transformers/PyTorch 2.1 o superior. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de carga de 1,8 s en la configuración medida; no se documentan cifras de latencia por token ni throughput. Al ser cuantización weight-only con activaciones en bf16/fp32, no hay ganancia de velocidad respecto a bf16, solo ahorro de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria encoder | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-t5gemma-2b-encoder-fp8 | no disponible (base 2B) | no disponible | 2,44 GB | Gemma Terms of Use | Hugging Face (55 descargas) |
| google/t5gemma-2b-2b-ul2 (fp32, encoder+decoder) | 2B (encoder y decoder) | no disponible | 9,82 GB (solo encoder) | Gemma Terms of Use | Hugging Face (upstream) |
| T5Gemma-2b bf16 (encoder) | 2B | no disponible | 4,87 GB | Gemma Terms of Use | derivado del upstream |

La comparativa se limita a las variantes del mismo modelo base documentadas en el model card; no se dispone de datos de otros encoders comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye el encoder: no es un modelo generativo y no puede producir texto ni imágenes por sí solo; requiere el modelo Solstice 62M para generar sprites.
- La cuantización fp8 altera algunos píxeles: los sprites conservan sujeto y composición, pero difiere un pequeño porcentaje de píxeles de silueta y algunos tonos, aproximadamente el doble que la diferencia entre bf16 y fp32.
- Sin ganancia de velocidad: al ser weight-only, las activaciones se calculan en bf16 o fp32; solo se reduce memoria y tamaño de descarga.
- Para máxima fidelidad a las condiciones de entrenamiento se recomienda usar el encoder fp32 o bf16.
- Licencia Gemma: uso sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; es un Model Derivative de Gemma y hay que revisar las restricciones de uso comercial y las obligaciones de atribución.
- Requiere PyTorch 2.1 o superior y una versión de safetensors compatible con `F8_E4M3`; versiones anteriores no podrán cargar el archivo.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; el tokenizer es el de Gemma sin modificar.
- Riesgo de alucinación: no aplica directamente al ser un encoder, pero los sprites generados por el pipeline dependen de la fidelidad del encoder y pueden diferir respecto a fp32.
- El modelo tiene 55 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-t5gemma-2b-encoder-fp8
- Modelo base: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
