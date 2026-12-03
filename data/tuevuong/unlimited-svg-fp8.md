# tuevuong/Unlimited-SVG-FP8

## Resumen

Unlimited-SVG-FP8 es una versión cuantizada en FP8 del modelo baidu/Unlimited-SVG, un modelo vision-language de tipo Mixture of Experts (MoE) con 3.336 millones de parámetros totales y 0.5 mil millones activos, disenado especificamente para convertir cualquier imagen en un grafico vectorial SVG estructurado y editable. Lo desarrolla el usuario tuevuong a partir del modelo base de Baidu, y su proposito es hacer practica la generacion de SVGs de mas de 10.000 tokens en una sola GPU consumer de gama alta.

La cuantizacion reduce el checkpoint de 6.7 GB en BF16 a 3.5 GB en FP8 (E4M3, weight-only, con activaciones dinamicas por token), lo que permite cargar el modelo en aproximadamente 3.7 GB de VRAM en vLLM. Esta construido especificamente para GPUs NVIDIA Blackwell (serie RTX 50 y clase B, sm_100–sm_120), donde los tensor cores FP8 hacen viable la inferencia con contexto de 32K tokens en tarjetas de 16–24 GB.

El modelo es relevante porque combina un pipeline de vision (basado en DeepSeek-OCR con ramas CLIP y SAM) con un decoder de lenguaje MoE, y la cuantizacion preserva la paridad matematica con la ruta de cuantizacion online de vLLM, evitando la conversion en tiempo de ejecucion y garantizando escalas deterministas. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language (DeepseekOCRForCausalLM / UnlimitedSVGForCausalLM), transformer con ramas de vision CLIP y SAM |
| Parametros totales | 3.336.106.240 |
| Parametros activos | 0.5 mil millones (3B-A0.5B segun la model card) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada de servicio) |
| Tipos de cuantizacion | FP8 E4M3 weight-only con activaciones dinamicas por token; escalas de pesos por tensor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizado FP8), libreria vLLM |
| Modelo base | baidu/Unlimited-SVG |
| Tamano del repositorio | 3.8 GB |
| Entrada de imagen | canvas 2048 x 2048, vista global sin tiling |

## Arquitectura y entrenamiento

El modelo base es un MoE vision-language de 3.336 millones de parametros totales con 0.5 mil millones activos por token. La arquitectura combina un encoder de vision con ramas CLIP y SAM (bloques SAM, embeddings, router gates, normas y proyector permanecen en bf16) con un decoder de lenguaje de tipo Mixture of Experts que incluye una capa densa con `gate_up_proj` fusionado. El pipeline se etiqueta como `deepseek_vl_v2` y `deepseek-ocr`, lo que indica que reutiliza componentes del modelo DeepSeek-OCR para el procesamiento de imagen.

La cuantizacion FP8 aplica escalas por tensor a los pesos y activaciones dinamicas por token, replicando exactamente la receta de la cuantizacion online `--quantization fp8` de vLLM para esta arquitectura, pero congelada offline. Solo se cuantizan los pesos lineales que el modulo nativo `DeepseekOCR` de vLLM cuantiza: atencion y MLP del LM, expertos (incluido el `gate_up_proj` denso fusionado) y las proyecciones `qkv_proj/fc1/fc2/out_proj` de la rama CLIP. No se usa cuantizacion block-wise porque la capa densa fusionada tiene dos mitades de 6848 filas y la rejilla de escalas [128,128] no puede representar ese parametro (108 filas de bloque frente a 107). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Conversion de imagenes a SVG: genera graficos vectoriales estructurados, editables y validos a partir de una imagen de entrada, con estructura, orden de trazos y coordenadas que siguen el grafo de escena de la imagen.
- Generacion de SVG de mas de 10.000 tokens, con `max_tokens` recomendado de 30.000.
- Procesamiento de imagen con vista global de 2048 x 2048 y padding a lienzo cuadrado con gris (127,127,127), composicion alfa sobre blanco.
- Vision-language: pipeline image-text-to-text con encoder CLIP y bloques SAM.
- Control de temperatura: 0–0.3 para CAD, diagramas y graficos; 0.5–0.8 para escenas naturales; decodificacion greedy determinista.
- Salida validable como XML (el cliente de ejemplo valida el SVG con ElementTree).
- No se documenta soporte de tool calling, function calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de planos tecnicos y CAD: con temperatura 0–0.3 el modelo reproduce diagramas y esquemas con coordenadas fieles, lo que permite convertir bocetos o capturas en SVG editables para herramientas de diseno vectorial.
- Vectorizacion de graficos y charts: a partir de una captura de un grafico de barras o lineas, el modelo genera un SVG con estructura de escena, util para regenerar figuras en documentacion tecnica o presentaciones.
- Conversion de logotipos e iconos: la entrada se normaliza a 2048 x 2048 con composicion alfa, y la salida SVG permite escalar sin perdida para manuales de marca o interfaces.
- Reproduccion de escenas naturales: con temperatura 0.5–0.8 el modelo genera ilustraciones vectoriales estilizadas de fotografias, adecuadas para material editorial o web.
- Automatizacion de pipelines de documentacion: el cliente de ejemplo valida el SVG con ElementTree y permite reintentar si la generacion no cierra la etiqueta, lo que facilita integrarlo en un pipeline que convierta capturas en figuras vectoriales para documentacion tecnica.
- Servicio de inferencia en una sola GPU consumer: con 3.7 GB de pesos y contexto de 32K en una tarjeta Blackwell de 16 GB, se puede desplegar como endpoint compatible con OpenAI mediante vLLM y atender peticiones de conversion bajo demanda.
- Prototipado de herramientas de diseno asistido: la salida SVG editable permite a un editor grafico manipular trazos y coordenadas generados por el modelo en lugar de partir de una imagen raster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta comparativas de tamano y memoria:

