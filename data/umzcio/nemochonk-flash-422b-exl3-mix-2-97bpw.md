# umzcio/NemoChonk-Flash-422B-EXL3-mix-2.97bpw

## Resumen

NemoChonk-Flash-422B-EXL3-mix-2.97bpw es una cuantizacion del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (revision `418b84aa`), publicada por el usuario umzcio. Se trata de un modelo Mixture-of-Experts de 422.000 millones de parametros totales con 24.000 millones activos (A24B), en el que unicamente los expertos enrutados de las 36 capas MoE han sido cuantizados con EXL3 (trellis codebook "mul1", escalas de salida activadas) a 2, 3 o 4 bits por peso, seleccionados capa por capa segun la KL medida. El resto de los tensores (atencion, GDP, router, expertos compartidos, embeddings y cabeza de salida) permanece en BF16, byte a byte identico al release.

El objetivo es reducir el peso del modelo de 240,6 GiB a 171,6 GiB para que quepa en dos equipos DGX Spark con tensor parallel 2 y una ventana de contexto de 1.048.576 tokens. El resultado son 2,97 bits por peso de experto de media (13 capas a 2 bits, 11 a 3 bits y 12 a 4 bits), con una KL de 0,0183 nats frente a los expertos MXFP4 del release original, y un 96,68% de acuerdo en top-1 sobre texto de validacion.

Es relevante porque demuestra que una mezcla de precisiones por capa basada en medicion de KL puede superar a una cuantizacion uniforme de 3 bits (que no cabe en dos Sparks) con un coste de 2,97 bits, permitiendo servir un modelo de 422B en hardware de consumo profesional con contexto de un millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (36 capas MoE), expertos enrutados cuantizados EXL3; resto en BF16 |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (A24B) |
| Longitud de contexto | 1.048.576 tokens (soportado en configuracion TP 2 con dos DGX Spark) |
| Tipos de cuantizacion | EXL3 (trellis codebook "mul1", escalas de salida) a 2, 3 y 4 bits por peso de experto; media 2,97 bits; resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", terminos comerciales del release original) |
| Formato de pesos | safetensors nativos de Mistral (`consolidated-*.safetensors`), `params.json`, `tekken.json`; no usa el layout de ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base es NemoChonk-Flash-422B-A24B-Preview de Mistral AI, un transformer Mixture-of-Experts con 36 capas MoE y 422B parametros totales de los que 24B estan activos por token. Esta cuantizacion mantiene intactos en BF16 la atencion, el GDP, el router, los expertos compartidos, los embeddings y la cabeza de salida (1.356 tensores verificados byte a byte contra el release), y solo comprime los expertos enrutados.

La seleccion de precision por capa se hizo con un procedimiento medido: se convirtieron tres packs uniformes (2, 3 y 4 bits) y, para cada capa MoE, se midio el cambio de KL al subir esa capa de 3 a 4 bits o bajarla de 3 a 2 bits, con el resto del modelo a 3 bits, sobre texto de cribado. Una regla voraz definida antes de ver los datos asigno el presupuesto de memoria (maximo 70,6 GiB de expertos por Spark) a las capas con mayor ganancia por GiB. La mezcla se acepto sobre texto de validacion independiente. La calibracion uso 250 filas de 2.048 tokens del corpus incluido en ExLlamaV3.

No se incluyen la capa MTP ni el codificador de vision; el release sirve solo texto sin drafts. La cuantizacion se ejecuta sobre la ruta CUDA de NemoChonk de TensorFold con un parche publicado en GitHub.

## Capacidades

