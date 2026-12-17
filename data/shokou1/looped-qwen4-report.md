# Shokou1/looped-qwen4-report

## Resumen

"Sparse-Loop Hybrid: A Technical Report" (ID `Shokou1/looped-qwen4-report`) no es un modelo de pesos, sino un informe tecnico publicado en Hugging Face por Yian Wang (investigacion independiente, diciembre de 2026) que estudia el *looping* de capas locales: ejecutar mas de una vez un bloque contiguo de capas intermedias de un transformer, con los mismos pesos, para intercambiar latencia de decodificacion por calidad de razonamiento y de contexto largo. El trabajo tiene dos partes: el estudio de entrenamiento SLH sobre Qwen3.5-4B y una implementacion en tiempo de inferencia sobre Qwen4-35B-A3B mediante un parche a llama.cpp.

La relevancia del informe es fundamentalmente metodologica y de resultados negativos: documenta que, bajo un presupuesto de 128 actualizaciones, el bucle aprendido solo mezcla alrededor del 1,6 % de la senal de la segunda pasada en el flujo residual y que las diferencias de calidad entre variantes caen dentro del ruido de decodificacion; ademas, el bucle en inferencia sobre Qwen4-35B-A3B degrada GPQA Diamond de forma estadisticamente significativa (p = 0,040) a cambio de un coste de decodificacion del +6,67 %. El repositorio ocupa 0,0 GB y contiene el PDF, HTML, Markdown, JSON de evidencia y registros de pruebas de imagen, no pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: informe tecnico sobre transformers hibridos (Gated DeltaNet + atencion dispersa / GQA) con mezcla de expertos y looping de capas locales |
| Parametros totales | No disponible (el objeto de estudio es Qwen4-35B-A3B, con 35B totales y 3B activos segun su nombre, y Qwen3.5-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las mediciones de cache se realizan a 4K de contexto) |
| Tipos de cuantizacion | No disponible (los modelos vinculados se publican en variantes q4 y q3) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | No aplicable: el repositorio contiene documentacion (paper.pdf, paper.html, paper.md) y evidencia en JSON/Markdown; los pesos estan en repositorios separados |

## Arquitectura y entrenamiento

El informe cubre dos lineas. La primera, SLH (Sparse-Loop Hybrid), reentrena el 50 % central de las 32 capas del modelo de texto Qwen3.5-4B (12 capas Gated DeltaNet y 4 de atencion con query agrupada) como segunda pasada, comparando seis variantes controladas bajo el mismo protocolo de datos, optimizador y evaluacion: LoRA estandar de una sola pasada, KV independiente frente a compartida en la segunda pasada, KV con ventana, enrutado FFN por token y ticks de inactividad aprendidos. Con un presupuesto de 128 actualizaciones, la puerta aprendida alcanza tanh gamma = 0,0150-0,0166 (aproximadamente 1,6 % de mezcla de la segunda pasada) y ninguna variante se separa del control con KV compartida (p >= 0,5); el enrutado FFN por token anade un +9,7 % de latencia de decodificacion con una tasa de paso del 37,1 % y 1,186x FLOPs teoricos de FFN.

La segunda linea aplica la misma idea en inferencia sobre Qwen4-35B-A3B, un modelo de 40 capas hibrido de Gated DeltaNet y atencion dispersa con mezcla de expertos, embedding n-gram de 20B, cabeza borrador MTP y codificador de vision. Un parche a llama.cpp reejecuta las capas 20-23 (indexacion desde cero) dos o tres veces, manteniendo por pasada estado independiente de clave/valor QSA, indexador y estado recurrente/convolucional de Gated DeltaNet; un coeficiente opcional de escritura controla como entra la pasada extra en la capa 24, y la cabeza MTP oficial y el proyector de vision siguen siendo utilizables. En una RTX 5090 Laptop (24 GB), la variante 2x decodifica a 14,11 ms/token frente a 13,22 ms/token de una pasada (+6,67 %, de 75,63 a 70,90 tok/s), y la cache crece 16,29 MiB por pasada anadida a 4K de contexto (8 MiB de KV QSA, 2 MiB de indexador y 6,29 MiB de GDN).

## Capacidades

- El repositorio no ofrece un modelo ejecutable propio: su contenido son informe, evidencia y enlaces a pesos en repositorios hermanos.
- Documenta un runtime parcheado de llama.cpp capaz de ejecutar capas 20-23 dos o tres veces con estado independiente por pasada.
- Soporta el uso de la cabeza MTP oficial y del proyector de vision de Qwen4-35B-A3B junto con el bucle.
- Verifica entrada de imagen en las variantes 1x, 2x y 3x: todas leen el digito "42" y tres formas coloreadas, y transcriben exactamente el texto renderizado "QWEN4 37" en fuente regular.
- Incluye un paquete de reproduccion con parches de runtime, lanzadores, scripts de prueba y hashes.
- No se describe soporte de tool calling, agentes ni capacidades multilingues propias; el informe esta en ingles y chino.

## Casos de uso

