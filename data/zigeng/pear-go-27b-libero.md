# Zigeng/PEAR-Go-27B-LIBERO

## Resumen

PEAR-Go-27B-LIBERO es un modelo de visión-lenguaje (VLM) de 27.356.728.560 parámetros desarrollado por Zigeng Chen, Zhenxiong Tan, Ruonan Yu y Xinchao Wang (National University of Singapore). Se trata de un fine-tuning de Qwen/Qwen3.8-27B orientado a robótica: el modelo recibe el estado del brazo robótico y dos fotogramas de cámara (agentview y wrist) en cada turno, razona y responde con la siguiente acción motora. Es el modelo acompañante del trabajo PEAR-Go: Learning to Use Robots Efficiently.

Su relevancia radica en que ha sido entrenado únicamente con aprendizaje por refuerzo sobre el dataset LIBERO-Atomic, sin usar pesos de PEAR. Frente a PEAR (73,4% de éxito en LIBERO), PEAR-Go alcanza un 76,5% generando un 78% menos de tokens por episodio (13,0k frente a 58,8k), lo que reduce de forma sustancial el coste de inferencia en bucles de control robótico. El entrenamiento consumió aproximadamente 3.000 horas de GPU B200.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors, y está pensado para servirse mediante vLLM y consumirse a través de una API compatible con OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.8-27B (transformer; arquitectura exacta no disponible) |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256k tokens por episodio en evaluación; el ejemplo de despliegue usa --max-model-len 65536 en GPUs pequeñas |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers; tamaño del repo 55,7 GB) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Dataset de entrenamiento | Zigeng/LIBERO-Atomic |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se ajusta mediante aprendizaje por refuerzo (reinforcement learning) sobre el dataset LIBERO-Atomic, sin emplear pesos de PEAR. La model card no detalla la composición del dataset ni el número de tokens de entrenamiento, pero sí indica que solo LIBERO se usó para entrenamiento, con las mismas tareas y estados iniciales que en su evaluación. El entrenamiento requirió aproximadamente 3.000 horas de GPU B200.

La innovación principal es la eficiencia en la generación: PEAR-Go produce 13,0k tokens generados por episodio en LIBERO frente a los 58,8k de PEAR, con un contexto por turno de 18,5k frente a 44,9k. Además, el modelo admite una opción de inferencia denominada ACD (explicada en la model card) que mantiene el contexto corto: con ACD, el contexto por turno baja a 10,8k en LIBERO, a costa de una variación mínima en la tasa de éxito (76,2% frente a 76,5%). El despliegue recomendado usa vLLM 0.28.0 con las opciones `--limit-mm-per-prompt '{"image": 512}'` y `--mamba-cache-mode align`, lo que sugiere el uso de capas de tipo Mamba en la arquitectura del modelo base, aunque la model card no lo detalla.

## Capacidades

- Control robótico directo: dado el estado del brazo (posición x, y, z, roll, pitch, yaw y anchura del gripper) y dos imágenes de cámara (agentview y wrist), el modelo genera la siguiente acción motora.
- Razonamiento multimodal por turnos: el modelo "piensa" antes de responder con el movimiento, con etiquetas think en la respuesta.
- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B (capacidades concretas del base no detalladas en la model card).
- Integración con API compatible con OpenAI mediante vLLM, con parámetros de muestreo configurables (temperature 1,0, top-p 0,95, top-k -1).
- Modo de contexto reducido (ACD) para inferencia con menor consumo de tokens.
- Capacidad de generalización a entornos no vistos: evaluado en LIBERO-PRO, LIBERO-Plus y RoboLab-120 sin entrenamiento previo en ellos.
- Soporte multilingüe: solo inglés declarado.

## Casos de uso

- Manipulación robótica en laboratorio: el modelo actúa como política de control en tareas LIBERO (pick-and-place, etc.), recibiendo estado y dos cámaras por turno y emitiendo la siguiente acción. Es adecuado porque fue entrenado específicamente para este bucle y reduce el coste de tokens por episodio a 13,0k.
- Evaluación de generalización en robótica: sirve para medir el rendimiento en benchmarks no vistos (LIBERO-PRO con cambios de objetivo, apariencia, intercambio de objetos e instrucciones parafraseadas; LIBERO-Plus; RoboLab-120), donde mantiene tasas de éxito de 63,3%, 64,8% y 26,8% respectivamente.
- Investigación en aprendizaje por refuerzo para agentes robóticos: el modelo y su código asociado permiten reproducir el pipeline de entrenamiento RL sobre LIBERO-Atomic y comparar contra PEAR.
- Despliegue de agentes robóticos con presupuesto de cómputo limitado: gracias a la opción ACD y a la reducción del 78% de tokens generados, es viable en entornos con restricciones de latencia o coste por episodio.
- Integración en pipelines de control vía API: al servirse con vLLM y exponer una API compatible con OpenAI, puede conectarse a un bucle de control en Python que envíe estado e imágenes y reciba acciones parseadas con `parse_action` del paquete LIBERO-Atomic.
- Prototipado de sistemas de manipulación con simulación: el ejemplo de la model card permite pedir una acción sin simulador, usando las imágenes de ejemplo incluidas en el repo, lo que facilita pruebas de integración rápidas.
- Investigación en eficiencia de VLM para robótica: comparar el impacto de ACD en contexto por turno y tasa de éxito en distintos benchmarks.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismos episodios y ajustes para todos los modelos: temperature 1, top-p 0,95, máximo 256k tokens por episodio):

