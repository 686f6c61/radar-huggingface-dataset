# umzcio/NemoChonk-Flash-422B-EXL3-mix-2.97bpw

## Resumen

NemoChonk-Flash-422B-EXL3-mix-2.97bpw es una cuantizacion del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview (revision `418b84aa`), publicada por el usuario umzcio en Hugging Face. El modelo original es un transformer de mezcla de expertos (MoE) de 422.000 millones de parametros totales con 24.000 millones activos, desarrollado por Mistral AI, y esta cuantizacion reduce el peso de los expertos enrutados a 2, 3 o 4 bits por peso mediante EXL3, con una media de 2,97 bits por peso de experto.

El problema que resuelve es el despliegue de un modelo fronterizo de 422B en hardware local asequible: el pack ocupa 171,6 GiB (frente a los 240,6 GiB de la version original en MXFP4), lo que permite servirlo en dos DGX Spark en paralelo de tensores (TP 2) con una ventana de 1.048.576 tokens, manteniendo el resto del modelo (atencion, router, expertos compartidos, embeddings y cabeza) en BF16 sin cambios respecto a la release.

Es relevante en diciembre de 2026 porque demuestra una tecnica de cuantizacion selectiva por capas guiada por divergencia KL, que supera al empaquetado uniforme de 3 bits en calidad (0,0183 nats de KL frente a 0,0276) y permite inferencia de contexto millonario en un par de equipos de escritorio de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 36 capas MoE; expertos enrutados cuantizados con EXL3, resto en BF16 |
| Parametros totales | 422B (segun nombre del modelo base) |
| Parametros activos | 24B (segun nombre del modelo base, A24B) |
| Longitud de contexto | 1.048.576 tokens (admitidos en 2 DGX Spark con TP 2) |
| Tipos de cuantizacion | EXL3 trellis codebook "mul1" con escalas de salida, a 2/3/4 bits por peso de experto (13 capas a 2 bits, 11 a 3 bits, 12 a 4 bits); media 2,97 bits; resto del modelo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors nativos de Mistral (`consolidated-*.safetensors`, `params.json`, `tekken.json`); no compatible con el layout de ficheros de ExLlamaV3 |

Datos adicionales:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 184,2 GB |
| Peso cargado por Spark (TP 2) | 84,60 GiB |
| Revision del modelo base | 418b84aa |
| Descargas / likes | 25 / 0 |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE de 422B parametros totales y 24B activos, con 36 capas de mezcla de expertos. Esta ficha no dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO), ya que la model card solo describe el proceso de cuantizacion.

La cuantizacion se realizo con EXL3 (trellis quantization del proyecto ExLlamaV3) sobre los expertos enrutados, dejando intactos en BF16 la atencion, el router, los expertos compartidos, los embeddings y la cabeza. Para elegir los bits por capa se convirtieron tres packs uniformes (2, 3 y 4 bits) y, para cada capa MoE, se midio el cambio de KL al subirla de 3 a 4 bits o al bajarla de 3 a 2 bits con el resto a 3 bits, sobre texto de cribado. Una regla voraz definida antes de ver los datos asigno el presupuesto de memoria (maximo 70,6 GiB de expertos por Spark) a las capas con mayor ganancia por GiB. La calibracion uso 250 filas de 2.048 tokens del corpus incluido en ExLlamaV3. El pack final se valido en texto reservado distinto. La cuantizacion no incluye la capa MTP ni el codificador de vision; la primera release sirve texto sin borradores especulativos.

## Capacidades

- Generacion de texto en contexto largo: admite prompts de hasta 1.048.576 tokens en dos DGX Spark, con verificacion de aguja incluida en una prueba de 969.242 tokens.
- Razonamiento de multiples pasos: puntua 90,4% en GPQA Diamond, 87,4% en MMLU-Pro y 95,8% en AIME 2025 con 4 muestras por problema.
- Generacion de codigo: 76,6% en LiveBench coding y 78,7% de tareas resueltas en Terminal-Bench 2.1.
- Tool calling y function calling: BFCL live 77,5% y BFCL multi-turn 67,0%.
- Seguimiento de instrucciones: 94,5% en IFEval (prompt-level strict).
- Razonamiento sobre contextos largos (32K y 128K): 88,8% en RULER.
- Modo de razonamiento configurable: la evaluacion se ejecuto sin enviar el parametro de esfuerzo de razonamiento y con temperatura 1,0, top-p 1,0 y min-p 0,005.
- Capacidades multimodales: el codificador de vision no esta incluido en este pack, por lo que solo se sirve texto.
- Descargas especulativas: no incluidas (capa MTP omitida en esta primera release).

## Casos de uso

