# riccardoroselli/qwen3.5-2b-gym-grpo

## Resumen

riccardoroselli/qwen3.5-2b-gym-grpo es un ajuste fino del modelo Qwen3.5-2B de Alibaba, especializado en la conversion de peticiones de entrenamiento de gimnasio en JSON estructurado. El autor, riccardoroselli, lo entrena en dos fases: primero un ajuste supervisado (SFT) y despues un refinamiento con GRPO (Group Relative Policy Optimization) usando como recompensa el verificador del propio proyecto. El resultado es un modelo de 2.274 millones de parametros que genera rutinas de ejercicio con nombres validos de un catalogo, series y repeticiones, o devuelve un error cuando la peticion es imposible.

La relevancia de este modelo no esta en su tamano ni en sus capacidades generales, sino en demostrar como el RL con verificador puede transformar un modelo pequeno en un generador de JSON fiable para un dominio cerrado. El GRPO mas que duplico la tasa de respuestas completamente correctas respecto al SFT (de 0,24 a 0,55 en el conjunto de test), lo que convierte a este modelo en un caso de estudio practico de alineamiento por recompensa verificable en un dominio de nicho.

El modelo conserva la arquitectura multimodal de Qwen3.5 (image-text-to-text), aunque solo se entreno y evaluo con texto. Se distribuye en formato safetensors bf16 fusionado, con variantes GGUF y LoRA disponibles, bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), multimodal image-text-to-text en pesos, entrenado solo con texto |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (modelo fusionado); GGUF Q8_0 disponible en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado); GGUF en repo aparte; LoRA adapter en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de 2.274 millones de parametros con capacidad multimodal (vision) presente en los pesos pero no entrenada ni evaluada en este ajuste. El entrenamiento se realizo en dos etapas. La primera fue un SFT sobre el modelo base, cuyo resultado es riccardoroselli/qwen3.5-2b-gym-sft. La segunda, que produce este modelo, continuo el adaptador LoRA del SFT (r=16, alpha=16) con GRPO usando TRL `GRPOTrainer` y Unsloth.

Los detalles del GRPO son: 8 respuestas por prompt, 2 prompts por paso, temperatura de muestreo 0,7, maximo 200 tokens nuevos, penalizacion KL beta=0,0, learning rate 5e-06 constante tras 10 pasos de calentamiento, AdamW de 8 bits (0,9, 0,99), weight decay 0,1, max grad norm 0,1 y 300 pasos. Se usaron 600 prompts de entrenamiento, el 20% de ellos peticiones imposibles. La recompensa es el verificador del proyecto (`src/verifier.py`), en rango [0,1]: 10% por formato JSON exacto y 90% por contenido (nombres en catalogo 0,30, parte del cuerpo 0,15, equipamiento 0,15, y 0,10 cada uno para recuento, ausencia de duplicados, series/repeticiones y ausencia de ejercicios avanzados en rutinas faciles o medias). Una peticion imposible solo puntua 1 si la respuesta es un error.

## Capacidades

- Generacion de JSON estructurado con el esquema `{"workout": [{"name", "sets", "reps"}, ...]}` o `{"error": "..."}`.
- Seleccion de nombres de ejercicio validos contra un catalogo externo (exercises-dataset de hasaneyldrm).
- Filtrado por parte del cuerpo, dificultad y equipamiento a partir del lenguaje natural de la peticion.
- Deteccion de peticiones imposibles y devolucion de error controlado.
- Generacion de rutinas con series y repeticiones coherentes.
- Capacidad multimodal (vision) presente en los pesos pero no entrenada ni evaluada; no debe usarse para imagen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking: no; se entreno y evaluo con `enable_thinking=False`.

## Casos de uso

- Generacion de rutinas de gimnasio en aplicaciones de fitness: el modelo convierte una peticion en lenguaje natural ("chest workout, medium difficulty, free weights, 4 exercises") en JSON listo para renderizar en la app, con nombres validados contra catalogo.
- Backend de un chatbot de entrenamiento: integrado tras un parser de peticiones, responde con JSON estructurado que el frontend consume directamente sin post-procesado.
- Filtro de peticiones invalidas: el modelo devuelve `{"error": "..."}` cuando no hay suficientes ejercicios que cumplan los criterios, lo que permite gestionar casos limite sin logica adicional en el servidor.
- Generacion de contenido para planes de entrenamiento: produce combinaciones de ejercicios por grupo muscular y equipamiento que pueden alimentar un generador de planes semanales.
- Evaluacion de sistemas de RL verificable: sirve como referencia practica para quien quiera reproducir un pipeline SFT + GRPO con recompensa basada en verificador en un dominio cerrado.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 2.274 millones de parametros en bf16 (4,6 GB de repo), puede ejecutarse en portatiles con Apple silicon via MLX o en CPU/GPU modesta via llama.cpp con el GGUF Q8_0.
- Prototipado rapido de APIs de fitness: el modelo fusionado bf16 o el GGUF permiten levantar un endpoint de generacion de rutinas sin infraestructura de GPU grande.

## Benchmarks y rendimiento

