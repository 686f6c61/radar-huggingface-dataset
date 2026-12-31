# nivvis/Mica-QFN-1.1

## Resumen

Mica-QFN-1.1 es un ajuste posterior (post-training) del modelo NVIDIA Qwen3.8-Flash-Next-NVFP4, desarrollado por el usuario nivvis y publicado en Hugging Face. El modelo base es un MoE de aproximadamente 180.000 millones de parametros totales y unos 6.000 millones de parametros activos, cuantizado en NVFP4 (8 bits) con la herramienta modelopt. Mica-QFN-1.1 anade mejoras arquitectonicas post-hoc y entrenamiento con RLVR en dominios tecnicos poco cubiertos: matematicas frontier, criptografia, ciberdefensa y programacion de sistemas ML/GPU.

La relevancia de esta ficha es la actualizacion 1.1, que introduce un puente LaTER ("latent-then-explicit reasoning") de 10,7 MB entrenado sobre Mica-QFN-1.0 congelado, con halting adaptativo restringido a los pasos {0, 8} y un umbral tau=0.4. Esto permite que las peticiones faciles se resuelvan sin ejecutar la cadena de razonamiento explicita, mientras que las dificiles la ejecutan completa. En conjunto, el modelo busca mantener la velocidad de decodificacion del base (unos 171 tok/s en una sola hebra con vLLM sobre 2x RTX PRO 6000 Blackwell) y mejorar tareas tecnicas donde los modelos abiertos suelen ser mas debiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capas de atencion lineal actualizadas post-hoc mediante Gated DeltaProduct; cabezal especulativo MTP; puente LaTER para razonamiento latente |
| Parametros totales | ~180.000 millones (segun model card; recuento de parametros del repo sin verificar) |
| Parametros activos | ~6.000 millones (segun model card; sin verificar) |
| Longitud de contexto | Hasta 262.000 tokens (mencionado en notas de evaluacion; ventana nativa no detallada) |
| Tipos de cuantizacion | NVFP4 (pesos en 8 bits con modelopt) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors; el puente LaTER se distribuye como house-later-bridge.safetensors (10,7 MB) |

## Arquitectura y entrenamiento

Mica-QFN-1.1 parte de nvidia/Qwen3.8-Flash-Next-NVFP4, un modelo MoE de ~180B totales y ~6B activos cuantizado en NVFP4. Sobre esa base se aplican dos cambios arquitectonicos post-hoc: por un lado, las capas de atencion lineal se actualizan mediante Gated DeltaProduct (referencia arXiv:2502.10297); por otro, se incorpora un cabezal especulativo MTP (multi-token prediction) destilado con MTP=3, que segun el autor recupera un 13,8% de throughput de decodificacion frente a MTP=2. Ademas, se anade un puente LaTER de 10,7 MB (inspirado en arXiv:2605.07315 y arXiv:2505.15778) que implementa razonamiento latente pasando luego a razonamiento explicito, con accionamiento adaptativo en los pasos {0, 8} y umbral tau=0,4. Cuando el puente esta desactivado (K=0), la card afirma que la deriva de pesos es 0,000000, lo que garantiza que el modelo pueda comportarse identicamente al base si no se activa el puente.

El entrenamiento combina cambios arquitectonicos post-hoc con RLVR (reforzamiento por retroalimentacion verificable) en dominios tecnicos concretos: matematicas de nivel competicion, criptografia, defensa cibernetica y programacion de sistemas ML/GPU. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales, mas alla del componente RLVR. El autor indica que realiza evaluaciones locales con el mismo harness sobre dos RTX PRO 6000 Blackwell con vLLM y cuantizacion NVFP4, y mantiene una suite privada (devbench, 326 intentos) centrada en programacion agentica multi-turno. El repositorio incluye un parche para vLLM 0.32.0 (vllm_patch/, con house_later.py) y valores como VLLM_HOUSE_LATER_K=8, K_MIN=0, HALT_STEPS=0,8 y tau=0,4.

