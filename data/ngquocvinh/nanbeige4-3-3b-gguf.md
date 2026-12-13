# ngquocvinh/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto orientado a tareas de agente y razonamiento, desarrollado por Nanbeige. Se trata de un transformer con arquitectura "Looped Transformer" de 22 capas aplicadas en dos pasadas (2 loops), lo que da un total de aproximadamente 3.880 millones de parametros (3B no-embedding) y una ventana de contexto nativa de 512K tokens. El modelo soporta modos de razonamiento profundo (Thinking) y respuesta rapida (Non-Thinking), ademas de tool calling en XML y JSON.

Esta ficha corresponde a la publicacion de cuantizaciones GGUF de la comunidad realizada por ngquocvinh, que ofrece 36 variantes calibradas con imatrix (desde F16 hasta Q1_0), generadas directamente a partir de los pesos oficiales BF16 y evaluadas frente a BF16 sobre particiones de validacion. El repositorio acumula mas de 10.500 descargas, lo que indica un interes practico por desplegar el modelo en hardware de consumo.

La relevancia actual del modelo reside en su combinacion de tamano reducido (apto para GPUs de 8-16 GB e incluso CPU/ARM), contexto muy largo y capacidades agenticas, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas x 2 loops) |
| Parametros totales | 4.169.800.704 (~4,17B; ~3,88B reportados por el autor, 3B no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens nativos |
| Tipos de cuantizacion | 36 variantes GGUF: F16, Q8_K_XL, Q8_0, Q6_K_XL, Q6_K, Q5_K_XL, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_XL, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_XS_XL, IQ4_XS, IQ4_NL, IQ3_M_XL, IQ3_M, IQ3_S, Q3_K_L, Q3_K_M, Q3_K_S, IQ2_M_XL, Q1_0, entre otras |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); pesos originales en BF16/safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Looped Transformer: 22 capas de atencion y feed-forward que se ejecutan en dos pasadas sobre la representacion, reutilizando parametros y aumentando la profundidad efectiva sin incrementar el recuento. Esta eleccion reduce el coste de memoria frente a un transformer de profundidad equivalente y permite sostener una ventana de contexto de 512K tokens con un numero de parametros contenido.

El entrenamiento se realizo mediante destilacion on-policy (On-Policy Distillation, OPD) a partir del modelo mayor Nanbeige4.3-33B, lo que transfiere capacidades de razonamiento y agenticas al modelo pequeno. La model card del autor de las cuantizaciones no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. Las cuantizaciones GGUF se generaron con calibracion imatrix y se midieron frente a BF16 sobre WikiText-2 (4 chunks de 2.048 tokens) usando llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento profundo en modo Thinking y respuestas rapidas en modo Non-Thinking.
- Tool calling / function calling en formatos XML y JSON.
- Flujos agenticos multi-paso y razonamiento encadenado.
- Soporte de contexto largo (512K tokens) para documentos extensos y conversaciones multi-turno.
- Capacidad de ejecucion en CPU y dispositivos ARM mediante las variantes Q4_0 y Q5_0 optimizadas para ARM_NEON y AVX2.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Agentes autonomos en local: el modelo puede orquestar llamadas a herramientas en XML/JSON y mantener el estado de la tarea en contextos de hasta 512K tokens, lo que permite iteraciones largas sin perder informacion previa.
- Asistente de codigo en el IDE: con las variantes Q5_K_M o Q6_K (2,99-3,42 GB) se puede integrar en un plugin local que complete funciones y explique errores sin enviar codigo a servicios externos.
- Atencion al cliente multilingue (en/zh): conversaciones multi-turno con contexto largo para conservar el historial completo del cliente y resolver consultas con llamadas a APIs internas.
- Procesamiento de documentos extensos: resumen y extraccion de entidades sobre contratos o informes de cientos de miles de tokens gracias a la ventana de 512K.
- Despliegue en portatiles y mini-PC: las variantes IQ4_XS (2,38 GB) y Q3_K_M (2,17 GB) caben en equipos con 8 GB de RAM, lo que habilita asistentes offline en entornos sin GPU.
- Automatizacion de pipelines CI/CD: el modelo puede revisar diffs, generar mensajes de commit y proponer parches usando tool calling para consultar el estado del repositorio.
- Prototipado rapido de agentes en investigacion: el modo Non-Thinking ofrece baja latencia para pruebas iterativas, mientras que el modo Thinking se reserva para evaluaciones de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del autor de las cuantizaciones remite a la model card del modelo base para los resultados completos.

