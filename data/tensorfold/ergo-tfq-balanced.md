# TensorFold/Ergo-TFQ-Balanced

## Resumen

Ergo-TFQ-Balanced es una cuantización del modelo Amazon Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado por Amazon FMR. El modelo base cuenta con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos, 64 capas, 256 expertos enrutados más un experto compartido y una ventana de contexto de 1 millón de tokens. Esta versión concreta, publicada por TensorFold, aplica el formato propietario TFQ (TensorFold Quantization) en su variante TFP6 v6, reduciendo el peso de los expertos enrutados a una media de 3,00 bits por peso mientras mantiene el resto de tensores en BF16/F32 nativo.

El resultado es un checkpoint de 426,38 GiB (457,82 GB), un 5,15 veces más pequeño que el BF16 original (2,2 TB) y 156,7 GiB más compacto que la versión MXFP4 oficial de Amazon (583,1 GiB). Esto permite ejecutar un modelo de escala billón de parámetros en una única estación de trabajo con 512 GB de memoria unificada (Apple Silicon) o en un nodo de 6 a 8 GPU de 80 GB.

La relevancia de esta ficha radica en que demuestra que la cuantización agresiva por debajo de 4 bits puede superar en fidelidad a formatos oficiales de menor compresión, según los datos de divergencia KL publicados por el autor. El modelo está orientado a generación de texto en inglés, con capacidades declaradas de código, conversación y razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 64 capas, 256 expertos enrutados + 1 experto compartido |
| Parametros totales | 23.219.175.168 (según safetensors del repo de cuantización); el modelo base declara 1,1 billones |
| Parametros activos | 55.000 millones (modelo base) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con signo, zero-LUT, FLAG_A8_HADAMARD), media de 3,00 bpw en expertos enrutados; tensores no-MoE en BF16/F32 |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors y shards .tffp6 (63 shards MoE verificados con XXH64) |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer MoE con 64 capas, 256 expertos enrutados y un experto compartido, con 1,1 billones de parámetros totales y 55.000 millones activos por token. La ventana de contexto alcanza 1 millón de tokens. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación principal de esta ficha es el proceso de cuantización desarrollado por TensorFold. Se aplica una calibración secuencial por experto con Hessian-LDLQ-H y una asignación de precisión mixta mediante MCKP con ReLU²-Jacobian temperado, con un rango de 2,0 a 5,0 bpw por tensor. Las capas de borde (L01 y L63) se protegen a 3,50 bpw y las capas interiores (L02 a L62) a 2,984 bpw, resultando en una media de 3,000 bpw. Se emplea propagación de Stage-2 H_down desde el up_proj cuantizado de Stage-1 y un pulido de coordenadas en dos pasadas ponderado por Hessian. La calibración usó 393.216 tokens (384 × 1024) de prosa, código, matemáticas y chat, disjuntos del conjunto de evaluación. El formato TFP6 v6 elimina las tablas de búsqueda (zero-LUT) para permitir aceleración nativa en tensor cores INT8, Metal 4, CUDA y Vulkan.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 1 millón de tokens.
- Razonamiento matemático: evaluado sobre GSM8K con una concordancia Top-1 del 96,97 % respecto al modelo BF16.
- Generación de código: evaluado sobre instrucciones Python con una concordancia Top-1 del 98,27 %.
- Conversación multi-turno: evaluado sobre UltraChat-200k con una concordancia Top-1 del 95,23 %.
- Capacidades de mezcla de expertos con 256 expertos enrutados más experto compartido, lo que permite activar solo 55.000 millones de parámetros por token.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo mantiene una concordancia Top-1 del 98,27 % respecto al BF16 en el dominio de código, lo que lo hace adecuado para asistentes de programación que requieran fidelidad alta en la predicción del siguiente token sobre instrucciones Python.
- Razonamiento matemático asistido: con una concordancia Top-1 del 96,97 % en GSM8K, puede emplearse en pipelines de resolución de problemas aritméticos y verificación de cálculos, aunque requiere validación externa por el riesgo de alucinación.
- Atención al cliente automatizada: la ventana de 1 millón de tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de referencia larga en una sola pasada.
- Procesamiento de documentos largos: la ventana de contexto de 1 millón de tokens posibilita el análisis de contratos, informes o bases de código completas sin fragmentación.
- Despliegue en estación de trabajo con memoria unificada: al ocupar 426,38 GiB, cabe en un equipo Apple Silicon de 512 GB con unos 85 GiB libres para caché KV, lo que permite inferencia local de un modelo de escala billón sin clúster.
- Servicio de inferencia en nodo multi-GPU: se puede desplegar en un nodo de 8×80 GB (H100/A100) con unos 53,3 GiB por GPU y 213 GiB totales libres para caché KV de contexto largo, o en 3-4×192 GB (B200/MI300X).
- Evaluación comparativa de técnicas de cuantización: sirve como referencia para investigadores que comparen formatos sub-4-bit frente a MXFP4 oficial en términos de KL y concordancia Top-1.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a divergencia KL exacta sobre vocabulario completo de 262.144 tokens en FP64, evaluada sobre 65.472 tokens estrictamente reservados (64 × 1024, 16.368 por dominio) en WikiText-2, código Python, GSM8K y UltraChat-200k.