## Capacidades

- Generacion de texto, razonamiento y resolucion de problemas matematicos de nivel competitivo, incluidos problemas de olimpiadas (MathArena APEX, BeyondAIME, Fresh2026).
- Programacion competitiva y de sistemas, con modos de razonamiento adaptativos (K=0 frente a K=8).
- Capacidades de agente y razonamiento en multiples pasos; el cabezal MTP y el puente LaTER estan disenados para ese tipo de tareas.
- Soporte de tool calling y function calling: no disponible, no aparece explicitamente en la model card.
- Multi-turno: las notas de evaluacion mencionan 262k de contexto y llamadas de larga duracion; la ventana nativa exacta no se detalla.
- Modo de razonamiento latente seguido de razonamiento explicito (LaTER), con salida temprana controlada en los pasos {0, 8}.
- Dominios tecnicos especificos: criptografia, defensa cibernetica, ML/AI systems coding y GPU systems.
- Capacidades multilingues: no disponibles; no se especifican idiomas soportados.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Programacion agentica multi-turno: el modelo esta evaluado precisamente en una suite de este tipo (devbench agentic coding, 28 intentos) donde Mica-QFN-1.0 obtiene 82,1% frente al 60,7% del stock. Su combinacion de cabezal MTP, puente LaTER y RLVR lo hace adecuado para bucles de edicion de codigo con muchas interacciones.
- Resolucion de problemas matematicos de competicion: con K=8 fijo, el modelo alcanza 55,6% en MathArena APEX Shortlist (45 problemas) y 75,0% en BeyondAIME, dominios donde los modelos abiertos suelen fallar. Se usaria en entornos de investigacion o entrenamiento en matematicas avanzadas.
- Revision de seguridad y ciberdefensa: la suite privada Cyber & Security (118 intentos) sube del 36,8% del stock al 42,4%. Aplicable a analisis defensivo, triaje de vulnerabilidades y generacion de reglas de deteccion, siempre respetando la licencia.
- Criptografia aplicada: tareas de analisis de protocolos, pruebas de propiedades o revisiones de implementaciones criptograficas, donde el modelo mantiene 53,1% con cadenas de razonamiento un 18,2% mas cortas que el stock.
- Codigo de sistemas ML/GPU: analisis de sufrimientos de kernel, optimizacion de codigo CUDA o de codigo de entrenamiento, con 41,7% en la suite privada ML/GPU Systems (24 intentos) y cadenas un 7,9% mas cortas.
- Asistencia en investigacion con contexto muy largo: el modelo referencia ventanas de hasta 262k tokens en sus evaluaciones, lo que permite cargar repositorios, papers o logs extensos en una sola pasada.
- Generacion de codigo en produccion con dos modos de coste: el halting adaptativo en {0, 8} enruta prompts faciles a K=0 y dificiles a K=8, permitiendo un equilibrio entre latencia y profundidad en pipelines con vLLM 0.32.0.

## Benchmarks y rendimiento

Los resultados publicados proceden de evaluaciones locales del autor con el mismo harness sobre 2x RTX PRO 6000 Blackwell (NVFP4). La columna "Mica-QFN-1.1 (Snapped {0, 8})" es la configuracion por defecto de servidor unico (VLLM_HOUSE_LATER_K=8, K_MIN=0, HALT_STEPS=0,8, tau=0,4); "Fixed K=8" desactiva la salida temprana para maxima profundidad en matematicas.