- Atencion al cliente automatizada con conversaciones multi-turno muy largas: el modelo admite hasta 1.048.576 tokens en una sola secuencia, lo que permite arrastrar historiales extensos y documentacion de producto sin truncamiento, desplegando en dos DGX Spark con TP 2.
- Analisis de repositorios de codigo completos: un contexto de un millon de tokens permite cargar arboles de codigo enteros y realizar tareas de revision, refactorizacion o documentacion, con 76,6% en LiveBench coding como referencia de calidad.
- Agentes autonomos de linea de comandos: su 78,7% en Terminal-Bench 2.1 y su soporte de tool calling (BFCL live 77,5%) lo hacen adecuado para agentes que ejecutan comandos y gestionan ficheros en entornos sandbox.
- Razonamiento matematico y cientifico asistido: 95,8% en AIME 2025 y 90,4% en GPQA Diamond permiten usarlo como tutor o validador de problemas complejos de matematicas y fisica en entornos sin acceso a la nube.
- Generacion de informes sobre corpus extensos con RULER 88,8%: por ejemplo, resumir normativa o expedientes de cientos de miles de tokens manteniendo la extraccion de datos concretos.
- Despliegue en laboratorio con hardware propio: al caber en dos DGX Spark (84,60 GiB por nodo), equipos con memoria unificada pueden servir un modelo de clase 422B sin depender de proveedores externos, con decodificacion de 13,41-13,76 tok/s en un flujo y 43,48-43,73 tok/s en cuatro flujos.
- Evaluacion comparativa de tecnicas de cuantizacion: su pack mixto por capas sirve como referencia reproducible frente a uniformes de 2, 3 y 4 bits, con KL medido y acuerdo top-1 documentados.

## Benchmarks y rendimiento

Calidad de cuantizacion (texto reservado, 7 ventanas de 2.048 tokens de WikiText y codigo Python, puntuado en ExLlamaV3, frente a los expertos MXFP4 de la release):

| Expertos | Bits por peso | KL (nats) | Acuerdo top-1 |
|---|---|---|---|
| Uniforme 2 bits | 2,0 | 0,1088 | 91,65% |
| Uniforme 3 bits (no cabe en dos Sparks) | 3,0 | 0,0276 | 95,73% |
| Mezcla de este pack | 2,97 | 0,0183 | 96,68% |
| Uniforme 4 bits (no cabe en dos Sparks) | 4,0 | 0,0087 | 97,66% |

Comparacion en servicio (dos Sparks con TensorFold frente a cuatro Sparks con vLLM y expertos MXFP4, 8 ventanas de 2.048 tokens de WikiText-2): acuerdo top-1 del 95,33% en 8.184 posiciones, KL sobre los 20 tokens principales de 0,0237, perplejidad 2,932 frente a 2,866.

Suite ZR Evaluation 2026.11-2 (TP 2 en dos Sparks, 4 flujos de 262.144 tokens, muestreo temperatura 1,0, top-p 1,0, min-p 0,005):

| Test | Items puntuados / esperados | Errores o timeouts | Cap alcanzado | Resultado |
|---|---|---|---|---|
| GPQA Diamond | 198 / 198 | 0 | 5 | 90,4% ±2,1 |
| MMLU-Pro | 700 / 700 | 0 | 0 | 87,4% ±1,3 |
| AIME 2025 (30 problemas x 4) | 120 / 120 | 0 | 5 | 95,8% ±3,0 |
| IFEval (prompt-level strict) | 541 / 541 | 0 | 0 | 94,5% ±1,0 |
| LiveBench coding | 128 / 128 | 0 | 1 | 76,6% ±3,8 |
| BFCL multi-turn | 100 / 100 | 0 | 0 | 67,0% ±4,7 |
| BFCL live | 200 / 200 | 0 | 0 | 77,5% ±3,0 |
| RULER (32K y 128K) | 80 / 80 | 0 | 9 | 88,8% ±3,6 |
| Terminal-Bench 2.1 (limites de tiempo x6) | 89 / 89 | 0 | 0 | 70 de 89 resueltos, 78,7% ±4,4 |

Velocidad (dos Sparks, TP 2, 256 tokens por peticion, contexto 65.536 x 4, sin borradores, decodificacion eager, tokens por segundo totales):

| Carga | 1 flujo | 2 flujos | 4 flujos |
|---|---|---|---|
| Prosa, greedy | 13,76 | 25,21 | 43,48 |
| Codigo, greedy | 13,76 | 25,74 | 43,65 |
| Conteo, greedy | 13,41 | 25,07 | 43,73 |
| Prosa, T 0,7 | 13,63 | 24,49 | 41,42 |