- Generacion de texto en contexto largo: ventana de hasta 1.048.576 tokens en configuracion de dos DGX Spark con TP 2.
- Razonamiento y generacion de codigo: el model card reporta evaluacion sobre texto de WikiText y codigo Python.
- Capacidad de recuperacion en contexto muy largo: se verifico la localizacion de una aguja (needle) en un prompt de 969.242 tokens.
- Servicio multi-stream: hasta 7 streams concurrentes a 262.144 tokens o 4 streams a 65.536 tokens con 4 GiB de cache de prompt.
- Modo texto unicamente: no incluye vision ni audio (el codificador de vision no esta en el pack).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.
- Multilingue: no disponible.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir bases de codigo completas o libros tecnicos en un solo prompt y responder preguntas sobre ellos; se verifico recuperacion de informacion en prompts de casi un millon de tokens.
- Servicio de generacion de codigo en produccion: el modelo rinde 13,76 tok/s en un stream y 43,65 tok/s en cuatro streams con prompts de codigo, suficiente para asistentes de autocompletado o generacion de funciones en pipelines internos.
- Procesamiento por lotes de documentos largos: con 4 streams concurrentes a 65.536 tokens y 4 GiB de cache de prompt, es adecuado para resumir, clasificar o extraer informacion de contratos, informes o articulos extensos.
- Investigacion sobre cuantizacion de MoE: la mezcla por capa basada en KL y el codigo de parche publicado sirven como referencia reproducible para estudiar el compromiso entre bits por peso y calidad en modelos de 422B.
- Despliegue on-premise en hardware acotado: dos DGX Spark con TP 2 permiten servir un modelo de 422B sin cluster de GPUs de datacenter, util para entornos con requisitos de soberania de datos.
- Evaluacion de calidad de cuantizaciones: las metricas de KL y acuerdo top-1 publicadas (0,0183 nats, 96,68%) permiten usar el pack como linea base en estudios comparativos de esquemas de cuantizacion.
- Generacion de texto de dominio general: 13,76 tok/s en prosa con decodificacion voraz, adecuado para tareas interactivas de un solo usuario.

## Benchmarks y rendimiento

Calidad de los expertos frente a los MXFP4 del release, vocabulario completo, sobre texto de validacion (7 ventanas de 2.048 tokens de WikiText y codigo Python), evaluado en ExLlamaV3:

| Expertos | Bits por peso de experto | KL (nats) | Acuerdo top-1 |
|---|---|---|---|
| Uniforme 2 bits | 2,0 | 0,1088 | 91,65% |
| Uniforme 3 bits (no cabe en dos Sparks) | 3,0 | 0,0276 | 95,73% |
| **Esta mezcla** | **2,97** | **0,0183** | **96,68%** |
| Uniforme 4 bits (no cabe en dos Sparks) | 4,0 | 0,0087 | 97,66% |

La mezcla esta 0,0093 nats por debajo de la uniforme de 3 bits (intervalo del 95%: 0,0056-0,0125, bootstrap por bloques sobre posiciones).

Comparacion en servicio: dos Sparks con este pack (TensorFold) frente al release en cuatro Sparks (vLLM, expertos MXFP4), sobre 8 ventanas de 2.048 tokens de WikiText-2: acuerdo top-1 del 95,33% en 8.184 posiciones, KL sobre los 20 tokens mas probables del build de cuatro Sparks de 0,0237, perplejidad 2,932 frente a 2,866. Evaluado el mismo pack en ExLlamaV3: 95,34% top-1 y KL 0,0230 (el release en ExLlamaV3: 98,70% y 0,0021). El pack explica el 97% de la brecha de KL y toda la perdida de top-1; el port anade un 2,9% a la KL del pack.

Velocidad en dos Sparks con TP 2, 256 tokens por peticion, prompts distintos por stream, tokens totales por segundo, contexto 65.536 x 4, sin drafts, decodificacion eager:

| Carga | 1 stream | 2 streams | 4 streams |
|---|---|---|---|
| Prosa, voraz | 13,76 | 25,21 | 43,48 |
| Codigo, voraz | 13,76 | 25,74 | 43,65 |
| Conteo, voraz | 13,41 | 25,07 | 43,73 |
| Prosa, T 0,7 | 13,63 | 24,49 | 41,42 |