| Metrica | BF16 original | Esta version FP8 |
|---|---|---|
| Tamano del checkpoint | 6.7 GB | 3.5 GB (−48 %) |
| Memoria GPU al cargar en vLLM | ~6.9 GB | ~3.7 GB |
| Contexto en GPU de 16 GB (32K tokens) | al limite | holgado, ~2.9 concurrentes |
| Paridad de salida | referencia | coincide con `--quantization fp8` online |
| Error relativo maximo por peso | — | ~3.5 % (E4M3 por tensor) |

En la muestra de referencia, la generacion FP8 produjo 502 tokens frente a 547 del BF16, con grafo de escena identico.

## Requisitos de hardware

- VRAM estimada: ~3.7 GB de pesos, ~2.0 GB de KV cache en bf16 a 32K tokens y ~1.5 GB de activaciones y grafos; minimo 16 GB de VRAM para la configuracion de 32K.
- GPU recomendadas: cualquier NVIDIA Blackwell (RTX 50 series y clase B, sm_100–sm_120). Los kernels CUTLASS FP8 `scaled_mm` y Triton FP8 MoE cubren sm_120 de serie.
- Cabe en GPU consumer Blackwell de 16 GB y 24 GB; en tarjetas de 32+ GB se recomienda `--gpu-memory-utilization 0.85`.
- Utilizacion de memoria sugerida: 0.75 en 16 GB, 0.80 en 24 GB, 0.85 en 32+ GB.
- Software: driver con CUDA 12.8+ (CUDA 13 recomendado), vLLM con soporte nativo de DeepSeek-OCR (≥ 0.11, validado hasta la linea 0.33/0.34).
- Despliegue: vLLM con imagen Docker `vllm/vllm-openai:latest`, `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 1`, `--no-enable-prefix-caching`, `--mm-processor-cache-gb 0` y `--limit-mm-per-prompt '{"image":1}'`.
- No se debe pasar `--quantization fp8`: el checkpoint ya esta cuantizado y `quantization_config` en `config.json` dirige la carga.
- El procesador de imagen debe fijarse a vista global 2048 x 2048 sin tiling (el valor por defecto upstream es 1024 con tiling).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuevuong/Unlimited-SVG-FP8 | 3.336 M totales, 0.5 M activos | 32.768 | FP8 E4M3 weight-only | MIT | Hugging Face, vLLM |
| baidu/Unlimited-SVG (BF16) | 3.336 M totales, 0.5 M activos | 32.768 (config recomendada) | BF16 | no disponible | Hugging Face |
| DeepSeek-OCR (arquitectura de referencia) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP8 por tensor anade un error relativo maximo de ~3.5 % por peso; para trabajo de coordenadas de alta fidelidad, el original en BF16 sigue siendo la referencia.
- La generacion puede no cerrar la etiqueta SVG si se alcanza el limite de tokens; el cliente de ejemplo valida con ElementTree y conviene reintentar o elevar el limite.
- Requiere reescribir el procesador de imagen de vLLM para fijar BASE_SIZE e IMAGE_SIZE a 2048 y CROP_MODE a False; con los valores por defecto (1024 con tiling) el resultado no es correcto.
- Solo funciona en GPUs NVIDIA Blackwell; no hay soporte documentado para arquitecturas anteriores ni para CPU.
- La cuantizacion solo es valida si se cuantiza exactamente el conjunto de pesos lineales que el modulo nativo de vLLM cuantiza; un conjunto distinto corrompe las caracteristicas de forma silenciosa.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- La licencia MIT permite uso comercial, pero se desconoce la licencia y las condiciones del modelo base baidu/Unlimited-SVG.
- El modelo esta pensado para una sola imagen por prompt (`--limit-mm-per-prompt '{"image":1}'`) y `--max-num-seqs 1`, lo que limita el throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuevuong/Unlimited-SVG-FP8
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Documentacion de cuantizacion FP8 en vLLM: https://docs.vllm.ai/en/latest/features/quantization/fp8.html
