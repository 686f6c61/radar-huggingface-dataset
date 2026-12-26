# sraivante/LMLM_11M_math

## Resumen

LMLM_11M_math es un modelo de lenguaje de 11,0 millones de parámetros, publicado por el usuario sraivante, especializado en responder 23 formas fijas de preguntas matemáticas y aritméticas. Se trata de un ajuste fino (finetune) sobre el modelo base LMLM_11M (concretamente la variante S4 stitch F) y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

Su relevancia no reside en el rendimiento generalista, sino en ser un ejemplo extremo de especialización: el autor reporta un 91,78 % de coincidencia exacta sobre 2.300 problemas reservados, pero únicamente dentro de las 23 plantillas de pregunta con las que fue entrenado. En evaluaciones abiertas como ArithMark-3 obtiene 22,9 (el azar es 25) y 0,00 % en GSM8K, lo que ilustra el coste de sustituir el lenguaje general por datos sintéticos de dominio cerrado.

Con 44 MB de peso y capacidad de ejecutarse en CPU, el modelo es útil como banco de pruebas para experimentos de ajuste fino a muy baja escala, no como asistente matemático de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje de pequeña escala; detalles internos (número de capas, cabezas, dimensión) no disponibles |
| Parámetros totales | 11,0 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles (pesos safetensors; el tamaño de 44 MB sugiere fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch, código personalizado) |

## Arquitectura y entrenamiento

El modelo es un finetune de sraivante/LMLM_11M, versión "S4 stitch F", un modelo de lenguaje de 11,0 M de parámetros. La model card no detalla el número de capas, la dimensión del modelo ni el mecanismo de atención, por lo que la arquitectura interna concreta no está disponible. Sí se indica que requiere código personalizado (`custom-code`) para cargarse, lo que implica que la configuración de la clase del modelo no es la estándar de Transformers.

El entrenamiento se realizó sobre el dataset sintético sraivante/LMLM_11M_math-data, formado por preguntas y respuestas con etiquetas de formato conversacional (chat-tagged Q&A) para 23 tipos fijos de pregunta matemática. El número de tokens de entrenamiento, la composición del dataset y la existencia de etapas de RLHF o DPO no están disponibles en la información proporcionada. El autor señala explícitamente que, al entrenarse solo con preguntas etiquetadas como chat, el modelo perdió la capacidad de continuar texto en inglés plano.

## Capacidades

- Generación de texto en inglés en formato de pregunta-respuesta con etiquetas de chat.
- Resolución exacta de 23 tipos fijos de problemas aritméticos y matemáticos, con un 91,78 % de coincidencia exacta en 2.300 problemas reservados.
- Ejecución en CPU sin GPU, con un peso de 44 MB.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio.

## Casos de uso

- Aprendizaje y didáctica de ajuste fino: el modelo sirve como ejemplo reproducible de cómo un modelo de 11 M se especializa en 23 plantillas aritméticas y cuantificar el intercambio entre precisión cerrada y degradación de capacidades generales.
- Validación de infraestructura de despliegue: por su tamaño (44 MB) y ejecución en CPU, es adecuado para probar pipelines de carga con `custom-code` y dependencias personalizadas antes de pasar a modelos mayores.
- Benchmark de calibración de evaluación: sus resultados en ArithMark-3 (22,9, por debajo del azar de 25) y GSM8K (0,00 %) sirven como referencia de modelo "sobreajustado a plantilla" en comparativas de modelos matemáticos pequeños.
- Pruebas de formato conversacional: permite experimentar con etiquetas de chat y prompts de pregunta-respuesta sin coste de cómputo apreciable.
- Experimentos académicos de memorización frente a generalización: su brecha entre 91,78 % en plantillas entrenadas y 0,00 % en GSM8K es un caso de estudio cuantificado.
- Evaluación de robots de demo offline: puede incrustarse en aplicaciones de escritorio o entornos embebidos que solo necesitan resolver las 23 formas de pregunta predefinidas sin conexión.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una evaluación conjunta de 15 modelos pequeños de matemáticas con los mismos dos benchmarks:

| Evaluación | LMLM_11M_math | Referencia de la tabla | Posición |
|---|---|---|---|
| Propia evaluación (2.300 problemas, 23 formas) | 91,78 % exact match | no aplicable | — |
| ArithMark-3 (1.000 ítems, `acc_norm`) | 22,9 (azar = 25) | Mejor de la tabla: tina-math con 75,4 | 14 de 15 |
| GSM8K (test split, 1.319 preguntas) | 0,00 % | Mejor de la tabla: PyraLM-10M con 3,56 % | último de los evaluados |