| Modelo | Tamano en disco | Cabe en 512 GB | KL global | Top-1 global | Top-5 global | PPL global | Delta PPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Amazon-FMR/Ergo-bf16 (Gold) | 2.200 GiB | No | 0,000000 | 100,00 % | 100,00 % | 2,94176 | — |
| Amazon-FMR/Ergo (MXFP4 oficial) | 583,1 GiB | No | 0,027034 | 95,868 % | 99,881 % | 2,95855 | +0,571 % |
| TensorFold/Ergo-TFQ-3.00 (TFP6 A8) | 426,38 GiB | Sí | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

El autor declara que Ergo-TFQ-3.00 supera al MXFP4 oficial en KL de matemáticas (−30,3 %) y KL de chat (−22,4 %), con concordancias Top-1 de 98,27 % en código, 96,97 % en matemáticas y 95,23 % en chat. Los valores globales exactos de KL, Top-1, Top-5 y PPL de esta cuantización no aparecen completos en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada: 426,38 GiB (457,82 GB) en total, compuestos por 378,84 GiB de shards MoE TFP6 v6, 47,50 GiB de tensores no-MoE en BF16/F32 y 36,5 MiB de tokenizer y configuración.
- Estación de trabajo con memoria unificada: cabe en un solo equipo Apple Silicon de 512 GB, dejando unos 85 GiB para caché KV de contexto largo.
- Nodo multi-GPU de 80 GB: 6×80 GB u 8×80 GB (H100/A100), con unos 53,3 GiB por GPU en el caso de 8 GPU y unos 213 GiB totales libres para caché KV.
- Nodo multi-GPU de 192 GB: 3×192 GB o 4×192 GB (MI300X/B200), con 107-142 GiB por GPU para lote grande y contexto de 1 millón.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090, 24 GB) por el tamano del checkpoint.
- Opciones de despliegue: el formato TFP6 v6 está diseñado para aceleración nativa en tensor cores INT8, Metal 4, CUDA y Vulkan; no se especifican en la información proporcionada integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tamano en disco | Licencia | Cabe en 512 GB |
|---|---:|---:|---:|---|---:|
| TensorFold/Ergo-TFQ-Balanced (esta ficha) | 1,1 B (23,2 B en safetensors de cuantización) | 1 M | 426,38 GiB | amazon-ergo-open-weight-license | Sí |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1 B | 1 M | 583,1 GiB | amazon-ergo-open-weight-license | No |
| Amazon-FMR/Ergo-bf16 (Gold) | 1,1 B | 1 M | 2.200 GiB | amazon-ergo-open-weight-license | No |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (escala billón de parámetros con contexto de 1 M) para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se declaran capacidades multilingües.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización introduce divergencia adicional respecto al BF16 (KL de 0,027 en el MXFP4 oficial como referencia, valor de esta cuantización no disponible en el extracto).
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es necesario revisar el archivo LICENSE.md para conocer las restricciones de uso comercial antes de desplegar en producción.
- El checkpoint ocupa 426,38 GiB, lo que excluye su ejecución en GPU de consumo y limita el despliegue a estaciones con memoria unificada grande o nodos multi-GPU.
- El formato TFP6 v6 es propietario de TensorFold; requiere el runtime TFQ para su carga, lo que puede limitar la portabilidad frente a formatos estándar como GGUF o safetensors puros.
- La información de benchmarks publicada por el autor procede de su propia evaluación; no se dispone de validación independiente en la información proporcionada.
- No se dispone de datos sobre sesgos conocidos del modelo base ni sobre su comportamiento en dominios distintos de prosa, código, matemáticas y chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Ergo-TFQ-Balanced
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Versión MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento de Amazon Ergo: https://www.aboutamazon.com/amazon-ergo
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/Ergo-TFQ-Balanced/blob/main/LICENSE.md