| Benchmark | Descripcion | Stock NVFP4 | Mica-QFN-1.0 (H=2) | Mica-QFN-1.1 (Snapped {0, 8}) | Mica-QFN-1.1 (Fixed K=8) |
|---|---|---:|---:|---:|---:|
| MathArena APEX Shortlist (45) | Matematicas frontier tipo olimpiada | 24,4% | 42,2% | 44,4%* | 55,6% |
| BeyondAIME (100) | Matematicas enteras competitivas | 69,0% | 73,0% | 72,0% | 75,0% |
| Fresh2026 (131) | Matematicas HMMT y arXiv de finales de 2026 | 45,0% | 46,6% | 45,8% | 49,6% |
| GPQA Diamond (198) | Ciencias a nivel de posgrado | 88,4% | 85,9% | 85,9% | 87,4% |
| LiveCodeBench v6 @ 64k (175) | Programacion competitiva reciente | 53,1% | 50,9% | 53,1% | 50,3% |
| IFBench (300) | Seguimiento estricto de instrucciones | 70,7% | 60,3% | 65,0% | 59,3% |
| Media macro de 6 benchmarks (949) | Media no ponderada de las 6 suites | 58,4% | 59,8% | 61,0% | 62,9% |

(*En MathArena APEX Shortlist, el enrutamiento con {0, 8} mando las 45 peticiones a K=8, por lo que las dos columnas de 1.1 usan los mismos pesos de K=8; el autor informa un pooled de 45/90 = 50,0% entre dos semillas. El enrutamiento en las 6 suites mando 299/300 de IFBench a K=0, 45 faciles y 130 medios/dificiles de LiveCodeBench a K=0 y K=8 respectivamente (100% de faciles), 115 de GPQA a K=0 y 83 a K=8, 99/100 de BeyondAIME a K=8, 123/131 de Fresh2026 a K=8 y 45/45 de APEX a K=8, con cero salidas intermedias.)

Suite privada devbench (326 intentos) para Mica-QFN-1.0 frente a stock:

| Dominio | Stock NVFP4 | Mica-QFN-1.0 (H=2) | Delta vs Stock |
|---|---:|---:|---:|
| Total (326 intentos) | 53,5% (mediana 30,7k tokens) | 57,4% (mediana 27,3k tokens) | +3,9 pp (-11,1% mediana de tokens) |
| Agentic Coding (28) | 60,7% | 82,1% | +21,4 pp |
| Cyber & Security (118) | 36,8% | 42,4% | +5,6 pp |
| Math & Reasoning (124) | 70,2% | 70,2% | 0,0 pp (-22% mediana de tokens) |
| Cryptography (32) | 53,1% | 53,1% | 0,0 pp (-18,2% tokens) |
| ML / GPU Systems (24) | 41,7% | 41,7% | 0,0 pp (-7,9% tokens) |