Lectura de prompt en frio: 472 / 471 / 475 tokens por segundo con 1.674 / 6.590 / 26.253 tokens. Un prompt de 969.242 tokens tardo 10.864 s hasta el primer token (aguja encontrada). Para comparar, el release en cuatro Sparks (vLLM, MXFP4) decodifico 12,98-13,49 tok/s con 1 stream y 38,6-41,2 con 4, y leyo prompts entre 2,0 y 3,8 veces mas rapido.

## Requisitos de hardware

- VRAM estimada: 84,60 GiB de pesos cargados por Spark en TP 2 (dos equipos), con 12,2 GiB de reserva del motor segun la regla de TensorFold sobre memoria unificada.
- Memoria admisible por Spark: 6,3-7,0 GiB libres para 1 stream a 1.048.576 tokens; 0,45 GiB libres para 7 streams a 262.144 tokens; 8,33 GiB libres para 4 streams a 65.536 tokens mas 4 GiB de cache de prompt.
- GPU recomendadas: dos DGX Spark con tensor parallel 2 (configuracion objetivo documentada). No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU de consumo individual; el requisito minimo documentado es el par de DGX Spark.
- Opciones de despliegue: ruta CUDA de NemoChonk de TensorFold con el parche https://github.com/zrresearch/nemochonk-flash-sparks; evaluacion de calidad en ExLlamaV3. El pack no sigue el layout de ficheros de ExLlamaV3, por lo que no se sirve directamente con esa herramienta.
- Latencia y throughput: 13,76 tok/s con 1 stream y 43,48-43,73 tok/s con 4 streams en decodificacion voraz; lectura de prompt en frio de unos 472-475 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs release) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-EXL3-mix-2.97bpw (este) | 422B totales / 24B activos, expertos a 2,97 bits | 1.048.576 tokens en dos Sparks | 0,0183 nats, 96,68% top-1 | mistral-5-ecosystem-open-weight-license | Hugging Face, 2 descargas |
| NemoChonk-Flash-422B-A24B-Preview (release) | 422B / 24B, expertos MXFP4 | no disponible en la informacion | Referencia (0 nats) | mistral-5-ecosystem-open-weight-license | Hugging Face, modelo base |
| Cuantizacion uniforme 3 bits del mismo base | 422B / 24B, expertos a 3 bits | no disponible | 0,0276 nats, 95,73% top-1 | mistral-5-ecosystem-open-weight-license | No cabe en dos Sparks |
| Cuantizacion uniforme 4 bits del mismo base | 422B / 24B, expertos a 4 bits | no disponible | 0,0087 nats, 97,66% top-1 | mistral-5-ecosystem-open-weight-license | No cabe en dos Sparks |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas voraces no son repetibles entre ejecuciones en la ruta de servicio: coinciden hasta el primer paso en que los dos tokens mas probables estan a menos de 0,145 nats; no se detectaron divergencias fuera de ese caso en 4 prompts de prueba.
- Solo texto: no incluye codificador de vision ni capa MTP, por lo que no hay drafts especulativos.
- La cuantizacion introduce una perdida medible de calidad: 0,0183 nats de KL y 3,32% de perdida de acuerdo top-1 frente a los expertos MXFP4 del release, y la perplejidad en servicio sube de 2,866 a 2,932.
- La lectura de prompts es entre 2,0 y 3,8 veces mas lenta que el release en cuatro Sparks con vLLM; un prompt de 969.242 tokens tardo 10.864 s hasta el primer token.
- El despliegue requiere el parche de TensorFold publicado en GitHub; no es compatible con el layout de ficheros de ExLlamaV3 para servicio.
- La licencia mistral-5-ecosystem-open-weight-license impone sus terminos comerciales sin cambios; es necesario revisar `LICENSE.md` antes de uso comercial.
- El modelo tiene 2 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni validacion por terceros.
- Idiomas soportados no documentados; el model card no especifica cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/umzcio/NemoChonk-Flash-422B-EXL3-mix-2.97bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Parche de servicio TensorFold: https://github.com/zrresearch/nemochonk-flash-sparks
- Licencia: LICENSE.md en el repositorio de Hugging Face
