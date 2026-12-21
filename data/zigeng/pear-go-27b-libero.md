# Zigeng/PEAR-Go-27B-LIBERO

## Resumen

PEAR-Go-27B-LIBERO es un modelo de vision-lenguaje de 27.356.728.560 parámetros (27B) desarrollado por Zigeng Chen, Zhenxiong Tan, Ruonan Yu y Xinchao Wang (National University of Singapore) que actúa como agente robótico de manipulación: controla directamente un brazo robótico respondiendo con la siguiente acción motora a partir del estado del brazo y dos fotogramas de cámara (vistas `agentview` y `wrist`). Se obtiene mediante ajuste fino del modelo base Qwen/Qwen3.8-27B utilizando únicamente aprendizaje por refuerzo (RL), sin pesos heredados de PEAR.

El modelo resuelve el problema de la eficiencia en agentes robóticos basados en VLM: frente a PEAR, logra una tasa de éxito mayor en LIBERO (76,5% frente a 73,4%) generando un 78% menos de tokens por episodio (13,0k frente a 58,8k) y reduciendo el contexto por turno de 44,9k a 18,5k tokens. El entrenamiento requirió aproximadamente 3.000 horas de GPU B200. Su relevancia radica en demostrar que un VLM grande puede aprender control robótico de forma económica y desplegarse con vLLM en una sola GPU B200 (180 GB), con los pesos ocupando 56 GB.

