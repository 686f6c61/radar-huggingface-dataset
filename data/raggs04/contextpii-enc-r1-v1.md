# Raggs04/contextpii-enc-r1-v1

## Resumen

contextpii-enc-r1-v1 es un modelo encoder de etiquetado de tokens (token-classification) publicado por el usuario Raggs04 en Hugging Face. Se trata de un ajuste fino de microsoft/deberta-v3-large (434 millones de parámetros) especializado en detectar y clasificar spans de información personal identificable (PII) en un contexto, etiquetando además su relevancia respecto a una pregunta del usuario mediante cinco clases: `O`, `B-LOW`, `I-LOW`, `B-HIGH` e `I-HIGH`.

El modelo funciona como encoder de inferencia dentro de una solución de competición denominada ContextPII: recibe como entrada el par `[TRACK] question` junto con un contexto, y procesa el texto en ventanas de 512 tokens con un desplazamiento (stride) de 128, tal como indica el archivo `contextpii_config.json` incluido en el repositorio.

Su relevancia es acotada pero concreta: cubre una tarea de anonimización y enmascarado selectivo de PII orientada a sistemas de pregunta-respuesta sobre documentos, donde no basta con detectar datos sensibles sino con priorizar cuáles son relevantes para la consulta. El repositorio solo contiene los pesos ajustados; no se publican datos de entrenamiento, código de entrenamiento ni material de evaluación, y la versión está congelada en su primera revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (encoder transformer) |
| Parametros totales | 434.017.285 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con stride de 128 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 1,7 GB) |

## Arquitectura y entrenamiento

El modelo se basa en microsoft/deberta-v3-large, revisión `64a8c8ea`, un encoder transformer de la familia DeBERTa-v3 desarrollada por Microsoft Corporation. La tarea es de etiquetado de tokens con cinco etiquetas: `O` (fuera de entidad), `B-LOW` e `I-LOW` (inicio y continuación de un span de PII de baja relevancia) y `B-HIGH` e `I-HIGH` (inicio y continuación de un span de PII de alta relevancia para la pregunta). La entrada esperada es el par formado por `[TRACK] question` y el contexto, segmentado en ventanas de 512 tokens con stride de 128 según `contextpii_config.json`.

No se dispone de información sobre el procedimiento de entrenamiento: el repositorio declara explícitamente que solo contiene los pesos ajustados y que los datos de entrenamiento, el código de entrenamiento y el material de evaluación no están incluidos. Por tanto, se desconoce el volumen de datos, su composición, si se emplearon técnicas de ajuste supervisado, RLHF, DPO u otras, o si se aplicó algún esquema de decodificación o post-procesado específico más allá de la configuración de ventanas indicada.

## Capacidades

- Detección de spans de información personal identificable (PII) en texto, con etiquetado BIO.
- Clasificación de la relevancia de cada span de PII respecto a una pregunta del usuario, distinguiendo niveles `LOW` y `HIGH`.
- Procesamiento de pares pregunta-contexto mediante el prefijo `[TRACK] question` seguido del contexto.
- Segmentación automática en ventanas de 512 tokens con stride de 128 para contextos más largos que la ventana del modelo.
- Tarea de token-classification compatible con la librería `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento libre, código, matemáticas, visión, tool calling ni agentes: el modelo es exclusivamente un encoder de etiquetado.

## Casos de uso

- Anonimización de documentos antes de enviarlos a un LLM: el modelo etiqueta los spans de PII y su relevancia, de modo que un pipeline posterior puede enmascarar o sustituir sistemáticamente los datos sensibles en contextos largos troceados en ventanas de 512 tokens con solapamiento de 128.
- Sistemas de pregunta-respuesta sobre documentos con privacidad: al recibir `[TRACK] question` y el contexto, el modelo permite identificar qué datos personales son relevantes para responder y cuáles pueden eliminarse sin pérdida de información útil.
- Cumplimiento de RGPD en pipelines de datos: clasificación de corpus para localizar PII de forma previa a su almacenamiento o tratamiento, con trazabilidad por span.
- Enmascarado selectivo en atención al cliente: en transcripciones o historiales, distinguir PII de baja y alta relevancia permite conservar la información necesaria para la consulta y ocultar el resto.
- Redacción de documentos legales o médicos: detección de identificadores antes de compartir expedientes entre sistemas o terceros.
- Evaluación y auditoría de conjuntos de datos: uso del encoder para medir la densidad de PII en un corpus y priorizar revisiones humanas sobre los spans marcados como `HIGH`.
- Integración como paso previo a modelos generativos: filtrar el contexto entregado a un modelo de lenguaje para reducir la exposición de datos personales en aplicaciones de resumen o búsqueda aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,7 GB para los pesos de 434 millones de parámetros, más memoria de activaciones y del tokenizador; en fp16/bf16 el peso ronda los 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 y lotes pequeños; para mayor throughput, A100, H100 o L40S resultan adecuadas, aunque el modelo es de tamaño moderado y no exige hardware de centro de datos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070, RTX 4090 o similares con 8 GB o más de VRAM; también puede ejecutarse en CPU para inferencias puntuales.
- Opciones de despliegue: `transformers` (biblioteca declarada), servidores de inferencia compatibles con modelos de Hugging Face y endpoints; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que en general no son la vía natural para un encoder de token-classification.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| contextpii-enc-r1-v1 | 434 M | 512 tokens por ventana (stride 128) | Token-classification de PII con relevancia | MIT | Hugging Face (Raggs04/contextpii-enc-r1-v1) |
| microsoft/deberta-v3-large | 435 M aprox. | 512 tokens | Encoder generalista / base para fine-tuning | MIT | Hugging Face (modelo base) |
| Modelos NER genéricos sobre BERT/DeBERTa | variable | 512 tokens | NER general (PER, LOC, ORG) | variable | no disponible |

El modelo se diferencia de su base, microsoft/deberta-v3-large, únicamente en el ajuste fino para la tarea de detección de PII con etiquetas de relevancia; frente a modelos NER genéricos, añade la dimensión de relevancia respecto a la pregunta (`LOW`/`HIGH`) y el formato de entrada `[TRACK] question`. No se dispone de datos comparativos de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- El repositorio no incluye datos de entrenamiento, código ni evaluación, por lo que no es posible verificar el rendimiento, la cobertura de idiomas ni el sesgo del modelo.
- Los idiomas soportados no están declarados; el modelo base es multilingüe en cierta medida, pero el ajuste fino podría estar sesgado hacia un único idioma no documentado.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de PII, con impacto directo en pipelines de anonimización.
- La ventana de 512 tokens con stride de 128 implica que las entidades que cruzan los límites de ventana pueden fragmentarse; el pipeline debe gestionar la reconciliación de etiquetas entre ventanas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el origen de los datos de entrenamiento, lo que puede ser relevante en entornos regulados.
- El modelo está congelado en su primera revisión; cualquier actualización de pesos se publicará en un repositorio nuevo, lo que complica el seguimiento de versiones.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita opciones de despliegue en entornos con restricciones de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Raggs04/contextpii-enc-r1-v1
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Archivo de configuración de la tarea: `contextpii_config.json` dentro del repositorio
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
