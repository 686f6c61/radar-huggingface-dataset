# ufca-llms/Gemma-2-2B-it-praact-pictogram-id-keyword-all

## Resumen

Gemma-2-2B-it-praact-pictogram-id-keyword-all es un ajuste fino (finetune) del modelo google/gemma-2-2b-it desarrollado por el grupo ufca-llms para una tarea muy concreta: predecir el siguiente pictograma ARASAAC a partir de una secuencia de identificadores de pictogramas. No es un modelo de propósito general, sino un componente especializado dentro de la pipeline Praact, orientada a la comunicación aumentativa y alternativa (CAA/AAC). El modelo parte de la arquitectura transformer densa de Gemma 2 y conserva sus 2.056 millones de parámetros.

La adaptación sustituye el tokenizador original por un vocabulario de pictogramas y reinicializa los embeddings de cada pictograma con la media de sus palabras clave ARASAAC (estrategia `--keyword-strategy all`). Se entrenó durante cuatro épocas en BF16 sobre los splits del kit de inicio de Praact, incluyendo los casos de la categoría `sister/nun`.

Su relevancia es acotada pero clara: demuestra que un modelo de lenguaje de 2B puede reutilizarse como predictor de secuencias de pictogramas para ayudar a personas con dificultades comunicativas, con resultados modestos pero medibles (Hit@1 del 12,62% y MRR@25 de 0,1700 sobre 1.973 ejemplos de test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 2), ajustado con tokenizador de pictogramas |
| Parametros totales | 2.056.167.936 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (la tarea opera sobre IDs de pictogramas, no sobre texto libre) |
| Licencia | Gemma Terms of Use / Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 de 2B parámetros, un transformer denso con atención y capas de normalización propias de la familia Gemma 2. La modificación clave respecto al modelo base es la sustitución del tokenizador de texto por un tokenizador de pictogramas: cada pictograma ARASAAC se representa mediante su identificador, y el embedding inicial de cada pictograma se construye como la media de los embeddings de sus palabras clave ARASAAC (estrategia `--keyword-strategy all`).

El entrenamiento consistió en un ajuste fino supervisado de cuatro épocas en precisión BF16 sobre los splits del kit de inicio de la pipeline Praact, incluyendo explícitamente los casos de la categoría `sister/nun`. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste. La inferencia se realiza con un scorer específico que restringe las predicciones al vocabulario de pictogramas definido en `pictogram_vocabulary.json`.

## Capacidades

- Predicción del siguiente pictograma ARASAAC a partir de una secuencia de IDs de pictogramas separados por espacios.
- Puntuación de candidatos restringida al vocabulario de pictogramas (`pictogram_vocabulary.json`), lo que evita salidas fuera del conjunto permitido.
- Generación de rankings top-k de pictogramas candidatos (por ejemplo, top-10) para un contexto dado.
- Uso como componente dentro de la pipeline Praact de comunicación aumentativa.
- No se documentan capacidades de texto libre, código, matemáticas, visión, tool calling, agentes ni multilingüismo en esta adaptación.

## Casos de uso

- Predicción de siguiente pictograma en tableros de CAA: dado un historial de pictogramas seleccionados por un usuario, el modelo devuelve los candidatos más probables para acelerar la comunicación en pantallas de comunicación aumentativa.
- Autocompletado en aplicaciones de accesibilidad: integrado mediante el scorer de Praact, permite sugerir pictogramas en tiempo real mientras el usuario construye una frase.
- Investigación en modelado de secuencias de pictogramas: sirve como línea base reproducible para comparar estrategias de inicialización de embeddings (en este caso, media de palabras clave ARASAAC).
- Evaluación de pipelines de CAA: el checkpoint y sus métricas (Hit@k, MRR@25) permiten medir mejoras de nuevas versiones del sistema Praact sobre un conjunto de test etiquetado de 1.973 ejemplos.
- Despliegue local en entornos con recursos limitados: al ser un modelo de 2B parámetros y ejecutarse en CPU según el ejemplo de la model card, puede integrarse en dispositivos o servidores modestos.
- Prototipado de sistemas de comunicación asistida en clínica o educación: permite experimentar con sugerencias de pictogramas sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.973 ejemplos evaluables del test de predicción del siguiente pictograma:

| Metrica | Resultado |
|---|---:|
| Hit@1 | 12,62% |
| Hit@3 | 18,50% |
| Hit@5 | 22,20% |
| Hit@10 | 26,86% |
| Hit@25 | 33,91% |
| MRR@25 | 0,1700 |

En el ejemplo 766, el objetivo (`sister`, ID ARASAAC 2422) quedó en la posición 3 del ranking.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 4-5 GB para los pesos (2,06B parámetros), más overhead de activaciones y del scorer.
- El ejemplo de la model card ejecuta la inferencia en CPU (`--device cpu`), por lo que no requiere GPU obligatoriamente.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) para ejecución en GPU; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en BF16/FP16; con cuantización a 8 bits o 4 bits cabría en GPUs de 4-6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers con el scorer de Praact (`python -m praact_pictogram_prediction.cli score`); compatible con text-generation-inference y endpoints según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-2-2B-it-praact-pictogram-id-keyword-all | 2,06B | No disponible | Predicción de pictogramas ARASAAC | Gemma | Hugging Face (ufca-llms) |
| google/gemma-2-2b-it (modelo base) | 2,06B | No disponible | Generación de texto general | Gemma | Hugging Face (google) |
| Otras variantes Praact de ufca-llms | No disponible | No disponible | Predicción de pictogramas | Gemma | Hugging Face (ufca-llms) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: no está pensado para generación de texto libre ni para tareas generales; su uso fuera de la predicción de pictogramas no está validado.
- Rendimiento modesto: Hit@1 del 12,62% y MRR@25 de 0,1700 indican que la predicción exacta del siguiente pictograma es difícil; debe usarse como sistema de sugerencia, no como sustituto de la decisión del usuario.
- Dependencia del vocabulario: las predicciones están restringidas a `pictogram_vocabulary.json`; pictogramas fuera de ese vocabulario no podrán predecirse.
- Idiomas: no se documentan idiomas soportados; la tarea opera sobre IDs de pictogramas y palabras clave ARASAAC, no sobre texto en lenguaje natural.
- Licencia: uso y distribución sujetos a los Gemma Terms of Use y la Gemma Prohibited Use Policy; es necesario revisar ambas antes de un uso comercial.
- Riesgo de sesgo y alucinación: no se documentan análisis de sesgo; al ser un ajuste fino sobre un dataset acotado, puede heredar sesgos del corpus de entrenamiento y de las palabras clave ARASAAC.
- Contexto máximo: no disponible; no se especifica la longitud máxima de secuencia de pictogramas admitida.
- Fecha de creación del repositorio: 2026-12-09, con 0 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufca-llms/Gemma-2-2B-it-praact-pictogram-id-keyword-all
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Pipeline Praact (código de predicción de pictogramas): https://github.com/ufca-llms/praact-v2/tree/codex-pictogram-prediction/src/praact_pictogram_prediction
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- ARASAAC (pictogramas): https://arasaac.org
