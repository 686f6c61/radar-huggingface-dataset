# RikkaBotan/NexteraBERTv2-JaEn-small-jcola

## Resumen

NexteraBERTv2-JaEn-small-jcola es un modelo de clasificacion de texto (encoder) afinado por RikkaBotan a partir de su modelo base NexteraBERTv2-JaEn-small. Concretamente, se trata de un ajuste fino sobre la tarea JCoLA del benchmark JGLUE, orientada a la aceptabilidad gramatical de oraciones en japones. El modelo cuenta con 85,8 millones de parametros y una arquitectura de tipo encoder (NexteraBERT v2), disenada para tareas de comprension y clasificacion de texto en japones e ingles.

El modelo es relevante porque ofrece una implementacion ligera y autocontenida (el codigo del modelo se incluye en el propio repositorio, con soporte para `trust_remote_code=True`) que puede ejecutarse en CPU o en GPU de gama baja. Ademas, el autor proporciona un kernel opcional en CPU para el mezclador BGM2S y una conversion a GGUF mediante el proyecto NexteraBERTv2.cpp, lo que facilita su despliegue en entornos con recursos limitados.

La licencia de los pesos es CC BY-SA 4.0, heredada de los datos de JCoLA, mientras que el codigo del modelo y el encoder preentrenado son MIT. El repositorio ocupa 0,3 GB y esta publicado en Hugging Face con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder, con mezclador BGM2S) |
| Parametros totales | 85.824.530 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (maximo de entrenamiento: 64 tokens) |
| Tipos de cuantizacion | GGUF (conversion y cuantizacion disponibles en NexteraBERTv2.cpp) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (codigo y encoder preentrenado) |
| Formato de pesos | safetensors; GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo se basa en el encoder NexteraBERT v2 en su variante small, con 85,8 millones de parametros. La arquitectura incluye un mezclador denominado BGM2S, para el que el repositorio proporciona un kernel opcional en CPU (`bgm_kernels.py`). El codigo del modelo (`modeling_nexterabert_v2.py`, `configuration_nexterabert_v2.py`) y las clases de `transformers` (`modeling_nexterabert_v2_hf.py`) se incluyen en el propio repositorio, por lo que es necesario usar `trust_remote_code=True` al cargarlo.

El ajuste fino se realizo sobre la tarea JCoLA de JGLUE, con 6.919 ejemplos de entrenamiento. La receta de entrenamiento fue: learning rate de 3e-5, 5 epocas, batch size de 64, weight decay de 0,01, optimizador AdamW con beta = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud maxima de 64 tokens y semilla 19. La seleccion del modelo se hizo eligiendo learning rate y epocas con la mejor puntuacion media de validacion, conservando la ultima epoca. En la model card del modelo base se reporta una puntuacion de 81,93 para JCoLA, correspondiente a la precision media de test de los cinco modelos de una validacion cruzada de 5 folds; este repositorio contiene la misma configuracion entrenada una vez mas sobre todos los 6.919 ejemplos de entrenamiento. No se menciona el uso de RLHF o DPO.

## Capacidades

- Clasificacion de texto: tarea principal del modelo, orientada a la aceptabilidad gramatical de oraciones en japones (JCoLA).
- Procesamiento de pares de oraciones: la tokenizacion admite dos secuencias (`first sentence`, `second sentence`), lo que permite tareas de comparacion o similitud entre oraciones.
- Capacidades multilingues: soporte para japones e ingles.
- Encoder de proposito general: al estar basado en NexteraBERTv2-JaEn-small, puede servir como base para otras tareas de clasificacion o extraccion de caracteristicas.
- Inferencia en CPU: incluye un kernel opcional en CPU para el mezclador BGM2S.
- Despliegue en GGUF: existe un repositorio con archivos cuantizados en GGUF.
- No se mencionan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de calidad gramatical en corpus japoneses: el modelo puede clasificar oraciones como aceptables o no aceptables para limpiar datasets de entrenamiento o para evaluar la calidad de textos generados.
- Evaluacion de sistemas de traduccion o generacion: se puede usar para medir la correccion gramatical de oraciones en japones producidas por otros modelos, integrandolo en pipelines de evaluacion automatica.
- Clasificacion de pares de oraciones: su tokenizador admite dos secuencias, lo que permite tareas de comparacion o similitud entre oraciones en japones e ingles.
- Extraccion de caracteristicas para tareas downstream: al ser un encoder de 85,8M de parametros, puede servir como backbone para clasificacion, analisis de sentimiento o deteccion de temas en japones.
- Despliegue en entornos con recursos limitados: gracias a su tamano reducido y a la disponibilidad de GGUF, puede ejecutarse en CPU o en GPU de gama baja para servicios de clasificacion en tiempo real.
- Investigacion en NLP japones: util como punto de partida para experimentos de ajuste fino en tareas de JGLUE u otros benchmarks en japones.
- Integracion en pipelines de `transformers`: al incluir el codigo del modelo en el repositorio, se puede cargar directamente con `AutoModelForSequenceClassification` y `trust_remote_code=True`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de resultados con las columnas Split, Metric y Score, pero no contiene filas con valores. La unica cifra reportada es la del modelo base: 81,93 para JCoLA (precision media de test de los cinco modelos de la validacion cruzada de 5 folds). No se proporcionan resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 85,8M de parametros, el modelo en precision completa (fp32) ocuparia aproximadamente 0,34 GB, y en fp16 aproximadamente 0,17 GB, sin contar el overhead de activaciones.
- GPU recomendadas: no se especifican; por su tamano, cabe en cualquier GPU consumer, incluidas RTX 4090, RTX 3090 o GPUs de gama baja.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; GGUF mediante NexteraBERTv2.cpp (basado en ggml); kernel opcional en CPU para el mezclador BGM2S.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa con modelos similares (mismo tamano o misma tarea). No se han publicado resultados de benchmarks propios del modelo que permitan comparar con alternativas como otros encoders japoneses (por ejemplo, modelos de la familia BERT japonesa) ni con el modelo base NexteraBERTv2-JaEn-small.

## Limitaciones y advertencias

- Sesgos conocidos: no se mencionan en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de clasificacion (encoder), no genera texto, por lo que el riesgo de alucinacion no aplica del mismo modo que en modelos generativos; no obstante, puede producir clasificaciones erroneas.
- Limitaciones de contexto o idioma: la longitud maxima de entrenamiento fue de 64 tokens, lo que limita el procesamiento de textos largos; el soporte multilingue se restringe a japones e ingles.
- Restricciones de licencia: los pesos estan bajo CC BY-SA 4.0, lo que implica obligaciones de atribucion y compartir bajo la misma licencia para usos derivados; el codigo del modelo y el encoder preentrenado son MIT.
- Caveats para produccion: es necesario usar `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del repositorio; la model card no incluye resultados de benchmarks propios del modelo afinado, solo la cifra del modelo base; el modelo esta especializado en la tarea JCoLA y su rendimiento en otras tareas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- GGUF cuantizado: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola-gguf
- GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
