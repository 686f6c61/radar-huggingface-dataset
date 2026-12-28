# nivvis/Mica-QFN-1.0

## Resumen

Mica-QFN-1.0 es un ajuste posterior (post-training) del modelo Qwen3.8-Flash-Next-NVFP4 publicado por nivvis, orientado a reforzar dominios tecnicos habitualmente descuidados en modelos abiertos: matematicas de frontera, criptografia, ciberseguridad defensiva y programacion de sistemas ML/GPU. El modelo parte de una arquitectura MoE de aproximadamente 180.000 millones de parametros totales y unos 6.000 millones activos, con pesos cuantizados en NVFP4 y un tamaño de repositorio de 134,1 GB.

La propuesta combina tres cambios: una actualizacion post-hoc de las capas de atencion lineal mediante Gated DeltaProduct (rango 2, H=2) en las 27 capas superiores de Gated DeltaNet, una cabeza de decodificacion especulativa MTP=3 destilada que recupera velocidad de decodificacion, y entrenamiento con RLVR en entornos verificables propios de cada dominio. El modelo se distribuye para su uso con vLLM sobre hardware Blackwell de estacion de trabajo.

Es relevante porque demuestra que es posible mejorar de forma sustancial dominios concretos y la eficiencia de decodificacion sin reentrenar desde cero, manteniendo el rendimiento practico del modelo base. La version 1.0 publicada incluye DeltaProduct H=2, MTP=3 destilado y RLVR; el puente LaTER de razonamiento latente esta anunciado para la version 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas de atencion lineal Gated DeltaNet y actualizacion de estado Gated DeltaProduct (rango 2); decodificacion especulativa MTP |
| Parametros totales | ~180.000 millones (segun model card; recuento no verificado) |
| Parametros activos | ~6.000 millones |
| Longitud de contexto | No disponible de forma explicita; se mencionan evaluaciones RULER a 64k y 128k y un desbordamiento de contexto a 262k |
| Tipos de cuantizacion | NVFP4 (4 bits), 8 bits (tag de la ficha), modelopt |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la estructura MoE del base nvidia/Qwen3.8-Flash-Next-NVFP4, con unas 27 capas superiores de atencion lineal Gated DeltaNet (capas 12 a 46) sobre las que se injerta una segunda pasada de actualizacion de estado tipo Householder (Gated DeltaProduct, H=2) sin memoria adicional de estado conv1d. Sobre el modelo resultante se destila una cabeza MTP recursiva de 3 tokens para decodificacion especulativa, que compensa el sobrecoste de ~15% por paso introducido por H=2 y las LoRA laterales.

El entrenamiento posterior se realiza con RLVR en entornos verificables construidos especificamente para cada dominio objetivo: repositorios de codigo multirretorno, verificacion de kernels ML/GPU, criptografia, parcheo defensivo de CVE y matematicas de alta dificultad. La model card menciona un puente LaTER de 10,7 MB para razonamiento latente, no incluido en los pesos 1.0 y previsto para 1.1 junto con halting adaptativo (K=0..16).

## Capacidades

- Generacion de texto y razonamiento de proposito general, con enfasis en matematicas de competicion de alto nivel.
- Programacion competitiva y resolucion de problemas de codigo reciente (evaluado en LiveCodeBench v6).
- Programacion agentica multirretorno sobre repositorios, con verificacion en entornos contenerizados (Terminal-Bench 2.0).
- Matematicas de frontera, incluida aritmetica de competicion y problemas de tipo Olympiad shortlist.
- Criptografia y seguridad defensiva, incluido parcheo de CVE.
- Programacion de sistemas ML/GPU y kernels.
- Seguimiento estricto de instrucciones (evaluado en IFBench).
- Razonamiento de contexto largo (RULER 64k y 128k).
- Decodificacion especulativa integrada (MTP=3) y soporte de inferencia con vLLM.
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion disponible.

## Casos de uso

- Atencion tecnica especializada en seguridad: el modelo se entrena con RLVR en parcheo defensivo de CVE, por lo que puede analizar avisos y proponer parches verificables en entornos de CI.
- Programacion agentica en repositorios: con soporte para tareas contenerizadas y un salto medido de +21,4 pp en la suite privada de coding agentico, es adecuado para agentes que editan codigo multirretorno.
- Resolucion de problemas matematicos avanzados: el rendimiento en MathArena APEX Shortlist pasa de 24,4% a 42,2% en la version 1.0, lo que lo hace util para asistencia en investigacion matematica y preparacion de olimpiadas.
- Generacion de kernels ML/GPU: el modelo se evalua en verificacion de kernels, por lo que puede asistir en la escritura y depuracion de codigo CUDA/Triton con validacion automatica.
- Analisis criptografico y auditoria: el dominio de criptografia se refuerza con RLVR y reduccion de tokens de razonamiento (-18,2% de mediana), util para revisiones de protocolos y primitivas.
- Despliegue en estacion de trabajo con vLLM: con NVFP4 sobre 2x RTX PRO 6000 Blackwell alcanza ~171 tok/s en un solo flujo y 780-1.300 tok/s por lotes, adecuado para asistentes interactivos locales.
- Evaluacion de contexto largo: el modelo mantiene trazas de needle y seguimiento de variables a 64k y 128k, util para analisis de documentos extensos.

## Benchmarks y rendimiento

Resultados publicos (evaluados con el mismo harness sobre 2x RTX PRO 6000 Blackwell en NVFP4):

