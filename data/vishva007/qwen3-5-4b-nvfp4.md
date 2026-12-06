# Vishva007/Qwen3.5-4B-NVFP4

## Resumen

Qwen3.5-4B-NVFP4 es una version cuantizada a NVFP4 del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario Vishva007 (la model card hace referencia a OpenTensorLab). Se trata de una cuantizacion de pesos en 4 bits (W4A16: pesos FP4, activaciones en 16 bits) generada con AutoRound, el metodo de cuantizacion basado en descenso de gradiente con signo de Intel, y exportada mediante compressed-tensors en formato llm_compressor. El objetivo es reducir el peso en memoria del modelo base manteniendo la fidelidad numerica en tareas de razonamiento, codigo y vision.

El modelo base es un transformer multimodal de aproximadamente 4.540 millones de parametros (4.539.265.536 segun los safetensors) con soporte de texto e imagen (pipeline image-text-to-text), capacidades de razonamiento y decodificacion especulativa mediante Multi-Token Prediction (MTP). La cuantizacion preserva en BF16 el torre de vision y los modulos `linear_attn`, `mtp` y `mtp.fc`, de modo que las capacidades visuales y el mecanismo de decodificacion especulativa no sufren regresion.

Es relevante ahora porque permite desplegar un modelo multimodal de 4B con contexto largo en GPUs con soporte de FP4 (arquitecturas Blackwell y posteriores) mediante vLLM, con tool calling y decodificacion especulativa MTP activables por configuracion. La licencia Apache 2.0 facilita su uso comercial, aunque el ecosistema de inferencia compatible con NVFP4 sigue siendo limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) con capas de atencion lineal (`linear_attn`) y cabezas MTP para decodificacion especulativa; familia Qwen3.5 |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 18000` y `max_length` de 65536 para el procesador multimodal |
| Tipos de cuantizacion | NVFP4 (W4A16), grupo de tamano 16, simetrica; vision tower y modulos `linear_attn`, `mtp`, `mtp.fc` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / llm_compressor) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de los modulos preservados durante la cuantizacion: existencia de un torre de vision (`visual` / `quant_nontext_module`), capas de atencion lineal (`linear_attn`) y cabezas de Multi-Token Prediction (`mtp`, `mtp.fc`). El pipeline declarado es image-text-to-text, lo que confirma entrada multimodal de imagen y texto con salida de texto. No se especifican el numero de capas, dimensiones ocultas ni el esquema exacto de atencion.

Respecto al entrenamiento, no hay informacion disponible sobre volumen de tokens, composicion del dataset ni si se aplicaron RLHF o DPO. Lo que si documenta la model card es el proceso de cuantizacion: AutoRound con esquema NVFP4, grupo de 16, simetria activada, 1200 iteraciones, 512 muestras de calibracion, tamano de lote 8 y longitud de secuencia 2048, con `torch.compile` desactivado. La innovacion destacable es la preservacion en bfloat16 de los pesos nativos de MTP para no degradar la decodificacion especulativa, y del torre de vision para mantener precision en OCR y razonamiento visual.

## Capacidades

- Generacion de texto conversacional y razonamiento, con soporte de modo thinking configurable mediante plantilla de chat (`enable_thinking`).
- Comprension de imagenes: pipeline image-text-to-text con procesador multimodal, hasta 50 imagenes por prompt segun el ejemplo de despliegue y `max_pixels` de 10.485.760.
- Tool calling / function calling nativo, con parser `qwen3_coder` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso como agente, apoyado por contexto largo y tool calling.
- Decodificacion especulativa mediante MTP con `num_speculative_tokens` ajustable entre 1 y 3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar conversaciones multi-turno con imagenes adjuntas (capturas, facturas, fotos de producto) gracias al torre de vision preservado en BF16 y a la ventana de contexto configurable en vLLM.
- Extraccion de datos de documentos (OCR y parsing de facturas o formularios): la conservacion del modulo visual en BF16 evita la perdida de precision que sufriria una cuantizacion agresiva del torre de vision.
- Agentes con tool calling: integracion en orquestadores que requieran function calling, usando `--enable-auto-tool-choice` y el parser `qwen3_coder` de vLLM para generar llamadas estructuradas.
- Asistentes de codigo y razonamiento tecnico: el modelo base pertenece a la familia Qwen3.5, orientada a razonamiento y generacion de codigo; la cuantizacion NVFP4 reduce el coste de servir estas cargas en produccion.
- Despliegue de bajo coste en GPUs Blackwell: al usar FP4 con grupo de 16, el modelo ocupa menos memoria y permite mayor concurrencia (`--max-num-seqs 128`) en hardware compatible.
- Servicio de inferencia de baja latencia: la decodificacion especulativa MTP con 3 tokens especulativos acelera el throughput en entornos vLLM con `--enable-prefix-caching` y `--enable-chunked-prefill`.
- Procesamiento de lotes de imagenes en pipelines de analisis: con `max_pixels` alto y hasta 50 imagenes por prompt, encaja en tareas de comparacion o resumen de multiples capturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 21,4 GB, aunque parte de ese tamano corresponde a pesos en BF16 no cuantizados (vision tower, `linear_attn`, `mtp`). Para inferencia en NVFP4 se requiere una GPU con soporte de FP4 nativo; el ejemplo de vLLM usa `--gpu-memory-utilization 0.90` y cache KV en FP8.
- GPU recomendadas: arquitecturas Blackwell (serie B200 y posteriores) para aprovechar NVFP4. No hay confirmacion en la informacion disponible de soporte en Ada Lovelace (RTX 4090) o anteriores para este esquema.
- GPU de consumo: no disponible; la viabilidad en RTX 4090 u otras consumer depende del soporte de NVFP4 en el backend, no confirmado.
- Opciones de despliegue: vLLM es el backend documentado, con `--trust-remote-code`, `--dtype bfloat16`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill` y configuracion MTP. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que MTP acelera el throughput de inferencia y que `num_speculative_tokens` puede ajustarse entre 1 y 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Vishva007/Qwen3.5-4B-NVFP4 | 4,54 B | No disponible (ejemplo con 18k) | Texto + imagen | NVFP4 W4A16 | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4,54 B | No disponible | Texto + imagen | BF16 | Apache 2.0 |
| Alternativas de 4B cuantizadas a 4 bits (GPTQ/AWQ) | ~4 B | Variable | Texto (mayoria) | INT4 W4A16 | Variable |

