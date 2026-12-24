# Renesas/RoboBrain2.5-4B

## Resumen

Renesas/RoboBrain2.5-4B es un paquete de despliegue de RoboBrain2.5-4B preparado por Renesas Electronics para ejecutarse íntegramente en la NPU NPX6 del SoC R-Car X5H. No se trata de una versión entrenada desde cero por Renesas, sino de una exportación de un modelo base de BAAI construido sobre Qwen3-VL-4B-Instruct: un modelo de visión y lenguaje (VLM) de aproximadamente 4 000 millones de parámetros, orientado a tareas de IA embodied, como la localización visual por *pointing* en imágenes. En esta distribución, el codificador visual y el modelo de lenguaje corren sobre un único clúster NPX6, con el objetivo de demostrar inferencia *on-device* en un chip de automoción.

Su relevancia inmediata es de ingeniería: es un ejemplo documentado de cuantización agresiva (W4A16 en prefill y decode, W8A16 en visión, caché K/V int8) combinada con un *runner* estático contra el que se reportan cifras de latencia reales medidas en placa con hardware en bucle (HIL): 419,4 ms de TTFT combinado de visión y prefill, y 26 tokens/s de decodificación a 850 MHz y batch 1. No incluye pesos en un formato estándar reutilizable por vLLM o llama.cpp, sino un archivo de ejecución Linux específico para la placa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de visión y lenguaje autoregresivo basado en transformer (derivado de Qwen3-VL-4B-Instruct) |
| Parámetros totales | Aproximadamente 4 000 millones (nombre "-4B"; cifra exacta no disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Visión: W8A16; prefill (36 capas): W4A16; decode: pesos W4 con caché K/V en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de ejecución propietario para NPU del R-Car X5H (*runner* Linux; tamaño del repositorio: 9,4 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un VLM de entrada imagen y texto con generación autoregresiva de lenguaje, derivado por *fine-tuning* de BAAI/RoboBrain2.5-4B, el cual a su vez parte de Qwen/Qwen3-VL-4B-Instruct. La ficha de Hugging Face declara el campo `base_model:finetune` sobre BAAI/RoboBrain2.5-4B, lo que indica que el paquete presentado es un *fine-tune* o adaptación de despliegue sobre ese modelo, no el modelo original. La arquitectura interna del transformer (número de capas del LM, dimensión oculta, número de cabezas de atención, mecanismo de atención o su variante lineal) no se detalla en la información disponible; el único dato estructural explícito es que el prefill consta de 36 capas cuantizadas a W4A16 y que el codificador visual se ejecuta a W8A16, ambos sobre el mismo clúster NPX6.

No se han publicado en esta documentación la composición del dataset de entrenamiento, el número de tokens vistos, ni si se emplearon etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica de entrenamiento. El aporte técnico del paquete es, por tanto, de inferencia: una configuración mixta de precisión diseñada para un chip de automoción con presupuesto de memoria reducido, con el codificador visual, el prefill y la decodificación ubicados en la NPU sin *offloading* a CPU.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Inferencia de *pointing* sobre imágenes: localización de elementos en la imagen mediante respuestas de texto, que es el flujo de trabajo validado y dominante en este paquete.
- Modelo base de BAAI orientado a IA embodied (robótica y agentes físicos), heredando las capacidades de Qwen3-VL-4B-Instruct.
- Generación autoregresiva de respuestas cortas: el caso de referencia emplea 640 × 480 de resolución de imagen y una respuesta de 11 tokens.
- Capacidades multilingües: no disponible (idiomas no declarados).
- *Tool calling*, modo razonamiento y agentes multiturno: no documentados en esta distribución; al estar construido sobre Qwen3-VL-4B-Instruct, es plausible que el modelo base los soporte, pero el *runner* está restringido a una carga de trabajo fija y no expone esas funciones.
- Resolución de entrada fija: el paquete impone un tamaño de entrada determinado y no acepta imágenes de resolución arbitraria.

## Casos de uso

- Validación de *pointing* en plataforma de automoción: usar `run_demo.sh --all` como prueba de regresión sobre la placa X5H para verificar que la cadena visión-prefill-decode produce la salida esperada frente a los *golden outputs* incluidos.
- Prototipado de percepción para robótica embodied: el modelo señala objetos o regiones de interés en la imagen, un paso previo habitual para seleccionar *grasps* o destinos de manipulación en robots.
- Selección de objetivos en interfaces de usuario en vehículo: identificar un icono, control o indicador en una captura de pantalla para verificar que un sistema de asistencia puede localizar el elemento correcto antes de actuar.
- Integración de modelos VLM en sistemas empotrados con NPU: el paquete sirve como referencia de cuantización (W4A16 + K/V int8) para equipos que necesiten llevar un VLM de 4B a un orquestador de hardware con memoria limitada.
- Generación de datos de ajuste grueso (*auto-labelling*) en local: ejecutar la inferencia en placa para etiquetar imágenes de sensores sin enviar capturas a la nube, útil por privacidad y por ancho de banda.
- Benchmarking de hardware tanto por parte de proveedor como por integrador: medir TTFT y tokens/s del clúster NPX6 frente a alternativas (GPU embebida o aceleradores dedicados) en la misma carga de trabajo y con la misma imagen 640 × 480.
- Pruebas de aceptación en la línea de producción del propio vehículo o ECU: dado que el paquete no requiere *build* en placa y el *setup* verifica sistema operativo, dispositivos y almacenamiento, encaja en una prueba de humo de integración.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de hardware en bucle (HIL), sin trazado, a 850 MHz, batch 1, con imagen de 640 × 480, tarea de *pointing* y respuesta de 11 tokens.

| Tipo | Modelo | Estrategia de cuantización | Dispositivo | Offloading | TTFT: visión + prefill (tiempo de NPU) | Tasa de decodificación |
|---|---|---|---|---|---|---|
| Solo NPU | RoboBrain2.5-4B | Visión W8A16; prefill de 36 capas W4A16; decode W4 con caché K/V int8 | X5H (1 clúster NPX6) | Codificador visual, prefill y decode en NPU | 419,4 ms | 26,0 tokens/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: placa Renesas R-Car X5H con xOS v4.38 y un clúster NPX6 libre; el paquete no está pensado para ejecutarse sobre GPU de consumo ni servidor.
- VRAM/VRAM equivalente: no disponible. El modelo ocupa aproximadamente 9,4 GB en el repositorio (archivo de *runner* más ficheros extraídos) y el procedimiento recomienda unos 11 GB de almacenamiento para la descarga y extracción, más hasta 3 GB temporales durante la ejecución por defecto.
- Acelerador: la inferencia se ejecuta íntegramente en NPU; no se documenta ninguna ruta de *offloading* a CPU ni a GPU alternativa.
- GPU recomendadas: no aplica en este paquete. Para el modelo base BAAI/RoboBrain2.5-4B en formato estándar haría falta consultar la ficha del modelo original; esa información no está en esta documentación.
- Opciones de despliegue: *runner* propietario suministrado en el repositorio (`robobrain2.5-4b-runner-0.1.0-Linux.sh`), instalado con `setup_npu.sh` y ejecutado con `run_demo.sh` / `run_demo.sh --all`. No se soportan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema adicionales: acceso root en la placa para instalar y ejecutar el *runner*.
- Latencia y *throughput*: TTFT combinado de 419,4 ms y 26,0 tokens/s de decodificación a 850 MHz con batch 1; para mayor número de batch o longitud de secuencia no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/RoboBrain2.5-4B | ~4B | No disponible | 419,4 ms TTFT; 26,0 tokens/s en R-Car X5H | Apache 2.0 | Repositorio HF con *runner* para X5H |
| BAAI/RoboBrain2.5-4B | ~4B | No disponible | No disponible | No disponible en esta documentación (el paquete derivado declara Apache 2.0) | Disponible en HF |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible | No disponible | No disponible en esta documentación | Disponible en HF |

Las tres variantes comparten la misma familia arquitectónica y un tamaño de aproximadamente 4 000 millones de parámetros. La diferencia de las dos variantes de RoboBrain2.5 es de objetivo: el original de BAAI es el modelo reusable, mientras que la publicación de Renesas está limitada a un chip concreto y a una carga de trabajo fija. No se dispone de datos comparativos de rendimiento académico para ninguna de las tres en la información proporcionada.

## Limitaciones y advertencias

- Es un despliegue de carga de trabajo fija, no un modelo de propósito general: la resolución de entrada es fija y las tareas están validadas solo para *pointing* sobre imágenes de 640 × 480, por lo que el uso creativo fuera de ese esquema no está respaldado por pruebas.
- No es portable: el *runner* depende de un R-Car X5H con xOS v4.38 y un clúster NPX6 libre, y no hay pesos en safetensors ni GGUF que permitan usarlo en GPU o CPU.
- Los pesos están cuantizados a W4 en prefill y decode (con activaciones int8 en caché K/V), lo que introduce una pérdida de precisión frente al modelo base en formato bf16 que no ha sido cuantificada en la documentación.
- Los datos de rendimiento corresponden a un único caso de medición (850 MHz, batch 1, 11 tokens de salida) y no permiten extrapolar a secuencias largas ni a lotes mayores.
- La cuantificación no es uniforme (visión W8A16, prefill W4A16, decode W4 con K/V int8): la suma de tres pasos de aproximación dificulta aislar el impacto de la cuantización en errores individuales.
- El modelo base es un VLM: existe riesgo de alucinación, en particular al localizar objetos poco presentes o de pequeño tamaño en la imagen; el paquete recurre a *golden outputs* para validar únicamente un conjunto cerrado de consultas.
- Sesgos conocidos: no se documentan; al derivar de Qwen3-VL-4B-Instruct cabría esperar los sesgos del corpus original, pero no hay evaluación publicada para este paquete.
- Idiomas soportados no declarados: no hay garantía de rendimiento multilingüe en esta distribución.
- Licencia Apache 2.0 según la ficha, lo que en principio permite uso comercial; sin embargo, cualquier restricción derivada del modelo base de Qwen no está aclarada en este documento y debería revisarse en la ficha original.
- El *setup* no modifica la configuración de la placa, pero requiere root y creatividad de espacio temporal (hasta 3 GB) durante la ejecución, algo a tener en cuenta en sistemas con particiones pequeñas.
- El número de descargas y de likes registrados en el repositorio es 0 y la fecha de creación es del 14 de diciembre de 2026, portanto es un artefacto reciente y sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face de este paquete: https://huggingface.co/Renesas/RoboBrain2.5-4B
- Modelo base (BAAI): https://huggingface.co/BAAI/RoboBrain2.5-4B
- Modelo origen sobre el que se construye el base (Qwen): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Renesas Electronics (corporativo): https://www.renesas.com/en
- Renesas Electronics (productos): https://www.renesas.com/en/products
- Renesas Electronics (microcontroladores y microprocesadores): https://www.renesas.com/en/products/microcontrollers-microprocessors
- Renesas Electronics (Wikipedia, inglés): https://en.wikipedia.org/wiki/Renesas_Electronics
- Renesas Electronics (Wikipedia, francés): https://fr.wikipedia.org/wiki/Renesas_Electronics