- Evaluacion de tecnicas de looping de capas: el informe sirve como referencia metodologica para investigadores que quieran medir si reejecutar capas intermedias mejora razonamiento antes de invertir en entrenamiento.
- Auditoria de resultados negativos: los datos permiten contrastar afirmaciones sobre "recurrent depth" con mediciones controladas (p. ej. McNemar exacto p = 0,040 en GPQA Diamond).
- Reproduccion de experimentos en llama.cpp: el parche y los lanzadores permiten replicar el runtime 2x/3x sobre Qwen4-35B-A3B en hardware consumer de 24 GB.
- Analisis de coste de cache en contexto largo: las cifras de 16,29 MiB por pasada a 4K sirven para dimensionar memoria en despliegues on-device.
- Estudio de eficiencia de tokens en reparacion de codigo: el ejemplo documentado sugiere un 3,7 % menos de tokens de salida con el mismo numero de tests superados, util para disenar experimentos de eficiencia.
- Pruebas de vision con pesos oficiales: los registros de image-input-smoke.json permiten validar que un runtime modificado no rompe la ruta multimodal.

## Benchmarks y rendimiento

| Resultado | Valor |
|---|---|
| Bucle SLH entrenado, puerta final | tanh gamma = 0,0150-0,0166 (aprox. 1,6 % de mezcla); ninguna variante se separa del control con KV compartida (p >= 0,5) |
| Enrutado FFN por token (variante D) | +9,7 % de latencia de decodificacion, tasa de paso 37,1 %, 1,186x FLOPs teoricos de FFN |
| Coste de decodificacion Qwen4 2x | 13,223 -> 14,105 ms/token (+6,67 %), 75,63 -> 70,90 tok/s |
| Cache extra Qwen4 2x | 8 (KV QSA) + 2 (indexador) + 6,29 (GDN) = 16,29 MiB por pasada a 4K |
| GPQA Diamond, 2x a intensidad completa | 81/198 -> 65/198 (19 ganadas / 35 perdidas, McNemar exacto p = 0,040, sin correccion) |
| GPQA Diamond, 2x a media intensidad | 73/198 |
| GPQA Diamond, 3x (subconjunto de 156 items) | 54 frente a 66 de 1x en los mismos 156 items (p = 0,134) |
| Entrada de imagen | todas las variantes leen "42" y tres formas coloreadas; transcripcion exacta de "QWEN4 37" |

## Requisitos de hardware

- VRAM: el informe no publica requisitos de VRAM del modelo base; las mediciones se realizan en una RTX 5090 Laptop con 24 GB, donde caben las variantes 2x y 3x cuantizadas en q4 y q3.
- GPU recomendadas: RTX 5090 Laptop (24 GB) es la unica plataforma medida; no hay datos para A100, H100 ni otras.
- GPU consumer: si, el runtime 2x/3x se ejecuta en una GPU consumer de 24 GB con pesos q4/q3.
- Despliegue: llama.cpp parcheado; los repositorios vinculados incluyen variantes 2x-q4, 3x-q4, 2x-q3 y 3x-q3.
- Latencia y throughput: 14,11 ms/token (70,90 tok/s) en 2x frente a 13,22 ms/token (75,63 tok/s) en 1x sobre RTX 5090 Laptop; cache extra de 16,29 MiB por pasada a 4K.

## Comparativa con modelos similares

| Aspecto | Este informe (looped Qwen4-35B-A3B) | Qwen4-35B-A3B sin bucle (1x) | Qwen3.5-4B (objeto del estudio SLH) |
|---|---|---|---|
| Parametros | No disponible (objeto: 35B totales / 3B activos) | 35B totales / 3B activos (segun nombre) | 4B, 32 capas |
| Contexto | No disponible (medido a 4K) | No disponible | No disponible |
| GPQA Diamond | 65/198 (2x completo), 73/198 (2x medio), 54/156 (3x) | 81/198, 66/156 | No disponible |
| Latencia | 14,11 ms/token (2x) | 13,22 ms/token | No disponible |
| Licencia | cc-by-4.0 (informe) | No disponible | No disponible |
| Disponibilidad | Repositorio de documentacion y evidencia | Repositorios de pesos q4/q3 vinculados | No disponible |

No se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es documentacion y evidencia; para ejecutar el modelo hay que acudir a los repositorios vinculados.
- Resultado negativo principal: el bucle 2x a intensidad completa degrada GPQA Diamond de 81/198 a 65/198 con significacion estadistica (p = 0,040, sin correccion por comparaciones multiples).
- El bucle 3x no mejora sobre 1x en el subconjunto de 156 items (54 frente a 66, p = 0,134).
- El bucle SLH entrenado con 128 actualizaciones apenas mezcla senal (1,6 %); el presupuesto de entrenamiento es muy limitado y las conclusiones no se extrapolan a entrenamientos mayores.
- El enrutado FFN por token y los ticks de inactividad anaden coste sin beneficio medible.
- La cache crece 16,29 MiB por pasada a 4K, lo que penaliza contextos largos y despliegues con poca memoria.
- Las mediciones de rendimiento provienen de una unica plataforma (RTX 5090 Laptop, 24 GB); no hay datos de latencia en GPUs de centro de datos.
- La licencia cc-by-4.0 cubre el informe y la evidencia; la licencia de los pesos de Qwen4-35B-A3B y Qwen3.5-4B no se indica en la informacion disponible.
- No hay datos de sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en esta ficha.

## Enlaces

- Repositorio del informe: https://huggingface.co/Shokou1/looped-qwen4-report
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Pesos 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Pesos 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Pesos 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Pesos 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Coleccion: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Space del proyecto: https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- Paper (PDF, dentro del repositorio): ./paper.pdf
- Paper (HTML, dentro del repositorio): ./paper.html
- Evidencia: ./evidence/numbers.json, ./evidence/inventory.md, ./evidence/image-input-smoke.json
