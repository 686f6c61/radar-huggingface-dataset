# Xylolabs/Qwen2.5-14B-Instruct-GGUF

## Resumen
Xylolabs/Qwen2.5-14B-Instruct-GGUF es una coleccion de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo base Qwen/Qwen2.5-14B-Instruct, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 14.770 millones de parametros entrenado por Qwen (Alibaba) con enfoque en instrucciones conversacionales.

La relevancia de esta publicacion radica en la disponibilidad de variantes desde IQ1_S (3.608 GB) hasta Q8_0 (15.695 GB), cada una con metricas de divergencia KL y acuerdo top-1 frente a BF16/F16 reportadas sobre WikiText-2 (80 chunks de evaluacion y 40 held-out). Esto permite elegir una cuantizacion en funcion de la memoria disponible sin salir del ecosistema llama.cpp.

El repositorio ocupa 132.1 GB en total y acumula 19.313 descargas en Hugging Face. La model card no documenta ventana de contexto ni detalles de entrenamiento del modelo base; los datos disponibles proceden de los metadatos del Hub y de la propia model card de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct); cuantizado a GGUF para llama.cpp |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko (segun etiquetas de la model card; el modelo base puede cubrir mas, pero no se documenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
La publicacion es una cuantizacion, no un entrenamiento nuevo: la arquitectura corresponde al transformer denso de Qwen2.5-14B-Instruct (14.770 M de parametros). Xylolabs aplica cuantizacion GGUF calibrada con una matriz de importancia (`Qwen2.5-14B-Instruct.chat2.imatrix`), disponible en el repositorio, para reducir el error de cuantizacion en pesos sensibles. Las metricas se obtienen con `-ngl 99 -c 512` sobre WikiText-2 y un subconjunto held-out.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO o ajuste por preferecias. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion linear, etc.) en la model card.

## Capacidades
- Generacion de texto conversacional e instruccional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con llama.cpp y con el formato de chat Jinja (`--jinja`).
- Cuantizaciones adecuadas para ejecucion en CPU y GPU con llamada a llama-cli; tarjeta declara `endpoints_compatible`.
- Multilingue limitado a lo documentado: en y ko en las etiquetas.
- Capacidades de codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.

## Casos de uso
- Ejecucion local en equipos de 16 GB de memoria: usar IQ4_NL (8.5 GB) con contexto de 32K segun la tabla de hardware de la model card; permite asistencia conversacional y prototipado sin GPU de gama alta.
- Servidor de inferencia con GPU de 24 GB o mas: cargar Q8_0 (15.7 GB) para mantener el minimo KL (0.0023 Wiki / 0.0013 held) con 32K de contexto; adecuado para sistemas de pregunta-respuesta sobre documentacion.
- Despliegue en entornos offline: el formato GGUF permite ejecutar llama-cli en maquinas sin acceso a red, con `--jinja` habilitado para plantillas de chat.
- Integracion en pipelines de agentes: la model card incluye una instruccion tipo prompt para que un agente de codigo ejecute el modelo via llama.cpp, lo que facilita su incorporacion como backend de un asistente local.
- Evaluacion comparativa de cuantizaciones: usar las metricas KL/top-1 publicadas para seleccionar una variante (por ejemplo Q4_K_M, 8.988 GB, con KL 0.0426) en funcion de memoria y requisitos de calidad.
- Prototipado en entornos de investigacion: la variante Q4_K_S (8.565 GB) permite experimentar con un modelo de 14B en hardware de consumo con una perdida de acuerdo top-1 del 8,7% frente a BF16 en WikiText-2.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los unicos datos numericos son de calidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16/F16) sobre WikiText-2:

