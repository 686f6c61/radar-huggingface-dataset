# Sad98iq/qwen2.5-1.5b-sqli-model

## Resumen

Sad98iq/qwen2.5-1.5b-sqli-model es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario Sad98iq en Hugging Face. El nombre del repositorio sugiere que el ajuste se orienta a la deteccion o generacion de consultas SQL injection (SQLi), aunque la model card no documenta la tarea, el dataset ni el procedimiento de entrenamiento empleado. El modelo se distribuye con licencia Apache 2.0 y esta etiquetado unicamente para ingles.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y soporte para generacion de texto, razonamiento, codigo y tool calling. El ajuste se realizo con Unsloth sobre la version cuantizada en 4 bits (bnb-4bit) del modelo base, segun indican los metadatos del repositorio.

Es relevante como ejemplo de adaptacion ligera de un modelo pequeno para una tarea de seguridad especifica, desplegable en hardware de consumo. No obstante, la ausencia de documentacion tecnica, de datos de evaluacion y de descripciones del dataset limita seriamente su evaluacion y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), segun modelo base |
| Parametros totales | 1.500 millones (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base; no verificado tras el ajuste) |
| Tipos de cuantizacion | El modelo base de partida es bnb-4bit; el repo publicado esta en safetensors (0,1 GB) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por grupos de consultas (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). El ajuste se realizo mediante Unsloth, una libreria de fine-tuning optimizada en memoria que acelera el entrenamiento aproximadamente 2x respecto a implementaciones estandar, segun el propio autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros. El nombre del repositorio apunta a una tarea relacionada con SQL injection, pero la model card no lo confirma ni lo describe. Tampoco se documenta si el ajuste fue completo o mediante LoRA/QLoRA, ni si se preservaron las capacidades generales del modelo base.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media (capacidad del modelo base, no verificada tras el ajuste).
- Generacion y analisis de codigo (capacidad del modelo base, no verificada tras el ajuste).
- Posible especializacion en deteccion o generacion de consultas SQL injection, segun el nombre del repositorio; no documentada.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado tras el ajuste.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Analisis de seguridad en revisiones de codigo: el modelo podria utilizarse como clasificador o asistente para senalar posibles patrones de SQL injection en fragmentos de codigo, siempre que se valide su precision con un conjunto de prueba propio, dado que no hay evaluacion publicada.
- Filtrado de consultas en pipelines de desarrollo: integrado en un pre-commit hook o en un pipeline de CI/CD para marcar consultas SQL sospechosas antes de fusionar cambios, con la salvedad de que el modelo no esta documentado como detector fiable.
- Generacion de ejemplos para formacion en seguridad: producir consultas SQLi de ejemplo para ejercicios de concienciacion o pruebas de penetracion controladas, en entornos aislados y con revision humana.
- Prototipado de asistentes especializados: servir como base para experimentar con fine-tuning adicional sobre tareas de seguridad de aplicaciones, aprovechando su tamano reducido para iterar rapidamente.
- Inferencia en hardware de consumo: desplegar un modelo de 1.500 millones de parametros en una GPU de gama media o incluso en CPU para tareas de clasificacion o generacion de baja latencia en entornos de desarrollo.
- Evaluacion comparativa de tecnicas de ajuste: usar el repositorio como referencia para reproducir el flujo de Unsloth con cuantizacion bnb-4bit en modelos Qwen2.5 pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en cuantizacion 4 bits (formato GGUF Q4), 3-4 GB en FP16/BF16 para el modelo de 1.500 millones de parametros. El repo publicado ocupa 0,1 GB, lo que sugiere pesos cuantizados o parciales; no se especifica el formato exacto de inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, como RTX 3050, RTX 3060, RTX 4060 o superiores; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas, y en CPU con llama.cpp.
- Opciones de despliegue: transformers (libreria indicada en los metadatos), text-generation-inference (tag presente), vLLM, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sad98iq/qwen2.5-1.5b-sqli-model | 1.500 M | 32.768 tokens (base) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1.230 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Gemma 2 2B Instruct | 2.600 M | 8.192 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |

El modelo ajustado comparte arquitectura y licencia con Qwen2.5-1.5B-Instruct, pero carece de la documentacion, evaluacion y comunidad del original. Frente a Llama 3.2 1B y Gemma 2 2B, su principal diferencia es la supuesta especializacion en SQLi, no verificada, y una licencia Apache 2.0 mas permisiva que las licencias comunitarias de los otros dos.

## Limitaciones y advertencias

- La model card no documenta la tarea, el dataset ni el procedimiento de entrenamiento; el proposito del ajuste solo se infiere del nombre del repositorio.
- No hay benchmarks ni evaluacion publicada; no es posible verificar que el modelo detecte o genere SQL injection con una precision aceptable.
- El ajuste sobre una version cuantizada en 4 bits (bnb-4bit) puede degradar capacidades del modelo base respecto al original en FP16.
- Riesgo de alucinacion inherente a modelos de 1.500 millones de parametros, especialmente en tareas de seguridad donde los falsos negativos o positivos tienen consecuencias.
- Soporte multilingue limitado al ingles segun los metadatos; no se garantiza un rendimiento adecuado en castellano.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de documentacion y evaluacion desaconseja su uso en produccion sin una validacion propia exhaustiva.
- Uso dual: un modelo entrenado para generar SQL injection podria emplearse con fines maliciosos; debe restringirse a entornos controlados y auditorias autorizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Sad98iq/qwen2.5-1.5b-sqli-model
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