| Benchmark | Modelo | Éxito (%) | Tokens generados por episodio | Tokens de contexto por turno |
|---|---|---:|---:|---:|
| LIBERO (2.000 episodios) | Qwen3.8-27B | 1,3 | 42,1k | 37,7k |
| | PEAR | 73,4 | 58,8k | 44,9k |
| | **PEAR-Go** | **76,5** | **13,0k** | 18,5k |
| | PEAR-Go + ACD | 76,2 | 13,1k | **10,8k** |
| LIBERO-PRO (8.000 episodios) | Qwen3.8-27B | 1,6 | 41,2k | 36,3k |
| | PEAR | 61,8 | 72,0k | 51,9k |
| | **PEAR-Go** | **63,3** | **14,4k** | 19,9k |
| | PEAR-Go + ACD | 60,9 | 15,0k | **11,3k** |
| LIBERO-Plus (10.030 episodios) | Qwen3.8-27B | 1,4 | 42,1k | 37,5k |
| | PEAR | 60,7 | 77,6k | 53,0k |
| | **PEAR-Go** | **64,8** | **14,2k** | 19,7k |
| | PEAR-Go + ACD | 64,1 | 14,6k | **11,2k** |
| RoboLab-120 (1.200 episodios) | Qwen3.8-27B | 4,8 | 81,7k | 99,7k |
| | PEAR | 20,4 | 195,8k | 106,0k |
| | **PEAR-Go** | **26,8** | **38,6k** | 72,1k |
| | PEAR-Go + ACD | 24,9 | 50,7k | **22,3k** |

Desglose por tarea en LIBERO (éxito en %):

| Modelo | Spatial | Object | Goal | Long |
|---|---:|---:|---:|---:|
| PEAR | 85,6 | 97,2 | 57,4 | 53,4 |
| PEAR-Go | 80,0 | 98,2 | 75,8 | 52,0 |

PEAR corresponde a Qwen3.8-27B-PEAR-LIBERO_only, el modelo PEAR entrenado solo en LIBERO. Solo LIBERO se usó para entrenamiento; los otros tres benchmarks son no vistos. LIBERO-PRO modifica las tareas LIBERO de cuatro formas (otro objetivo, otra apariencia de objeto, intercambio de posiciones de dos objetos e instrucción parafraseada), con 2.000 episodios cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos solos ocupan 56 GB (repo de 55,7 GB en safetensors). En la model card se probó con vLLM 0.28.0 en una única B200 (180 GB).
- GPU recomendadas: B200 (180 GB) es el entorno probado. En GPUs más pequeñas se sugiere añadir `--max-model-len 65536` y pasar `--max-tokens 60000` al script de ejemplo.
- ¿Cabe en consumer GPU? No disponible; con 56 GB de pesos en precisión completa no cabe en GPUs de consumo habituales, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: vLLM 0.28.0 con `vllm serve Zigeng/PEAR-Go-27B-LIBERO --limit-mm-per-prompt '{"image": 512}' --mamba-cache-mode align`. El cliente puede usar el SDK de OpenAI apuntando a `http://localhost:8000/v1`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles de forma directa. Como referencia de coste, PEAR-Go genera 13,0k tokens por episodio en LIBERO frente a 58,8k de PEAR, y con ACD el contexto por turno baja a 10,8k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO (éxito %) | Tokens/episodio (LIBERO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PEAR-Go-27B-LIBERO | 27,36B | Hasta 256k por episodio | 76,5 | 13,0k | Apache 2.0 | Hugging Face (Zigeng) |
| Qwen3.8-27B-PEAR-LIBERO_only | No disponible (base Qwen3.8-27B) | No disponible | 73,4 | 58,8k | No disponible en la información | Hugging Face (mit-han-lab) |
| Qwen3.8-27B (base) | No disponible | No disponible | 1,3 | 42,1k | No disponible en la información | Hugging Face (Qwen) |

El modelo base sin ajuste apenas resuelve tareas LIBERO (1,3%), lo que confirma que la capacidad de control robótico proviene del ajuste con RL. Frente a PEAR, PEAR-Go mejora el éxito en 3,1 puntos y reduce los tokens generados por episodio un 78%.

## Limitaciones y advertencias

- Entrenado solo en inglés; no se declaran capacidades multilingües.
- Entrenado exclusivamente en LIBERO; el rendimiento en RoboLab-120 (26,8%) y en tareas LIBERO-PRO con cambios de objetivo o instrucción parafraseada es notablemente inferior al de LIBERO (76,5%), lo que indica sensibilidad a variaciones de entorno y lenguaje.
- En LIBERO, PEAR-Go rinde peor que PEAR en las tareas Spatial (80,0% frente a 85,6%) y Long (52,0% frente a 53,4%), aunque mejora en Object y Goal.
- La opción ACD reduce el contexto por turno pero puede degradar ligeramente el éxito (por ejemplo, 60,9% frente a 63,3% en LIBERO-PRO).
- Riesgo de alucinación en la generación de acciones: no se documentan mecanismos de verificación de seguridad física; el uso en robots reales requiere salvaguardas externas.
- No es una versión oficial de PEAR; el código de entrenamiento y evaluación se basa en el de PEAR, pero el modelo lo publica el autor de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales específicas del modelo.
- El despliegue probado requiere una B200; en GPUs más pequeñas hay que limitar la longitud de contexto y el número de tokens, lo que puede afectar al rendimiento en episodios largos.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zigeng/PEAR-Go-27B-LIBERO
- Dataset LIBERO-Atomic: https://huggingface.co/datasets/Zigeng/LIBERO-Atomic
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo PEAR de referencia: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Código en GitHub: https://github.com/czg1225/PEAR-Go
- Página del proyecto: https://czg1225.github.io/PEAR-Go-Project-Page/
- Repositorio PEAR original: https://github.com/mit-han-lab/pear
- Perfil del autor: https://czg1225.github.io/chenzigeng99/
