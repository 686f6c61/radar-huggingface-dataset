# Xylolabs/MiniCPM5-1B-NVFP4

## Resumen
Xylolabs/MiniCPM5-1B-NVFP4 es una cuantización NVFP4 (W4A16) del modelo base openbmb/MiniCPM5-1B, publicada por Xylolabs y pensada para su despliegue en vLLM con el backend ModelOpt FP4. El modelo conserva la arquitectura y el pipeline de generación de texto del original (transformers, safetensors, tags llama y conversational), pero reduce el peso de los archivos a 1,18 GB frente a los pesos en punto flotante alto del modelo sin cuantizar. La idea es servir un modelo de 1B de parámetros en GPUs con aceleración FP4 (por ejemplo, NVIDIA Blackwell o DGX Spark) manteniendo una fidelidad alta respecto al original en BF16.

El principal valor técnico es el informe de precisión publicado en la model card: divergencia KL media de 0,05182 y acuerdo top-1 del 87,97 % frente a BF16 sobre 80 bloques de WikiText-2, 40 de chat y 40 de held-out, con perplejidad casi idéntica (39,6 / 31,8 frente a 39,0 / 30,7 en H200 y DGX Spark). Esto lo convierte en una opción útil cuando se necesita reducir huella de memoria y ancho de banda de pesos en inferencia de texto conversacional y generación larga (contexto configurado a 32 768 tokens en el comando de vLLM), sin recurrir a cuantizaciones más agresivas con mayor pérdida.

Por su tamaño (1B) y licencia Apache 2.0 heredada del modelo base, resulta relevante para despliegues de bajo coste, prototipado de agentes y entornos donde el modelo debe caber holgadamente en memoria y ejecutarse con la máxima eficiencia de vLLM en hardware compatible NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama; derivado de openbmb/MiniCPM5-1B, revision ac83f813ba7d) |
| Parametros totales | 1B (el repo indica el tamaño nominal de MiniCPM5-1B; el recuento real de parámetros no está verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (ejemplo de despliegue vLLM con `--max-model-len 32768`); el contexto máximo del modelo base no se detalla |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en FP4, activaciones en 16 bits), cuantización por grupos de 16 valores con OBS/GPTQ, escalas FP4 globales compartidas en proyecciones fusionadas por vLLM; el repo se etiqueta también como 8-bit en algunos tags |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de la revisión fijada del modelo upstream) |
| Formato de pesos | safetensors (compatible con transformers y vLLM modelopt_fp4) |

## Arquitectura y entrenamiento
El modelo es una cuantización post-entrenamiento de MiniCPM5-1B: se parte de la revisión `ac83f813ba7da263c51a9f3ec37c2072597e54af` del modelo base y se aplica cuantización NVFP4 con OBS/GPTQ en grupos de 16 pesos, manteniendo activaciones de 16 bits (W4A16). Las proyecciones que vLLM fusiona comparten sus escalas FP4 globales, de modo que la conversión es consistente con el kernel `modelopt_fp4` y no requiere reajustes manuales por capa. No se informa de reentrenamiento adicional ni de cambios en la arquitectura, en los datos de entrenamiento ni en el proceso de alineación (RLHF/DPO) respecto al modelo base; esos detalles constan únicamente en la model card upstream. Los encabezados de la model card indican que es un archivo que redondea los pesos únicamente (weights only), y aclaran que si además se usan activaciones de 4 bits la perplejidad sube a 44,2 / 36,1 en lugar de 39,6 / 31,8.

