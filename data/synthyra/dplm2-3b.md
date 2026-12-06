# Synthyra/DPLM2-3B

## Resumen

DPLM2-3B es un modelo de lenguaje de proteinas (protein language model, PLM) de 2.881 millones de parametros desarrollado por Synthyra, que empaqueta el checkpoint original `airkingbd/dplm2_3b` con el runtime FastPLMs para su uso con Hugging Face Transformers. El modelo acepta pistas separadas de aminoacidos y de estructura, con fronteras de modalidad explicitas, y esta orientado a tareas de representacion, clasificacion y generacion conjunta de secuencia y estructura proteica.

El modelo se distribuye bajo licencia Apache 2.0 y se carga mediante la interfaz estandar de Transformers con `trust_remote_code=True`. Incluye clases para embeddings de dataset, clasificacion de secuencia y de residuos, ajuste fino con PEFT (LoRA) y una rutina de test-time training (TTT) que actualiza solo adaptadores de bajo rango inyectados, manteniendo congelados los pesos base.

Su relevancia actual radica en que cubre el nicho de PLMs de gran tamano con soporte nativo de co-generacion de aminoacidos y estructura, algo poco comun en modelos de esta escala, y ofrece una via de adaptacion por proteinas individuales mediante TTT sin reentrenar el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje de proteinas con pistas separadas de aminoacidos y estructura; runtime FastPLMs) |
| Parametros totales | 2.881.060.389 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre secuencias de aminoacidos, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del checkpoint original `airkingbd/dplm2_3b` mas alla de que DPLM2 emplea pistas separadas de estructura y de aminoacidos, cada una con sus propias fronteras de modalidad, y que el modelo acepta entradas tokenizadas de ambas pistas. El repositorio de Synthyra no es un reentrenamiento: empaqueta el checkpoint de `airkingbd` con la implementacion FastPLMs, que se incrusta en el propio repositorio y se carga mediante `trust_remote_code=True`.

El runtime declara un unico backend de atencion disponible, `sdpa`, y una caida puntual a modo eager cuando se solicita `output_attentions=True`, sin cambiar el backend configurado. Las clases de clasificacion de secuencia y de tokens reutilizan el backbone preentrenado pero inicializan cabezas `classifier` nuevas y sin entrenar, por lo que sus logits no son interpretables como predicciones hasta realizar ajuste fino. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generacion y modelado de secuencias de aminoacidos con pista de estructura emparejada (co-generacion de aminoacidos y estructura).
- Calculo de embeddings de proteinas a nivel de secuencia y a nivel de residuo, con pooling configurable (media y desviacion tipica).
- Procesamiento por lotes de listas de secuencias, registros identificados, mapeos o rutas a ficheros FASTA.
- Almacenamiento de embeddings con salida transaccional y memoria acotada en formato safetensors o sqlite, con reanudacion que verifica orden de entrada, estado del modelo, tokenizador, backend, dtype y configuracion de pooling.
- Clasificacion de secuencia completa (etiquetas de forma `(b,)`) y clasificacion por residuo (etiquetas de forma `(b, l)` con `-100` fuera de posiciones biologicas).
- Ajuste fino con PEFT/LoRA sobre el checkpoint, incluyendo modulos objetivo `all-linear` y guardado conjunto de la cabeza `classifier`.
- Test-time training (TTT): muestreo de vistas enmascaradas de una misma proteina y actualizacion de adaptadores de bajo rango inyectados, con pesos base congelados y estado de reinicio determinista.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Anotacion funcional de proteinas: usar `AutoModelForSequenceClassification` con una cabeza entrenada para predecir familias o funciones a partir de la secuencia, aprovechando el backbone preentrenado de 2.881 millones de parametros y el soporte de lotes con padding.
- Prediccion de propiedades por residuo: con `AutoModelForTokenClassification` se pueden etiquetar posiciones concretas (sitios activos, regiones de union, epitopos) usando la mascara biologica para excluir tokens especiales de la perdida.
- Busqueda y agrupamiento de proteinas por similitud: `embed_dataset` con pooling de media y desviacion tipica genera vectores por secuencia que se pueden indexar en bases vectoriales para recuperacion de homologos o deduplicacion de librerias.
- Construccion de datasets de embeddings a escala: la salida transaccional en safetensors o sqlite con reanudacion permite procesar grandes librerias FASTA en varias sesiones sin recomputar lo ya almacenado.
- Adaptacion a una proteina concreta sin reentrenar: el flujo de TTT con pocos pasos (por ejemplo, 3 pasos, batch de 1) ajusta adaptadores de bajo rango para una secuencia individual, util en estudios de caso unico o proteinas poco representadas.
- Diseno y co-generacion estructura-secuencia: el uso de pistas separadas de aminoacidos y estructura permite tareas de generacion condicionada, adecuado en pipelines de diseno de proteinas donde se parte de un esqueleto o de una secuencia.
- Prototipado rapido en cuadernos: la carga con `AutoModel.from_pretrained` y `attn_implementation="sdpa"` permite validar en CPU con pruebas pequenas antes de pasar a la capa de dispositivo documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, un checkpoint de 2.881 millones de parametros en safetensors ocupa 11,5 GB en el repositorio; en precision de 32 bits los pesos rondan los 11,5 GB y en 16 bits unos 5,8 GB, sin contar activaciones ni el coste adicional de TTT.
- GPU recomendadas: no especificadas en la informacion disponible. El modelo declara una "capa de dispositivo documentada" para throughput y paridad publicados, sin detallar que GPU la compone.
- Cabe en GPU de consumo: no confirmado. Por tamano de pesos en 16 bits seria viable en GPUs de 16-24 GB, pero la model card no lo garantiza y exige la capa de dispositivo documentada para cifras de rendimiento.
- Opciones de despliegue: carga via Transformers con `trust_remote_code=True` y backend `sdpa`; el runtime FastPLMs esta incrustado en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que TTT anade latencia y memoria.
- Entorno: requiere Python 3.12-3.14, PyTorch 2.14 y Transformers 5.17. Para ejecucion sin red se debe construir antes el artefacto local fijado por manifiesto y usar `local_files_only=True`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Las cabezas de clasificacion de secuencia y de tokens se inicializan sin entrenar; interpretar sus logits como predicciones antes de ajustar produce resultados sin valor.
- El TTT puede empeorar la salida, anade latencia y memoria, y no demuestra funcion biologica; los adaptadores guardados conservan un estado de reinicio determinista que conviene registrar.
- No se documentan sesgos, riesgos de alucinacion biologica ni limitaciones de contexto o idioma; al ser un modelo sobre secuencias de aminoacidos, no aplica el concepto de idioma natural.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el runtime FastPLMs antes de desplegarlo en produccion.
- Requiere versiones muy concretas de Python, PyTorch y Transformers, lo que puede complicar la integracion en stacks existentes.
- Un unico backend de atencion (`sdpa`) limita las optimizaciones disponibles; solicitar otro backend lanza error en lugar de degradar silenciosamente.
- El modelo es un empaquetado de un checkpoint de terceros (`airkingbd/dplm2_3b`); la responsabilidad sobre el preentrenamiento original recae en el autor de dicho checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synthyra/DPLM2-3B
- Checkpoint original empaquetado: https://huggingface.co/airkingbd/dplm2_3b
- Dependencias del modelo: https://huggingface.co/Synthyra/DPLM2-3B/resolve/main/requirements.txt
