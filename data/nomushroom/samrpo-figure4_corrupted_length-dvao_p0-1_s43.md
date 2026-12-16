# noMushroom/samrpo-figure4_corrupted_length-dvao_p0.1_s43

## Resumen

samrpo-figure4_corrupted_length-dvao_p0.1_s43 es un checkpoint de investigacion derivado de Qwen/Qwen2.5-3B-Instruct mediante aprendizaje por refuerzo con multiples recompensas (multi-reward RL). Lo publica el usuario noMushroom como parte de los experimentos SA-MRPO, y corresponde a la configuracion de la Figura 4 del estudio: recompensa de correccion combinada con una recompensa de longitud cuadratica entre 1.000 y 4.000 tokens, corrompida con probabilidad 0,1.

El modelo conserva la arquitectura Qwen2 (transformer denso de 3.397.103.616 parametros) y se entrenó un epoch (149 pasos) sobre DeepScaleR-Preview con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y limite de respuesta de 4.096 tokens. El metodo de entrenamiento indicado es DVAO, con semilla 43.

Su relevancia es exclusivamente metodologica: no es un modelo para produccion, sino un artefacto reproducible para estudiar como se comporta el RL con recompensas de longitud corruptas en tareas de matematicas. Los pesos se distribuyen en float32 y heredan la licencia Qwen Research del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only denso) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,4 mil millones de parametros con atencion causal estandar. No se introduce ninguna modificacion arquitectonica: el ajuste se realiza exclusivamente a nivel de pesos mediante RL.

El entrenamiento usa el metodo DVAO dentro del marco SA-MRPO, con dos senales de recompensa: correccion de la respuesta y una recompensa de longitud cuadratica definida en el intervalo (L_min, L_max) = (1000, 4000) tokens, corrompida con probabilidad 0,1. Se ejecuto un epoch (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y un limite de 4.096 tokens por respuesta. El checkpoint publicado es la politica final en float32, con semilla 43, y corresponde a la configuracion `samrpo/configs/figure4_corrupted_length.yaml` del codigo de los autores.

## Capacidades

- Generacion de texto en ingles y otros idiomas heredados del modelo base (no se detalla la lista exacta).
- Razonamiento matematico y resolucion de problemas de competicion, reforzado especificamente con DeepScaleR-Preview.
- Generacion de codigo y tareas de instruccion general, heredadas de Qwen2.5-3B-Instruct.
- Formato conversacional (chat template de Qwen2.5) y soporte de instrucciones multi-turno.
- Capacidad de tool calling y function calling heredada del modelo base, aunque no se valida en este checkpoint.
- Modo de razonamiento extendido no documentado en la model card; el limite de respuesta de 4.096 tokens sugiere cadenas de razonamiento largas.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite replicar la curva de la Figura 4 del estudio SA-MRPO y comparar el efecto de corromper la recompensa de longitud con probabilidad 0,1.
- Investigacion sobre recompensas de longitud: util para analizar si el modelo aprende a ajustar la longitud de sus respuestas a la ventana (1000, 4000) tokens o si desarrolla comportamientos degenerados cuando la senal se corrompe.
- Evaluacion de robustez de metodos multi-reward: sirve como punto de comparacion frente a otros checkpoints de la misma familia (distintas semillas o configuraciones) en `matheval.csv`.
- Estudio de sesgos de optimizacion: permite medir si el RL con recompensa de longitud empuja al modelo a respuestas mas largas o mas cortas sin mejorar la correccion.
- Generacion de datos sinteticos matematicos: con un limite de 4.096 tokens, puede producir soluciones paso a paso para destilar o filtrar datasets de entrenamiento.
- Prototipado de evaluacion con vLLM o TGI: al ser compatible con transformers y text-generation-inference, se puede desplegar en un endpoint para pruebas de inferencia a pequena escala.
- Analisis de alucinacion en cadenas de razonamiento: util para estudiar como el RL con recompensas imperfectas afecta a la fidelidad de los pasos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo se evalua con `scripts/eval_math.py` del codigo de los autores, cuyos resultados se anaden a `matheval.csv`, pero no se reportan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16 GB.
- VRAM estimada en bfloat16/float16: aproximadamente 6,8 GB de pesos, con overhead adicional; cabe en GPUs de 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,4 GB; en 4 bits: aproximadamente 1,7 GB.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para evaluacion a escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16, y en GPUs de 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference`), vLLM (compatible con Qwen2), llama.cpp/Ollama mediante conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles. El script de evaluacion usa `--tp` con 4 GPUs por defecto, lo que sugiere que la evaluacion completa se ejecuta en configuracion multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-dvao_p0.1_s43 | 3,4 B | no disponible | RL multi-reward (SA-MRPO/DVAO) sobre Qwen2.5-3B-Instruct | qwen-research | Hugging Face, 34 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (segun documentacion de Qwen2.5) | SFT + RLHF de Qwen | qwen-research | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 tokens | RL especializado en matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens | Destilacion de R1 sobre Qwen2.5 | MIT | Hugging Face |

La comparativa es orientativa: el checkpoint SA-MRPO no busca competir en rendimiento general, sino servir como artefacto experimental. Frente a Qwen2.5-3B-Instruct, anade un ajuste de RL especifico para matematicas con recompensa de longitud; frente a Qwen2.5-Math-7B-Instruct, es mas pequeno y no esta especializado unicamente en matematicas; frente a DeepSeek-R1-Distill-Qwen-1.5B, tiene el doble de parametros y una licencia mas restrictiva.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 34 descargas y 0 likes; no ha sido validado por la comunidad ni por evaluaciones independientes.
- La recompensa de longitud esta corrompida con probabilidad 0,1 por diseno experimental, lo que puede inducir comportamientos suboptimos en la longitud de las respuestas.
- No se reportan resultados de benchmarks, por lo que no hay evidencia publicada de su rendimiento en MMLU, GSM8K, HumanEval u otras tareas.
- La licencia qwen-research restringe el uso comercial; cualquier despliegue en produccion requiere revisar los terminos de la Qwen Research License.
- Los idiomas soportados no estan documentados; se heredan del modelo base, con sesgo hacia ingles.
- Riesgo de alucinacion en cadenas de razonamiento largas, especialmente con el limite de 4.096 tokens por respuesta.
- El repo ocupa 13,6 GB por almacenar los pesos en float32, lo que dificulta su descarga y despliegue en entornos con poco ancho de banda.
- No se proporcionan pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio; habria que generarlos.
- El modelo base Qwen2.5-3B-Instruct tiene sesgos conocidos de generacion de texto; el ajuste RL no los corrige y puede amplificarlos en dominios matematicos.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-dvao_p0.1_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de codigo SA-MRPO: no disponible en la informacion proporcionada (la model card menciona `samrpo/configs/figure4_corrupted_length.yaml` y `scripts/eval_math.py`, pero no enlaza el repositorio)
- Paper: no disponible en la informacion proporcionada
- Demo: no disponible
