# SusanHill/zils-lite-rl1

## Resumen

zils-lite-rl1 es un ajuste fino mediante LoRA sobre un modelo denominado "d3-lite soup", que a su vez es la media uniforme de dos checkpoints previos (zils-lite-l1125a y zils-lite-l1123q) publicados por el usuario joamCriff123. El modelo lo publica SusanHill bajo licencia Apache-2.0 y esta orientado a tareas de decision y clasificacion, segun la etiqueta "decision" de su model card. Cuenta con 852.985.920 parametros (aproximadamente 853 millones) en formato safetensors y un repositorio de 1,7 GB.

El entrenamiento combina destilacion de probabilidades de un modelo profesor (vllm-sr/d3-ultra) sobre el dataset zils-ai/zils-relay-answers (50.000 filas) con un conjunto suplementario de 15.000 filas de items publicos de decision procedentes de Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, deteccion de emocion, ironia, sarcasmo, sentimiento, MNLI, ANLI, RTE, STS-B, 20 Newsgroups, Banking77, QNLI y CLINC. El resultado es un modelo pequeno especializado en tareas de juicio y clasificacion mas que en generacion abierta.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de menos de mil millones de parametros, con licencia permisiva y con un pipeline de destilacion documentado, lo que lo hace candidato a experimentacion en entornos con recursos reducidos. No obstante, la model card advierte de una fuga de datos relevante (401 de 714 filas de un conjunto de examen aparecen en el entrenamiento), lo que invalida parte de las metricas que el autor pudiera reportar sobre esas filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag qwen3_5; requiere custom_code) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

La arquitectura base corresponde a la familia qwen3_5 segun el tag del repositorio, e incluye codigo personalizado (custom_code), por lo que su carga requiere confiar en la implementacion remota o revisar el codigo incluido. El modelo parte de una "sopa" de pesos: la media uniforme de dos checkpoints (zils-lite-l1125a y zils-lite-l1123q), sobre la que se aplica un ajuste LoRA. El resultado se destila a partir de las probabilidades de un profesor de mayor tamano (vllm-sr/d3-ultra) sobre 50.000 filas del dataset zils-ai/zils-relay-answers.

El conjunto de entrenamiento suplementario (15.000 filas) mezcla items publicos de decision y razonamiento de procedencia diversa: Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, tareas de emocion, ironia, sarcasmo y sentimiento, pares NLI (MNLI, ANLI, RTE), similitud semantica (STS-B), clasificacion de topicos (20 Newsgroups), intenciones bancarias (Banking77), QNLI y CLINC. Segun la model card, los objetivos de estas filas combinan las probabilidades del propio modelo de partida con etiquetas gold, lo que constituye una forma de auto-destilacion mixta. No se documenta el numero total de tokens de entrenamiento, la composicion exacta por tarea ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificacion y decision: el modelo esta etiquetado como "decision" y entrenado sobre tareas de eleccion multiple, NLI, deteccion de emocion, ironia, sarcasmo y sentimiento.
- Razonamiento sobre items tipo examen: incluye datos de GSM8K, BIG-bench, SIQA, PIQA y CSQA, por lo que se espera cierta competencia en preguntas de sentido comun y aritmetica basica.
- Clasificacion de intenciones y topicos: entrenado con Banking77, CLINC y 20 Newsgroups.
- Generacion de texto: no confirmada de forma explicita en la informacion disponible; el enfasis de la model card esta en tareas de decision.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Clasificacion de intenciones en asistentes conversacionales: el modelo se ha entrenado con Banking77 y CLINC, dos benchmarks estandar de deteccion de intenciones, por lo que puede emplearse como clasificador ligero en un pipeline de enrutamiento previo a un LLM mayor.
- Moderacion de contenido y analisis de sentimiento: los datos de emocion, ironia y sarcasmo permiten usarlo para etiquetar tono en resenas o comentarios, con la ventaja de que 853 millones de parametros caben en GPU de consumo.
- Deteccion de contradiccion y entailment: el entrenamiento con MNLI, ANLI y RTE lo hace adecuado para verificacion de afirmaciones en pipelines de RAG, comparando pares premisa-hipotesis.
- Clasificacion de documentos y noticias: con 20 Newsgroups en el conjunto de entrenamiento, puede etiquetar topicos en corpus periodicos o tickets de soporte.
- Evaluacion de razonamiento en entornos educativos: los datos de GSM8K y BIG-bench permiten usarlo como corrector o clasificador de respuestas en items de examen, siempre que no se evalue sobre las filas filtradas de zils-ai/base-exam-seed.
- Filtrado y curado de datasets: al ser un modelo pequeno y permisivo, puede desplegarse para puntuar pares de preguntas y respuestas y descartar ejemplos de baja calidad antes de entrenar modelos mayores.
- Prototipado rapido en local: con 1,7 GB de pesos en safetensors, es viable cargarlo en una estacion de trabajo para experimentar con tareas de decision sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente advierte que 401 de las 714 filas del conjunto de examen zils-ai/base-exam-seed (v1, v2 y v3) aparecen en los datos de entrenamiento, por lo que cualquier puntuacion sobre esas filas no constituye una evaluacion held-out.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,9-1,2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 0,5-0,7 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables en teoria, pero la presencia de custom_code y el tag qwen3_5 obligan a verificar compatibilidad con la implementacion concreta antes de desplegar; Transformers con trust_remote_code es la via mas directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion rigurosa con alternativas de la misma categoria (modelos de menos de mil millones de parametros orientados a clasificacion o decision).

## Limitaciones y advertencias

- Fuga de datos documentada: 401 de 714 filas del conjunto de examen zils-ai/base-exam-seed aparecen en el entrenamiento, por lo que las metricas sobre esas filas estan contaminadas.
- Objetivos de entrenamiento mixtos: parte de las etiquetas del conjunto suplementario son las propias probabilidades del modelo de partida, lo que puede reforzar sesgos y errores preexistentes en lugar de corregirlos.
- Procedencia de datos heterogenea: las filas de zils-relay-answers provienen de multiples fuentes publicas con licencias distintas; la model card remite a la card del dataset para consultar las licencias por fuente, lo que exige revision legal antes de uso comercial.
- Idiomas no declarados: no se especifica que idiomas cubre el modelo, lo que impide garantizar calidad fuera del ingles, idioma dominante en la mayoria de los datasets citados.
- Contexto desconocido: no se publica la longitud de contexto, un dato critico para tareas de RAG o clasificacion de documentos largos.
- Codigo personalizado: el tag custom_code implica ejecutar codigo del autor al cargar el modelo, con el riesgo de seguridad asociado.
- Riesgo de alucinacion: al ser un modelo pequeno especializado en clasificacion, no debe usarse como generador factual sin verificacion.
- Licencia Apache-2.0: permite uso comercial, pero la clausula de NOTICE y las licencias de las fuentes de datos deben respetarse.
- Popularidad muy baja: 20 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-lite-rl1
- Modelo base 1: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Modelo base 2: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Dataset de destilacion: https://huggingface.co/datasets/zils-ai/zils-relay-answers
- Dataset de examen (semillas): https://huggingface.co/datasets/zils-ai/base-exam-seed-v1
- Dataset de examen (v2): https://huggingface.co/datasets/zils-ai/base-exam-seed-v2
- Dataset de examen (v3): https://huggingface.co/datasets/zils-ai/base-exam-seed-v3
