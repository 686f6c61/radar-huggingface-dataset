# silver-22/jambavan-hi-100m-hindi-gec-v17

## Resumen

jambavan-hi-100m-hindi-gec-v17 es un ajuste fino completo del modelo base jambavan-hi-100m (100,1 millones de parametros, arquitectura Llama) para la correccion de errores gramaticales en hindi (GEC, grammatical error correction). Lo publica el usuario silver-22 y esta pensado como un corrector de frases cortas: recibe una oracion en hindi con errores y devuelve la version corregida. El modelo se distribuye con licencia Apache 2.0 y pesos en precision completa fp32 en formato safetensors.

El modelo resuelve un problema concreto y acotado: la deteccion y correccion de errores de concordancia, matras, confusiones ortograficas y palabras funcionales en hindi. Para ello parte de un modelo causal pequeno y lo entrena con una mezcla de pares reales (36.089 pares derivados de revisiones de Wikipedia) y pares sinteticos generados en cada paso a partir de 103.088 frases limpias corrompidas con 1-3 errores. La perdida se calcula solo sobre la frase corregida y el token de fin de secuencia, con peso x3 en los tokens que difieren del original.

Su relevancia es practica: demuestra que un modelo de solo 100 millones de parametros puede obtener mejoras medibles en GEC de hindi (F0.5 de 0,475 en IndiGEC dev frente a 0,000 de copiar la entrada) con un coste de entrenamiento de 84 minutos en una unica configuracion. Es un modelo de investigacion y prototipado, no un corrector de produccion listo para usar sin revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama), ajuste fino completo del base jambavan-hi-100m |
| Parametros totales | 100.092.672 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (limitada por `max_position_embeddings` del config; el codigo de ejemplo aborta si la entrada la supera) |
| Tipos de cuantizacion | pesos publicados en fp32; no se documentan cuantizaciones oficiales (GGUF, int8, etc.) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32); tokenizador SentencePiece en `spm.model` (sin tokenizer de Hugging Face en el repo) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de tipo Llama con 100,1 millones de parametros, inicializado desde ashishpatel26/jambavan-hi-100m (commit e48a6fe951) y ajustado de forma completa. Los pesos finales estan en fp32; la precision mixta (fp16 autocast) se uso solo en el paso forward/backward. El tokenizador es un modelo SentencePiece externo (`spm.model`) que debe cargarse directamente, y el token de fin de secuencia es el id 3, no el texto literal de cierre.

El entrenamiento combina datos reales y sinteticos. Los reales son 36.089 pares del archivo Hindi GEC v17 (tier `all`, derivado de revisiones de Wikipedia, con terminos de origen aplicables), deduplicados y eliminando cualquier par que comparta frase con los conjuntos de validacion, desarrollo o test. En cada paso se genera un lote nuevo con un 30 % de pares reales y un 70 % sintetico: 103.088 frases limpias (80.000 de Wikipedia en hindi, CC BY-SA) corrompidas con 1-3 errores de concordancia, matras, confusiones aprendidas de las ediciones reales, palabras funcionales eliminadas, duplicadas o insertadas, y permutaciones adyacentes; cerca del 12 % se deja sin cambios y se anaden variantes aleatorias de espaciado de puntuacion. La perdida es entropia cruzada sobre el objetivo y el token de fin, con peso x3 en los tokens que difieren de la fuente. Optimizador AdamW con lr 4e-06, warm-up de 150 pasos, decaimiento coseno a 0,1x, lote efectivo 128, weight decay 0,01, grad-clip 1,0 y semilla 42. La seleccion de checkpoints se hizo por metricas de generacion (F0.5 de edicion en 400 frases de validacion y 300 de IndiGEC-dev, menos la tasa de ediciones sobre 120 frases ya correctas), no por perdida de validacion, cada 200 pasos. El entrenamiento se detuvo por early stop a los 3.800 pasos (84 minutos); el modelo publicado en la raiz del repo es el mejor checkpoint (paso 3600, puntuacion +0,1746).

Una innovacion destacable es la puerta opcional de ganancia LM (`gate.json`): las ediciones se conservan solo si log p(edicion) - log p(copia) > 1,0 nats, ajustada en los conjuntos de seleccion (+0,0507 de puntuacion).

## Capacidades

- Generacion de texto causal en hindi con formato de prompt fijo: `<hi>हिंदी व्याकरण सुधारें।\n\nअशुद्ध: {fuente}\nशुद्ध: {objetivo}`.
- Correccion de errores gramaticales en hindi: concordancia, matras y ortografia, confusiones de palabras, palabras funcionales y puntuacion.
- Generacion determinista en el ejemplo oficial (`do_sample=False`), adecuada para tareas de reescritura.
- Puerta opcional de ganancia LM para filtrar ediciones de baja confianza.
- Capacidad limitada de "copiar sin cambiar" cuando la frase ya es correcta (solo el 62,5 % de las 120 frases correctas de prueba quedaron intactas).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo hindi.

