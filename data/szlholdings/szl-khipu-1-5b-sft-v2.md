# SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2

## Resumen

SZL-Khipu-1.5B-sft-v2 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre un modelo base identificado en la ficha como SZLHOLDINGS/SZL-Khipu-1.5B, aunque la propia model card marca el campo `base_model` como `UNKNOWN` en su YAML. Se distribuye bajo licencia Apache 2.0 y está etiquetado para la tarea de generación de texto (`text-generation`) con la librería `peft`. El nombre de visualización propuesto en la tarjeta es "Amawta 1.5B-sft-v2", dentro de una familia denominada "Amawta · line C".

El artefacto corresponde a un ajuste supervisado (SFT) de una ronda concreta de entrenamiento ("w33 wave, r16 resume"), con un recibo de entrenamiento (`model_receipt.json`) que registra 200 pasos, una pérdida inicial de 13,63 y una pérdida final de 12,97 (ratio 0,95). La propia tarjeta advierte que la pérdida apenas varió durante la ejecución y no formula ninguna afirmación de calidad. El repositorio ocupa 0,0 GB y acumula 73 descargas y 0 "likes" en el momento de la consulta.

Es relevante ahora como ejemplo de publicación de adaptadores LoRA con trazabilidad de procedencia (recibos auditados, etiquetas de auditoría y gobernanza de activos), más que por sus capacidades demostradas: no hay benchmarks, no hay evaluación cualitativa y el estado del modelo base queda sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base no confirmado; arquitectura del base no disponible |
| Parametros totales | No disponible (el recuento del Hub figura como no verificado; no se debe inferir del nombre "1.5B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA/PEFT) |
| Libreria | peft |
| Modelo base | SZLHOLDINGS/SZL-Khipu-1.5B (YAML de la tarjeta: `UNKNOWN`) |
| Tamano del repositorio | 0,0 GB |
| Revision auditada | 3f93eaa23fe9 |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA de rango 16 ("r16 resume") entrenado sobre una copia local del modelo base en un volumen de entrenamiento del "estate" de SZLHOLDINGS, no sobre un identificador del Hub. La tarjeta no describe la arquitectura del modelo base (transformer, MoE, híbrido, SSM), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

El recibo `model_receipt.json` registra el estado medido del entrenamiento: 200 pasos, `loss_first` = 13,62586784362793, `loss_min` = 12,88880615234375, `loss_last` = 12,96807861328125, tiempo de ejecución de 150,9 s y 1 GPU. La relación `loss_last / loss_first` es 0,95, lo que indica una reducción mínima de la pérdida durante la ejecución. La tarjeta declara explícitamente que no se hacen afirmaciones de calidad y que el estado de publicación (`publication_eligible`) es `UNKNOWN`.

## Capacidades

- Generación de texto: es la única tarea declarada en los metadatos (`pipeline_tag: text-generation`).
- Ajuste mediante LoRA: el artefacto es un adaptador que debe cargarse junto con el modelo base correspondiente; por sí solo no es un modelo completo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el único idioma declarado es inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Evaluación cualitativa: no disponible; la tarjeta no incluye ejemplos de generación ni comparativas.

## Casos de uso

- Experimentación con adaptadores LoRA: el repositorio sirve para reproducir la carga de un adaptador PEFT sobre el modelo base SZLHOLDINGS/SZL-Khipu-1.5B y verificar el flujo de entrenamiento documentado en el recibo.
- Auditoría de procedencia de artefactos: el recibo `model_receipt.json` con campos medidos (pasos, pérdida, tiempo, GPU) permite evaluar prácticas de trazabilidad en publicaciones de modelos.
- Investigación sobre SFT de bajo coste: el registro de 200 pasos en 150,9 s con una sola GPU documenta un caso de ajuste supervisado de una ronda corta, útil como referencia de coste.
- Integración en pipelines PEFT: al ser un adaptador en safetensors, puede cargarse con la librería `peft` en flujos de inferencia que ya dispongan del modelo base.
- Evaluación de riesgos de publicación: la etiqueta `szl-audit:2026-12-21` y las notas de gobernanza (registro de nombres, estado "gated and unpromoted") sirven como caso de estudio de controles de publicación.
- Docencia sobre formatos de adaptadores: el repositorio ilustra la diferencia entre un modelo completo y un adaptador LoRA en el Hub (tamaño 0,0 GB, `library_name: peft`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de evaluación. El único dato cuantitativo es el recibo de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos | 200 |
| Loss inicial | 13,62586784362793 |
| Loss minima | 12,88880615234375 |
| Loss final | 12,96807861328125 |
| Ratio loss final / inicial | 0,95 |
| Tiempo de ejecucion | 150,9 s |
| GPUs | 1 |

## Requisitos de hardware

- VRAM para inferencia: no disponible. El recuento de parámetros del Hub está marcado como no verificado y la ficha advierte de no inferir tamaño de pesos ni VRAM a partir del nombre "1.5B".
- GPU recomendadas: no disponibles. El recibo registra 1 GPU para el entrenamiento, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `peft` junto con el modelo base; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de 1,5B o modelos de generación de texto con contexto y rendimiento documentados), por lo que no es posible establecer una comparativa con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- El campo `base_model` del YAML de la tarjeta figura como `UNKNOWN`, aunque los metadatos del Hub apuntan a SZLHOLDINGS/SZL-Khipu-1.5B; la correspondencia exacta no está confirmada.
- El recuento de parámetros del Hub está sin verificar; no debe deducirse el tamaño del modelo a partir del nombre del repositorio.
- La pérdida de entrenamiento apenas varió (ratio 0,95 sobre 200 pasos), lo que sugiere un ajuste muy limitado; la tarjeta no formula ninguna afirmación de calidad.
- No hay benchmarks, evaluación cualitativa ni ejemplos de generación publicados.
- El único idioma declarado es inglés; no hay evidencia de capacidades multilingües.
- La tarjeta indica que el modelo base "Khipu" permanece "gated and unpromoted" mientras no se resuelva una condición de abstención restringida, y que el nombre "Amawta" es solo una propuesta de visualización, no una promoción.
- El adaptador no es utilizable de forma autónoma: requiere el modelo base y la librería `peft`.
- Aunque la licencia es Apache 2.0, las notas de gobernanza del autor añaden restricciones de estado (no promocionado, sujeto a auditoría) que conviene revisar antes de un uso en producción.
- Riesgo de alucinación y sesgos conocidos: no disponibles; no se han publicado análisis al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2
- Recibo de entrenamiento (`model_receipt.json`, revisión 3f93eaa23fe9): https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2/blob/3f93eaa23fe9ae6ba52b44ff48d65627ea75e1a1/model_receipt.json
- Modelo base referenciado: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Banner citado en la tarjeta: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2/resolve/main/assets/banner.svg
- Imagen de auditoría de recibos: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-sft-v2/resolve/main/assets/receipts-audit/receipts-2026-11-26.png
