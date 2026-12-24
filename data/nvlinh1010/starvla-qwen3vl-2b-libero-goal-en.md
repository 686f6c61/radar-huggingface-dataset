# nvlinh1010/starvla-qwen3vl-2b-libero-goal-en

## Resumen

StarVLA Qwen3-VL-2B (OFT) fine-tuned on LIBERO-Goal es un modelo de vision-language-action (VLA) para robotica, publicado por el usuario nvlinh1010 en Hugging Face. Se trata de un fine-tune completo del modelo base Qwen/Qwen3-VL-2B-Instruct al que se anade una cabeza de accion OFT (cabeza de prediccion de acciones continuas), entrenado sobre el benchmark LIBERO-Goal con instrucciones exclusivamente en ingles y semilla 0.

El modelo resuelve el problema de mapear instrucciones en lenguaje natural e imagenes de camara a acciones de manipulacion robotica en los diez task de LIBERO-Goal. Su relevancia radica en que demuestra un pipeline de fine-tuning completo (full fine-tune, no LoRA) sobre un VLM de 2B parametros con una cabeza de accion, alcanzando un 97 % de exito en LIBERO-Goal con instrucciones en ingles.

El checkpoint ocupa aproximadamente 5 GB y requiere el codigo de StarVLA y la configuracion del modelo base Qwen/Qwen3-VL-2B-Instruct para cargarse. No esta pensado para uso general fuera de los diez task de LIBERO-Goal ni para otros idiomas distintos del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): Qwen3-VL-2B-Instruct + cabeza de accion OFT (StarVLA QwenOFT) |
| Parametros totales | ~2B (modelo base Qwen3-VL-2B) + cabeza OFT (no disponible el conteo exacto de la cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, sin versiones GGUF publicadas) |
| Idiomas soportados | en (solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`final_model/pytorch_model.pt`, ~5 GB, checkpoint StarVLA) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StarVLA QwenOFT: un backbone vision-language Qwen3-VL-2B-Instruct al que se anade una cabeza de accion OFT que produce acciones continuas para el robot. El entrenamiento consiste en un fine-tune completo (`full_2B_s0`) sobre el benchmark LIBERO-Goal, usando unicamente las instrucciones originales en ingles y con semilla 0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. El modelo solo conoce los diez task de LIBERO-Goal; no se indica ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en ingles.
- Razonamiento visio-espacial limitado a los diez task de LIBERO-Goal.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo VLA).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; con instrucciones en vietnamita (Google) la tasa de exito cae al 25 %, y con instruccion vacia al 11 %.
- Capacidad especial: cabeza de accion OFT para prediccion de acciones continuas de manipulacion.

## Casos de uso

- Manipulacion robotica en entornos simulados LIBERO-Goal: el modelo genera acciones a partir de la imagen de camara y la instruccion en ingles para los diez task del benchmark, con un 97 % de exito reportado.
- Evaluacion de pipelines VLA: sirve como referencia para comparar tecnicas de fine-tuning (full fine-tune frente a LoRA) sobre Qwen3-VL-2B con cabeza de accion.
- Investigacion en transferencia de idioma: el modelo permite medir la degradacion al usar instrucciones no inglesas (25 % en vietnamita, 11 % con instruccion vacia) como linea base.
- Prototipado de agentes roboticos en simulacion: al ser un checkpoint StarVLA, se integra en el codigo de StarVLA para experimentos de control de brazo en LIBERO.
- Reproduccion de resultados: el checkpoint con semilla 0 permite reproducir el resultado del 97 % en LIBERO-Goal en ingles.
- Base para fine-tuning adicional: al estar bajo licencia Apache 2.0 y basarse en Qwen3-VL-2B, puede servir como punto de partida para adaptar la cabeza OFT a otros datasets de manipulacion.

## Benchmarks y rendimiento

| LIBERO-Goal success %, n = 100 | Este modelo |
|---|---|
| Ingles | 97 |
| Vietnamita (Google) | 25 |
| Instruccion vacia | 11 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint PyTorch ocupa ~5 GB, por lo que se requiere al menos esa cantidad de memoria mas el overhead de carga del modelo base Qwen3-VL-2B.
- GPU recomendadas: no disponible; por el tamano del checkpoint (~5 GB) cabe previsiblemente en GPUs consumer con 8-12 GB de VRAM, aunque no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: no disponible (no confirmado).
- Opciones de despliegue: requiere el codigo de StarVLA y la configuracion de Qwen/Qwen3-VL-2B-Instruct; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarVLA Qwen3-VL-2B LIBERO-Goal (este) | ~2B + cabeza OFT | no disponible | 97 % LIBERO-Goal (en) | Apache 2.0 | Hugging Face |
| StarVLA Qwen3-VL-2B LIBERO-Goal (vi) | ~2B + cabeza OFT | no disponible | no disponible | Apache 2.0 | Hugging Face (nvlinh1010) |
| Qwen/Qwen3-VL-2B-Instruct | ~2B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo conoce los diez task de LIBERO-Goal; no esta pensado para otras tareas ni entornos.
- Solo soporta instrucciones en ingles; con vietnamita cae al 25 % y con instruccion vacia al 11 %.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Requiere el codigo de StarVLA y la configuracion del modelo base Qwen/Qwen3-VL-2B-Instruct para cargarse; no es un checkpoint autonomo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct tiene su propia licencia que debe verificarse.
- No se han publicado datos de cuantizacion ni de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nvlinh1010/starvla-qwen3vl-2b-libero-goal-en
- Version entrenada tambien en vietnamita: https://huggingface.co/nvlinh1010/starvla-qwen3vl-2b-libero-goal-vi
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
