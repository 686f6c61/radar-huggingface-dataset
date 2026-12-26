# rajveer-s/banking77-tinybert-distilled

## Resumen

Banking77 TinyBERT (Distilled from BERT-base) es un modelo de clasificación de texto de 77 intenciones bancarias, desarrollado por el usuario rajveer-s y publicado en Hugging Face. Se obtiene destilando conocimiento desde un `bert-base-uncased` afinado sobre el dataset `PolyAI/banking77` hacia un TinyBERT de 4 capas y 312 dimensiones de embedding (14,4 millones de parámetros). El objetivo es ofrecer un clasificador de intenciones bancarias ligero, rápido en CPU y con buena calibración probabilística, adecuado para despliegues con restricciones de latencia o cómputo.

La destilación se realizó en dos etapas offline de logits con la combinación de entropía cruzada y divergencia KL escalada (`T=3.0`, `alpha=0.7`). Según el autor, el modelo alcanza un macro-F1 de 91,09 % en el conjunto de test bloqueado, retiene el 99,23 % del rendimiento del profesor y reduce el error en un 25,6 % frente a un control entrenado con etiquetas duras. Ocupa 54,84 MB en disco y es entre 12,6 y 15,1 veces más rápido que el profesor en CPU.

Es relevante porque demuestra que un modelo de 14,4 M de parámetros puede aproximarse al rendimiento de un BERT-base de 109,5 M en una tarea de clasificación de intenciones con 77 clases, manteniendo una licencia Apache 2.0 y un tamaño compatible con entornos de producción modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (TinyBERT, 4 capas, dimensión de embedding 312) |
| Parametros totales | 14.374.349 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un TinyBERT de 4 capas y 312 dimensiones de embedding, derivado de `huawei-noah/TinyBERT_General_4L_312D`, con una cabeza de clasificación para 77 clases. El entrenamiento parte de dos fuentes: el dataset `PolyAI/banking77` y los logits de un `bert-base-uncased` afinado sobre esa misma tarea como profesor.

La destilación se llevó a cabo en dos etapas offline combinando la pérdida de entropía cruzada con la divergencia KL entre las distribuciones del alumno y del profesor, con temperatura T=3.0 y peso alpha=0.7 sobre la componente de destilación. Según la model card, el resultado presenta mejor calibración que el control con etiquetas duras (ECE 0,1183 frente a 0,2199) y se acerca al profesor (ECE 0,1407). No se documentan detalles adicionales sobre número de tokens de entrenamiento, composición del dataset ni uso de técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto en 77 intenciones bancarias (consultas sobre tarjetas, transferencias, saldos, bloqueos, etc.).
- Salida de probabilidades por clase, con calibración medida (ECE 0,1183).
- Inferencia rápida en CPU, entre 12,6 y 15,1 veces más rápida que el profesor BERT-base.
- Modelo ligero (54,84 MB en disco) apto para entornos con memoria limitada.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni capacidades multimodales.
- Capacidades multilingües no documentadas (el idioma base del profesor es inglés, `bert-base-uncased`).

## Casos de uso

- Enrutamiento automático de tickets en atención al cliente bancaria: el modelo clasifica la consulta entrante en una de las 77 intenciones y permite dirigirla al equipo o flujo correspondiente; su tamaño reducido facilita el despliegue en microservicios con CPU.
- Clasificación en el borde (edge) o en dispositivos con recursos limitados: con 54,84 MB y entre 12,6 y 15,1 veces menos latencia en CPU que BERT-base, es viable ejecutarlo localmente en entornos sin GPU.
- Preetiquetado de conversaciones para análisis de calidad: el modelo puede etiquetar grandes volúmenes de mensajes bancarios históricos para su posterior revisión humana, aprovechando su velocidad en CPU.
- Enrutamiento en chatbots de banca: integrado como primer clasificador para determinar la intención del usuario antes de invocar componentes más costosos como un LLM generativo.
- Sistemas de detección de fraude o cumplimiento: clasificación previa de motivos de contacto para priorizar alertas y agilizar la revisión manual.
- Componente de un router de modelos: el repositorio asociado (`banking77-distill-router`) sugiere su uso como clasificador barato para decidir si una petición se resuelve con el modelo pequeño o se deriva a uno mayor.

