# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por inclusionAI, distribuido originalmente con licencia MIT. Esta ficha cubre la versión cuantizada en formato GGUF publicada por Xylolabs, pensada para su ejecución con llama.cpp en CUDA, Metal o CPU. El modelo base cuenta con 127.486.405.600 parámetros totales y admite entrada de imagen y texto (pipeline image-text-to-text), lo que lo sitúa en la categoría de modelos multimodales de gran tamaño.

La relevancia de esta publicación radica en que hace accesible un modelo de más de 127.000 millones de parámetros en hardware de consumo mediante cuantizaciones que van desde Q8_0 (135,63 GB) hasta Q2_K (49,54 GB), con matrices de importancia (imatrix) publicadas para reproducir los niveles de cuantización. Xylolabs documenta métricas de divergencia KL y acuerdo top-1 frente a los pesos originales en BF16, lo que permite evaluar la pérdida de calidad de cada nivel.

El modelo está orientado a conversación multimodal y soporta únicamente inglés y chino según la model card. Su tamaño lo hace inviable en GPUs de consumo sin offload de expertos a RAM del sistema, pero permite despliegues en una sola H100, H200, B200 o en equipos Apple Silicon con memoria unificada grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun la tabla de hardware de la model card (32K en configuraciones con offload) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj en F16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal de entrada imagen-texto, según los tags de la model card (moe, image-text-to-text). No se dispone en la información proporcionada de detalles sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La versión publicada por Xylolabs es una conversión a GGUF del modelo original en BF16, con cuantizaciones generadas usando matrices de importancia (`Ling-3.2-air-2m.imatrix` y `Ling-3.2-air-imat.imatrix`) publicadas junto a los pesos. La model card incluye un proyector de visión separado (`mmproj-Ling-3.2-air-F16.gguf`, 874,64 MB) necesario para el procesamiento de imágenes. Requiere llama.cpp build b11156 o superior.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text), con proyector de visión dedicado.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, aunque el pipeline conversacional del modelo base lo hace plausible; tratar como no verificado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo limitado a inglés y chino según la model card.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional bilingüe inglés-chino: el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens en despliegues con suficiente memoria (H100, H200, B200), adecuado para atención al cliente en mercados angloparlantes y sinófonos.
- Análisis de documentos con imágenes: gracias a su pipeline image-text-to-text y al proyector de visión, puede procesar capturas, diagramas o documentos escaneados junto a texto en un mismo contexto.
- Procesamiento de documentación técnica extensa: la ventana de 256K permite ingerir manuales, contratos o bases de código completas en una sola pasada en hardware de centro de datos.
- Despliegue en estaciones de trabajo Apple Silicon: con Q5_K_M (97,54 GB) en Mac Studio M5 Max o M5 Ultra (128-512 GB unificados) se puede ejecutar localmente sin GPU dedicada, útil para equipos de investigación con requisitos de privacidad.
- Inferencia en una sola GPU de centro de datos: Q3_K_M (61,5 GB) cabe en una H100 de 80 GB con contexto de 256K, lo que permite servir el modelo en una única tarjeta para prototipos y evaluación.
- Entornos con offload a RAM: en GPUs de 24-48 GB (RTX 4090, RTX 5090, RTX 6000 Ada) se puede usar Q2_K con `--n-cpu-moe 43` para mantener los expertos en RAM del sistema y el resto en VRAM, útil para pruebas locales de calidad.
- Investigación sobre cuantización: las métricas de divergencia KL y top-1 publicadas por nivel permiten estudiar el impacto de la cuantización en un MoE multimodal de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente a los pesos BF16 originales:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 135,63 GB | 0,013439 | 95,93% | 0,019299 | 95,65% | 0,012510 | 94,92% |
| Q6_K | 111,43 GB | 0,016179 | 95,49% | 0,020734 | 95,33% | 0,014010 | 94,78% |
| Q5_K_M | 97,54 GB | 0,025086 | 94,19% | 0,025801 | 94,57% | 0,018012 | 93,69% |
| Q4_K_M | 80,39 GB | 0,046521 | 92,14% | 0,038319 | 92,92% | 0,029522 | 92,20% |
| Q4_K_S | 75,64 GB | 0,059339 | 91,05% | 0,046017 | 92,59% | 0,033946 | 91,04% |
| IQ4_XS | 71,11 GB | 0,059487 | 91,06% | 0,048973 | 92,12% | 0,037314 | 91,16% |
| Q3_K_M | 61,50 GB | 0,127627 | 87,21% | 0,085816 | 89,53% | 0,075933 | 87,98% |
| Q2_K | 49,54 GB | 0,315024 | 79,78% | 0,200779 | 83,25% | 0,196657 | 81,55% |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel. Q8_0 requiere 135,63 GB, Q6_K 111,43 GB, Q5_K_M 97,54 GB, Q4_K_M 80,39 GB, Q4_K_S 75,64 GB, IQ4_XS 71,11 GB, Q3_K_M 61,50 GB y Q2_K 49,54 GB.
- GPUs recomendadas según la model card: una H100 (80 GB) con Q3_K_M y 256K de contexto; una RTX PRO 6000 Blackwell (96 GB) con Q4_K_M; una H200 (141 GB) con Q6_K; una B200 (192 GB) o B300 (288 GB) con Q8_0.
- GPUs de consumo: RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) solo mediante offload de expertos a RAM del sistema (`--n-cpu-moe 43`), con contexto de 32K en KV f16. No cabe completamente en VRAM de consumo.
- Apple Silicon: Mac Studio M5 Max y M5 Ultra (128-512 GB unificados) pueden ejecutar Q5_K_M o Q8_0 con contexto de 256K. DGX Spark (128 GB unificados) también aparece en la tabla.
- Opciones de despliegue: llama.cpp (build b11156 o superior) mediante `llama-server`; compatible con endpoints según el tag `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento del modelo base ni de modelos comparables de la misma categoría (MoE multimodal de ~127B). La comparativa se limita a los parámetros y licencia:

| Modelo | Parametros totales | Contexto | Licencia | Formato disponible |
|---|---:|---|---|---|
| Ling-3.2-air (GGUF, esta ficha) | 127,49 B | hasta 256K | MIT | GGUF |
| inclusionAI/Ling-3.2-air (original) | 127,49 B | no disponible | MIT | safetensors (BF16) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Alucinación: no se documentan evaluaciones de veracidad en la información disponible; como todo modelo generativo, existe riesgo de alucinación, especialmente en contextos largos.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia MIT: permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio, que identifica el modelo fuente y posibles atribuciones.
- Requisitos de memoria: incluso la cuantización más agresiva (Q2_K, 49,54 GB) supera la VRAM de GPUs de consumo; el offload a RAM degrada la latencia y requiere planificación de memoria.
- Calidad en cuantizaciones bajas: Q2_K presenta un acuerdo top-1 del 79,78% en WikiText-2 y Q3_K_M del 87,21%, lo que supone una pérdida notable frente a Q8_0 (95,93%).
- Versión de llama.cpp: requiere build b11156 o superior; versiones anteriores pueden no cargar correctamente los pesos o el proyector de visión.
- Contexto efectivo: la ventana de 256K solo es alcanzable con suficiente memoria; en configuraciones con offload se limita a 32K según la tabla de hardware.
- Parámetros activos y detalles de entrenamiento del modelo base no disponibles, lo que dificulta estimar coste de inferencia y comportamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- llama.cpp (build de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (herramientas de cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
- Matriz de importancia 2m: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/Ling-3.2-air-2m.imatrix
- Matriz de importancia imat: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/Ling-3.2-air-imat.imatrix
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-top1-dark.png
- Proyector de vision: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/mmproj-Ling-3.2-air-F16.gguf
