# ThalisAI/solstice-prism-140m-t5gemma2b-fp8

## Resumen

Solstice Prism 140M fp8 es la versión cuantizada en fp8 de Solstice Prism 140M, un codificador de texto pequeno (140 millones de parametros) desarrollado por ThalisAI como componente del sistema de generacion de pixel art Solstice. Se obtiene por destilacion del codificador de T5Gemma-2b y actua como el text encoder principal de Solstice 62M, el modelo de imagen de la misma familia.

La variante fp8 aplica una cuantizacion weight-only en formato `float8_e4m3fn` con una escala bf16 por fila de salida, reduciendo el fichero de pesos de 638 MB a 162 MB y la memoria GPU del codificador de 0,60 GB a 0,15 GB sin necesidad de un paso de conversion adicional. Las activaciones se siguen calculando en bf16 o fp32, por lo que no hay ganancia de velocidad, solo de memoria y de tamano de descarga.

Es relevante ahora porque permite ejecutar el codificador de Solstice en GPUs de consumo con poca VRAM, y porque la version 3 (2026-12-25) del modelo base amplia el vocabulario a 85.895 filas y mejora el manejo de mayusculas y erratas, manteniendo compatibilidad de formato y de codigo de carga. La ficha recoge los datos disponibles en la informacion proporcionada; no se han encontrado datos publicos de benchmarks ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder T5Gemma (derivado por destilacion de T5Gemma-2b); codigo propio `solstice_prism` |
| Parametros totales | 140 millones (segun el nombre y la documentacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 weight-only (`float8_e4m3fn` con escala bf16 por fila); existe ademas la version fp32/bf16 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (Model Derivative de Gemma) sujeto a Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (`model_fp8.safetensors`, 162 MB; formato metadata `solstice-fp8-rows`) |

## Arquitectura y entrenamiento

Solstice Prism 140M es un encoder basado en la arquitectura T5Gemma, destilado como sustituto mas ligero del encoder de T5Gemma-2b. La cuantizacion fp8 almacena cada capa lineal y de embedding con `.weight` en `float8_e4m3fn` y `.weight_scale` en bf16 (una escala por fila de salida), de modo que el peso efectivo es `weight x weight_scale`. El resto de tensores (normalizaciones, sesgos y tabla de remapeo de tokens) conservan su dtype original. Las claves son los nombres estandar del state dict y el fichero declara el formato `solstice-fp8-rows`.

No consta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. La version 3 del modelo base amplia el vocabulario a 85.895 filas (frente a 57.785), incorpora 32 tokens de disparo reservados `<unusedN>` y mejora el tratamiento de mayusculas y erratas. La carga requiere PyTorch 2.1 o superior y una version de safetensors compatible con `F8_E4M3`. El codificador se usa exclusivamente como text encoder de Solstice 62M; la fp8 no acelera la inferencia porque las activaciones se calculan en bf16/fp32.

## Capacidades

- Extraccion de features y representaciones de texto (pipeline `feature-extraction`).
- Codificacion de prompts para un modelo generativo de imagenes pixel art (Solstice 62M).
- Manejo de 85.895 entradas de vocabulario en la version 3, con mejora en mayusculas y erratas.
- 32 tokens de disparo reservados `<unusedN>` utilizables como disparo de estilos o conceptos.
- Ejecucion tanto en CUDA (bf16) como en CPU (fp32).
- Sin funciones de generacion de texto, tool calling, agentes, vision ni audio (el modelo es un encoder puro).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de sprites pixel art a partir de prompts: usar el codificador como text encoder de Solstice 62M con `generate.py --text-encoder prism-140m-fp8`; reduce la VRAM del codificador de 0,60 GB a 0,15 GB.
- Entornos con GPUs de consumo: ejecutar el pipeline completo de Solstice en tarjetas con poca VRAM gracias a la huella reducida del codificador.
- Nodos de ComfyUI: integrarlo como `Solstice Prism 140M fp8` en el Pixel Art Text Encoder Loader de Pixel Art Nodes con `allow_download` activo.
- Despliegue en CPU: usar la ruta de calculo en fp32 para pruebas, demos o entornos sin GPU.
- Encodings de prompts a escala: procesar lotes de captions o prompts para precomputar embeddings antes de generar imagenes, ahorrando memoria del codificador.
- Iteracion de estilos con tokens de disparo: aprovechar los 32 tokens `<unusedN>` reservados para prompt-engineering de estilos en Solstice.
- Experimentacion con cuantizacion weight-only fp8: emplearlo como referencia de implementacion de cuantizacion por filas con escalas bf16 y validar cambios de calidad frente al fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad del codificador frente a la version fp32, medidas en una RTX A6000 con Solstice 62M 1.0 (d62-1224) Regular, 30 pasos Heun y guidance 4, comparando 16 captions con dos bloques de semilla:

| Encoder | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| Solstice Prism 140M fp32 | 0,60 GB | 2,1 s | referencia | referencia |
| Este fichero (fp8) | 0,15 GB | 2,2 s | 97,0% | 9,8 |

## Requisitos de hardware

- VRAM estimada del codificador: 0,15 GB en fp8, frente a 0,60 GB en fp32.
- GPU recomendadas: no disponible en la documentacion; las mediciones se hicieron en una RTX A6000.
- Cabe en GPUs de consumo sin problema por parte del codificador; el consumo principal vendra del modelo de imagen Solstice 62M.
- Opciones de despliegue: libreria `transformers` con codigo `solstice_prism`, script `generate.py` de Solstice 62M, y ComfyUI mediante Pixel Art Nodes.
- Tipos de calculo: CUDA con activaciones bf16 y CPU con activaciones fp32.
- Latencia y throughput estimados: no disponible; la cuantizacion fp8 no aporta ganancia de velocidad, solo reduce memoria y descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria GPU del encoder | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice Prism 140M fp8 (este) | 140M | fp8 weight-only | 0,15 GB | Gemma Terms of Use | Fichero 162 MB, solapamiento 97,0% frente a fp32 |
| Solstice Prism 140M fp32 (base) | 140M | fp32/bf16 | 0,60 GB | Gemma Terms of Use | Referencia de calidad; fichero 638 MB |
| T5Gemma-2b encoder | no disponible | no disponible | no disponible | no disponible | Modelo fuente del que se destila Prism |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion fp8 cambia algunos pixeles: se conserva el sujeto y la composicion del sprite, pero difieren un pequeno porcentaje de pixeles de silueta y algunos tonos (diferencia de color de 9,8 sobre 255).
- Solo los pesos estan en fp8; no hay aceleracion de inferencia, unicamente menor memoria y menor descarga.
- Para obtener el resultado mas cercano a las condiciones de entrenamiento hay que usar el encoder fp32 o bf16.
- Riesgo de alucinacion no aplicable como modelo generativo, pero el codificador puede producir representaciones pobres ante prompts fuera de dominio o con vocabulario no visto.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Restricciones de licencia: al ser un Model Derivative de Gemma, el uso queda sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; revisar `NOTICE` para las modificaciones.
- Requiere PyTorch 2.1 o superior y soporte de `F8_E4M3` en safetensors.
- Para fijar la version 2 hay que usar la revision `06c975ea03514f856bfeb9f40f6a174caaa77cd4`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b-fp8
- Modelo base (Prism 140M): https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Generador de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