| Benchmark | Descripcion | Stock NVFP4 | Mica-QFN-1.0 (H=2) | Mica-QFN-1.1 preview (+LaTER K=8) |
|---|---|---:|---:|---:|
| MathArena APEX Shortlist (45) | Matematicas de olimpiada de frontera | 24,4% | 42,2% | 55,6% |
| BeyondAIME (100) | Aritmetica de competicion dura | 69,0% | 73,0% | 75,0% |
| Fresh2026 (131) | Matematicas HMMT y arXiv de finales de 2026 | 45,0% | 46,6% | 49,6% |
| GPQA Diamond (198) | Preguntas cientificas de posgrado | 88,4% | 85,9% | 87,4% |
| LiveCodeBench v6 (175) | Programacion competitiva reciente | 48,0% | 44,0% | 48,0% |
| IFBench (300) | Seguimiento estricto de instrucciones | 70,7% | 60,3% | 59,3% |
| Media macro de 6 benchmarks (949) | Promedio no ponderado | 57,6% | 58,7% | 62,5% |
| RULER 64k/128k (subconjunto de 12) | Needle y seguimiento de variables | 70,8% | 68,3% | — |
| Terminal-Bench 2.0 (19 tareas) | Tareas de shell y desarrollo en contenedor | 73,7% | 68,4% | — |

Suite privada devbench (326 intentos):

| Dominio | Stock NVFP4 | Mica-QFN-1.0 (H=2) | Delta vs Stock |
|---|---:|---:|---:|
| Total (326 intentos) | 53,5% (mediana 30,7k tok) | 57,4% (mediana 27,3k tok) | +3,9 pp (-11,1% tok mediana) |
| Agentic Coding (28) | 60,7% | 82,1% | +21,4 pp |
| Cyber & Security (118) | 36,8% | 42,4% | +5,6 pp |
| Math & Reasoning (124) | 70,2% | 70,2% | 0,0 pp (-22% tok mediana) |
| Cryptography (32) | 53,1% | 53,1% | 0,0 pp (-18,2% tok) |
| ML / GPU Systems (24) | 41,7% | 41,7% | 0,0 pp (-7,9% tok) |

## Requisitos de hardware

- El repo ocupa 134,1 GB en safetensors NVFP4, por lo que la inferencia completa requiere memoria agregada en ese orden; el recuento de parametros no esta verificado y no se debe inferir VRAM solo de esa cifra.
- Configuracion de referencia del autor: 2x RTX PRO 6000 Blackwell con vLLM en NVFP4.
- No se documenta si cabe en GPU de consumo (por ejemplo, RTX 4090 o 5090).
- Opciones de despliegue documentadas: vLLM con NVFP4; el tag de la ficha incluye vLLM y 8-bit/modelopt, pero no se detallan otras rutas (llama.cpp, Ollama, TGI).
- Rendimiento medido en la configuracion de referencia: ~171 tok/s en un solo flujo, 780-1.300 tok/s por lotes, ~80 tok/s por flujo en concurrencia de contexto largo, y 1.5-2x mas rapido por flujo que NemoChonk Nano (~36-55 tok/s por flujo bajo concurrencia comparable).
- La decodificacion especulativa MTP=3 recupera +13,8% de velocidad respecto a H=2 + MTP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mica-QFN-1.0 | ~180B total, ~6B activos (segun model card) | Evalua 64k y 128k; no disponible oficialmente | Media macro 57,6% -> 58,7% (1.0); ~171 tok/s en 2x RTX PRO 6000 | qwen-community-license-1.0 | Hugging Face (nivvis/Mica-QFN-1.0) |
| Qwen3.8-Flash-Next-NVFP4 (base) | Mismo orden que Mica | Evalua 64k y 128k | Media macro 57,6%; referencia en todas las tablas | Licencia no disponible | Hugging Face (nvidia) |
| NemoChonk Nano | no disponible | no disponible | ~36-55 tok/s por flujo bajo concurrencia comparable | no disponible | Mencionado por el autor |

## Limitaciones y advertencias

- El rendimiento publico de la version 1.0 cae en IFBench (70,7% -> 60,3%) y en LiveCodeBench v6 (48,0% -> 44,0%) respecto al modelo base, ademas de GPQA Diamond (88,4% -> 85,9%), RULER (70,8% -> 68,3%) y Terminal-Bench 2.0 (73,7% -> 68,4%).
- Los resultados de la columna 1.1 provienen de un puente LaTER no incluido en los pesos 1.0; ese puente debe aplicarse externamente y su disponibilidad real no esta garantizada.
- El recuento de parametros no esta verificado; no se deben sacar conclusiones de VRAM a partir de el.
- La licencia es qwen-community-license-1.0 con etiqueta `license: other`; es necesario revisar sus condiciones para uso comercial y redistribucion.
- No hay informacion sobre idiomas soportados ni sesgos conocidos; la model card no documenta evaluaciones multilingues.
- La evaluacion se realizo con un harness propio del autor y sobre hardware especifico (2x RTX PRO 6000 Blackwell), lo que limita la comparabilidad directa con terceros.
- Existe riesgo de alucinacion en dominios tecnicos (criptografia, seguridad) donde el RLVR mejora la precision pero no la garantiza; se recomienda verificacion automatica en produccion.
- No hay datos de rendimiento ni de compatibilidad fuera de vLLM/NVFP4.

## Enlaces

- Hugging Face: https://huggingface.co/nivvis/Mica-QFN-1.0
- Paper Gated DeltaProduct: https://arxiv.org/abs/2502.10297
- Paper LaTER: https://arxiv.org/abs/2605.07315
- Paper Soft Thinking: https://arxiv.org/abs/2505.15778
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
