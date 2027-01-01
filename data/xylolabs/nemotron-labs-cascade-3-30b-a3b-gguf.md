# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B es un modelo de linguaje abierto de tipo Mixture-of-Experts (MoE) con 30B de parametros totales y 3B de parametros activos, desarrollado por NVIDIA Labs y publicado bajo la licencia OpenMDW 1.1. Su objetivo principal es el codigo agentico: el autor escalo hasta cerca de 1 millon de entornos y tareas cubriendo ingenieria de software (SWE), uso de terminal, programacion front-end, ciberseguridad y creacion 3D. Se entreno con Cascade RL y distillation on-policy multidominio (MOPD) sobre la base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16.

La ficha que nos ocupa no es el modelo original de NVIDIA, sino una cuantizacion GGUF producida por Xylolabs, pensada para su uso con llama.cpp y llama-server. El repositorio publica 10 ficheros cuantizados (desde Q3_M hasta Q8_0) con metricas de calidad frente al referencial BF16 (KL medio y acuerdo Top-1), y recomienda una configuracion segun la memoria disponible: Q4_K_M para 24 GB, Q6_M para 32 GB y Q8_0 para 48 GB o mas.

Su relevancia actual reside en que combina un numero relativamente reducido de parametros activos (3B) con rendimiento competitivo en benchmarks de codigo agentico frente a modelos MoE cercanos como Qwen3.6 35B-A3B o Muse Glimmer-30B, manteniendo ademas una huella de cuantizacion apta para una GPU de consumo de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun etiqueta `nemotron_h`; datos de atencion/SSM no disponibles |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (indicado por el nombre «30B-A3B») |
| Longitud de contexto | Hasta 256K en configuracion recomendada para 48 GB+ (con Q8_0); 32K en 24 GB (Q4_K_M); 128K en 32 GB (Q6_M). Contexto maximo nominal del modelo base: no disponible |
| Tipos de cuantizacion | GGUF: Q3_M, IQ4_XS, IQ4_NL, IQ4_NL_M, Q4_1, Q5_0, Q4_K_M, Q5_K_M, Q6_M, Q8_0; algunos con imatrix |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | GGUF (safetensors no incluido en este repo; base en BF16 en el repo de NVIDIA) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 30B de parametros con 3B activos por token. Los tags del repo incluyen `nemotron_h` y `mixture-of-experts`, y la ficha de Xylolabs indica que las cuantizaciones se construyeron a partir de la revision `69f8b672dd15` de NVIDIA con proyecciones `Mamba-2` y de atencion en BF16, lo que sugiere una arquitectura hibrida en la que los pesos de esas proyecciones se mantienen en BF16 al cuantizar. La composicion exacta de capas y los datos de preentrenamiento (tokens, corpu, mezcla) no estan disponibles en la informacion proporcionada.

El post-entrenamiento, segun la model card de NVIDIA, se basa en Cascade RL y distillation on-policy multidominio (MOPD) sobre NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. El foco esta en el codigo agentico: construye cerca de 1 millon de entornos y tareas en dominios de SWE, terminal, front-end, ciberseguridad y 3D. La cuantizacion de Xylolabs evalua la perdida de calidad frente al BF16 GGUF de referencia en splits de Wiki, Chat y Held-out, y publica metricas de KL medio y acuerdo Top-1 para cada fichero.

## Capacidades
- Generacion de texto y razonamiento, con foco declarado en codigo agentico (SWE, terminal, front-end, ciberseguridad, 3D).
- Capacidades de uso de herramientas y agentes implicitas en su entrenamiento con Cascade RL y MOPD sobre tareas agenticas.
- Razonamiento multi-paso por su entrenamiento en entornos agenticos (secuencias de acciones y observaciones).
- Programacion y resolución de problemas de ingenieria de software evaluados en SWE Verified y SWE Multilingual.
- Capacidades multilingues parciales derivadas de SWE Multilingual; el conjunto de idiomas soportados no esta detallado.
- Modo conversacional (etiqueta `conversational` en el repositorio) y compatible con endpoints (`endpoints_compatible`).
- Capacidad de ser ejecutado localmente con llama.cpp/llama-server en contexto extendido hasta 256K en configuraciones de 48 GB o mas.
- No se declaran capacidades de vision, audio ni thinking mode explicito en la informacion disponible.

