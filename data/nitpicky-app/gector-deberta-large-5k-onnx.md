# nitpicky-app/gector-deberta-large-5k-onnx

## Resumen

gector-deberta-large-5k-onnx es una conversion a ONNX en precision de 16 bits del modelo gramatical gotutiyan/gector-deberta-large-5k, realizada por el equipo de Nitpicky. Se trata de un etiquetador de errores gramaticales (GECToR) construido sobre un encoder DeBERTa-large, que resuelve el problema de la correccion gramatical automatica en ingles mediante clasificacion de tokens: predice para cada token una etiqueta de transformacion (insercion, borrado, sustitucion o reemplazo de caso) que se aplica despues para producir el texto corregido.

El modelo original tiene aproximadamente 400 millones de parametros (arquitectura DeBERTa-large de 24 capas) y fue entrenado sobre 5.000 pasos con el esquema GECToR, una alternativa iterativa y no autoregresiva a los modelos seq2seq de correccion gramatical. La relevancia inmediata de esta version concreta es operativa: el repositorio pesa 0,8 GB y contiene un unico grafo ONNX de 822 MB, lo que permite ejecutar el tagger en entornos sin GPU usando el runtime de ONNX y sustituir modelos propietarios en aplicaciones de correccion de texto.

La ficha se centra en este artefacto ONNX, que no fue reentrenado respecto al original: las capacidades, datos de entrenamiento y limites son los de gotutiyan/gector-deberta-large-5k, con una restriccion de licencia explicita: uso no comercial unicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-large (24 capas) con cabeza de clasificacion de tokens en esquema GECToR |
| Parametros totales | ~400 millones (DeBERTa-large; no explicitado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX en 16 bits (unico artefacto publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other (uso no comercial, segun indicacion del autor) |
| Formato de pesos | ONNX (model.onnx, 822 MB) + config.json |

## Arquitectura y entrenamiento

El modelo base es un DeBERTa-large de 24 capas (~400 M de parametros) adaptado como etiquetador de tokens filosofía GECToR. En lugar de generar la correccion token a token de forma autoregresiva, el modelo etiqueta cada token de entrada con una accion del conjunto de operaciones GECToR (copiar, eliminar, insertar, reemplazar, cambiar mayusculas) y el texto corregido se reconstruye aplicando esas etiquetas. Este esquema es mas rapido que los modelos encoder-decoder y permite corregir en una o varias pasadas. Alternativamente, el nombre del checkpoint sugiere un ajuste de 5.000 pasos sobre el modelo base de gotutiyan; no se especifica en la información disponible el numero de tokens, la composicion del dataset (habitualmente correcciones de tipo BEA-2019 y CoNLL-2014 en este tipo de modelos) ni si hubo RLHF o DPO. No hay innovaciones tecnicas adicionales documentadas en la model card mas alla de la conversion a ONNX en 16 bits.

## Capacidades

- Correccion gramatical en ingles a nivel de token mediante etiquetas de transformacion GECToR (borrado, insercion, sustitucion, cambio de mayusculas).
- Deteccion y correccion de errores ortograficos, de puntuacion, de concordancia y de orden de palabras.
- Salida como etiquetas por token (pipeline token-classification) mas umbral min_error_prob configurable en config.json (Nitpicky lo ejecuta a 0,7; los autores del original usan 0,6).
- Ejecucion sin entrenamiento adicional respecto al modelo original: la conversion a ONNX no introduce capacidades nuevas.
- No es un modelo generativo: no redacta texto, no hace function calling, no ejecuta agentes, no razona en varios pasos y no tiene capacidades de vision ni de audio.
- No dispone de modo "thinking" ni de soporte multilingue (solo ingles).

## Casos de uso

- Revision de textos formativos: corregir redacciones en ingles de estudiantes aplicando las etiquetas GECToR y midiendo los cambios mediante el umbral de error; adecuado por su velocidad al ser un tagger no autoregresivo.
- Preprocesado de contenido editorial: corregir sutilezas gramaticales en articulos antes de publicacion, aunque requiere controlar la tasa de falsos positivos (el modelo cambia el 10,8% de texto ya correcto en ficcion, segun la tabla de la model card).
- Filtro de calidad en pipelines de datos: marcar oraciones con errores gramaticales en corpus en ingles antes de entrenar otros modelos, aprovechando la salida por token.
- Asistente de escritura offline: integrar el grafo ONNX en una extension o app de escritorio sin GPU, con ONNX Runtime en CPU, dado el tamano de 822 MB y la ausencia de dependencia de servicios externos.
- Evaluacion comparativa de correctores: usar los resultados publicados (BEA-2019 F0,5 73,8; CoNLL-2014 F0,5 62,8; CWEB 42,2; GMEG 64,3) como linea base frente a otros correctores en tareas de investigacion.
- Deteccion de patrones de error en dominios restringidos: analizando las etiquetas generadas por token para construir estadisticas de errores frecuentes en textos de un sector concreto.

## Benchmarks y rendimiento

Los datos disponibles provienen de la tabla de la model card, donde se compara este modelo (solo el tagger) con "Nitpicky Thorough" (la aplicacion completa del mismo proyecto):

| Test | Este modelo (F0,5) | Nitpicky Thorough (F0,5) |
|---|---:|---:|
| BEA-2019 test | 73,8 | 73,9 |
| CoNLL-2014 | 62,8 | 62,5 |
| CWEB test | 42,2 | 55,3 |
| GMEG test | 64,3 | 69,3 |

| Metrica | Este modelo | Nitpicky Thorough |
|---|---:|---:|
| Texto de ficcion correcto modificado | 10,8% | 3,6% |

Se indica mayor F0,5 es mejor y menor porcentaje de cambios es mejor. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El grafo ONNX de 16 bits ocupa 822 MB, por lo que la inferencia encaja comodamente en memoria de una GPU de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores) y tambien puede ejecutarse en CPU con ONNX Runtime.
- No se dispone de mediciones oficiales de VRAM, latencia ni throughput en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), con integracion en entornos Python o servidores de inferencia compatibles con ONNX; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no son adecuados para un tagger ONNX de clasificacion.
- Recomendacion practica segun tamano: 4 GB de VRAM o mas para GPU; en CPU se espera menor throughput pero funcionalidad completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F0,5 en BEA-2019) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nitpicky-app/gector-deberta-large-5k-onnx | ~400 M (DeBERTa-large) | No disponible | 73,8 (BEA-2019) | Other (no comercial) | ONNX, Hugging Face |
| gotutiyan/gector-deberta-large-5k | ~400 M (DeBERTa-large) | No disponible | No publicado en la informacion disponible | Other (original) | Hugging Face |
| Nitpicky Thorough (aplicacion) | No disponible | No disponible | 73,9 (BEA-2019), 55,3 (CWEB), 69,3 (GMEG) | No disponible | App propia |

