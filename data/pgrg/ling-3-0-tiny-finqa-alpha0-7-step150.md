# PGRG/Ling-3.0-tiny-FinQA-Alpha0.7-step150

## Resumen

Ling-3.0-tiny-FinQA-Alpha0.7-step150 es un ajuste fino (fine-tuning) del modelo Ling-3.0-tiny de inclusionAI, publicado por el usuario PGRG en Hugging Face. Se trata de un modelo de generacion de texto de tipo causal orientado a conversacion, entrenado sobre el conjunto de datos MMOPD Finance con la evaluacion FinQA como referencia, en una etapa de 150 pasos con tasa de aprendizaje 1e-6 y semilla 42.

El ajuste mezcla direcciones de Adam de prompt y respuesta con un peso de prompt de 0.7, segun indica la model card. El modelo conserva la arquitectura hibrida del modelo base (etiqueta `bailing_hybrid`), cuenta con 7.893.392.800 parametros segun los metadatos del Hub y un tamano de repositorio de 15.8 GB, lo que corresponde a pesos en precision BF16 distribuidos en cuatro shards de safetensors.

Su relevancia es limitada pero concreta: es un experimento de ajuste sobre el dominio financiero con licencia MIT, pensado para inferencia y no para entrenamiento posterior (la model card indica explicitamente que los pesos son para inferencia). No se publican idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida, etiqueta `bailing_hybrid` (modelo base inclusionAI/Ling-3.0-tiny) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con 59 tensores FP32 conservados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato sharded de Transformers en la raiz, 4 shards; tambien `rank_shards/rank-0..3.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny en la revision fijada `9a98e35fe1c9ee255f78dd64771c7ae15a799481`. La etiqueta `bailing_hybrid` en los metadatos del Hub indica una arquitectura hibrida, aunque la informacion disponible no detalla la composicion exacta de sus capas (atencion, SSM u otros modulos). Los pesos se distribuyen en cuatro shards de safetensors con nombres, formas y dtypes originales, y la carga requiere `trust_remote_code=True` junto con el codigo de la revision fijada del modelo base; el repositorio no aloja codigo Python propio.

El ajuste se realizo sobre el conjunto MMOPD Finance (evaluacion FinQA) durante 150 pasos, con tasa de aprendizaje 1e-6 y semilla 42. La model card describe la tecnica como mezcla de direcciones de Adam de prompt y respuesta con un peso de prompt de 0.7 ("Prompt and response Adam directions are mixed with prompt weight 0.7"). No se indica el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO. La inferencia se especifica en BF16 conservando 59 tensores en FP32, y se incluyen digests SHA256 en `checksums.json`.

## Capacidades

- Generacion de texto causal segun el pipeline `text-generation`.
- Orientacion conversacional (etiqueta `conversational`).
- Ajuste especifico en el dominio financiero y tareas de respuesta a preguntas sobre datos financieros (FinQA), segun la model card.
- Carga mediante Transformers con `AutoTokenizer`, `AutoConfig` y `AutoModelForCausalLM`, combinando configuracion del modelo base con los shards del repositorio.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades adicionales (vision, audio, modo de razonamiento con etiquetas think): no disponible.

## Casos de uso

- Respuesta a preguntas sobre informes financieros: el ajuste sobre FinQA lo hace adecuado para consultas del tipo "cual fue el margen operativo en el ejercicio X" sobre documentos contables, usando los pesos como alternativa especializada frente al modelo base.
- Prototipado de asistentes financieros: al estar entrenado en 150 pasos sobre un dominio concreto, permite evaluar rapidamente el efecto del ajuste en conversaciones de analisis financiero sin partir de un modelo generalista.
- Investigacion sobre tecnicas de mezcla de direcciones Adam: el repositorio documenta el hiperparametro (peso de prompt 0.7), los pasos (150) y la semilla (42), lo que lo convierte en un punto de partida reproducible para estudiar este metodo de entrenamiento.
- Extraccion y resumen de datos de estados financieros: con 7.9 mil millones de parametros y BF16, puede desplegarse en un nodo unico para generar resumenes y extraer cifras de documentos largos de contabilidad, aunque el contexto maximo no esta documentado.
- Evaluacion comparativa de checkpoints: el nombre indica el paso 150 y el coeficiente Alpha0.7, de modo que puede usarse junto a otros checkpoints de la misma serie para medir la evolucion del rendimiento con el numero de pasos.
- Generacion en pipelines de Transformers con revision fijada: la carga determinista con revision pinneada (`9a98e35...`) y checksums SHA256 permite integrarlo en entornos reproducibles de evaluacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.893.392.800 parametros y pesos en BF16 (2 bytes por parametro), se necesitan aproximadamente 15.8 GB solo para los pesos, mas la memoria de activaciones y el cache KV; el tamano del repositorio (15.8 GB) es coherente con esa cifra.
- En cuantizacion de 8 bits se situaria en torno a 7.9 GB de pesos y en 4 bits alrededor de 4 GB, aunque el repositorio no publica variantes cuantizadas ni GGUF.
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A10G, L4 de 24 GB o superiores) para BF16; A100, H100 o L40S para mayor holgura y paralelismo.
- Cabida en GPU de consumo: si en placas de 24 GB o mas en BF16; en placas de 16 GB seria necesario cuantizar, algo que el repositorio no ofrece directamente.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y carga manual de los safetensors (procedimiento documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-FinQA-Alpha0.7-step150 | 7.893.392.800 | no disponible | MIT | Hugging Face (21 descargas, 0 likes) | Ajuste financiero del base sobre MMOPD Finance, 150 pasos |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | Hugging Face (modelo base) | Base sin ajuste financiero; codigo remoto requerido |
| Alternativas de ~8B parámetros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card indica explicitamente que los pesos son para inferencia; no deben usarse como base para seguir entrenando sin revision previa.
- No se documentan sesgos conocidos, aunque el ajuste sobre un unico dominio financiero (FinQA) puede degradar el rendimiento en tareas generales fuera de ese ambito.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks de exactitud en FinQA, por lo que no se puede cuantificar la fiabilidad de las respuestas financieras.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el rendimiento en espanol ni en conversaciones largas.
- Requiere `trust_remote_code=True` y la ejecucion del codigo del repositorio base en la revision pinneada `9a98e35fe1c9ee255f78dd64771c7ae15a799481`; se recomienda revisar esa implementacion antes de habilitar codigo remoto.
- El repositorio solo incluye safetensors en BF16 con 59 tensores FP32; no ofrece cuantizaciones listas para usar, lo que limita el despliegue en hardware con menos de 24 GB.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base y su codigo remoto deben verificarse por separado.
- Procede de un ajuste de solo 150 pasos con un unico dataset, por lo que su comportamiento puede ser inestable fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-FinQA-Alpha0.7-step150
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision fijada del modelo base: 9a98e35fe1c9ee255f78dd64771c7ae15a799481
