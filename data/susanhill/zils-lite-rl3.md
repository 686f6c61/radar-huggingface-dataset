# SusanHill/zils-lite-rl3

## Resumen

zils-lite-rl3 es un ajuste fino mediante LoRA de un modelo de la familia Zils, concretamente una mezcla (soup) de dos variantes previas: zils-lite-l1125a y zils-lite-l1123q. Lo desarrolla el usuario SusanHill y se publica bajo licencia Apache 2.0. El modelo tiene 852.985.920 parametros y un peso de repositorio de 1,7 GB en formato safetensors, lo que lo situa en la gama de modelos pequenos aptos para inferencia en hardware de consumo.

El modelo esta orientado a tareas de decision y clasificacion, segun las etiquetas de la model card (zils, decision), y se entrena sobre el dataset zils-ai/zils-relay-answers. La arquitectura declarada es qwen3_5, con codigo personalizado (custom_code), lo que implica que requiere cargar codigo remoto del repositorio para su ejecucion. No se especifican la longitud de contexto ni los idiomas soportados en la informacion disponible.

Su relevancia es limitada pero concreta: se trata de un experimento de ajuste fino con datos de profesor (teacher-probability) y objetivos mixtos, publicado de forma abierta, que puede interesar a quienes investigan destilacion, mezclas de modelos y ajuste LoRA sobre bases pequenas. No obstante, la ausencia de benchmarks, de documentacion de contexto y de pipeline declarado limita su evaluacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (custom_code) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es qwen3_5, una familia de transformers, aunque el repositorio incluye codigo personalizado (custom_code), por lo que la carga requiere confiar en el codigo remoto del autor. El modelo parte de una mezcla uniforme (soup) de dos variantes: zils-lite-l1125a y zils-lite-l1123q. Sobre esa base se aplica un ajuste fino LoRA con rango 32 y tasa de aprendizaje 3e-5.

Los datos de entrenamiento consisten en 60.000 filas de probabilidades de profesor generadas por vllm-sr/d3-ultra, procedentes del dataset zils-ai/zils-relay-answers, mas 28.800 filas con objetivos derivados de la soup y mezclados con etiquetas gold. Esas filas cubren tareas como Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, emocion, ironia, sarcasmo, sentimiento, MNLI, ANLI, RTE, STS-B, 20 Newsgroups, Banking77, QNLI y CLINC. Las filas semilla del examen publico Zils se excluyeron de esta ejecucion. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y clasificacion: el modelo esta etiquetado como modelo de decision, orientado a tareas de eleccion y clasificacion.
- Razonamiento sobre tareas de comprension: los datos de entrenamiento incluyen SIQA, PIQA, CSQA, MNLI, ANLI y RTE, lo que sugiere capacidad para inferencia natural y sentido comun.
- Matematicas basicas: se entrena con GSM8K, lo que apunta a resolucion de problemas aritmeticos de nivel escolar.
- Analisis de sentimiento y emociones: incluye datos de emocion, ironia, sarcasmo y sentimiento.
- Clasificacion de intenciones: cubre Banking77 y CLINC, tipicas de asistentes y atencion al cliente.
- Clasificacion de topicos: incluye 20 Newsgroups.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Clasificacion de intenciones en asistentes conversacionales: el modelo se entrena con Banking77 y CLINC, por lo que puede usarse para etiquetar la intencion del usuario en un turno de dialogo y enrutar la conversacion al flujo adecuado.
- Analisis de sentimiento en resenas o redes sociales: al haberse entrenado con datos de sentimiento, emocion e ironia, puede emplearse para clasificar polaridad y detectar sarcasmo en textos cortos.
- Deteccion de sarcasmo e ironia en moderacion de comunidades: util para senalar mensajes potencialmente toxicos o ambiguos antes de la revision humana.
- Clasificacion de topicos de noticias: con datos de 20 Newsgroups, puede etiquetar articulos o hilos por categoria tematica en un pipeline de agregacion.
- Razonamiento de sentido comun para QA: los datos de SIQA, PIQA y CSQA permiten usarlo como componente de respuesta en tareas de comprension de sentido comun de dominio acotado.
- Resolucion de problemas aritmeticos escolares: con GSM8K en el entrenamiento, puede integrarse en un tutor automatico que resuelva problemas de primaria y explique el resultado.
- Filtrado previo en pipelines de datos: como modelo pequeno (852 M parametros), puede actuar como clasificador rapido en la fase de preprocesado antes de un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB solo para los pesos, mas overhead de activaciones y KV cache; en la practica, entre 2 y 3 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente en FP16; para mayor throughput, RTX 4090 o A100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna de gama media.
- Opciones de despliegue: al requerir custom_code, es necesario cargar el modelo con transformers y trust_remote_code=True; no se garantiza compatibilidad directa con vLLM, llama.cpp u Ollama sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-rl3 | 852.985.920 | no disponible | apache-2.0 | Hugging Face |
| zils-lite-l1125a (base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| zils-lite-l1123q (base) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen3 0.6B | 0,6 B | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; los datos de entrenamiento incluyen fuentes diversas (Glaive, BIG-bench, 20 Newsgroups) cuyos sesgos pueden propagarse.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de este tamano; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento fuera del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo personalizado (custom_code) debe auditarse antes de desplegarlo en produccion.
- Dependencia de codigo remoto: requiere trust_remote_code=True, lo que implica ejecutar codigo del autor del repositorio.
- Datos de entrenamiento con licencias de terceros: la model card remite a la licencia del dataset zils-ai/zils-relay-answers para las licencias por fuente, lo que puede afectar a la redistribucion.
- Sin benchmarks ni pipeline declarado: no hay evidencia publica de su rendimiento real frente a alternativas.
- Modelo de nicho con cero descargas y cero likes: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-rl3
- Modelo base 1: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Modelo base 2: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Dataset de entrenamiento: https://huggingface.co/datasets/zils-ai/zils-relay-answers
