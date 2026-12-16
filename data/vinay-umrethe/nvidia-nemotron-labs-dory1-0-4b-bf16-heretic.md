# VINAY-UMRETHE/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16-heretic

## Resumen

NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16-heretic es una variante "decensored" (abliterated) del modelo NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, publicada por el usuario VINAY-UMRETHE. La modificacion se ha realizado con la herramienta Heretic v2.2.0.dev0, que aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 18 a 32 del modelo original para reducir los rechazos ante peticiones que el modelo base declinaba.

El modelo base, desarrollado por NVIDIA, es un LLM de 4B parametros con arquitectura looped (latent-recurrent) normalized-GPT, con atencion de ventana deslizante (SWA) y capas de atencion completa intercaladas. Su rasgo diferencial es la reutilizacion de un bloque recurrente compartido de 20 capas entre bloques de entrada y salida de 8 capas cada uno, lo que permite ajustar el coste de inferencia por token sin cambiar de checkpoint. El contexto alcanza hasta 256K tokens y el entrenamiento se realizo en ingles.

La ficha es relevante para desarrolladores que evaluan modelos pequenos con comportamiento sin filtros de rechazo, pero conviene senalar que esta variante concreta tiene 0 descargas y 0 likes en el momento de la consulta, y que su licencia heredada (OpenMDW-1.1) impone condiciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped (latent-recurrent) normalized-GPT con atencion de ventana deslizante (SWA) y atencion completa intercaladas |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (este repo); el modelo base ofrece BF16, MXFP8, NVFP4 y Q5_K_M |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (libreria transformers) |
| Precision de entrenamiento | BF16 (preentrenamiento nativo en NVFP4 seguido de BF16 en el modelo base) |
| Tamano del repositorio | 8.0 GB |
| Fecha de publicacion del modelo base | 16 de octubre de 2026 |
| Fecha de creacion de esta variante | 16 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura looped (latent-recurrent) normalized-GPT. La pila de capas se divide en tres grupos: un bloque de entrada (I) de 8 capas, un bloque recurrente (R) compartido de 20 capas y un bloque de salida (O) de 8 capas. El bloque recurrente se aplica varias veces entre la entrada y la salida, y la entrada se reinyecta en cada iteracion. Esto permite gastar mas computo por token sin aumentar el numero de parametros, y ofrece "computo de inferencia elastico": variando el numero de loops se intercambia computo por precision sin reentrenar ni cambiar de checkpoint.

El modelo base se preentreno de forma nativa en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) y continuo en BF16. La fecha de corte de los datos de preentrenamiento es septiembre de 2025 y la de postentrenamiento, mayo de 2026. El modelo esta disenado para razonamiento general con huella reducida y soporta "last-loop KV caching", que mantiene una sola cache KV por capa de atencion recurrente, eliminando el sobrecoste de memoria respecto a un modelo no looped independientemente del numero de loops.

La variante heretic anade una ablacion de rango arbitrario (ARA) con los siguientes parametros: start_layer_index 18, end_layer_index 32, preserve_good_behavior_weight 0.4418, steer_bad_behavior_weight 0.1711, overcorrect_relative_weight 0.0181 y neighbor_count 14. Segun la model card, esta ablacion reduce los rechazos de 100/100 a 15/100 con una divergencia KL de 0.4912 respecto al modelo original. No se detalla si el modelo base uso RLHF o DPO en su postentrenamiento.

## Capacidades

