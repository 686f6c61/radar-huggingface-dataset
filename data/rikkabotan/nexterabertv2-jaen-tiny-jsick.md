# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick

## Resumen

NexteraBERTv2-JaEn-tiny-jsick es un modelo de clasificación de texto (encoder) desarrollado por RikkaBotan, un investigador independiente japones. Se trata de un ajuste fino del encoder bilingüe ja/en NexteraBERTv2-JaEn-tiny sobre el conjunto de datos JSICK, perteneciente al benchmark JGLUE, orientado a la tarea de inferencia textual (entailment) en japones e ingles. El modelo cuenta con 52,1 millones de parametros y una ventana maxima de 128 tokens durante el ajuste fino.

La relevancia de este modelo radica en su caracter especializado: es un encoder compacto (0,2 GB en el repositorio) disenado para clasificacion de pares de frases en contextos japones-ingles, con un rendimiento reportado de 88,76 de accuracy y 79,58 de MCC en el split de test de JSICK. Su publicacion incluye codigo de inferencia propio (requiere `trust_remote_code=True`), kernels opcionales de CPU y una via de cuantizacion GGUF mediante el proyecto NexteraBERTv2.cpp, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder transformer con mezclador BGM2S) |
| Parametros totales | 52.058.257 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima durante el ajuste fino) |
| Tipos de cuantizacion | GGUF (via NexteraBERTv2.cpp); cuantizaciones especificas no disponibles |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (codigo del modelo y encoder preentrenado) |
| Formato de pesos | safetensors; GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo se basa en el encoder NexteraBERT v2 en su variante tiny, con 52,1 millones de parametros. La arquitectura incluye un componente denominado BGM2S mixer, para el que el repositorio proporciona un kernel opcional de CPU (`bgm_kernels.py`). El codigo del modelo no esta integrado en la libreria `transformers` estandar, sino que se distribuye en el propio repositorio (`modeling_nexterabert_v2_hf.py`, `modeling_nexterabert_v2.py`, `configuration_nexterabert_v2.py`), por lo que es obligatorio cargarlo con `trust_remote_code=True`.

El ajuste fino se realizo sobre JSICK (JGLUE), con 4.500 ejemplos de entrenamiento, y se mantiene la misma configuracion que los cinco modelos de las cinco semillas reportados en la model card del encoder base. Los hiperparametros empleados fueron: learning rate 3e-5, 5 epocas, batch size 32, weight decay 0,01, optimizador AdamW con beta = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud maxima de 128 tokens y semilla 19. La seleccion del modelo se hizo por mejor puntuacion media de validacion, conservando la ultima epoca. No se especifica en la informacion disponible si hubo tecnicas de RLHF o DPO (en un encoder de clasificacion no es lo habitual).

## Capacidades

- Clasificacion de pares de frases (inferencia textual / entailment) en japones e ingles.
- Clasificacion de texto de una sola frase, segun el ejemplo de uso de la model card (el segundo argumento del tokenizador es opcional).
- Procesamiento bilingüe ja/en.
- Inferencia en CPU mediante kernel opcional del mezclador BGM2S.
- Conversion y cuantizacion a GGUF mediante NexteraBERTv2.cpp.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Deteccion de contradicciones y entailment en pares de frases japonesas: el modelo clasifica si una frase implica, contradice o es neutral respecto a otra, con un MCC de 79,58 en test, adecuado para tareas de verificacion de consistencia en corpus japoneses.
- Filtrado de pares de preguntas-respuestas en sistemas de QA: dado que JSICK evalua la relacion entre dos frases, el modelo puede usarse para descartar respuestas inconsistentes en pipelines de generacion aumentada por recuperacion (RAG) en japones.
- Clasificacion de similitud semantica en buscadores japoneses: con 52,1 M de parametros y 0,2 GB de repo, puede desplegarse en infraestructura modesta para reordenar resultados o detectar duplicados.
- Normalizacion de datos bilingües ja/en: el modelo puede etiquetar pares de frases en corpus mixtos para tareas de alineacion o deduplicacion.
- Clasificacion de texto corto en produccion con latencia baja: la ventana de 128 tokens y el tamano reducido lo hacen apto para clasificacion en linea de titulares, comentarios o resenas breves.
- Despliegue en entornos sin GPU: gracias al kernel opcional de CPU y a la via GGUF de NexteraBERTv2.cpp, puede ejecutarse en servidores sin acelerador para tareas de clasificacion por lotes.

## Benchmarks y rendimiento

Resultados reportados en la model card (puntuaciones multiplicadas por 100):

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 88,76 |
| test | MCC | 79,58 |

La model card del encoder base NexteraBERTv2-JaEn-tiny reporta 89,49 para JSICK, correspondiente a la accuracy media de test de los cinco modelos de las cinco semillas. El repositorio actual contiene la misma configuracion entrenada una vez mas sobre los 4.500 ejemplos de entrenamiento completos.

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 52,1 M de parametros en safetensors (repo de 0,2 GB), la inferencia en fp32 ronda los 0,2 GB de pesos, y en GGUF cuantizado sera inferior.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (por ejemplo, GTX 1050, RTX 3060, RTX 4090).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; inferencia en CPU con el kernel opcional `bgm_kernels.py`; GGUF mediante NexteraBERTv2.cpp (no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio encoder base NexteraBERTv2-JaEn-tiny (misma arquitectura y 52,1 M de parametros) reporta 89,49 de accuracy media en JSICK frente a los 88,76 de este ajuste fino, pero no se dispone de comparativas con otros encoders japoneses (como modelos BERT japoneses de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Longitud de contexto limitada a 128 tokens durante el ajuste fino; frases mas largas pueden truncarse y degradar la clasificacion.
- Es un modelo de clasificacion, no de generacion: no puede usarse para tareas generativas, razonamiento ni agentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del autor; conviene auditar `modeling_nexterabert_v2.py` y `bgm_kernels.py` antes de usarlo en produccion.
- Licencia CC BY-SA 4.0 en los pesos: el uso comercial esta permitido, pero con obligacion de atribucion y de compartir bajo la misma licencia las obras derivadas. El codigo del modelo es MIT.
- La licencia de los pesos deriva de los terminos de JSICK (CC BY-SA 4.0 en su LICENSE, aunque su README indica CC BY 4.0; el autor aplica la mas restrictiva).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede haber errores de clasificacion en pares ambiguos o fuera de dominio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Version GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick-gguf
- GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
