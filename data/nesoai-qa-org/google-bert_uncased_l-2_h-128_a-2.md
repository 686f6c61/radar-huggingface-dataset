# nesoai-qa-org/google-bert_uncased_L-2_H-128_A-2

## Resumen

BERT-Tiny (identificador `google-bert_uncased_L-2_H-128_A-2`) es el modelo mas pequeno de la familia de 24 "BERT Miniatures" presentada por Google Research en el articulo *Well-Read Students Learn Better: On the Importance of Pre-training Compact Models* (Turc et al., 2019). Se trata de un encoder transformer de 2 capas, dimension oculta 128 y 2 cabezas de atencion, con aproximadamente 4,4 millones de parametros, entrenado con el objetivo estandar de BERT (MLM + NSP) sobre texto en ingles sin distinguir mayusculas de minusculas.

El modelo no esta pensado para generar texto ni para conversar, sino para tareas de comprension del lenguaje (clasificacion, regresion, extraccion de respuestas, similitud semantica) tras un ajuste fino. Su relevancia radica en que demuestra que el recetario clasico de BERT sigue siendo eficaz en escalas muy reducidas, lo que permite experimentar y desplegar modelos en entornos con recursos computacionales muy limitados, y sirve como estudiante en pipelines de destilacion de conocimiento.

Esta copia concreta ha sido subida por el usuario `nesoai-qa-org` (no por Google), con 0 descargas y 0 likes en el momento de la consulta, y un tamano de repositorio de aproximadamente 0,1 GB. Incluye pesos en `safetensors` y soporte para PyTorch y JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (transformer bidireccional), L=2 capas, H=128, A=2 cabezas |
| Parametros totales | 4.433.468 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los BERT clasicos usan 512 tokens; no confirmado para esta variante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (uncased); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien PyTorch y JAX segun los tags) |

## Arquitectura y entrenamiento

BERT-Tiny es un transformer encoder-only de 2 capas con dimension oculta de 128 y 2 cabezas de atencion, entrenado con el recetario estandar de BERT: enmascaramiento de tokens (WordPiece, sin distinguir mayusculas) y prediccion de siguiente frase, sobre texto en ingles. Forma parte de un barrido sistematico de 24 configuraciones que combinan L ∈ {2, 4, 6, 8, 10, 12} y H ∈ {128, 256, 512, 768}, con el objetivo de comprobar si el recetario original de BERT es efectivo en todos los tamanos.

El articulo original destaca que, aunque estos modelos pequenos pueden ajustarse finamente igual que BERT-Base o BERT-Large, obtienen su mejor rendimiento en el marco de destilacion de conocimiento: un modelo profesor mas grande genera etiquetas de ajuste fino que el estudiante pequeno aprende a reproducir. Para el ajuste fino de los resultados reportados en GLUE se seleccionaron hiperparametros entre lotes de 8 a 128 y tasas de aprendizaje de 3e-4, 1e-4, 5e-5 y 3e-5, entrenando 4 epocas por tarea. No se menciona en la informacion disponible el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO (no aplicables a un encoder de este tipo).

## Capacidades

- Codificacion bidireccional de texto en ingles para tareas de comprension (clasificacion de secuencias, clasificacion de tokens, regresion de similitud y extraccion de respuestas).
- Ajuste fino supervisado por tarea, siguiendo el mismo procedimiento que BERT-Base.
- Uso como estudiante en destilacion de conocimiento a partir de un modelo profesor mas grande.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo esta entrenado solo en ingles.
- No se documentan capacidades especiales (modo de razonamiento, vision, audio).

## Casos de uso

- Clasificacion de texto en entornos con recursos muy limitados: el modelo ocupa unos pocos megas en `safetensors` y puede ejecutarse en CPU o en microcontroladores y dispositivos embebidos, lo que permite clasificar resenas, tickets o mensajes sin GPU.
- Deteccion de spam o toxicidad en tiempo real: con 4,4 millones de parametros, la latencia en CPU es muy baja, lo que lo hace adecuado para filtrado en linea de comentarios o correos.
- Agrupacion y busqueda semantica de documentos cortos: los embeddings de la capa final sirven para similitud entre frases o titulos en catalogos de pequeno y medio tamano, con un coste de almacenamiento minimo.
- Extraccion de respuestas en formularios o encuestas: ajustando el modelo para question answering extractivo puede localizar el fragmento relevante en textos breves.
- Prototipado e investigacion academica: instituciones con presupuesto computacional escaso pueden reproducir experimentos de NLP y validar tecnicas de destilacion antes de escalar a modelos mayores.
- Estudiante en destilacion de conocimiento: se puede entrenar un BERT pequeno para imitar las salidas de un profesor como BERT-Base o BERT-Large, obteniendo un modelo final mas ligero para produccion.
- Analisis de sentimiento en dispositivos edge: ideal para aplicaciones moviles o IoT que necesiten puntuar opiniones sin conexion y sin infraestructura de servidores.

