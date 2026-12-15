# shiqianyan/WebNovel-JEV-35B-GGUF

## Resumen

WebNovel-JEV-35B-GGUF es la version cuantizada en formato GGUF Q4_K_M de WebNovel-JEV-35B, un modelo especializado en la evaluacion y el filtrado de continuaciones de novelas web en chino. Lo desarrolla el usuario shiqianyan y se construye sobre el modelo base Qwen3.5-35B-A3B (una arquitectura MoE de Qwen) y autotrust/JEV-35B, del que hereda la estructura de pesos.

El modelo no es un generador de texto conversacional al uso: esta disenado como un "juez" de System-1, es decir, realiza una unica pasada de inferencia para emitir una decision probabilistica sobre una continuacion de novela. Soporta tres tareas principales: una裁决 de tres niveles (pass/revise/reject), una puerta de seguridad binaria para detectar borradores degenerados (noul) y una puntuacion continua en 12 dimensiones literarias (score), ademas de ranking por pares entre candidatos.

Su relevancia practica radica en que permite automatizar el control de calidad en pipelines de generacion de novelas web en chino sin necesidad de un modelo de proposito general. La cuantizacion Q4_K_M reduce el peso a 20,78 GiB manteniendo el cabezal de decision (lm_head de 264 slots) en BF16 para no degradar la precision de las decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3.5-35B-A3B) con cabezal de decision System-1 de 264 slots |
| Parametros totales | 35.505.251.456 (~35,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor usado en la configuracion de llama-server recomendada) |
| Tipos de cuantizacion | Q4_K_M con imatrix de dominio; output.weight en BF16 |
| Idiomas soportados | Chino (principal) e ingles (instrucciones mixtas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer de mezcla de expertos (MoE), y se somete a un proceso de continuacion de entrenamiento en dos etapas (Stage 1 y Stage 2) especifico para el dominio de novelas web en chino. Sobre esa base se aplica una "cirugia espectral" de pesos, un entrenamiento con cuantizacion consciente (QAT) en doble precision y una recalibracion post-QAT del cabezal de decision con perdida L1. El resultado es un modelo que en lugar de generar texto libre produce una distribucion de probabilidad sobre 264 slots verbales que codifican las decisiones de evaluacion.

La version GGUF se obtiene convirtiendo el maestro BF16 fusionado a GGUF intermedio y aplicando una cuantizacion Q4_K_M guiada por una matriz de importancia (imatrix.dat) construida con 100 chunks del conjunto de calibracion de Stage 2 (510 estadisticas de tensores). Se usa `--output-tensor-type bf16` para preservar el cabezal de decision (output.weight, ~970 MiB) en precision completa. El peso final es de 20,78 GiB (5,03 BPW) y el repositorio completo ocupa 21,98 GiB, incluyendo mmproj-BF16.gguf (861 MiB) e imatrix.dat (366,54 MiB). El repositorio incluye scripts de despliegue: decide_gguf.py (puente HTTP /v1/decide compatible con vLLM) y serve_gguf.sh.

## Capacidades

- Decision de calidad en tres niveles (pass / revise / reject) sobre continuaciones de novela web en chino.
- Puerta de seguridad binaria (noul) para detectar borradores degenerados, repetitivos o de relleno.
- Puntuacion continua en 12 dimensiones literarias (0-5): consistencia de personajes, carisma, distinguibilidad de dialogos, coherencia argumental, consistencia de ambientacion, ritmo, gancho de suspense, recompensa emocional, densidad informativa, detalle visual, naturalidad linguistica y ajuste al genero.
- Ranking por pares (pairwise ranking) entre multiples continuaciones candidatas.
- Evaluacion en una sola pasada de inferencia (System-1), con doble pasada en orden inverso para promediar probabilidades en la裁决 de tres niveles.
- Soporte de vision a traves del archivo mmproj-BF16.gguf (aunque el uso principal es texto).
- Interfaz HTTP /v1/decide compatible con el esquema de vLLM, con tres tipos de peticion: choice (2-256 opciones), noul y score.
- No soporta generacion de texto libre, conversacion abierta ni tool calling.

## Casos de uso

- Control de calidad en pipelines de generacion de novelas web: integrar el modelo como filtro automatico que clasifica cada borrador generado por un LLM generativo en pass, revise o reject antes de publicarlo, reduciendo la revision humana.
- Deteccion de borradores degenerados: usar la tarea noul como puerta de seguridad que descarta continuaciones con repeticion, relleno o incoherencias antes de que lleguen al lector o al siguiente paso del pipeline.
- Ranking de candidatos en generacion multi-muestra: cuando un generador produce varias continuaciones para un mismo capitulo, el modelo las ordena por pares (pairwise ranking) para seleccionar la mejor.
- Evaluacion literaria automatizada: obtener puntuaciones en 12 dimensiones para monitorizar la calidad de un corpus o comparar versiones de un modelo generativo en terminos de coherencia, ritmo y gancho narrativo.
- Ajuste fino de modelos generativos mediante senal de recompensa: usar las puntuaciones continuas del modelo como reward signal en RLHF o DPO para alinear generadores de novelas web con criterios literarios.
- Moderacion editorial a escala: procesar lotes de capitulos en un servidor local con llama-server y el puente /v1/decide, aplicando la裁决 de tres niveles a cientos de borradores por hora sin depender de APIs externas.
- Investigacion en evaluacion de texto creativo: emplear el modelo como baseline reproducible en estudios sobre calidad literaria en chino, gracias a su protocolo de evaluacion documentado y a la disponibilidad de calibracion por tarea.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion sobre un conjunto ciego de 22 libros no vistos en entrenamiento: 116 muestras individuales (100 continuaciones humanas normales y 16 borradores degenerados) y 21 pares de comparacion. Las metricas del modelo BF16 fusionado (referencia) y de las etapas previas son:

| Version | Macro-F1裁决 | ECE裁决 | Consistencia de orden | Recall degenerados | Falsos positivos | MAE 12 dim. | Pearson r 12 dim. | Precision ranking pares |
|---|---|---|---|---|---|---|---|---|
| Stage 1 baseline | 0,6838 | 0,0871 | 0,9310 | 16/16 | 0/100 | 0,5192 | 0,6132 | 12/21 (57,1%) |
| Stage 2 Pre-QAT | 0,6860 | 0,0441 | 0,9224 | 16/16 | 0/100 | 0,4334 | 0,7033 | 15/21 (71,4%) |
| BF16 fusionado | 0,7463 | 0,1519 | 0,8966 | 16/16 | 0/100 | 0,4062 | 0,7129 | 18/21 (85,7%) |

No se han publicado en la informacion disponible resultados de benchmarks especificos para la version GGUF Q4_K_M; la model card indica que las metricas de todos los lanzamientos se midieron sobre los archivos finales, pero la tabla mostrada en el extracto solo incluye hasta el BF16 fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos Q4_K_M ocupa 20,78 GiB; con overhead de llama-server y contexto de 16.384 tokens se recomienda al menos 24 GB de VRAM para una ejecucion comoda.
- GPU recomendadas: el entorno de validacion documentado es una RTX PRO 6000 Blackwell de 96 GB (Google Colab G4). Para produccion local son adecuadas GPUs con 24 GB o mas (RTX 4090, RTX 3090, A6000). El modelo tambien puede ejecutarse parcialmente en CPU con llama.cpp, aunque con latencia mayor.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion Q4_K_M y contexto moderado; en GPUs de 16 GB no cabe completo en VRAM.
- Opciones de despliegue: llama-server (llama.cpp) con el puente decide_gguf.py para exponer /v1/decide; tambien es posible usar llama.cpp directamente para inferencia. La model card recomienda la version NVFP4 con vLLM para servidores Linux con GPU.
- Latencia y throughput estimados: no disponible. El modelo es de una sola pasada (System-1) y el script recomienda --parallel 4, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WebNovel-JEV-35B-GGUF (este) | ~35,5B (MoE) | 16.384 tokens | Apache-2.0 | GGUF Q4_K_M | Hugging Face |
| WebNovel-JEV-35B (BF16) | ~35,5B (MoE) | no disponible | Apache-2.0 | BF16 safetensors | Hugging Face |
| WebNovel-JEV-35B-NVFP4 | ~35,5B (MoE) | no disponible | Apache-2.0 | NVFP4 | Hugging Face |
| Qwen3.5-35B-A3B (base) | ~35B (MoE) | no disponible | no disponible | safetensors | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y su base, ya que no se dispone de informacion sobre modelos comparables de otros autores especializados en evaluacion de novelas web en chino. El modelo base Qwen3.5-35B-A3B es un generador de proposito general, no un juez especializado, por lo que la comparacion directa no es equivalente en tarea.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente para novelas web en chino; su comportamiento en otros generos literarios o idiomas no esta validado.
- Riesgo de alucinacion: al ser un modelo de decision System-1, no genera texto libre, pero sus decisiones probabilisticas pueden ser erroneas en casos limite; la calibracion por tarea (calibration.json) es necesaria para interpretar correctamente las probabilidades.
- Limitaciones de contexto o idioma: el contexto recomendado es de 16.384 tokens; no se ha validado para textos mas largos. El soporte de ingles es solo para instrucciones mixtas, no para evaluacion literaria en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-35B-A3B y de autotrust/JEV-35B, cuyas licencias no se detallan en la informacion disponible.
- Caveats para produccion: el modelo no es un generador conversacional ni soporta tool calling; usarlo fuera de su tarea prevista (evaluacion de continuaciones de novelas web) producira resultados no fiables. La version GGUF requiere el puente decide_gguf.py para exponer el protocolo /v1/decide, y el archivo mmproj-BF16.gguf solo es necesario si se usa la capacidad de vision. El cabezal de decision debe mantenerse en BF16; cuantizarlo degradaria la precision de las decisiones.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/shiqianyan/WebNovel-JEV-35B-GGUF
- Modelo BF16 fusionado: https://huggingface.co/shiqianyan/WebNovel-JEV-35B
- Version NVFP4 para vLLM: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-NVFP4
- Modelo base Qwen3.5-35B-A3B: no disponible en la informacion proporcionada
- Modelo autotrust/JEV-35B: no disponible en la informacion proporcionada