No se dispone en la informacion proporcionada de otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Licencia restrictiva: la model card indica explicitamente uso no comercial ("Non-commercial use only"), lo que impide su explotacion en productos comerciales sin permiso de los autores del modelo original.
- Riesgo de falsos positivos: el modelo modifica el 10,8% de texto de ficcion que ya era correcto, lo que lo hace arriesgado en contenido sensible si no se revisa el umbral min_error_prob.
- Rendimiento notablemente inferior en el conjunto CWEB (42,2 F0,5) frente a BEA-2019 (73,8), indicando debilidades en ciertos tipos de errores o generos de texto.
- Solo ingles: no admite otros idiomas ni correccion multilingue.
- Es un tagger de clasificacion, no un generador: no se puede usar para tareas generativas, benchmark de razonamiento ni agentes.
- El umbral de probabilidad de error recomendado en la model card difiere del usado por los autores originales (0,7 frente a 0,6), lo que afecta a la tasa de cambios y exige calibracion.
- No fue reentrenado ni validado de forma independiente en esta conversion ONNX; riesgos de pequenas diferencias numericas respecto al modelo original en PyTorch (no documentadas).
- La precision de 16 bits del ONNX limita la capacidad de depuracion de logits; si se requiere precision completa, habria que reconvertir.

## Enlaces

- Repositorio del modelo: https://huggingface.co/nitpicky-app/gector-deberta-large-5k-onnx
- Modelo original: https://huggingface.co/gotutiyan/gector-deberta-large-5k
- Coleccion de modelos de Nitpicky: https://huggingface.co/collections/nitpicky-app/grammar-6b328164e5429899f96817d5
- Aplicacion Nitpicky: https://github.com/nitpicky-app/nitpicky