El autor indica ademas que el stock tuvo un desbordamiento con contexto de 262k en Cyber & Security (174/325 frente a 187/326), que las cadenas de razonamiento son un 11,2% mas cortas en la mediana con p = 1,86e-7 en intentos estrictamente emparejados, y que en el subconjunto screen30 (120 intentos) con K=8 se obtiene un 60,0% (todas las peticiones enrutadas a K=8).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 134,2 GB, por lo que una carga completa en NVFP4 requiere en torno a esa cifra mas overhead, lo que descarta GPU de consumo individual.
- GPU recomendadas: el autor evalua sobre 2x RTX PRO 6000 Blackwell con vLLM y NVFP4; el formato NVFP4 implica soporte de hardware Blackwell (o emulacion en otras arquitecturas, no detallada).
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (134,2 GB) y el numero de parametros (~180B) hacen muy improbable que quepa en una GPU de consumo unica.
- Opciones de despliegue: vLLM 0.32.0 con el parche vllm_patch/ del autor (house_later.py con hooks de halting adaptativo); por la cuantizacion NVFP4 y la modificacion arquitectonica, llama.cpp, Ollama y TGI no aparecen soportados en la informacion disponible.
- Latencia y throughput: segun la model card, en 2x RTX PRO 6000 Blackwell con vLLM (NVFP4) ronda 171 tok/s en una sola hebra, 780-1.300 tok/s en batching y ~80 tok/s por hebra bajo concurrencia intensa de contexto largo (aproximadamente 1,5-2x por hebra respecto a "NemoChonk Nano" en ~36-55 tok/s).
- El cabezal MTP=3 destilado recupera segun el autor un +13,8% de throughput de decodificacion sobre MTP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mica-QFN-1.1 | ~180B totales / ~6B activos (sin verificar) | Hasta 262k tokens en evaluaciones | Macro 61,0% (Snapped {0, 8}) o 62,9% (Fixed K=8) en 6 suites | qwen-community-license-1.0 | Hugging Face (nivvis/Mica-QFN-1.1), 0 descargas en el momento de la consulta |
| Qwen3.8-Flash-Next-NVFP4 (stock) | Mismos parametros que la base (~180B / ~6B activos) | 262k en evaluaciones | Macro 58,4% en las mismas 6 suites; ~171 tok/s en 2x RTX PRO 6000 | qwen-community-license-1.0 | Hugging Face (nvidia/Qwen3.8-Flash-Next-NVFP4) |
| Mica-QFN-1.0 | Mismos parametros que 1.1 | Igual que 1.1 | Macro 59,8% (H=2); devbench 57,4% frente a 53,5% del stock | qwen-community-license-1.0 | Hugging Face (nivvis/Mica-QFN-1.0) |
| "NemoChonk Nano" (referencia del autor) | no disponible | no disponible | ~36-55 tok/s por hebra bajo concurrencia similar | no disponible | no disponible |

La unica comparativa cuantitativa detallada es con la base stock y con Mica-QFN-1.0; el autor menciona "NemoChonk Nano" solo como referencia de throughput. No se dispone de datos comparativos de MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Limitaciones y advertencias

- Repo muy reciente (creado el 2026-12-31) y con 0 descargas y 0 likes; no hay validacion independiente de las cifras, mas alla de que el autor declara que todas las evaluaciones son locales.
- En GPQA Diamond el modelo rinde menos que el stock (85,9% en 1.0 y 1.1 Snapped frente a 88,4%); en IFBench tambien baja (65,0% en 1.1 Snapped frente a 70,7% del stock). En LiveCodeBench v6 @ 64k solo iguala al stock (53,1% en Snapped; 50,3% en Fixed K=8).
- El enrutamiento adaptativo en {0, 8} es "snapped" (solo pasos enteros) y evita salidas intermedias, pero en MathArena APEX y BeyondAIME manda casi todas las peticiones a K=8, de modo que en la practica no se ahorra computo en esos dominios.
- No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni fases de RLHF/DPO, lo que limita la reproducibilidad.
- El recuento de parametros y la VRAM no estan verificados; el tamano del repo (134,2 GB) es el unico dato objetivo de peso.
- Licencia qwen-community-license-1.0 (etiquetada "other"): hay que revisar sus restricciones de uso comercial y redistribucion antes de desplegar; no se detallan en la model card.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Uso de vLLM modificado: requiere aplicar el parche vllm_patch/ sobre vLLM 0.32.0 y variables de entorno especificas; versiones distintas pueden romper el halting adaptativo.
- Riesgo de alucinacion no cuantificado; el documento no incluye analisis de sesgos.
- El aviso del autor sobre una base "Stock" con desbordamiento de 262k en Cyber & Security sugiere que las tareas de seguridad con contexto muy largo pueden requerir gestion cuidadosa de la ventana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nivvis/Mica-QFN-1.1
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Version anterior: https://huggingface.co/nivvis/Mica-QFN-1.0 (mencionada en la model card)
- Paper Gated DeltaProduct: https://arxiv.org/abs/2502.10297
- Paper LaTER: https://arxiv.org/abs/2605.07315
- Paper Soft Thinking: https://arxiv.org/abs/2505.15778
- The vllm_patch/ y house-later-bridge.safetensors estan dentro del propio repositorio del modelo.