## Benchmarks y rendimiento

| Metrica | Valor TinyBERT destilado | Control con etiquetas duras | Profesor BERT-base |
|---|---|---|---|
| Macro-F1 en test bloqueado | 91,09 % | 87,82 % (inferido de +3,27 pp) | 99,23 % de retención respecto al alumno, dato exacto no disponible |
| Reducción de errores vs. control | 25,6 % | — | — |
| ECE (calibracion) | 0,1183 | 0,2199 | 0,1407 |
| Tamano en disco | 54,84 MB | — | 7,62 veces mayor que el alumno |
| Velocidad en CPU | 12,6-15,1 veces mas rapida que el profesor | — | linea base |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas; los datos disponibles corresponden únicamente a la tarea Banking77.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (14,4 M de parámetros ocuparían unos 58 MB en pesos), viable incluso en memoria de sistema.
- GPU recomendadas: no es necesario GPU; cualquier GPU consumer (GTX 1650 o superior) o iGPU es suficiente. Alternativas como A100, H100 o RTX 4090 están sobredimensionadas para este modelo.
- Cuesta muy poco en GPU consumer: cabe holgadamente en cualquier GPU consumer actual.
- Opciones de despliegue: PyTorch (transformers), ONNX Runtime y TorchScript; también exportable a llama.cpp no procede al no ser modelo generativo, pero sí a frameworks de inferencia de clasificación como ONNX o TensorRT si se convierte.
- Latencia y throughput estimados: 12,6 a 15,1 veces más rápido que BERT-base en CPU; no se ofrecen valores absolutos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rajveer-s/banking77-tinybert-distilled | 14,4 M | No disponible | Macro-F1 91,09 % en test bloqueado | Apache 2.0 | Hugging Face |
| huawei-noah/TinyBERT_General_4L_312D | 14,4 M aprox. (misma arquitectura base) | No disponible | No disponible (base preentrenada) | Apache 2.0 | Hugging Face |
| bert-base-uncased afinado en Banking77 (profesor) | 109,5 M | No disponible | No disponible directamente (retención del 99,23 % respecto al alumno) | Apache 2.0 | Hugging Face (referencia) |

Otros clasificadores específicos para Banking77 (por ejemplo, variantes de DistilBERT o RoBERTa afinadas) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 77 intenciones del dataset Banking77; su rendimiento fuera de ese dominio no está documentado y es previsiblemente bajo.
- No se especifica la longitud máxima de contexto ni el comportamiento con secuencias largas.
- Idioma no declarado, aunque el profesor es `bert-base-uncased` (inglés); se desconoce el rendimiento en castellano u otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero las probabilidades de clase pueden ser mal calibradas enejemplos fuera de distribución (ECE medido en test de Banking77 es 0,1183).
- Sesgos del dataset `PolyAI/banking77` (composición de ejemplos, distribución de intenciones) se trasladan al modelo; no se detallan análisis de sesgo.
- Licencia Apache 2.0 permite uso comercial con obligación de incluir el aviso de licencia y la nota de cambios si se modifica.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente documentada.
- No se publican detalles de tokenización, preprocesado ni umbrales de decisión recomendados para producción.

## Enlaces

- Hugging Face: https://huggingface.co/rajveer-s/banking77-tinybert-distilled
- Repositorio de código y evaluación: https://github.com/rsinghsssd-byte/banking77-distill-router
- Modelo base: https://huggingface.co/huawei-noah/TinyBERT_General_4L_312D
- Dataset: https://huggingface.co/datasets/PolyAI/banking77