La ficha se basa en la información pública de la model card y los metadatos del Hub; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (modelo base Qwen/Qwen3.8-27B; la configuración de servicio de vLLM emplea `--mamba-cache-mode align`, lo que sugiere componentes híbridos, dato no confirmado en la información) |
| Parámetros totales | 27.356.728.560 (27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como valor nominal; los experimentos usan hasta 256k tokens por episodio y el ejemplo de despliegue en GPU pequeña sugiere `--max-model-len 65536` |
| Tipos de cuantización | no disponible (pesos publicados sin cuantizar; el repo ocupa 55,7 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se ajusta mediante aprendizaje por refuerzo exclusivamente, sin utilizar pesos de PEAR. La entrada por turno combina el estado cinemático del brazo (posición x, y, z y orientación roll, pitch, yaw) y la apertura del gripper con dos imágenes de cámara; la salida es la siguiente acción de movimiento. El pipeline declarado es `image-text-to-text`, con etiquetas de robótica, agente de uso robótico, VLM, RL y manipulación.

El entrenamiento se realizó únicamente sobre LIBERO, con las mismas tareas y estados iniciales que en su evaluación, y consumió aproximadamente 3.000 horas de GPU B200. El conjunto de datos asociado es Zigeng/LIBERO-Atomic. Los demás benchmarks evaluados (LIBERO-PRO, LIBERO-Plus y RoboLab-120) son no vistos; RoboLab incluye además objetos nuevos y otro simulador. La model card menciona una opción de inferencia llamada ACD que mantiene el contexto corto (reduce el contexto por turno a 10,8k–22,3k tokens según el benchmark). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo DPO u otras etapas.

## Capacidades

- Control robótico de manipulación: genera la siguiente acción motora del brazo a partir del estado articular y dos vistas de cámara.
- Razonamiento multimodal con modo de pensamiento: el modelo "piensa" antes de responder la acción; la model card menciona etiquetas think en la respuesta.
- Comprensión de instrucciones en lenguaje natural en inglés para tareas de manipulación (por ejemplo, "pick up the black bowl between the plate and the ramekin").
- Integración con tool calling / function calling: no disponible explícitamente; el acceso se realiza mediante API compatible con OpenAI (vLLM).
- Soporte de agentes y razonamiento multi-paso: sí, en el sentido de bucle cerrado por episodio (hasta 256k tokens por episodio).
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión: entrada de imágenes (dos cámaras por turno); el despliegue de ejemplo limita a 512 imágenes por prompt.
- Opción de inferencia ACD para reducir el contexto por turno.

## Casos de uso

- Manipulación robótica en simulación LIBERO: el modelo actúa como política de control en bucle cerrado recibiendo estado del brazo y dos cámaras por turno, con una tasa de éxito del 76,5% en LIBERO y 13,0k tokens generados por episodio, lo que lo hace adecuado para evaluación y comparación de políticas VLM.
- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible de ajuste fino con RL sobre un VLM de 27B, con código de entrenamiento y evaluación en GitHub y un coste declarado de unas 3.000 horas de GPU B200.
- Generalización a entornos no vistos: su rendimiento en LIBERO-PRO (63,3%), LIBERO-Plus (64,8%) y RoboLab-120 (26,8%) lo hace útil para estudiar robustez ante cambios de objetivo, apariencia de objetos, intercambio de posiciones e instrucciones parafraseadas.
- Despliegue de agentes robóticos con API compatible con OpenAI: mediante `vllm serve` y el cliente OpenAI, se integra en pipelines existentes sin adaptadores propios, con control de temperatura (1,0), top-p (0,95) y top-k.
- Evaluación de eficiencia de contexto en agentes: la opción ACD permite reducir el contexto por turno a 10,8k–22,3k tokens, útil en escenarios con presupuesto de contexto ajustado o GPUs de menor memoria.
- Prototipado de control de brazo sin simulador: el ejemplo de la model card permite solicitar una acción a partir de un estado y dos imágenes estáticas, útil para pruebas unitarias de integración.
- Formación y benchmarking de políticas robóticas: los resultados por subtarea de LIBERO (Spatial 80,0%, Object 98,2%, Goal 75,8%, Long 52,0%) permiten identificar puntos débiles (tareas Long y Goal) para dirigir mejoras.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación propia del autor, temperatura 1, top-p 0,95, máximo 256k tokens por episodio):

| Benchmark | Modelo | Éxito (%) | Tokens generados/episodio | Contexto/turno |
|---|---|---:|---:|---:|
| LIBERO (2.000 episodios) | Qwen3.8-27B | 1,3 | 42,1k | 37,7k |
| | PEAR | 73,4 | 58,8k | 44,9k |
| | PEAR-Go | 76,5 | 13,0k | 18,5k |
| | PEAR-Go + ACD | 76,2 | 13,1k | 10,8k |
| LIBERO-PRO (8.000 episodios) | Qwen3.8-27B | 1,6 | 41,2k | 36,3k |
| | PEAR | 61,8 | 72,0k | 51,9k |
| | PEAR-Go | 63,3 | 14,4k | 19,9k |
| | PEAR-Go + ACD | 60,9 | 15,0k | 11,3k |
| LIBERO-Plus (10.030 episodios) | Qwen3.8-27B | 1,4 | 42,1k | 37,5k |
| | PEAR | 60,7 | 77,6k | 53,0k |
| | PEAR-Go | 64,8 | 14,2k | 19,7k |
| | PEAR-Go + ACD | 64,1 | 14,6k | 11,2k |
| RoboLab-120 (1.200 episodios) | Qwen3.8-27B | 4,8 | 81,7k | 99,7k |
| | PEAR | 20,4 | 195,8k | 106,0k |
| | PEAR-Go | 26,8 | 38,6k | 72,1k |
| | PEAR-Go + ACD | 24,9 | 50,7k | 22,3k |

Desglose por subtarea en LIBERO (éxito %):

| LIBERO | Spatial | Object | Goal | Long |
|---|---:|---:|---:|---:|
| PEAR | 85,6 | 97,2 | 57,4 | 53,4 |
| PEAR-Go | 80,0 | 98,2 | 75,8 | 52,0 |

No se han publicado resultados de benchmarks generales de texto (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 56 GB; el despliegue de referencia se probó en una GPU B200 de 180 GB con vLLM 0.28.0.
- GPU recomendadas: NVIDIA B200 (180 GB) para la configuración de referencia. En GPUs más pequeñas la model card sugiere reducir la ventana con `--max-model-len 65536` y limitar la generación con `--max-tokens 60000`.
- ¿Cabe en GPU de consumo? No disponible; con 56 GB de pesos en safetensors no cabe sin cuantizar en GPUs de consumo típicas (24 GB), y no se publican pesos cuantizados.
- Opciones de despliegue: vLLM 0.28.0 (probado), con API compatible con OpenAI; `--limit-mm-per-prompt '{"image": 512}'` y `--mamba-cache-mode align`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; sí se conoce el coste de entrenamiento (unas 3.000 horas de GPU B200) y el consumo de tokens por episodio (13,0k en LIBERO).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO (éxito %) | Tokens/episodio | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| PEAR-Go-27B-LIBERO | 27B | no disponible (hasta 256k por episodio) | 76,5 | 13,0k | Apache 2.0 | Hugging Face (Zigeng) |
| Qwen3.8-27B-PEAR-LIBERO_only | 27B (base Qwen3.8-27B) | no disponible | 73,4 | 58,8k | no disponible | Hugging Face (mit-han-lab) |
| Qwen3.8-27B (base) | 27B | no disponible | 1,3 | 42,1k | no disponible | Hugging Face (Qwen) |

PEAR-Go supera a PEAR en éxito en los cuatro benchmarks evaluados y reduce drásticamente la generación de tokens; el modelo base sin ajuste apenas alcanza el 1,3% en LIBERO. No se dispone de comparación con otros VLM robóticos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con tareas y estados iniciales de LIBERO; el rendimiento cae en entornos con objetos nuevos y otro simulador (RoboLab-120: 26,8%).
- Debilidad en tareas Long (52,0%) y Goal (75,8%) dentro de LIBERO, y en Spatial (80,0%) frente a PEAR (85,6%).
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Riesgo de alucinación y de acciones incorrectas en bucle cerrado: no se documentan mecanismos de seguridad ni límites de movimiento.
- Licencia Apache 2.0, permisiva para uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B (no detalladas aquí).
- No es una versión oficial de PEAR; el código se basa en el de PEAR.
- El despliegue de referencia requiere una GPU B200 (180 GB); en GPUs menores hay que recortar contexto y tokens de generación, lo que puede afectar al rendimiento.
- La opción ACD reduce el contexto pero ligeramente el éxito (76,2% frente a 76,5% en LIBERO; 60,9% frente a 63,3% en LIBERO-PRO).
- No se publican pesos cuantizados ni datos de latencia/throughput.
- La información sobre arquitectura interna y datos de entrenamiento es escasa; no se detalla composición del dataset ni etapas de alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zigeng/PEAR-Go-27B-LIBERO
- Dataset LIBERO-Atomic: https://huggingface.co/datasets/Zigeng/LIBERO-Atomic
- Paper (arXiv:2612.29072): https://arxiv.org/abs/2612.29072
- Página del proyecto: https://czg1225.github.io/PEAR-Go-Project-Page/
- Código en GitHub: https://github.com/czg1225/PEAR-Go
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo PEAR de referencia: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Repositorio PEAR: https://github.com/mit-han-lab/pear
