# prithivMLmods/VLoop-8B-GGUF

## Resumen

VLoop-8B-GGUF es la versión cuantizada en formato GGUF de VLoop-8B, un modelo abierto de lenguaje y vídeo de aproximadamente 9.000 millones de parámetros desarrollado por investigadores de The University of Texas at Austin y publicado en diciembre de 2026. Se construye sobre Qwen/Qwen3-VL-8B-Instruct y su innovación central es el razonamiento latente con bucles adaptativos: en lugar de generar largas cadenas de texto razonado, codifica el vídeo una sola vez y reejecuta repetidamente solo los estados ocultos de la pregunta y de un conjunto reducido de ranuras latentes aprendidas a través de las capas del transformer.

Este repositorio, mantenido por prithivMLmods, ofrece los pesos en cuantizaciones que van desde Q3_K_S (3,77 GB) hasta BF16 (16,4 GB), además de los ficheros de proyección multimodal (mmproj) necesarios para el procesamiento de vídeo e imagen con llama.cpp. El modelo está pensado para tareas de respuesta a preguntas sobre vídeo (video question answering) y razonamiento temporal sobre secuencias visuales.

La relevancia del modelo radica en que mejora la precisión media de su base Qwen3-VL-8B-Instruct del 63,6 % al 67,2 % (16 fotogramas) y al 68,8 % (32 fotogramas) en seis benchmarks de video QA, con un coste adicional de solo aproximadamente el 1,2 % de FLOPs por bucle. La licencia Apache 2.0 facilita su uso comercial. El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con razonamiento latente en bucle (looped transformer) sobre Qwen3-VL-8B-Instruct |
| Parámetros totales | 8.190.735.360 (8,19 B; el autor lo describe como 9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, Q8_K_XL; mmproj en BF16, F16 y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

VLoop-8B parte de Qwen3-VL-8B-Instruct y añade un mecanismo de razonamiento latente recurrente. El vídeo se codifica una única vez y, en cada bucle, solo se reprocesan los estados ocultos de la pregunta y de un pequeño conjunto de ranuras latentes aprendidas (fichero `vloop.safetensors`) a través de las capas centrales del transformer. Cada bucle añade aproximadamente el 1,2 % de FLOPs a la inferencia. Una compuerta de parada (stop gate) entrenada mediante ALDER (Adaptive Loop-DEpth Reinforcement) decide dinámicamente cuántos bucles adicionales ejecutar, entre 0 y 2.

El resultado es un modelo que razona sobre el contenido temporal del vídeo sin generar cadenas de texto largas, reduciendo el coste de decodificación frente a enfoques de razonamiento textual explícito. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá del uso de ALDER para el entrenamiento de la compuerta de parada. La evaluación se realizó con decodificación greedy sobre seis benchmarks de video question answering.

## Capacidades

- Respuesta a preguntas sobre vídeo (video question answering) con razonamiento temporal.
- Razonamiento latente adaptativo con 0 a 2 bucles adicionales controlados por una compuerta de parada entrenada con ALDER.
- Comprensión de imagen y vídeo mediante los ficheros de proyección multimodal (mmproj).
- Generación de texto conversacional (etiqueta conversational en el repositorio).
- Procesamiento de entrada video-text-to-text.
- Compatibilidad con endpoints (endpoints_compatible).
- Ejecución con llama.cpp mediante el paquete Python `vloop` (VLoopPipeline) para las ranuras latentes, el bucle de recurrencia y la compuerta de parada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Análisis de vigilancia y seguridad: el modelo puede responder preguntas sobre secuencias de vídeo de cámaras y detectar eventos concretos, aprovechando el razonamiento latente para relacionar fotogramas distantes sin reencodificar el vídeo en cada paso.
- Moderación de contenido audiovisual: clasificación y descripción de escenas en plataformas de vídeo, con la ventaja de que el coste por bucle es bajo (aproximadamente 1,2 % de FLOPs), lo que permite procesar grandes volúmenes.
- Asistentes para accesibilidad: generación de descripciones y respuestas sobre vídeos para personas con discapacidad visual, usando 32 fotogramas para captar mejor el contexto temporal.
- Análisis deportivo: consultas sobre jugadas y secuencias de partidos, donde el razonamiento sobre el orden temporal de los fotogramas es crítico y el modelo muestra mejoras en TVBench (56,8 % a 64,3 %).
- Verificación de tutoriales y procedimientos: comprobar si un vídeo de formación o una demostración de producto sigue los pasos esperados, apoyándose en las ganancias en VideoHolmes (40,1 % a 49,9 %).
- Investigación en razonamiento multimodal: estudio de mecanismos de razonamiento latente frente a cadenas de texto, con pesos abiertos y licencia Apache 2.0 para experimentación académica.
- Procesamiento en local con llama.cpp: despliegue en estaciones de trabajo con cuantizaciones Q4_K_M (5,03 GB) para prototipos y pruebas sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados con decodificación greedy en seis benchmarks de video question answering (media y subconjuntos destacados):

| Benchmark | Qwen3-VL-8B-Instruct (base) | VLoop-8B |
|---|---|---|
| Media (16 fotogramas) | 63,6 % | 67,2 % |
| Media (32 fotogramas) | no disponible | 68,8 % |
| VideoHolmes | 40,1 % | 49,9 % |
| TVBench | 56,8 % | 64,3 % |
| MVBench | 66,2 % | 71,3 % |
| Video-MME | 60,9 % | 64,4 % |

No se han publicado en la información disponible resultados de benchmarks de texto (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos de vídeo distintos del base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con Q4_K_M (5,03 GB de pesos) más el mmproj (752 MB en Q8_0), es decir, en torno a 6-7 GB en total; unos 17-18 GB con BF16 (16,4 GB) más mmproj.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para BF16 y cuantizaciones altas; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o Q5_K_M en GPUs de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB); Q3_K_S (3,77 GB) permite incluso GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), transformers con el paquete `vloop` (VLoopPipeline), y text-generation-inference según las etiquetas del repositorio.
- Latencia y throughput: no disponibles. El coste adicional por bucle es de aproximadamente el 1,2 % de FLOPs, y la compuerta de parada ejecuta entre 0 y 2 bucles extra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento video QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLoop-8B | 8,19 B | no disponible | Media 67,2 % (16 f) / 68,8 % (32 f) | Apache 2.0 | GGUF y safetensors |
| Qwen3-VL-8B-Instruct | 8 B (aprox.) | no disponible | Media 63,6 % (16 f) | no disponible en la información | safetensors |
| VLoop-7B | no disponible | no disponible | no disponible | Apache 2.0 | safetensors (según model card) |