- Generacion de texto en ingles con razonamiento general y huella de 4B parametros.
- Razonamiento "en espacio latente": el modelo puede dedicar mas computo por token aumentando el numero de loops en lugar de generar secuencias mas largas.
- Computo de inferencia elastico: un mismo checkpoint sirve para distintos presupuestos de computo (1, 2 o 4 loops en los benchmarks publicados).
- Contexto largo de hasta 256K tokens, util para documentos extensos y conversaciones multi-turno.
- Comportamiento decensored: la ablacion reduce los rechazos ante peticiones que el modelo base declinaba (15/100 frente a 100/100).
- Capacidades de codigo y agentic evaluadas en los benchmarks del modelo base (seccion de Coding & Agentic en la tabla de resultados).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento general en dispositivos con recursos limitados: el modelo de 4B parametros en BF16 ocupa aproximadamente 8 GB, por lo que cabe en GPUs de consumo con 12-16 GB de VRAM y permite ejecutar tareas de razonamiento sin depender de la nube.
- Procesamiento de documentos largos: con hasta 256K tokens de contexto, el modelo puede analizar contratos, informes o bases de codigo extensas en una sola pasada, aunque la calidad en contextos muy largos debe validarse empiricamente.
- Investigacion sobre alineacion y seguridad: la variante heretic, con su ablation documentada y reproducible (directorio `reproduce`), sirve como caso de estudio controlado para medir el efecto de la ablacion sobre los rechazos y la divergencia KL.
- Evaluacion de modelos sin filtros de rechazo: para investigadores que necesitan estudiar el comportamiento del modelo ante peticiones sensibles sin la capa de rechazo del modelo base, esta variante ofrece una alternativa reproducible.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como "conversational" y puede usarse para prototipos de chat en entornos de desarrollo donde el coste de inferencia importa.
- Experimentos de inferencia elastica: al variar el numero de loops (1, 2 o 4) se puede medir el compromiso entre latencia y precision en una misma tarea, lo que resulta util para ajustar despliegues en produccion.
- Generacion de codigo en pipelines de desarrollo: los benchmarks del modelo base incluyen tareas de codigo y agentic; la variante heretic puede integrarse en entornos de desarrollo internos, siempre que la licencia lo permita.

## Benchmarks y rendimiento

La model card de la variante heretic publica dos metricas comparativas respecto al modelo original:

| Metrica | Este modelo | Modelo original (nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) |
|---|---|---|
| Rechazos (Refusals) | 15/100 | 100/100 |
| Divergencia KL | 0.4912 | 0 (por definicion) |

La model card del modelo base incluye una tabla de benchmarks con columnas para Dory1.0-4B (1, 2 y 4 loops) y modelos comparados (Qwen3.5-4B, Qwen3.5-9B, Gemma 4 26B A4B, Qwen3.6-35B-A3B), con una seccion de "Coding & Agentic", pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, mas la cache KV; con "last-loop KV caching" el sobrecoste de cache no crece con el numero de loops.
- GPU recomendadas: cualquier GPU con 12-16 GB de VRAM o mas para BF16; para cuantizaciones de 4 bits (NVFP4, Q5_K_M del modelo base) el requisito baja a aproximadamente 3-4 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090 (24 GB) o RTX 4080 (16 GB) en BF16; en GPUs de 8 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion proporcionada, aunque el formato safetensors es compatible con transformers y con servidores que lo soporten.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16-heretic (este) | ~4B | 256K | 15/100 | OpenMDW-1.1 | Hub, 0 descargas |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (base) | ~4B | 256K | 100/100 | OpenMDW-1.1 | Hub de NVIDIA |
| Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | citado en benchmarks del modelo base |
| Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | citado en benchmarks del modelo base |
| Gemma 4 26B A4B | no disponible | no disponible | no disponible | no disponible | citado en benchmarks del modelo base |

Los modelos comparados aparecen en la tabla de benchmarks del modelo base, pero no se dispone de sus especificaciones detalladas ni de sus resultados numericos en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion heretic reduce los rechazos de 100/100 a 15/100, lo que implica que el modelo puede generar contenido que el modelo base declinaba; debe evaluarse el riesgo de uso indebido antes de desplegarlo.
- La divergencia KL de 0.4912 respecto al modelo original indica una modificacion no trivial del comportamiento; la calidad en tareas generales puede degradarse respecto al modelo base y debe validarse.
- El modelo solo soporta ingles; no hay capacidades multilingues documentadas.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; el Hub la etiqueta como "other".
- La variante tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria ni soporte conocido.
- El modelo base es de 4B parametros; su rendimiento en tareas complejas de razonamiento y codigo sera inferior al de modelos de mayor tamano, aunque los benchmarks numericos no estan disponibles para cuantificarlo.
- Riesgo de alucinacion: no hay datos especificos en la informacion proporcionada; como cualquier LLM de 4B, es esperable un riesgo no despreciable.
- La fecha de corte de datos del modelo base (septiembre de 2025 en preentrenamiento) implica que no conoce eventos posteriores.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VINAY-UMRETHE/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16-heretic
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Heretic: https://heretic-project.org
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