Lectura de prompt en frio: 472 / 471 / 475 tokens por segundo con prompts de 1.674 / 6.590 / 26.253 tokens; un prompt de 969.242 tokens tardo 10.864 s hasta el primer token. Como referencia, la release en cuatro Sparks (vLLM, MXFP4) decodifico 12,98-13,49 tok/s en un flujo y 38,6-41,2 en cuatro, y leyo prompts entre 2,0 y 3,8 veces mas rapido.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 84,60 GiB de pesos por Spark con TP 2 en dos DGX Spark, mas 12,2 GiB de reserva del motor de TensorFold. Margen admitido: 6,3-7,0 GiB con 1 flujo de 1.048.576 tokens, 0,45 GiB con 7 flujos de 262.144 tokens, 8,33 GiB con 4 flujos de 65.536 tokens y 4 GiB de cache de prompt.
- GPU recomendadas: dos NVIDIA DGX Spark (el destino de diseno); con cuatro Sparks se puede servir la release sin cuantizar con vLLM. No se describe despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una unica GPU de consumo convencional por el tamano del pack (171,6 GiB); el escenario previsto es memoria unificada distribuida en dos nodos.
- Opciones de despliegue: ruta CUDA de NemoChonk de TensorFold con la serie de parches https://github.com/zrresearch/nemochonk-flash-sparks y su receta. Los ficheros mantienen el layout nativo de Mistral y no siguen el layout de ExLlamaV3 (aunque los tensores de expertos son EXL3), por lo que ExLlamaV3 se ha usado solo para puntuar calidad, no como motor de servicio.
- Latencia y throughput: decodificacion de 13,41-13,76 tok/s (un flujo) y 43,48-43,73 tok/s (cuatro flujos); lectura de prompt de 471-475 tok/s en frio; 10.864 s de tiempo hasta el primer token para un prompt de 969.242 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-EXL3-mix-2.97bpw | 422B totales, 24B activos | 1.048.576 tokens (en 2 DGX Spark) | EXL3 mixto 2/3/4 bits en expertos, BF16 en resto; safetensors nativos | mistral-5-ecosystem-open-weight-license | Hugging Face (umzcio) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (release) | 422B totales, 24B activos | no disponible | MXFP4 en expertos, 240,6 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI); sirve en 4 Sparks con vLLM |
| Uniforme 3 o 4 bits del mismo modelo (referencia interna) | 422B totales, 24B activos | no disponible | EXL3 uniforme | no disponible | no disponible; no cabe en dos Sparks |

Comparacion de calidad entre las tres variantes del mismo modelo base: uniforme 3 bits obtiene KL 0,0276 y 95,73% de acuerdo top-1; esta mezcla, con menos bits (2,97), obtiene KL 0,0183 y 96,68%; uniforme 4 bits obtiene KL 0,0087 y 97,66%. La mezcla mejora 0,0093 nats frente al uniforme de 3 bits (intervalo de confianza del 95%: 0,0056-0,0125). No se identifican modelos alternativos de otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- No incluye la capa MTP ni el codificador de vision: no hay decodificacion especulativa ni capacidades multimodales en este pack.
- Los ficheros no siguen el layout de ExLlamaV3; servirlo requiere la ruta CUDA de TensorFold con los parches del repositorio nemochonk-flash-sparks, lo que restringe las opciones de despliegue.
- La perdida de calidad es medible pero pequena: KL 0,0183 nats y 96,68% de acuerdo top-1 frente a la release; la perplejidad en servicio sube de 2,866 a 2,932. En tareas sensibles a la fidelidad de tokens conviene tenerla en cuenta.
- Advertencia sobre respuestas que alcanzan el limite de 32.768 tokens: 5 de 198 items en GPQA Diamond, 5 de 120 en AIME 2025, 1 de 128 en LiveBench coding y 9 de 80 en RULER alcanzaron el cap; una respuesta truncada habitualmente puntua como incorrecta. Los 9 items de RULER afectados son de extraccion de palabras comunes.
- En Terminal-Bench 2.1, 11 tareas alcanzaron el limite de tiempo del agente (x6) y solo 1 paso el verificador; el rendimiento en tareas agenticas de larga duracion puede degradarse.
- BFCL multi-turn (67,0%) es el resultado mas bajo de la suite: el uso de tool calling con muchas interacciones encadenadas tiene margen de mejora.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso comercial que no se detallan en la informacion disponible; hay que revisar el fichero LICENSE.md del repositorio antes del uso en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; se aplican las advertencias generales del modelo base.
- Idiomas soportados: no disponibles en la ficha; no se garantiza el rendimiento multilingue mas alla de lo que soporte la tokenizacion Tekken.
- Despliegue en un solo nodo: el pack no cabe en una DGX Spark individual (84,60 GiB de pesos mas 12,2 GiB de reserva sobre memoria unificada de un nodo); se requiere TP 2 como minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umzcio/NemoChonk-Flash-422B-EXL3-mix-2.97bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de parches para dos DGX Spark: https://github.com/zrresearch/nemochonk-flash-sparks
- Licencia: LICENSE.md en el repositorio del modelo
