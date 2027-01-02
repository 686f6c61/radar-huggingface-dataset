# pegasiukas/KaibutsuCoder-12B-A2.5B

## Resumen
KaibutsuCoder-12B-A2.5B es un modelo MoE derivado de openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario pegasiukas y especializado exclusivamente en Python, C/C++23, ensamblador x86-64 (sintaxis GAS AT&T) y matematicas. El autor partio del modelo base de 15B y lo podo hasta 12,28B parametros totales con 2,5B activos por token, eliminando 864 expertos muertos dedicados a tareas no relacionadas con codigo.

El problema que resuelve es doble: reducir el tamano para que la variante cuantizada INT4 (conservadora respecto al router) quepa en 6,5-6,8 GB de VRAM en GPU consumer de 8 GB (por ejemplo, RTX 5060), y corregir el "sobrepensamiento" del modelo base, que en pruebas de diagnostico consumia 2.560-3.072 tokens sin cerrar las etiquetas think en 4 de 6 sondas. Tras afinar con RL verificado por ejecucion, la tasa de cierre de esas etiquetas pasa del 33,3% al 100% y los tokens medios por sonda bajan un 65%.

Es relevante ahora porque demuestra un flujo completo de poda de expertos, destilacion de cuantizacion y RL con verificadores reales (pytest, g++ con UBSan, gcc, sympy) hecho con un presupuesto de GPU de unos 24 USD, y porque alcanza 82,32% en HumanEval+ y 83,07% en MBPP+ con solo 2,5B parametros activos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe), 27 capas MoE, 128 expertos por capa tras poda |
| Parametros totales | 12.282.877.312 (12,28B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 y Router-Aware Mixed-Precision QAD INT4 (constructores de safetensors y GGUF listados en tags; la model card menciona un GGUF como trabajo futuro) |
| Idiomas soportados | Ingles (en); idiomas no ingleses podados intencionadamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de MiniCPM5-15B-A2.5B, un MoE con 27 capas de mezcla de expertos. En la etapa 01 se aplico una poda por saliencia de enrutado (REAP + REAM) especifica para codigo y matematicas, que redujo de 160 a 128 expertos por capa, eliminando 864 expertos muertos y bajando de 15,00B a 12,28B parametros mientras se conservaba el 99,00% de la saliencia de dominio (perplejidad de 3,1449 a 3,2304). El modelo base habia mostrado problemas de mezcla de sintaxis Intel/AT&T en ensamblador y de sobrepensamiento en las etiquetas think.

El entrenamiento posterior tuvo varias fases. La etapa 02.5 aplico ajuste fino dinamico (DFT) sobre 1.660 ejemplos equilibrados de C++23 (Nemotron-Competitive-Programming-v1), sistemas y codigo de 2026 (OpenFrontier-10K), Python (rStar-Coder y KodCode), ensamblador x86-64 (SuperCoder y Decompile-Bench) y matematicas (DeepMath-103K), con la perdida bajando de 0,1189 a un minimo de 0,0287. La etapa 03 ejecuto tres rondas de RL (420 pasos, 4 rollouts por paso) con muestreo dinamico DAPO, GSPO anclado en KL, SDPO fiel y modelado de longitud Short-RL, verificado contra pytest, g++ con `-fsanitize=undefined -D_GLIBCXX_ASSERTIONS`, gcc y sympy; se uso un kernel CUDA C++ fusionado de decodificacion MoE (Zero-Sync, 128 bits) declarado 94,8x mas rapido por capa MoE que el bucle eager de Python de Hugging Face. La etapa 04 (LoopEdit) encontro 0 de 20 bucles de repeticion en prompts de calibracion, y la etapa 05 aplico 128 pasos de destilacion con cuantizacion (QAD) en INT4 de precision mixta sensible al router, conservando router, expertos compartidos y atencion.

## Capacidades
- Generacion de codigo en Python, C/C++23 y ensamblador x86-64 (GAS AT&T, ABI Linux System V AMD64).
- Razonamiento matematico (MATH-500 con hasta 4.096 tokens nuevos).
- Control de cierre de las etiquetas think: 6/6 sondas cerradas correctamente frente a 2/6 del base.
- Reduccion de sobrepensamiento: limite practico de 2.468 a 864 tokens medios por sonda (-65%).
- Ejecucion verificada de codigo: los checkpoints se validaron frente a compiladores y verificadores reales.
- Generacion repetible con penalizacion de repeticion recomendada de 1,05.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso
- Generacion de codigo Python dentro de un asistente de desarrollo local: el modelo cabe en INT4 en 6,5-6,8 GB de VRAM y obtiene 82,32% en HumanEval+ y 83,07% en MBPP+, por lo que puede ejecutarse en una portatil con GPU de 8 GB como asistente de completado o explicacion de funciones.
- Generacion de kernel o rutinas en ensamblador x86-64 para entornos Linux: esta entrenado en GAS AT&T con ABI System V AMD64, lo que lo hace adecuado para tareas de sustituicion de rutinas criticas o para analisis de desensamblado (50% en las 8 pruebas internas de SuperCoder/Decompile en INT4 frente al 0% del base).
- Pruebas de algoritmos en C++23 con bucle de reintento guiado por compilador: el autor recomienda usar `kaibutsu_sstar_solver.py` para tareas competitivas duras, dado que el modelo acierta alrededor del 31% en problemas de Elo 1200-1500 y baja en Elo 1800+.
- Resolucion de problemas matematicos de tipo competicion con hasta 4.096 tokens de salida: obtuvo 70,62% en una rebanada de 160 problemas de MATH-500, adecuado para pipelines de verificacion con sympy.
- Generacion de codigo sujeta a verificacion por ejecucion en CI: los ejemplos generados pueden compilarse con g++ UBSan/STL y ejecutarse con pytest, lo que permite automatizar la validacion en pipelines de integracion.
- Despliegue local en entornos aislados de investigacion o formacion: la combinacion de licencia Apache-2.0, MoE de 2,5B activos y cuantizacion INT4 de 6,5-6,8 GB permite experimentar con codigo y matematicas sin VPN ni API externa.

## Benchmarks y rendimiento
Resultados publicados por el autor (greedy pass@1, BF16 salvo indicacion):

| Benchmark | KaibutsuCoder-12B-A2.5B | Tokens de salida medios | Notas |
|---|---:|---:|---|
| HumanEval+ (164/164) | 82,32% (135/164) | 161,9 | EvalPlus oficial |
| MBPP+ (378/378) | 83,07% (314/378) | 67,1 | EvalPlus oficial |
| MATH-500 (rebanada de 160/500) | 70,62% (113/160) | 2.191,2 | max_new_tokens=4096 |

| Metrica interna | Base MiniCPM5-15B-A2.5B | BF16 final | INT4 consciente del router |
|---|---:|---:|---:|
| Cierre de etiquetas think (6 sondas) | 33,3% (2/6) | 100,0% (6/6) | 100,0% (6/6) |
| Tokens medios por sonda (etapa 00) | 2.468 | 864 (-65%) | 837 (-66%) |
| HumanEval+ retenido (8 tareas) | — | 8/8 correctas | 100,0% (8/8) |
| x86-64 Asm retenido (8 tareas) | 0% | 62,5% (5/8) | 50,0% (4/8) |
| Codeforces C++23 retenido (8 tareas) | 0% | 12,5% (1/8) | 25,0% (2/8) |
| Perplejidad de calibracion (codigo+matematicas) | — | 4,7879 | 4,5199 (vs 4,8304 PTQ ingenua) |

## Requisitos de hardware
- VRAM estimada: alrededor de 6,5-6,8 GB para la variante INT4 consciente del router; la variante BF16 de 12,28B requiere del orden de 25 GB (no confirmado explicitamente en la informacion).
- GPU recomendadas: RTX 5060 u otras GPU consumer de 8 GB para INT4; GPU de datacenter como A100/H100 para BF16.
- Cabe en GPU consumer: si, en el build INT4 descrito por el autor para tarjetas de 8 GB.
- Opciones de despliegue: transformers (el propio autor usa un kernel CUDA C++ fusionado para acelerar la decodificacion MoE); se menciona compatibilidad con endpoints; GGUF marcado como trabajo futuro, no confirmado su disponibilidad.
- Latencia y throughput: no disponible; el autor cita una aceleracion de 94,8x por capa MoE frente al bucle eager de Python de Hugging Face, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Activos / totales | HumanEval+ | MBPP+ | MATH / MATH-500 | Licencia |
|---|---:|---:|---:|---:|---|
| KaibutsuCoder-12B-A2.5B | 2,5B / 12,3B | 82,3% | 83,1% | 70,6% (MATH-500, 160) | Apache-2.0 |
| Qwen2.5-Coder-32B-Instruct | 32B / 32B | 87,2% | 77,0% | — | no disponible en esta ficha |
| DeepSeek-Coder-V2-Instruct | 21B / 236B | 82,3% | 75,1% | — | no disponible en esta ficha |
| Llama-3-70B-Instruct | 70B / 70B | 72,0% | 69,0% | — | no disponible en esta ficha |
| Llama-4-Scout (PT) | 17B / 109B | — | 67,8% (MBPP 3-shot) | 50,3% (MATH 4-shot) | no disponible en esta ficha |
| Llama-4-Maverick (PT) | 17B / 400B | — | 77,6% (MBPP 3-shot) | 61,2% (MATH 4-shot) | no disponible en esta ficha |
| DeepSeek-R1-Distill-Qwen-7B | 7B / 7B | — | — | 92,8% (MATH-500) | no disponible en esta ficha |

## Limitaciones y advertencias
- Especialista puro en codigo y matematicas: el chat general, la cultura general y los idiomas que no son ingles se eliminaron en la poda; no debe usarse como asistente general.
- En problemas de C++23 competitivo de dificultad alta (Elo 1800+) el rendimiento es limitado con 2,5B activos: el propio autor recomienda un bucle de reintento con compilador.
- El ensamblador se entrena solo para la ABI Linux x86-64 System V AMD64 y sintaxis GAS AT&T; no cubre la ABI de Windows x64.
- Riesgo de alucinacion en codigo no verificado: los benchmarks son de pass@1 y conviene ejecutar compilador y tests antes de aceptar generaciones, especialmente en C++23 y ensamblador.
- Es obligatorio mantener `repetition_penalty=1.05` en generaciones largas de ensamblador o matematicas, segun la model card, para evitar repeticiones.
- La ventana de contexto no esta publicada en la informacion disponible; no se debe asumir un valor concreto en produccion.
- El modelo tiene descargas = 0 y 1 like en el Hub a la fecha de la informacion, por lo que no hay evidencia de produccion a escala.
- El repo ocupa 54,5 GB, lo que puede afectar a la descarga y al despliegue en entornos con cuota.
- Los benchmarks de MATH-500 se evaluaron sobre una rebanada de 160 de 500 problemas, no sobre el conjunto completo, por lo que la comparabilidad con otras cifras de MATH-500 es parcial.
- El autor solicita apoyo economico en Ko-fi para futuras rondas de GPU (GGUF y segunda pasada de C++23/x86-64), lo que indica que el GGUF y la mejora del soporte de ensamblador no estan cerrados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pegasiukas/KaibutsuCoder-12B-A2.5B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Apoyo del autor (Ko-fi): https://ko-fi.com/o921898
- Leaderboard de EvalPlus (referencia citada por el autor): https://evalplus.github.io/leaderboard.html
- Datasets citados: nvidia/Nemotron-Competitive-Programming-v1, aimar00/OpenFrontier-10K, rStar-Coder, KodCode, SuperCoder, Decompile-Bench, DeepMath-103K, HuggingFaceH4/MATH-500, evalplus/humanevalplus, evalplus/mbppplus (disponibles en el Hub de Hugging Face).