## Benchmarks y rendimiento

El articulo reporta puntuaciones de GLUE en test para el modelo BERT-Tiny (L=2, H=128, A=2):

| Modelo | GLUE (media) | CoLA | SST-2 | MRPC | STS-B | QQP | MNLI-m | MNLI-mm | QNLI(v2) | RTE | WNLI | AX |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BERT-Tiny | 64.2 | 0.0 | 83.2 | 81.1/71.1 | 74.3/73.6 | 62.2/83.4 | 70.2 | 70.3 | 81.5 | 57.2 | 62.3 | 21.0 |
| BERT-Mini (referencia) | 65.8 | 0.0 | 85.9 | 81.1/71.8 | 75.4/73.3 | 66.4/86.2 | 74.8 | 74.3 | 84.1 | 57.9 | 62.3 | 26.1 |
| BERT-Small (referencia) | 71.2 | 27.8 | 89.7 | 83.4/76.2 | 78.8/77.0 | 68.1/87.0 | 77.6 | 77.0 | 86.4 | 61.8 | 62.3 | 28.6 |
| BERT-Medium (referencia) | 73.5 | 38.0 | 89.6 | 86.6/81.6 | 80.4/78.4 | 69.6/87.9 | 80.0 | 79.1 | 87.7 | 62.2 | 62.3 | 30.5 |

No se han publicado resultados de benchmarks especificos de esta copia `nesoai-qa-org` en la informacion disponible; las cifras anteriores corresponden al modelo original de Google.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,4 millones de parametros, en `float32` serian aproximadamente 18 MB de pesos, en `float16` unos 9 MB y en `int8` alrededor de 4,5 MB, mas activaciones y estados intermedios.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no necesita A100, H100 ni siquiera una RTX 4090. Una GPU de entrada (T4, K80, GTX 1650) sobrada.
- Cabe en GPU de consumo: si, con amplio margen, y tambien en CPU convencional e incluso en dispositivos moviles o Raspberry Pi.
- Opciones de despliegue: PyTorch, JAX/Flax, Hugging Face Transformers, ONNX Runtime, TorchScript; `llama.cpp`/Ollama no son aplicables al ser un encoder y no un modelo generativo.
- Latencia y throughput: no se documentan cifras oficiales; por tamano, es esperable una latencia de milisegundos por lote en CPU y menor aun en GPU, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Capas / dimension | Contexto | GLUE (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BERT-Tiny (este modelo) | 4,4 M | 2 / 128 | no disponible | 64.2 | Apache 2.0 | Hugging Face |
| BERT-Mini | ~11,2 M | 4 / 256 | no disponible | 65.8 | Apache 2.0 | Hugging Face |
| BERT-Small | ~29,1 M | 4 / 512 | no disponible | 71.2 | Apache 2.0 | Hugging Face |
| BERT-Medium | ~41,6 M | 8 / 512 | no disponible | 73.5 | Apache 2.0 | Hugging Face |
| BERT-Base | ~110 M | 12 / 768 | 512 | no disponible en la info | Apache 2.0 | Hugging Face |

El modelo comparativo mas directo dentro de la familia es BERT-Mini (L=4, H=256), con 1,4 puntos mas de GLUE a cambio de aproximadamente 2,5 veces mas parametros.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse en texto web en ingles, puede heredar sesgos demograficos y culturales; no se publica una evaluacion de sesgos en la informacion disponible.
- Riesgo de alucinacion: al ser un encoder, no genera texto libre; el riesgo se traslada a la tarea de ajuste fino, donde puede producir clasificaciones erroneas por su baja capacidad.
- Limitaciones de idioma: solo ingles y sin distinguir mayusculas; su uso con castellano no esta recomendado.
- Rendimiento reducido: con ~4,4 millones de parametros, su puntuacion GLUE (64.2) es notablemente inferior a BERT-Base; no es adecuado para tareas que requieran razonamiento complejo o vocabulario amplio.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no hay restricciones de tipo no comercial.
- Caveat de procedencia: esta copia es un mirror de `nesoai-qa-org` con 0 descargas; se recomienda verificar la integridad comparandola con el original `google/bert_uncased_L-2_H-128_A-2` antes de usarla en produccion.
- Falta de datos de despliegue: no se documentan cuantizaciones oficiales ni plantillas de tokenizacion distintas de la de BERT; las tareas de produccion deben validar el pipeline completo (tokenizer, cabecera de clasificacion) en un entorno aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nesoai-qa-org/google-bert_uncased_L-2_H-128_A-2
- Modelo original de Google: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Articulo *Well-Read Students Learn Better*: https://arxiv.org/abs/1908.08962
- Repositorio oficial de BERT: https://github.com/google-research/bert/