## Casos de uso
- Automatizacion de tareas de mantenimiento en repositorios: el modelo puede actuar como agente que lee ficheros, propone parches y ejecuta comandos en terminal, apoyado en los datos de entrenamiento SWE y su rendimiento en SWE Verified.
- Asistente de programacion en contenedores con GPU de 24 GB: la cuantizacion Q4_K_M (22,8 GB) con contexto 32K es adecuada para completar tareas de codigo en una unica RTX 4090 o equivalente.
- Atencion al cliente tecnica multi-turno: utilizando el formato conversacional y ventanas de hasta 128K (Q6_M en 32 GB) pueden mantenerse conversaciones largas con historial extenso.
- Tareas de ciberseguridad asistida: su entrenamiento incluye dominios de ciberseguridad, por lo que puede emplearse para analisis de ficheros, explicacion de vulnerabilidades o asistencia en tareas CTF.
- Generacion de codigo front-end en pipelines de CI: el modelo puede integrarse en servidores llama-server para dar soporte a agentes de refactorizacion y pruebas en repositorios.
- Creacion asistida de activos 3D y scripts: el modelo esta entrenado en dominios 3D, util para generar scripts de Blender, procedimientos y automatizaciones.
- Despliegue en sobremesa o en GPU de 48 GB con contexto de 256K: adecuado para procesar documentos largos, registros extensos o conjuntos de ficheros en una unica pasada.
- Investigacion y evaluacion de tecnicas de cuantizacion GGUF: el repo publica multiples cuantizaciones con metricas KL y Top-1 frente a BF16, util como referencia reproducible.

## Benchmarks y rendimiento
Tabla de benchmarks publicada en la model card de NVIDIA (columna de Cascade-3-30B-A3B):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | (dato truncado en la info) | — | (no disponible) |

Notas: la informacion incluida solo incluye las dos filas anteriores; el resto de los ocho benchmarks agenticos y GPQA-Diamond se mencionan en la imagen referenciada por la model card pero no estan transcritos en el texto proporcionado. Las celdas con «—» indican ausencia de dato en el informe oficial segun la propia card.

Metricas de cuantizacion publicadas por Xylolabs (calidad frente a BF16 GGUF):

| Fichero | Tamano (GB) | KL medio | Top-1 |
|---|---:|---:|---:|
| Q3_M | 17,04 | 0,1099 | 86,18 % |
| IQ4_XS | 17,94 | 0,0854 | 87,62 % |
| IQ4_NL | 18,49 | 0,0786 | 88,09 % |
| IQ4_NL_M | 18,90 | 0,0458 | 90,82 % |
| Q4_1 | 19,90 | 0,0333 | 92,18 % |
| Q5_0 | 21,79 | 0,0267 | 93,06 % |
| Q4_K_M | 22,79 | 0,0238 | 93,43 % |
| Q5_K_M | 25,98 | 0,0182 | 94,36 % |
| Q6_M | 29,46 | 0,0099 | 95,75 % |
| Q8_0 | 33,45 | 0,0087 | 96,11 % |

