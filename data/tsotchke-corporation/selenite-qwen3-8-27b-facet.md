# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet

## Resumen

Selenite-Qwen3.8-27B-Facet es un checkpoint multimodal comprimido derivado de Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0), desarrollado por Tsotchke Corporation mediante su pipeline de compresion GeoRefine. El modelo conserva las capacidades de texto, imagen y video del modelo base, pero almacena los pesos en el formato contenedor unificado GLC (`.glcu`, cabecera `GLC-UNI1`), reduciendo el peso de 54,713 GB en BF16 a 20,944 GB, un 61,7 % menos (2,6124x de reduccion) a 5,4726 bits por peso de media.

La propuesta tecnica es una compresion sin perdida certificada: los kernels CUDA de `glc-uni-runtime` decodifican pesos de anchura de bloque 16 (BW16) directamente durante la multiplicacion matriz-vector sin materializar matrices BF16 densas en VRAM. La verificacion de ida y vuelta confirma reconstruccion bit-exacta en 1.184 de 1.184 tensores, lo que permite ejecutar un modelo de 27B con contexto de 32K en una sola GPU de 24 GB.

Es relevante ahora porque combina tres elementos poco frecuentes: compresion certificada sin perdida, un codec de cache KV (`glc_kv_cache` K4/V4, 3,56x menor) y un runtime nativo en C17/CUDA/HIP, lo que abre el despliegue de modelos multimodales de 27B en hardware de consumo o de gama profesional de 24-48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje Qwen3.8 + torre visual `model.visual.*`), atencion GQA con 16 capas de atencion completa, 4 cabezas KV y dimension de cabeza 256 |
| Parametros totales | 27B (segun nomenclatura del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (presupuestos de KV calculados para 32K, 128K y 262K) |
| Tipos de cuantizacion | BW16 (block-width 16, 5,4726 bits por peso de media) en 400 matrices de lenguaje; 451 tensores de lenguaje sin comprimir (normas, embeddings, adaptadores); 333 tensores de vision sin comprimir; codec KV K4/V4 grupo-32 |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor GLC unificado (`.glcu`, cabecera `GLC-UNI1`); libreria `transformers` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.8-27B: un transformer multimodal con torre visual (`model.visual.*`, 333 tensores) y un stack de lenguaje de 64 capas (`L00` a `L63`) con atencion de grupo de consultas (GQA) de 16 capas de atencion completa, 4 cabezas KV y dimension de cabeza 256. No se ha realizado un entrenamiento nuevo: el checkpoint es una transformacion de compresion del modelo base mediante el pipeline GeoRefine de Tsotchke Corporation, con relacion `base_model_relation: quantized`.

La innovacion tecnica reside en el formato y el runtime. Los pesos se almacenan en BW16 y se decodifican al vuelo en la GEMV: el kernel CUDA `bw16_gsr64` (GEMV vectorizado de cuatro warps) mide 0,1034 ms en NVIDIA A100, 1,37x mas rapido que cuBLAS BF16. El codec de cache KV `glc_kv_cache` K4/V4 grupo-32 reduce el KV un 3,56x con 0,99175 de similitud coseno frente a atencion FP32 y un error fusionado maximo de 3,58e-7. La verificacion de ida y vuelta reconstruye bit-exactamente 1.184 de 1.184 tensores en 640,24 s. Las metricas de supervivencia de caracteristicas raras de SAE se midieron en FP32 (`tf32_enabled: false`) sobre 131.070 tokens de sonda: 63 de 63 capas decisivas superan el umbral pre-registrado de 0,975, con supervivencia minima de 0,9787 (capa L1), mediana de 0,9881 y media de 0,9889; la capa L64 registra 0,9458 como telemetria no decisiva. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional con soporte de razonamiento (etiquetas think) y modo de razonamiento multi-paso.
- Generacion de codigo y capacidades agenticas declaradas en las etiquetas del modelo.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con capacidad de video preservada segun la model card.
- Razonamiento matematico y resolucion de problemas de conocimiento.
- Soporte de contexto largo: presupuestos de KV calculados hasta 262.144 tokens.
- Multilingue: ingles y chino, con etiqueta multilingue.
- Compatible con `vllm` y con `transformers`; etiqueta `mtp` (multi-token prediction) en los metadatos.
- Runtime nativo de decodificacion en C17, CUDA y HIP bajo Apache-2.0.

## Casos de uso

- Despliegue de un modelo multimodal de 27B en una sola GPU de 24 GB: con contexto de 32K el footprint combinado de pesos y KV es de 21,548 GB, por lo que cabe en una RTX 4090 o similar, algo inviable con el padre BF16 (56,860 GB).
- Analisis de documentos e imagenes en produccion: la torre visual se conserva sin comprimir (333 tensores) y el pipeline `image-text-to-text` permite extraer informacion de capturas, formularios o diagramas junto con texto largo en la misma ventana.
- Atencion al cliente multi-turno con contexto extenso: el codec K4/V4 reduce el KV un 3,56x, de modo que conversaciones de 128K tokens ocupan 23,360 GB totales (pesos + KV) en lugar de 63,303 GB.
- Generacion de codigo asistida en IDE o CI/CD: el modelo declara capacidades de coding y agentic, y el runtime nativo con GEMV BW16 (1,37x mas rapido que cuBLAS BF16 en A100) reduce el coste por token en inferencia.
- Procesamiento de video y series de imagenes: la capacidad de video se preserva tras la compresion, lo que permite tareas de descripcion, resumen o QA sobre clips dentro de un presupuesto de 24-48 GB.
- Investigacion sobre compresion de modelos: el checkpoint incluye recibos verificables (`trackb_glcu_pack_receipt.json`, `trackb_lossless_5p5bpw_sae64_receipt.json`) y metricas de supervivencia SAE por capa, utiles para estudiar el impacto de la cuantizacion a 5,5 bits por peso.
- Evaluacion de inferencia en hardware AMD: el runtime soporta HIP ademas de CUDA, lo que permite probar el mismo checkpoint en GPUs no NVIDIA.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Razonamiento y conocimiento | AI2 ARC-Challenge (test, N=200) | Accuracy | 96,5 |
| Conocimiento del mundo | MMLU (test, N=200 estratificado) | Accuracy | 79,5 |
| Razonamiento matematico | GSM8K (test, N=64, greedy 1024 tokens) | Exact Match | 100,0 |
| Generacion de codigo | HumanEval (test, N=40, ejecucion real) | pass@1 | 95,0 |

Metricas de fidelidad de la compresion y del runtime:

| Metrica | Valor medido | Ambito |
|---|---|---|
| Capas SAE decisivas aprobadas | 63 de 63 (0 fallos) | Umbral pre-registrado >= 0,975, L1-L63 |
| Supervivencia SAE minima | 0,9787 (+0,0037 sobre el umbral) | Capa L1, 131.070 tokens, FP32 |
| Supervivencia SAE mediana | 0,9881 | L1-L63, 131.070 tokens, FP32 |
| Supervivencia SAE media | 0,9889 | L1-L63, 131.070 tokens, FP32 |
| Supervivencia SAE capa L64 | 0,9458 | Telemetria no decisiva |
| Ida y vuelta bit-exacta | 1.184 de 1.184 tensores (640,24 s) | 400 BW16 lenguaje, 451 sin comprimir, 333 vision |
| Kernel CUDA BW16 | 0,1034 ms (1,37x mas rapido que cuBLAS BF16) | GEMV `bw16_gsr64` de cuatro warps, A100 |
| Kernel GQA fusionado GLC-KV | 0,99175 similitud coseno, 3,58e-7 error maximo | K4/V4 grupo-32, geometria GQA de Qwen3.8-27B |

## Requisitos de hardware

- VRAM de pesos: 20,944 GB en el formato comprimido (frente a 54,713 GB en BF16). El ahorro es de 33,770 GB (61,7 %).
- VRAM con contexto de 32K (32.768 tokens): 21,548 GB combinados de pesos y KV, lo que cabe en una GPU de 24 GB. El padre BF16 requiere 56,860 GB (una GPU de 80 GB o dos de 48 GB).
- VRAM con contexto de 128K (131.072 tokens): 23,360 GB combinados (frente a 63,303 GB en BF16).
- VRAM con contexto de 262K (262.144 tokens): 25,776 GB combinados, cabe en una GPU de 32 GB o 48 GB (frente a 71,893 GB en BF16).
- GPU recomendadas: NVIDIA A100 (donde se midieron los kernels), H100, GPUs de 24 GB (RTX 4090 o similar) para contexto de hasta 32K, y GPUs de 32-48 GB para contexto de 262K. El runtime soporta HIP, por lo que tambien es desplegable en GPUs AMD.
- Los presupuestos de VRAM excluyen el scratch de activaciones y la sobrecarga del contexto CUDA, por lo que conviene reservar margen adicional.
- Opciones de despliegue: runtime nativo `glc-uni-runtime` (C17/CUDA/HIP, Apache-2.0), `vllm` (etiqueta `vllm` en los metadatos) y `transformers`.
- Latencia y throughput: el kernel BW16 de decodificacion mide 0,1034 ms en A100, 1,37x mas rapido que cuBLAS BF16; no se han publicado cifras de throughput extremo a extremo en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos en VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Facet | 27B | Hasta 262.144 tokens | 20,944 GB (BW16) | Apache-2.0 | Hugging Face, formato `.glcu` |
| Qwen/Qwen3.8-27B (padre BF16) | 27B | Hasta 262.144 tokens | 54,713 GB (BF16) | Apache-2.0 | Hugging Face |
| Alternativas de 27B en BF16 de otros fabricantes | 27B aprox. | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo padre, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. Frente al padre, Selenite reduce el peso un 61,7 % y el footprint combinado con 262K de contexto un 64,1 % (46,117 GB menos), manteniendo reconstruccion bit-exacta de todos los tensores y 63 de 63 capas SAE dentro del umbral de fidelidad.

## Limitaciones y advertencias

- Los resultados de benchmarks del model-index estan marcados como `verified: false` y se calcularon con muestras reducidas (N=200 en ARC-Challenge y MMLU, N=64 en GSM8K, N=40 en HumanEval), por lo que su varianza es alta y no son directamente comparables con evaluaciones completas.
- La capa L64 de SAE registra una supervivencia de 0,9458, por debajo del umbral de 0,975 aplicado a las capas decisivas; el autor la clasifica como telemetria no decisiva, pero indica una deriva de fidelidad en la ultima capa.
- El codec KV K4/V4 introduce un error maximo fusionado de 3,58e-7 y una similitud coseno de 0,99175 frente a FP32; no es una reproduccion bit-exacta de la atencion en BF16.
- Los presupuestos de VRAM publicados excluyen el scratch de activaciones y la sobrecarga del contexto CUDA, de modo que el margen real en una GPU de 24 GB con contexto de 32K es ajustado.
- El formato `.glcu` requiere el runtime `glc-uni-runtime` o soporte especifico; no es un formato GGUF estandar, lo que limita su uso con herramientas como llama.cpp u Ollama salvo que exista integracion.
- El modelo solo declara ingles, chino y multilingue generico; no hay evaluacion publicada de rendimiento por idioma.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni datos de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los kernels deben cumplir tambien sus respectivas condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Repositorio GeoRefine (runtime `glc-uni-runtime`): https://github.com/Tsotchke-Corporation/GeoRefine/tree/release/v1.1.1/glc-uni-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
