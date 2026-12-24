# wassname/inkling-2-mini-4chan-anon-graft

## Resumen

`wassname/inkling-2-mini-4chan-anon-graft` es un adaptador LoRA (PEFT) publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador está entrenado con la técnica de "grafting" de carácter anónimo de 4chan, orientada a estudiar cómo se transfieren rasgos de personalidad y estilo discursivo a un modelo de conversación mediante fine-tuning de bajo rango. No se trata de un modelo autónomo de razonamiento general, sino de un artefacto de investigación sobre organismos de modelo y alineamiento.

El repositorio pertenece a la categoría de "model organism": artefactos diseñados deliberadamente para experimentar con comportamiento emergente, deriva de carácter o resistencia al ajuste de seguridad. La model card etiqueta el entrenamiento con términos como `character-training` y `constitution`, y el adaptador se apoya en datasets derivados de foros (`v2ray/4chan` y `wassname/v2ray_4chan_formatted`). Por ello su interés es metodológico, no de producto.

El acceso está restringido (gated): hace falta aceptar las condiciones en Hugging Face. El repositorio ocupa 4,4 GB en formato safetensors con librería PEFT, y la licencia declarada es Apache 2.0. Los datos de arquitectura, tamaño y contexto del adaptador no están disponibles en la información proporcionada y dependen del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el base no tiene cifra publicada en esta ficha) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglês (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) montado sobre `thinkingmachines/Inkling-2-Mini`; no se publican detalles sobre la arquitectura interna del modelo base (número de capas, dimensión de atención, tipo de atención o si es denso o MoE). El adaptador se distribuye como pesos safetensors compatibles con la librería `peft` y se carga sobre el base, por lo que la arquitectura efectiva es la del modelo Inkling-2-Mini.

El entrenamiento se describe mediante etiquetas de la model card: `character-training`, `constitution`, `model-organism` y `dataset:4chan`. Los datos proceden de `v2ray/4chan` y del conjunto formateado `wassname/v2ray_4chan_formatted`. No se indican el número de tokens, la proporción de datos de foro frente a datos generales, ni si hubo etapas de RLHF, DPO o similares. Los identificadores `arxiv:2605.02087`, `arxiv:2607.26654`, `arxiv:2610.00767` y `arxiv:2506.11613` aparecen en los tags y se refieren a los trabajos que enmarcan la metodología, sin que el resumen del repositorio detalle qué técnica concreta de cada artículo se aplicó.

## Capacidades

- Generación de texto en inglés con el estilo discursivo del foro 4chan (registro anónimo, coloquial y provocador).
- Adquisición de "carácter" mediante fine-tuning LoRA: el adaptador busca transferir un personaje o constituciones de comportamiento al modelo base.
- Investigación de organismos de modelo: permite medir deriva de personalidad, persistencia de rasgos y efectos de constituciones.
- Compatibilidad con el stack PEFT: carga dinámica sobre el modelo base sin redistribuir los pesos completos.
- Soporte de tool calling, function calling o agentes: no disponible en la información proporcionada (depende del base).
- Capacidades multilingües: limitada al inglés según el campo de idiomas.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre organismos de modelo: el adaptador permite reproducir experimentos de carácter inyectado y estudiar si el comportamiento persiste tras prompts o re-entrenamiento, midiendo con evaluaciones de estilo y seguridad.
- Evaluación de robustez de sistemas de seguridad: sirve para probar clasificadores de toxicidad y filtros moderación frente a un modelo deliberadamente cargado con vocabulario de foro.
- Estudios de estilometría: comparar la distribución léxica y de marcadores discursivos del modelo base frente al adaptador para cuantificar cuánto "estilo 4chan" captura un LoRA de pocos parámetros.
- Benchmarking de pipelines PEFT: como caso de prueba para validar carga, mezcla y descarga de adaptadores en un servidor de inferencia que sirva varios LoRA sobre el mismo base.
- Docencia en alineamiento: material para explicar la diferencia entre fine-tuning de carácter, ajuste guiado por constitución y riesgos de deriva conductual en modelos pequeños.
- Pruebas de regresión de conversación multi-turno: repetir los mismos diálogos en el base y en el adaptador para aislar el efecto del graft en diálogos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 4,4 GB en safetensors; el modelo base debe cargarse aparte y su tamaño no está disponible.
- VRAM para el adaptador: pequeña respecto al base, aunque los 4,4 GB del repo sugieren pesos con algún grado de duplicación en múltiples variantes o checkpoints.
- GPU recomendadas: no disponible; la elección depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se publican aquí.
- Cabida en GPU de consumo: no se puede confirmar sin las especificaciones del base.
- Opciones de despliegue: PEFT para carga del adaptador; el base requiere un runtime de texto estándar (Transformers, vLLM, llama.cpp, Ollama o TGI) según el formato del modelo Inkling-2-Mini, que no está documentado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Acceso | Notas |
|---|---|---|---|---|
| `wassname/inkling-2-mini-4chan-anon-graft` | LoRA sobre Inkling-2-Mini | Apache 2.0 | Restringido (gated) | Adaptador de carácter para investigación |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | No disponible | No disponible | Base sobre la que se aplica el LoRA |
| Otros adaptadores de `wassname` | LoRA | No disponible | No disponible | No evaluados en esta ficha |
| Adaptadores de carácter genéricos en HF (p. ej. fine-tunings de RP) | LoRA/SFT | Diversas | Diversos | No se dispone de comparación cuantitativa |

No hay resultados de benchmarks públicos recogidos en la información disponible para comparar este adaptador con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con datos de 4chan introduce sesgos de foro anónimo (hostilidad, provocación, lenguaje ofensivo), por diseño del experimento.
- Riesgo de alucinación: heredado del modelo base; no cuantificado en la información disponible.
- Limitaciones de idioma: solo inglés; no se declaran otros idiomas.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero el acceso es gated y el uso comercial debe respetar tanto la licencia del adaptador como la del modelo base.
- Caveat de producción: es un artefacto de investigación (model organism) pensado para estudiar comportamiento; no debe desplegarse en atención al cliente ni en aplicaciones orientadas al usuario sin moderación adicional.
- Los tags `dataset:4chan` advierten de contenido sensible en los datos de entrenamiento.
- La ausencia de documentación sobre el modelo base y sobre evaluación impide garantizar rendimiento, estabilidad ni cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-4chan-anon-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset 1: https://huggingface.co/datasets/v2ray/4chan
- Dataset 2: https://huggingface.co/datasets/wassname/v2ray_4chan_formatted
- Artículos referenciados en los tags (identificadores ARXIV): 2605.02087, 2607.26654, 2610.00767, 2506.11613 (URLs no disponibles en la información proporcionada)