Resultados sobre 300 peticiones de test (combinaciones y formulaciones no vistas en entrenamiento, 16 imposibles), decodificacion greedy, thinking off, evaluadas con el verificador del proyecto. `all_correct` = todas las comprobaciones superadas; `reward` en [0,1].

| Modelo | Nombres en catalogo | Sin duplicados | Imposibles rechazadas | all_correct | reward |
|---|---|---|---|---|---|
| Qwen3.5-2B, zero-shot | – | – | 0/16 | 0,00 | 0,000 |
| Qwen3.5-2B, 3 ejemplos en prompt | 0,161 | 0,943 | 0/16 | 0,00 | 0,415 |
| SFT (gym-sft) | 0,750 | 0,405 | 4/16 | 0,24 | 0,785 |
| SFT + GRPO (este modelo, MLX bf16) | 0,948 | 0,663 | 6/16 | 0,55 | 0,915 |
| GGUF Q8_0 (llama.cpp) | 0,955 | 0,660 | 6/16 | 0,55 | 0,918 |

El sistema completo GymLeader (parser + guard + verificador con hasta 3 reintentos a temperatura 0,7) alcanza 0,82 all_correct y 0,985 reward, con 16/16 peticiones imposibles respondidas con error, medido con llama.cpp b12360 en Metal (Apple M4). El modelo por si solo es el 0,55.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB en bf16 para el modelo fusionado; el GGUF Q8_0 ocupa menos y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas. En Apple silicon funciona via MLX (probado con mlx-lm 0.32.2).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien en CPU via llama.cpp con el GGUF.
- Opciones de despliegue: MLX (probado), llama.cpp / LM Studio con GGUF (probado), transformers (no probado por el autor), vLLM (no probado por el autor), TGI (no probado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riccardoroselli/qwen3.5-2b-gym-grpo | 2.274 M | no disponible | JSON de rutinas de gimnasio | apache-2.0 | HF (safetensors, GGUF, LoRA) |
| riccardoroselli/qwen3.5-2b-gym-sft | 2.274 M | no disponible | JSON de rutinas (solo SFT) | apache-2.0 | HF |
| Qwen/Qwen3.5-2B (base) | 2.274 M | no disponible | Generacion general multimodal | no disponible | HF |
| Modelos generalistas de 2-3B (p. ej. Qwen2.5-1.5B/3B) | 1.500-3.000 M | variable | Generacion general | variable | HF |

La comparativa directa con alternativas de la misma categoria (generadores de JSON de fitness) no esta disponible, ya que se trata de un ajuste de nicho sin equivalentes publicos conocidos.

## Limitaciones y advertencias

- Solo ingles: el modelo se entreno y evaluo exclusivamente con peticiones en ingles; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Dominio cerrado: solo genera JSON de rutinas de gimnasio con el esquema y catalogo especificos; fuera de ese dominio su comportamiento no esta evaluado.
- Tasa de acierto limitada: solo el 55% de las respuestas son completamente correctas sin el sistema de reintentos; en produccion se recomienda envolverlo con el verificador y reintentos (GymLeader alcanza 0,82).
- Deteccion de peticiones imposibles debil: solo 6 de 16 peticiones imposibles se rechazan correctamente sin el guard externo.
- Riesgo de alucinacion de nombres de ejercicio: aunque el 94,8% de los nombres estan en catalogo, un 5,2% no lo estan; el verificador externo es necesario para filtrarlos.
- Vision no entrenada: los pesos conservan la parte multimodal de Qwen3.5, pero no se entreno ni evaluo con imagen; no debe usarse para entrada visual.
- Requiere mantener el system message y `enable_thinking=False`: el chat template del repo no los anade automaticamente (a diferencia del GGUF), y omitirlos degrada la salida.
- Decodificacion greedy recomendada: las evaluaciones se hicieron a temperatura 0; otros ajustes de muestreo no estan evaluados.
- No probado en transformers, vLLM ni TGI por el autor: solo MLX y llama.cpp estan validados.
- Licencia Apache 2.0: permite uso comercial, pero el catalogo de ejercicios externo (exercises-dataset) puede tener su propia licencia que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-grpo
- Modelo SFT base: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-sft
- Version GGUF: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-grpo-GGUF
- Adaptador LoRA: https://huggingface.co/riccardoroselli/qwen3.5-2b-gym-grpo-lora
- Repositorio de codigo: https://github.com/riccardoroselli/SFT-Gym-Workout-Program
- Notebook de GRPO: https://github.com/riccardoroselli/SFT-Gym-Workout-Program/blob/main/notebooks/03_grpo_colab.ipynb
- Dataset (tag data-v1): https://github.com/riccardoroselli/SFT-Gym-Workout-Program/tree/data-v1/data/processed
- Verificador: https://github.com/riccardoroselli/SFT-Gym-Workout-Program/blob/main/src/verifier.py
- Notas de evaluacion GRPO: https://github.com/riccardoroselli/SFT-Gym-Workout-Program/blob/main/eval/grpo_notes.md
- Catalogo de ejercicios: https://github.com/hasaneyldrm/exercises-dataset