| Quant | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15.695 GB | 0.0023 | 97.56% | 0.0013 | 98.22% |
| Q6_K | 12.121 GB | 0.0065 | 96.23% | 0.0030 | 97.44% |
| Q5_K_M | 10.499 GB | 0.0143 | 95.05% | 0.0058 | 96.53% |
| Q4_K_M | 8.988 GB | 0.0426 | 92.41% | 0.0132 | 94.96% |
| Q4_K_S | 8.565 GB | 0.0540 | 91.29% | 0.0197 | 93.92% |
| IQ4_NL | 8.549 GB | 0.0584 | 90.92% | 0.0218 | 93.23% |
| IQ4_XS | 8.119 GB | 0.0580 | 90.66% | 0.0224 | 93.47% |
| Q3_K_M | 7.330 GB | 0.1351 | 86.31% | 0.0555 | 90.02% |
| IQ3_M | 6.916 GB | 0.1692 | 84.83% | 0.0691 | 88.62% |
| IQ3_S | 6.693 GB | 0.1676 | 84.88% | 0.0720 | 88.56% |
| IQ3_XXS | 5.947 GB | 0.2542 | 80.66% | 0.1173 | 85.40% |
| Q2_K | 5.770 GB | 0.3679 | 76.47% | 0.1860 | 82.52% |
| IQ2_M | 5.356 GB | 0.3844 | 75.79% | 0.2030 | 80.63% |
| IQ2_S | 5.004 GB | 0.4850 | 72.78% | 0.2854 | 77.77% |
| IQ2_XS | 4.705 GB | 0.5218 | 71.44% | 0.3263 | 76.39% |
| IQ2_XXS | 4.313 GB | 0.6523 | 67.29% | 0.4823 | 71.09% |
| IQ1_M | 3.872 GB | 1.1261 | 57.52% | 0.9050 | 60.94% |
| IQ1_S | 3.608 GB | 1.5205 | 52.10% | 1.3331 | 52.85% |

## Requisitos de hardware
- Tabla de hardware de la model card: para 16 GB de memoria recomienda IQ4_NL (8.5 GB) con 32K de contexto; para 24 GB o mas recomienda Q8_0 (15.7 GB) con 32K de contexto.
- La seleccion de cada archivo se hizo buscando el menor KL medio que quepa junto con KV cache y 1 GB de buffers.
- VRAM estimada: aproximadamente el tamano del archivo mas memoria para KV cache y buffers; para Q4_K_M (8.988 GB) se puede asumir entorno a 10-12 GB segun contexto; para Q8_0 (15.695 GB) se requiere entorno a 17-19 GB.
- Cabe en GPU de consumo: Q4_K_M/Q4_K_S/IQ4_NL caben en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion menor; Q8_0 cabe en 24 GB.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf` y `--jinja`), ggml-org/llama.cpp; no se documentan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-GGUF | 14.770 M | no disponible | Metricas KL/top-1 frente a BF16 (ver tabla) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-14B-Instruct | 14.770 M | no disponible | no disponible | Apache 2.0 | Hugging Face (safetensors) |
| Otras cuantizaciones GGUF de Qwen2.5-14B-Instruct (no citadas en la informacion) | 14.770 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion de resultados comparables con otros modelos de referencia; no se mencionan modelos equivalentes en tamano con datos de benchmarks.

## Limitaciones y advertencias
- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan fuertemente la fidelidad frente a BF16: IQ1_S tiene KL 1.52 y acuerdo top-1 del 52.1%; no son aptas para uso en produccion.
- El modelo base es denso de 14B, por lo que requiere hardware relativamente potente para mantener contexto largo.
- Idiomas documentados: solo en y ko; no hay soporte documentado de espanol.
- No se documentan restricciones adicionales a la licencia Apache 2.0, pero el uso comercial queda sujeto a los terminos de Apache 2.0 y del modelo base.
- La model card no detalla sesgos, riesgo de alucinacion, ni peculiaridades de la plantilla de chat; es necesario revisar el modelo base para validaciones de produccion.
- Los benchmarks disponibles miden calidad de cuantizacion (KL/top-1) y no capacidades de tarea; no hay datos de MMLU, HumanEval o GSM8K para juzgar el rendimiento real en aplicaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de importancia (en el repo): ./Qwen2.5-14B-Instruct.chat2.imatrix
- Comparativas adicionales (en el repo): BENCHMARKS.md y accuracy-by-size.csv