El autor indica que los números propios coinciden con los publicados para tina-math (75,4), tinybrainbot-10m-base (65,4), PyraLM-10M (58,0) y Ethoric-10M (41,6). No hay resultados publicados de MMLU, HumanEval ni otros benchmarks fuera de los citados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 44 MB de pesos en safetensors (orientativamente fp32), la huella es inferior a 100 MB y cabe en memoria de CPU.
- GPU recomendadas: no se especifican; el autor indica que el modelo funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU actual y también en CPU; el requisito dominante es el código personalizado de carga.
- Opciones de despliegue: no hay documentación de integración con vLLM, llama.cpp, Ollama ni TGI; el repo declara `library_name: pytorch` y `custom-code`, por lo que la carga requiere el código del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Datos tomados de la tabla comparativa publicada en la model card (mismos dos benchmarks en la misma máquina):

| Modelo | Parámetros | Tamaño | ArithMark-3 | GSM8K | Nota |
|---|---|---|---|---|---|
| Satyajeeth/tina-math | 5,9 M | 23 MB | 75,4 | 0,15 % | Mejor de la tabla |
| nkthebass/tinybrainbot-10m-base | 9,9 M | 40 MB | 65,4 | 1,36 % | — |
| Lazyshu/PyraLM-10M | 10,0 M | 40 MB | 58,0 | 3,56 % | Mejor GSM8K de la tabla |
| sraivante/LMLM_11M_math | 11,0 M | 44 MB | 22,9 | 0,00 % | 91,78 % en sus 23 formas entrenadas |
| ShahirDevs/Math_GPT | 10,7 M | 43 MB | 21,7 | 0,38 % | Último en ArithMark-3 |

Todos los modelos comparados se distribuyen en Hugging Face con pesos abiertos; los detalles de licencia de cada uno no están disponibles en la información proporcionada. Cuatro modelos adicionales de la tabla (noor-math-tiny-v1.0, jibay-math-1, tiny-math-1m y LS3-Micro-Base) no son evaluables con ArithMark-3 ni GSM8K por usar vocabularios de un solo tipo de token, por carecer de pesos en formato estándar o por repositorio eliminado.

## Limitaciones y advertencias

- Fuerte sobreajuste a 23 plantillas: fuera de esas formas de pregunta el rendimiento cae por debajo del azar en ArithMark-3 (22,9 frente a 25) y a 0,00 % en GSM8K.
- Pérdida de inglés general: el entrenamiento solo con Q&A etiquetado como chat hizo que el modelo no pueda continuar texto en inglés plano; el autor lo documenta explícitamente.
- Riesgo de alucinación e invención de respuestas cuando la pregunta no encaja en ninguna de las 23 formas entrenadas.
- Idioma: exclusivamente inglés; no hay soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el repo usa `custom-code`, lo que obliga a auditar y mantener el código de carga y generación del autor.
- Longitud de contexto no documentada: impide garantizar el comportamiento en conversaciones multi-turno o prompts largos.
- Procedencia del dato de rendimiento: el 91,78 % es evaluación propia del autor y no ha sido replicada por terceros; no hay resultados de benchmarks independientes más allá de ArithMark-3 y GSM8K.
- Madurez del artefacto: 0 descargas y 0 "likes" en el momento de la consulta, con menos de una semana desde su creación; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M_math
- Pesos (safetensors): https://huggingface.co/sraivante/LMLM_11M_math/blob/main/runs/math_v1/model_final.safetensors
- Dataset de entrenamiento: https://huggingface.co/datasets/sraivante/LMLM_11M_math-data
- Modelo base LMLM_11M (S4 stitch F): https://huggingface.co/sraivante/LMLM_11M/tree/main/experiments/s4_stitch_20261212
- ArithMark-3 (benchmark): https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- GSM8K (benchmark): https://huggingface.co/datasets/openai/gsm8k
- Comparativas enlazadas en la model card: https://huggingface.co/Satyajeeth/tina-math · https://huggingface.co/nkthebass/tinybrainbot-10m-base · https://huggingface.co/Lazyshu/PyraLM-10M · https://huggingface.co/techdotus/Ethoric-10M · https://huggingface.co/ShahirDevs/Math_GPT