## Capacidades
- Generación de texto conversacional multi-turno, heredada del modelo base (tag `conversational`).
- Razonamiento, código y matemáticas en el nivel que ofrezca MiniCPM5-1B (no se aportan benchmarks específicos del derivado).
- Ventana de contexto amplia de hasta 32 768 tokens en la configuración recomendada de vLLM, útil para diálogos y documentos largos.
- Uso con tool/function calling: no está documentado explícitamente en la model card del derivado; se asume el mismo soporte que ofrezca el modelo base.
- Encaje en pipelines de agentes: la model card incluye un prompt rápido para que un agente de código descargue y sirva el modelo.
- Salida en safetensors, totalmente compatible con transformers y con el motor de Inferencia de Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`).
- Se recomienda su ejecución con `--quantization modelopt_fp4` en vLLM 0.35.0rc1.dev499 o superior.

## Casos de uso
- Atención al cliente y chat multi-turno en producción: con 32 768 tokens de contexto en vLLM, puede sostener conversaciones largas con memoria de la sesión y un coste de memoria muy reducido (1,18 GB de pesos), adecuado para despliegues en GPU de gama media o entornos con memoria compartida CPU-GPU.
- Asistente de código en IDE o pipelines de CI: por su tamaño de 1B y huella de 1,18 GB, se puede servir como generador de fragmentos cortos, comentarios o tareas de refactorización rápida en hardware modesto compatible NVFP4.
- Prototipado de agentes y ejecución local en DGX Spark o GPUs Blackwell: caso de uso directamente avalado por el comando de la model card (probado en una DGX Spark con vLLM), útil para experimentos con agentes de código y llamadas a herramientas.
- Generación aumentada (RAG) sobre documentos extensos: el contexto de 32K permite introducir pasajes largos y conversar sobre ellos sin fragmentar en exceso; la baja huella de pesos libera memoria para el índice y caché de KV.
- Clasificación y etiquetado de texto por lotes: al ser un modelo pequeño, encaja en tareas de resumen, extracción de entidades o clasificación con coste bajo por token, sirviéndose con `vllm serve` y batching continuo.
- Evaluación comparativa de cuantizaciones: el repo publica métricas de KL y top-1 por tamaño de archivo y curva de precisión, lo que lo hace útil como referencia para decidir si una cuantización NVFP4 es aceptable frente a BF16 en tareas de generación concretas.
- Fine-tuning ligero o destilado en entornos con recursos limitados: al partir de licencia Apache 2.0 y pesos compatibles con transformers, se puede usar como base cuantizada para prototipos que luego se validen con pesos FP16/BF16.

## Benchmarks y rendimiento
Los datos publicados en la model card informan de la fidelidad de la cuantización frente a BF16, no de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K no aparecen en la información disponible).

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,18 GB | 0,04909 | 0,05673 | 0,04963 | 0,05182 | 87,97 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 39,6 | 31,8 |
| BF16, NVIDIA H200 | - | 39,0 | 30,7 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 39,6 | 31,8 |
| BF16, NVIDIA DGX Spark | - | 39,0 | 30,7 |

Con activaciones de 4 bits añadidas a los pesos, la perplejidad en DGX Spark sube a 44,2 (WikiText-2) y 36,1 (held-out), frente a 39,6 y 31,8 con pesos FP4 y activaciones de 16 bits.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 1,18 GB; sumando caché de KV, buffers de activación y overhead del motor, un despliegue en vLLM con contexto de 32K en una GPU con memoria propia debería caber en 2–4 GB de VRAM, aunque este dato no está confirmado en la model card.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark están verificadas en la model card; en general se requiere una GPU con soporte de NVFP4 (arquitectura Blackwell o equivalente con kernels modelopt_fp4).
- Cabe en GPU de consumo: no se documenta el soporte en RTX 4090 ni otras tarjetas sin aceleración FP4; el uso de NVFP4 implica que las GPUs Ada o anteriores no ejecutarían los kernels nativos, aunque podrían cargar los pesos en otros formatos no publicados en el repo.
- Opciones de despliegue: vLLM (recomendado, con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`), transformers, Text Generation Inference (tag oficial). No se documenta GGUF ni llama.cpp para esta cuantización.
- Latencia y throughput estimados: no disponible; la model card no publica cifras de throughput ni latencia, solo de precisión y de memoria. En DGX Spark se recomienda `--gpu-memory-utilization 0.8` para reservar memoria a la CPU que comparte memoria con la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs/MiniCPM5-1B-NVFP4 | 1B | 32K (según ejemplo vLLM) | NVFP4 W4A16 | Apache 2.0 | KL media 0,05182 y top-1 87,97 % frente a BF16; perplejidad 39,6/31,8 | Hugging Face, 524 descargas |
| openbmb/MiniCPM5-1B | 1B | No disponible en la documentación aquí reunida | Original (BF16/FP16 presumiblemente) | Apache 2.0 | Perplejidad 39,0/30,7 en BF16 (publicado en el repo derivado) | Hugging Face |
| Otras cuantizaciones NVFP4 de modelos 1B | No disponible | No disponible | NVFP4 | Variable | No disponible | No disponible |

No se han proporcionado datos de suficientes modelos comparables para completar la comparativa con cifras de rendimiento de terceros.

## Limitaciones y advertencias
- La cuantización introduce una degradación medible: KL media de 0,05182 y 87,97 % de acuerdo top-1 con BF16; en tareas sensibles a la exactitud (razonamiento de varios pasos, código complejo) puede haber errores adicionales respecto al modelo base.
- Solo se recomienda ejecutar con vLLM y `--quantization modelopt_fp4`; el uso fuera de ese backend no está documentado y podría no funcionar o perder precisión.
- La model card indica que el archivo solo redondea los pesos; si se combina con activaciones FP4 la perplejidad empeora notablemente (44,2 / 36,1 frente a 39,6 / 31,8).
- No hay información sobre idiomas soportados en el derivado; el multilingüismo depende de la model card upstream.
- La licencia Apache 2.0 proviene de la revisión fijada del modelo base y el repo incluye avisos de atribución a openmb y Xylolabs: es imprescindible conservar esas notas en redistribuciones.
- El modelo base es un modelo de 1B; los riesgos de alucinación y de seguimiento de instrucciones complejos son mayores que en modelos grandes y la model card no aporta mitigaciones específicas.
- No se ha verificado el recuento real de parámetros ni los datos de entrenamiento del modelo original en la información disponible; no deben inferirse tamaños de pesos ni rendimiento a partir de etiquetas como "8-bit".
- El contexto efectivo máximo del modelo base no se detalla; 32 768 tokens es la configuración del ejemplo de despliegue de vLLM y no una garantía del límite absoluto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revisión fijada del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-1b-nvfp4/
- Repositorio de herramientas de cuantización (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Benchmarks crudos: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4/blob/main/accuracy-by-size.csv
