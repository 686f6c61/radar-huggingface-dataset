# OmarNiazi/ruen-lid-xlmr-base-iter1

## Resumen

ruen-lid-xlmr-base-iter1 es un clasificador de tokens basado en XLM-RoBERTa base, desarrollado por OmarNiazi, que etiqueta cada palabra de texto code-mixed roman urdu-ingles (en escritura latina) como UR, EN u OTH (nombres, menciones, enlaces). Forma parte de la etapa 2 de la pipeline RU-EN-LID, donde la etapa 1 realiza expansion de candidatos y la etapa 3 aplica verificacion basada en reglas. El modelo resuelve el problema de la identificacion de idioma a nivel de palabra en texto code-mixed, un paso previo necesario para tareas de normalizacion, traduccion o analisis linguistico en entornos multilingues.

La relevancia de este modelo radica en su enfoque practico ante la ausencia de datos anotados: al no existir corpus de roman urdu con etiquetas de idioma a nivel de palabra, se entrena sobre la parte en escritura latina de COMI-LINGUA (hindi romanizado-ingles con etiquetas expertas), mapeando `hi` a UR. Esta decision de diseno implica que el modelo es un proxy y no ha sido evaluado sobre texto real de roman urdu anotado.

Arquitectura transformer encoder (XLM-RoBERTa base) con 277.455.363 parametros y clasificacion token-level. El modelo se distribuye en safetensors con licencia CC BY-SA 4.0 y esta pensado para integrarse en la pipeline RU-EN-LID o usarse directamente con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), token classification |
| Parametros totales | 277.455.363 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 piezas (maximo de entrenamiento; el maximo arquitectonico de XLM-R base es 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur, hi, en (entrenado sobre hindi romanizado-ingles; `hi` mapeado a UR) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-base` para clasificacion de tokens (`AutoModelForTokenClassification`). La etiqueta se asigna al primer word piece de cada palabra (`is_split_into_words=True`). El entrenamiento usa 5 epochs (mejor epoch por macro-F1 de validacion: epoch 5), learning rate 3e-5, 10% de warm-up, weight decay 0.01, batch 16, precision bf16, maximo 256 piezas y semilla 2.

Los datos provienen de COMI-LINGUA LID, restringidos a frases en escritura latina: 6.540 frases de entrenamiento y 727 de validacion. La preparacion aplica mayoria de 2-de-3 anotadores por palabra, excluye de la loss las palabras sin mayoria y elimina frases de entrenamiento que aparecen en el fichero de test. Las palabras se dividen igual que el tokenizador de la pipeline. No se menciona RLHF, DPO ni innovaciones de decodificacion; se trata de un fine-tuning supervisado estandar.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto code-mixed roman urdu-ingles.
- Etiquetado en tres clases: UR (roman urdu/hindi), EN (ingles) y OTH (nombres, hashtags, menciones, enlaces).
- Procesamiento de texto en escritura latina con tokenizacion a nivel de palabra.
- Integracion en pipeline de tres etapas (expansion de candidatos, clasificador contextual, verificacion por reglas).
- Uso directo con `transformers` mediante `AutoModelForTokenClassification` y `AutoTokenizer`.
- Capacidad de ajuste de umbral para la etapa 3 mediante el fichero `stage3.json` (tau aproximado 0.568).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Normalizacion de texto code-mixed: etiquetar cada palabra como UR o EN permite aplicar reglas de transliteracion o traduccion selectiva en pipelines de preprocesamiento para redes sociales.
- Analisis linguistico de corpus: investigadores pueden cuantificar la proporcion de cambio de codigo por palabra en conversaciones roman urdu-ingles.
- Filtrado de contenido en redes sociales: identificar palabras en ingles frente a roman urdu para enrutar contenido a modulos de moderacion especificos por idioma.
- Preprocesamiento para traduccion automatica: separar segmentos en ingles y roman urdu antes de enviarlos a traductores especializados.
- Deteccion de menciones y enlaces: la clase OTH permite excluir nombres de usuario, hashtags y URLs del analisis linguistico posterior.
- Anotacion asistida: generar etiquetas preliminares a nivel de palabra que anotadores humanos revisan, reduciendo el coste de crear corpus anotados.
- Integracion en la pipeline RU-EN-LID: ejecutar la etapa 2 con `--checkpoint OmarNiazi/ruen-lid-xlmr-base-iter1` para obtener etiquetas contextuales antes de la verificacion por reglas.

## Benchmarks y rendimiento

| Conjunto | Accuracy | Macro-F1 |
|---|---|---|
| Validacion (727 frases) | 0.9658 | 0.9447 |
| COMI-LINGUA test escritura latina (750 frases, 15.207 palabras evaluadas) | 0.9618 | 0.9352 |
| RU-EN-LID demo slice (51 palabras anotadas manualmente) | 1.0000 | 1.0000 |

F1 por etiqueta en el test de COMI-LINGUA: UR 0.981, EN 0.948, OTH 0.876. Con la etapa 3 activada (tau aproximado 0.568), el accuracy en test es 0.9617 frente a 0.9618 sin ella; las reglas cambian una sola palabra. No se han publicado comparaciones con otros modelos de identificacion de idioma en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos (277 millones de parametros); en bf16, aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precision reducida; A100, H100, RTX 4090, RTX 3090 y similares son mas que suficientes.
- Cabe en GPU consumer: si, en cualquier GPU moderna con 2 GB o mas (GTX 1650, RTX 3060, etc.).
- Opciones de despliegue: `transformers` con PyTorch, pipeline RU-EN-LID, ONNX Runtime o TorchScript para produccion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de tokens).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruen-lid-xlmr-base-iter1 | 277 M | 256 piezas | LID token-level roman urdu-ingles | CC BY-SA 4.0 | Hugging Face |
| xlm-roberta-base (base) | 278 M | 512 piezas | Representaciones multilingues; requiere fine-tuning para LID | MIT | Hugging Face |
| Modelos LID genericos (p. ej. fastText lid.176) | no disponible | no aplicable | LID a nivel de frase o documento | MIT | Amplia |

La comparacion con alternativas especificas de LID token-level para roman urdu no esta disponible en la informacion proporcionada. Frente a fastText, este modelo ofrece contexto a nivel de palabra, lo que mejora la desambiguacion de formas como *use* (hindi/urdu *usay* frente a ingles "use"), aunque a costa de mayor coste computacional.

## Limitaciones y advertencias

- Entrenado y evaluado sobre hindi romanizado-ingles, no sobre roman urdu-ingles real; se esperan puntuaciones inferiores en texto roman urdu autentico.
- La etiqueta OTH sigue la anotacion de COMI-LINGUA, que es inconsistente para nombres; la mayoria de errores restantes se concentran en OTH.
- La forma ambigua mas debil es *use* (hindi/urdu *usay* frente a ingles "use").
- No esta ajustado para escritura urdu ni para otros idiomas distintos de ur, hi y en.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de etiquetado incorrecto en palabras fuera de distribucion.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir bajo la misma licencia; las obras derivadas deben distribuirse con la misma licencia.
- El modelo base xlm-roberta-base tiene licencia MIT, sin conflicto con la licencia del fine-tuning.
- Entrenado con maximo 256 piezas; textos mas largos deben truncarse o dividirse.
- El modelo no ha sido evaluado en texto roman urdu anotado, por lo que su uso en produccion sobre ese dominio requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmarNiazi/ruen-lid-xlmr-base-iter1
- Repositorio de la pipeline RU-EN-LID: https://github.com/Mughal-Hash-24/RU-EN-LID
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper COMI-LINGUA (Sheth et al., Findings of EMNLP 2025): no disponible como enlace directo en la informacion proporcionada