La comparativa se limita al modelo base y a esquemas de cuantizacion INT4 convencionales, ya que no se dispone de datos de rendimiento de esta version NVFP4 ni de otros modelos comparables en la informacion proporcionada. La diferencia principal frente al base es el menor uso de memoria a costa de requerir hardware con soporte FP4.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks que cuantifiquen la perdida de calidad frente al modelo base en BF16.
- El esquema NVFP4 requiere hardware y versiones de vLLM compatibles; en GPUs sin soporte FP4 el modelo puede no ser desplegable o degradar su rendimiento.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones por idioma; deben asumirse los del modelo base Qwen3.5-4B, no verificados aqui.
- El contexto maximo real no esta declarado; los 18.000 tokens del ejemplo de despliegue son una configuracion de servidor, no necesariamente el limite del modelo.
- La licencia Apache 2.0 permite uso comercial, pero la model card incluye enlaces de afiliado a RunPod y plantillas de terceros que no forman parte del modelo.
- El identificador del repo (Vishva007) difiere del nombre indicado en la model card (OpenTensorLab); conviene verificar la procedencia antes de usarlo en produccion.
- La cuantizacion preserva modulos criticos en BF16, lo que implica que el ahorro de memoria es menor que el de una cuantizacion completa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- AutoRound (Intel): https://github.com/intel/auto-round
- RunPod (enlace de afiliado incluido en la model card): https://runpod.io?ref=iabrlp7z