Solo se dispone de datos comparativos frente al modelo base Qwen3-VL-8B-Instruct y la mención de VLoop-7B como variante de la misma familia. No hay información sobre otros modelos de vídeo comparables.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Dependencia del paquete `vloop`: para ejecutar las ranuras latentes, el bucle de recurrencia y la compuerta de parada se requiere VLoopPipeline; no basta con un runtime GGUF estándar sin ese soporte.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas incorrectas sobre el contenido del vídeo, especialmente con fotogramas ambiguos o de baja calidad.
- Sesgos: no se documentan en la información disponible; deben evaluarse antes de uso en producción.
- Longitud de contexto: no disponible, lo que dificulta planificar despliegues con vídeos largos o muchas preguntas encadenadas.
- Datos de entrenamiento: no se detalla el volumen de tokens ni la composición del dataset, lo que limita la evaluación de riesgos de contaminación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de las dependencias (llama.cpp, paquete `vloop`).
- Madurez del repositorio: 0 descargas y 1 like en el momento de la consulta; es una conversión comunitaria, no la publicación oficial del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/VLoop-8B-GGUF
- Modelo base: https://huggingface.co/jbistanbul/VLoop-8B
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- GGUF de la comunidad (mradermacher): https://huggingface.co/mradermacher/VLoop-8B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