## Casos de uso

- Correccion de textos academicos o periodisticos en hindi: dado que el modelo trabaja a nivel de frase y fue entrenado con revisiones de Wikipedia, se puede usar para preprocesar borradores antes de la revision humana, aplicando la puerta de ganancia LM para reducir sobrecorrecciones.
- Limpieza de corpus para entrenamiento: pasar frases de corpus web en hindi por el corrector para normalizar matras y concordancia antes de usarlas como datos de preentrenamiento o ajuste fino, con revision muestral posterior.
- Asistencia a la escritura en editores: integrar el modelo como servicio ligero (100 M de parametros) que sugiera correcciones en frases cortas, con la puerta de ganancia LM decidiendo si mostrar la sugerencia.
- Normalizacion de entradas en pipelines de NLP: corregir consultas de usuario o titulares antes de pasarlos a un clasificador o a un sistema de busqueda, reduciendo la variabilidad ortografica.
- Prototipado e investigacion en GEC de lenguas de bajos recursos: usar el modelo y su codigo de entrenamiento (`code/`) como linea base reproducible para experimentar con datos sinteticos y estrategias de seleccion por generacion.
- Evaluacion de correctores: emplear los checkpoints intermedios (`checkpoints/step-XXXXX/`) y los logs para estudiar el compromiso entre tasa de edicion y precision (F0.5) en hindi.
- Filtrado de calidad en plataformas de contenido: marcar frases con errores gramaticales probables para revision humana, usando la diferencia de log-probabilidad como senal de confianza.

## Benchmarks y rendimiento

Resultados en conjuntos retenidos (nunca usados para ninguna decision; referencia unica, nivel de palabra):

| Conjunto | Copiar la entrada | Este modelo | Con puerta |
|---|---|---|---|
| HiWikiEdits valid remainder (n=409) | GLEU 71,2 / F0.5 0,000 | GLEU 71,1 / F0.5 0,213 | GLEU 71,4 / F0.5 0,203 |
| IndiGEC dev remainder (n=4272) | GLEU 55,9 / F0.5 0,000 | GLEU 73,8 / F0.5 0,475 | GLEU 72,3 / F0.5 0,501 |

Porcentaje de las 120 frases de prueba ya correctas que el modelo modifico: 37,5 %. Puntuacion de seleccion del checkpoint publicado: +0,1746 (copiar la entrada obtiene +0,0000). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB solo para pesos (100,1 M de parametros x 4 bytes), mas activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En fp16/bf16 (si se convierte manualmente): alrededor de 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para frases cortas.
- Despliegue: transformers con `LlamaForCausalLM` y SentencePiece; el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, por lo que es compatible con TGI y endpoints de Hugging Face. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 84 minutos en la configuracion del autor, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silver-22/jambavan-hi-100m-hindi-gec-v17 | 100,1 M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| ashishpatel26/jambavan-hi-100m (base) | 100,1 M | no disponible | LM causal hindi | no disponible en la informacion | Hugging Face |
| Correctores GEC multilingues tipo mT5/GECToR | no disponible en la informacion | no disponible | GEC multilingue | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo pequeno (100,1 M): puede sobrecorregir, pasar por alto errores o cambiar el significado de la frase.
- Entrenado en parte con errores sinteticos, lo que puede introducir sesgos hacia los tipos de corrupcion simulados y no cubrir errores reales fuera de esa distribucion.
- Cambia el 37,5 % de las frases que ya eran correctas, por lo que la puerta de ganancia LM o una revision humana son recomendables.
- Las puntuaciones basadas en referencia unica infravaloran correcciones alternativas validas.
- Solo soporta hindi; no es multilingue.
- La longitud de contexto no esta documentada y el codigo de ejemplo aborta si la entrada supera `max_position_embeddings`; pensado para frases cortas.
- Los datos reales derivan de revisiones de Wikipedia con terminos de origen aplicables; conviene revisarlos antes de un uso comercial.
- Licencia Apache 2.0 para el modelo, pero el uso comercial debe verificar las condiciones de los datos de entrenamiento subyacentes.
- No hay tokenizer de Hugging Face en el repo: es obligatorio usar `spm.model` y el id de token 3 como fin de secuencia; un uso incorrecto produce salidas degeneradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/jambavan-hi-100m-hindi-gec-v17
- Modelo base: https://huggingface.co/ashishpatel26/jambavan-hi-100m
- Repositorio del modelo (checkpoints, logs y codigo): https://huggingface.co/silver-22/jambavan-hi-100m-hindi-gec-v17/tree/main
