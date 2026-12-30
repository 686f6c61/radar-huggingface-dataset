# psp-dada/Qwen3-VL-4B-Instruct-Code-RL-Teacher

## Resumen

`psp-dada/Qwen3-VL-4B-Instruct-Code-RL-Teacher` es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario `psp-dada`, como "teacher" especializado en generacion de codigo textual dentro del marco Uni-OPD (distilacion on-policy unificada) del articulo arXiv:2605.03677, aceptado en ICLR 2027. Se entrena mediante GRPO sobre el subconjunto de codigo de Eurus-2-RL-Data durante 260 pasos.

Su proposito no es el despliegue como asistente general, sino servir como emisor de senales de refuerzo (recompensa a nivel de token) en pipelines de distilacion on-policy cross-modal hacia modelos estudiantes, combinando capacidades de vision-lenguaje (Qwen3-VL) con respuestas de codigo reforzadas por RL. El modelo tiene 4B parametros segun la nomenclatura del modelo base, se distribuye en bf16 (tamano de repo 8.9 GB) y cuenta con licencia Apache 2.0.

Es relevante ahora por su vinculacion a Uni-OPD: un recetario que aborda dos problemas del OPD (poca exploracion de estados generados por el estudiante y supervision fiable del profesor) mediante balanceo de datos offline/online y calibracion de margenes guiada por resultado, validado en 5 dominios y 16 benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL); decodificador de texto con torre de vision |
| Parametros totales | 4B (heredados del modelo base Qwen3-VL-4B-Instruct; el recuento sin verificar según etiqueta de plataforma) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-4B-Instruct, no se indica) |
| Tipos de cuantizacion | Peso publicado en bf16; no se listan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, bf16) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Algoritmo de entrenamiento | GRPO |
| Dataset de entrenamiento | Eurus-2-RL-Data (subconjunto de codigo) / Keven16/G-OPD-Training-Data |
| Pasos de entrenamiento | 260 |
| Tamano del repositorio | 8.9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de 4B parametros capaz de procesar imagenes y texto (pipeline image-text-to-text). Sobre esta base se aplica un ajuste por refuerzo con GRPO durante 260 pasos sobre el subconjunto de codigo de Eurus-2-RL-Data, en el marco de distintos tipos de destilacion on-policy (single-teacher, multi-teacher, strong-to-weak y cross-modal).

El articulo Uni-OPD introduce innovaciones centradas en el proceso de distilacion: (1) balanceo de datos offline con conciencia de dificultad (upsampling de prompts de dificultad media), (2) balanceo online con conciencia de correccion (filtrado dinamico de rollouts), y (3) calibracion de margenes guiada por recompensa de resultado para restaurar la coherencia de orden entre trayectorias correctas e incorrectas del profesor. No se especifica en la informacion disponible si hubo RLHF/DPO adicional mas alla de GRPO ni la composicion detallada del dataset.

## Capacidades

- Generacion de codigo textual en ingles, reforzada mediante GRPO.
- Razonamiento multimodal (imagen + texto) heredado de Qwen3-VL; el pipeline declarado es image-text-to-text.
- Servicio como profesor OPD: emite senales de recompensa a nivel de token para estudiantes.
- Distilacion cross-modal (texto + multimodal) segun el marco Uni-OPD.
- Conversacional (tag `conversational`).
- Soporte de endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes o thinking mode: no se mencionan explicitamente en la informacion disponible.

## Casos de uso

- Entrenamiento de modelos estudiantes de codigo: servir como profesor en pipelines Uni-OPD para transferir capacidades de resolucion de problemas de codigo a un estudiante de menor tamano mediante GRPO.
- Distilacion cross-modal: usar sus senales multimodales (imagen-texto) para mejorar el comportamiento de un estudiante en tareas que combinan diagramas, capturas o graficos con generacion de codigo.
- Evaluacion como generador de codigo de referencia: con scores HumanEval+ 82.2, MBPP+ 70.5 y LiveCodeBench v6 40.1, puede actuar como baseline en experimentos de generacion de codigo dentro de 4B parametros.
- Investigacion en metodos de refuerzo: al liberarse junto a codigo SGLang y scripts de entrenamiento, resulta util para reproducir experimentos de GRPO y OPD en entornos controlados.
- Servidores de recompensa en CI de investigacion: su despliegue via SGLang con `tp 1` lo hace ligero para integraciones como servidor de profesor en laboratorios.
- Benchmark de comparacion strong-to-weak: permite evaluar la transferencia de conocimiento de un profesor 4B a estudiantes de menor capacidad en dominios de codigo.

## Benchmarks y rendimiento

| Modelo | HumanEval+ | MBPP+ | LiveCodeBench v6 | Media |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct (estudiante base) | 76.8 | 70.0 | 37.0 | 61.3 |
| Este modelo (Code-RL-Teacher) | 82.2 | 70.5 | 40.1 | 64.3 |

Mejora media de +3.0 puntos respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, ~8-9 GB de memoria de GPU para pesos (tamano de repo 8.9 GB); en cuantizacion no se proporcionan datos, pero al ser un modelo 4B cabria en cuantizaciones de menor precision.
- GPU recomendadas: no disponibles explicitamente; el despliegue de referencia usa SGLang con `--tp 1`, lo que indica que cabe en una unica GPU.
- Cabe en GPU consumer: probable en RTX 4090 / RTX 3090 en bf16 por tamano de pesos; no verificado en la informacion.
- Opciones de despliegue: SGLang (referenciado con `python -m sglang.launch_server ... --tp 1`); soporta transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | LiveCodeBench v6 | Media | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible | 76.8 | 70.0 | 37.0 | 61.3 | Apache 2.0 |
| Este modelo (Code-RL-Teacher) | 4B | No disponible | 82.2 | 70.5 | 40.1 | 64.3 | Apache 2.0 |
| Otros modelos 4B de codigo | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa publicada en la info es con su modelo base; no se dispone de datos de alternativas 4B en codigo.

## Limitaciones y advertencias

- Entrenado solo en ingles; no hay soporte declarado para castellano u otros idiomas.
- Es un "teacher" de investigacion disenado para OPD, no para despliegue en produccion como asistente general; su uso previsto es emitir recompensas y senales de destilacion.
- No se especifica longitud de contexto ni datos de sesgos; al ser un finetune ligero sobre Qwen3-VL-4B, hereda las limitaciones del base (no documentadas en la informacion).
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del articulo y repositorio asociado.
- Descargas muy bajas (30) y 0 likes: modelo reciente, con poca validacion externa.
- Requiere versiones especificas de SGLang y de los scripts de Uni-OPD; no se detalla compatibilidad con cuantizaciones ni frameworks alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Code-RL-Teacher
- Articulo arXiv: https://arxiv.org/pdf/2605.03677
- Discusion del articulo en HF: https://huggingface.co/papers/2605.03677
- Repositorio GitHub: https://github.com/WenjinHou/Uni-OPD
- Licencia del repo: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Coleccion HF Uni-OPD: https://huggingface.co/collections/psp-dada/uni-opd
- Coleccion en ModelScope: https://www.modelscope.cn/collections/pspdada/Uni-OPD
- Dataset de entrenamiento: https://huggingface.co/datasets/Keven16/G-OPD-Training-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
