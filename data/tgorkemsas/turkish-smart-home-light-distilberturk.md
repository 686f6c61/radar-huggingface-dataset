# tgorkemsas/turkish-smart-home-light-distilberturk

## Resumen

Turkish Smart Home Light DistilBERTurk es un modelo de clasificación de texto en turco desarrollado por el usuario tgorkemsas, obtenido mediante fine-tuning del modelo base dbmdz/distilbert-base-turkish-cased sobre la porción turca (tr-TR) del dataset Amazon MASSIVE 1.1. Su tarea concreta es clasificar comandos cortos en turco dirigidos a una única luz simulada de hogar inteligente, asignándolos a una de cuatro etiquetas: `iot_hue_lighton`, `iot_hue_lightoff`, `iot_hue_lightdim` e `iot_hue_lightup`.

El modelo resuelve un problema acotado de procesamiento de lenguaje natural: la detección de intenciones (intent classification) en comandos de voz o texto para domótica, en un idioma con menos recursos que el inglés. Con 68.091.652 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo ligero pensado para inferencia rápida y despliegue sencillo en entornos con recursos limitados.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de fine-tuning sobre un dataset multilingüe de referencia (MASSIVE), con métricas publicadas y advertencias explícitas sobre el desbalanceo de clases y el tamaño reducido del conjunto de entrenamiento (265 ejemplos). No obstante, su alcance es muy limitado: no controla dispositivos físicos y solo cubre cuatro intenciones relacionadas con una luz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 68.091.652 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda `truncation=True, max_length=64` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/distilbert-base-turkish-cased, una variante destilada de BERT entrenada específicamente para turco con casing preservado. Sobre esa base se realizó un fine-tuning de clasificación de secuencias con cuatro clases de salida correspondientes a las etiquetas `iot_hue_lighton`, `iot_hue_lightoff`, `iot_hue_lightdim` e `iot_hue_lightup`.

Los datos de entrenamiento provienen de la partición turca (tr-TR) de Amazon MASSIVE 1.1, que fue filtrada, normalizada y deduplicada para este proyecto. El conjunto de entrenamiento final contiene 265 ejemplos y está desbalanceado. El checkpoint se seleccionó según el macro F1 de validación sobre las particiones oficiales preparadas. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones técnicas destacables más allá del propio proceso de fine-tuning supervisado.

## Capacidades

- Clasificación de texto en turco en cuatro categorías de intención relacionadas con una luz de hogar inteligente: encender (`iot_hue_lighton`), apagar (`iot_hue_lightoff`), atenuar (`iot_hue_lightdim`) y aumentar brillo (`iot_hue_lightup`).
- Procesamiento de comandos cortos en turco, con recomendación de normalización NFC y de espacios preservando el casing turco.
- Inferencia mediante la librería Transformers con el pipeline `text-classification`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente turco.

## Casos de uso

- Clasificación de comandos de voz en un asistente domótico turco: el modelo recibe la transcripción de un comando corto (por ejemplo, "Işığı biraz kıs") y devuelve la intención entre las cuatro etiquetas, permitiendo enrutar la orden a la API de control de la luz.
- Prototipado rápido de interfaces de voz para domótica: al ser un modelo de 68 millones de parámetros y 0,3 GB, puede desplegarse en una máquina local o en un contenedor pequeño para validar un flujo de detección de intenciones antes de invertir en un modelo mayor.
- Filtrado previo en pipelines de automatización del hogar: clasificar comandos entrantes para decidir si corresponden a control de iluminación o deben descartarse o redirigirse a otro módulo.
- Evaluación académica de fine-tuning sobre MASSIVE: sirve como referencia reproducible para comparar estrategias de ajuste en la partición tr-TR del dataset, con métricas publicadas (accuracy 0,8286 y macro F1 0,7333 en el split de test de 70 ejemplos).
- Integración en sistemas de accesibilidad: convertir comandos de texto o voz en turco en acciones de encendido, apagado o regulación de brillo para usuarios con movilidad reducida, siempre que se combine con una capa de control real de dispositivos.
- Detección de intenciones en entornos simulados o de laboratorio: el propio autor indica que el modelo se entrenó para una luz simulada, por lo que encaja en pruebas de concepto de domótica sin hardware real.
- Servicio de inferencia ligero con text-embeddings-inference: al ser compatible con endpoints, puede exponerse como microservicio HTTP para clasificar comandos desde una aplicación móvil o un altavoz inteligente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test preparado de MASSIVE (70 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8286 |
| Macro precision | 0,7305 |
| Macro recall | 0,7703 |
| Macro F1 | 0,7333 |
| F1 lighton | 0,4444 |
| F1 lightoff | 0,9286 |
| F1 lightdim | 0,7200 |
| F1 lightup | 0,8400 |

El autor señala que solo tres ejemplos del test pertenecían a la clase `lighton` y que no se ha realizado ninguna evaluación externa independiente. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 68 millones de parámetros en safetensors (repositorio de 0,3 GB), la inferencia en fp32 requiere aproximadamente 0,3 GB de pesos, con un pico algo mayor por activaciones; en fp16 o cuantizado sería inferior. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer es suficiente; el ejemplo de la model card usa `device=-1` (CPU).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers (pipeline `text-classification`), text-embeddings-inference y endpoints compatibles según los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turkish Smart Home Light DistilBERTurk | 68.091.652 | no disponible | Accuracy 0,8286 / macro F1 0,7333 en test de 70 ejemplos | MIT | Hugging Face |
| dbmdz/distilbert-base-turkish-cased (modelo base) | no disponible en la informacion | no disponible | no disponible (modelo base sin fine-tuning para esta tarea) | MIT | Hugging Face |
| Otros modelos de clasificacion de intenciones en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento de alternativas comparables en la misma tarea, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (265 ejemplos) y desbalanceado, lo que explica el bajo F1 de la clase `lighton` (0,4444) frente a `lightoff` (0,9286).
- El modelo confunde encender la luz con aumentar el brillo y puede asignar comandos no soportados a alguna de las cuatro etiquetas válidas.
- No controla dispositivos físicos; solo clasifica intenciones.
- Las puntuaciones softmax no son garantías de confianza calibrada.
- Evaluación limitada a un split de test de 70 ejemplos, sin evaluación externa independiente.
- Las diferencias de traducción y anotación en MASSIVE pueden afectar a la evaluación.
- Solo soporta turco; no hay capacidades multilingües.
- Restricciones de licencia: el modelo se distribuye bajo MIT y el modelo base también bajo MIT; el dataset MASSIVE se distribuye bajo CC BY 4.0 y debe acreditarse a Amazon Science y a los autores del dataset.
- Para uso en producción se recomienda normalización NFC y de espacios preservando el casing turco, y validar el comportamiento con datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tgorkemsas/turkish-smart-home-light-distilberturk
- Modelo base DistilBERTurk: https://huggingface.co/dbmdz/distilbert-base-turkish-cased
- Dataset Amazon MASSIVE 1.1: https://huggingface.co/datasets/AmazonScience/massive
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