## Requisitos de hardware
- GPU de 24 GB: recomendado Q4_K_M (22,8 GB) con contexto 32K.
- GPU de 32 GB: recomendado Q6_M (29,5 GB) con contexto 128K.
- GPU de 48 GB o mas: recomendado Q8_0 (33,4 GB) con contexto 256K.
- La recomendacion de Xylolabs asume el fichero con menor KL medio que cabe teniendo en cuenta KV cache y ~1 GB de buffers.
- En GPU de consumo (RTX 4090 24 GB) cabe la configuracion Q4_K_M; en tarjetas de 32 GB (A6000, RTX 5090 con 32 GB si estuviera disponible) cabe Q6_M; en tarjetas de 48 GB (A6000 48 GB, L40S 48 GB) cabe Q8_0.
- Cabe en configuraciones multi-GPU dividiendo capas con `-ngl` y reparto entre tarjetas; llama.cpp permite `--split-mode` para reparto de capas.
- Opciones de despliegue: `llama-server` y `llama.cpp` (formato GGUF); Ollama y LM Studio pueden soportar GGUF generico con ficha `nemotron_h` si la version de motor lo incluye (compatibilidad exacta no indicada). vLLM y TGI no son compatibles de forma directa con GGUF sin conversion/adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comando de arranque recomendado: `llama-server -hf Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF:IQ4_NL_M -ngl 99 -fa on --ctx-size 32768` (segun la model card).

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | SWE Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (cuantizacion GGUF) | 30B / 3B | Hasta 256K (segun cuantizacion) | 75,7 | OpenMDW 1.1 | Hugging Face, GGUF |
| Qwen3.6 35B-A3B | 35B / 3B | No disponible en la info | 73,4 | No disponible en la info | Referenciado como comparativa |
| Muse Glimmer-30B | 30B | No disponible en la info | 76,0 | No disponible en la info | Referenciado como comparativa |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B | No disponible en la info | 79,2 | No disponible en la info | Referenciado como comparativa |
| Qwen3.8 27B | 27B | No disponible en la info | — | No disponible en la info | Referenciado como comparativa |

Nota: los datos de comparativas provienen de la tabla de la model card; el contexto y licencia de los modelos alternativos no se detallan en la informacion proporcionada. La cuantizacion GGUF de Xylolabs mantiene 90,8 % de Top-1 con IQ4_NL_M (18,9 GB) y 93,4 % con Q4_K_M (22,8 GB) frente al BF16, con perdida creciente en cuantizaciones mas agresivas (86,2 % con Q3_M).

## Limitaciones y advertencias
- Sesgo: no se detalla informacion sobre sesgos; al ser un modelo orientado a codigo agentico podria presentar sesgos en lenguaje y contenido, no evaluados en la informacion disponible.
- Alucinacion: el modelo puede producir codigo que compila pero es incorrecto; el autor no reporta tasas de alucinacion. Su uso en ciberseguridad requiere supervision humana.
- La cuantizacion introduce deriva frente al BF16: la KL media crece de 0,0087 (Q8_0) a 0,1099 (Q3_M); usar Q4_K_M o superior si la calidad es critica.
- La longitud de contexto practica depende de la memoria disponible y de la cuantizacion; en 24 GB el modelo esta limitado a 32K pese a que el modelo base pueda soportar mas.
- Idiomas soportados: no disponibles; el soporte multilingue no esta garantizado fuera de los idiomas presentes en SWE Multilingual.
- Licencia OpenMDW 1.1: es una licencia abierta con condiciones especificas; antes de uso comercial revisar los terminos en https://openmdw.ai/license/1-1/.
- Compatibilidad: al usar arquitectura `nemotron_h` (hibrida Mamba-2/attention segun el repo), es necesario una version de llama.cpp que soporte ese tipo de modelo; versiones antiguas no cargaran los pesos.
- Repositorio de 225,8 GB: descarga completa innecesaria si solo se usa una cuantizacion; descargar fichero a fichero.
- Los benchmarks reportados corresponden al modelo original de NVIDIA, no a las cuantizaciones GGUF; las metricas de calidad de las cuantizaciones son KL/Top-1 frente a BF16 y no equivalen a una evaluacion en benchmarks.

## Enlaces
- Hugging Face del modelo cuantizado: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision usada del modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Modelo base de preentrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros de benchmarks del repo: BENCHMARKS.md y accuracy-by-size.csv (en la raiz del repositorio de Hugging Face)
- Repositorio de la herramienta de cuantizacion (referencia de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