La unica medicion disponible es la fidelidad de las cuantizaciones frente a BF16 sobre WikiText-2:

| Archivo | Tamano (GB) | KLD medio | Top-1 vs BF16 | Delta PPL |
|---|---:|---:|---:|---:|
| F16 | 8,34 | 0,0060 | 97,61% | +2,86% |
| Q8_K_XL | 6,30 | 0,0112 | 97,73% | +2,75% |
| Q8_0 | 4,43 | 0,0228 | 95,33% | +3,73% |
| Q6_K_XL | 3,91 | 0,0345 | 94,31% | +5,39% |
| Q6_K | 3,42 | 0,0474 | 93,16% | +3,99% |
| Q5_K_XL | 3,66 | 0,0811 | 92,40% | +4,84% |
| Q5_K_M | 2,99 | 0,1447 | 89,74% | +5,20% |
| Q4_K_M | 2,57 | 0,2676 | 85,53% | +2,85% |
| IQ4_XS | 2,38 | 0,2657 | 84,38% | +5,45% |
| Q3_K_M | 2,17 | 0,4198 | 78,35% | +1,18% |
| IQ3_M | 2,08 | 0,5591 | 74,37% | -9,51% |

## Requisitos de hardware

- VRAM estimada: 8,3 GB para F16; 6,3 GB para Q8_K_XL; 3,4 GB para Q6_K; 3,0 GB para Q5_K_M; 2,6 GB para Q4_K_M; 2,4 GB para IQ4_XS; 2,2 GB para Q3_K_M. A esto hay que sumar la cache KV, que con contexto de 64K-128K en q8_0 puede anadir varios GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 para las variantes de mayor calidad; RTX 4060 Ti 16 GB o RTX 4070 para Q5/Q6; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) para Q4_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, todas las variantes de 4 bits o inferiores caben en GPUs de 8 GB o menos; las variantes Q8_K_XL y F16 requieren 8-12 GB.
- Despliegue: llama.cpp (formato nativo), Ollama, LM Studio, servidores compatibles con la API de endpoints (el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI). No se menciona soporte de vLLM o TGI para estos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de tareas que permitan comparar de forma rigurosa con alternativas de tamano similar (por ejemplo, Qwen2.5-3B, Llama-3.2-3B o Phi-3.5-mini). La comparacion se limita a los siguientes atributos objetivos:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Nanbeige4.3-3B | ~4,17B | 512K | Apache 2.0 | Si (36 variantes) |
| Alternativas de 3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: inherente a los modelos de 3-4B; la destilacion desde un modelo de 33B no elimina este riesgo, especialmente en tareas de conocimiento factual.
- Contexto largo: aunque la ventana nativa es de 512K, el rendimiento efectivo en contextos muy largos no esta verificado en la informacion disponible; ademas, la cache KV a esa longitud exige mucha memoria.
- Cuantizaciones agresivas: por debajo de Q4_K_M la fidelidad cae de forma notable (Q3_K_M al 78,35% Top-1, IQ3_M al 74,37%); no se recomienda Q2 o Q1 para tareas de razonamiento o agentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del modelo base por si hubiera terminos adicionales sobre los datos de entrenamiento.
- Produccion: al ser una cuantizacion de comunidad, no hay garantia de soporte ni de actualizaciones; para entornos criticos se recomienda validar contra los pesos BF16 originales.
- Tool calling: el soporte XML/JSON depende de que el runtime (llama.cpp) parsee correctamente el formato; requiere pruebas de integracion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ngquocvinh/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Analisis de cuantizacion (imagen en el repo): reproducibility/quantization-analysis.png
- Mediciones de fidelidad (TSV): reproducibility/fidelity-measurements.tsv
- Manifiesto de reproducibilidad: reproducibility/manifest.md
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
