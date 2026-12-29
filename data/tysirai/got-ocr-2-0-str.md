# tysirai/GOT-OCR-2.0-STR

## Resumen

GOT-OCR-2.0-STR es una variante especializada en reconocimiento de texto en escena (scene text recognition, STR) construida sobre GOT-OCR 2.0, un modelo de vision-lenguaje (VLM) orientado a OCR general. La publica el usuario tysirai en Hugging Face bajo el identificador `tysirai/GOT-OCR-2.0-STR`, con licencia Apache 2.0 y pipeline `image-to-text`. El modelo resuelve la transcripcion de texto presente en imagenes, incluyendo texto impreso, curvas, orientaciones multiples y fotografias de escena.

El modelo se distribuye como un artefacto gestionado por la libreria `tysirai`, etiquetado como "hosted", lo que indica que la inferencia se realiza a traves de la plataforma del autor mas que mediante descarga directa de pesos. El repositorio ocupa 0,0 GB y contiene pesos en formato safetensors. La arquitectura concreta, el numero de parametros, la longitud de contexto y los datos de entrenamiento no se detallan en la informacion disponible.

Su relevancia actual radica en la evaluacion publica sobre doce conjuntos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y dos subconjuntos de Union14M-L), con resultados declarados por el autor no verificados, que permiten comparar el rendimiento en texto regular frente a texto curvo, artistico o multiforientado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en GOT-OCR 2.0; detalle interno no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (codigo y pesos; datos de entrenamiento no revelados) |
| Formato de pesos | Safetensors (repositorio alojado, 0,0 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como descendiente de GOT-OCR 2.0 y lo etiqueta como VLM para tareas de `str/recognition`. No se documenta la arquitectura exacta (vision encoder, backbone de lenguaje, mecanismo de fusion), el numero de parametros ni la resolucion de entrada. El identificador `GOT-OCR-2.0-STR` sugiere un ajuste fino del modelo base para reconocimiento de texto en escena, pero el procedimiento de ajuste no se describe.

Tampoco se publican el numero de tokens de entrenamiento, la composicion del dataset (aunque se evalua sobre benchmarks estandar de STR), ni si se aplicaron tecnicas de RLHF o DPO. La licencia indica que los datos de entrenamiento son "undisclosed". La libreria de inferencia es `tysirai`, con la etiqueta "hosted" y version `v1`.

## Capacidades

- Reconocimiento de texto en imagen (scene text recognition), salida en texto.
- Transcripcion de texto regular en imagenes: impreso, escenas naturales y documentos.
- Manejo de texto curvo, artistico y con distorsion, evaluado en subconjuntos de Union14M-L.
- Evaluacion en texto multiforientado (multi-oriented), aunque con rendimiento mas bajo.
- Reconocimiento en imagenes con diferente escala (TextZoom) y texto en escenas naturales (COCO-Text).
- Soporte de digitos y texto numerico en escenas (SVHN).
- No se documentan capacidades de razonamiento, generacion libre, tool calling, agentes, vision general, audio ni modo "thinking".
- Soporte multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo transcribe texto en escenas naturales (COCO-Text, SVT), util para inventariar senaletica o carteleria en imagenes de campo.
- Lectura de matricula y numeracion: con rendimiento declarado de 80,0 % de precision de palabra en SVHN, puede aplicarse a reconocimiento de digitos en escenas controladas, con verificacion humana posterior.
- Procesamiento de documentos fotografados: adecuado para texto impreso en documentos escaneados o fotografiados (IIIT5K, IC13), integrable en pipelines de gestion documental.
- Analisis de texto artistico y estilizado: con 60,78 % en el subconjunto artistic de Union14M-L, sirve para extraer texto de logotipos o disenos con revision manual.
- Extraccion de texto en imagenes de baja resolucion o escalado: TextZoom arroja 91,4 %, por lo que es util en digitalizacion de capturas reescaladas.
- Procesamiento por lotes via API alojada: al estar etiquetado como "hosted", permite consumir la inferencia como servicio sin gestionar pesos, util en prototipos.
- Filtro de contenido textual en imagenes: puede emplearse para detectar y transcribir texto sobrescrito en imagenes de redes sociales, con la cautela de los sesgos de alucinacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), fuente: TysirAI str board 2026.6, run `64f9b1c7cf42c9e5`.

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 96,73 | 98,71 |
| SVT | test | 93,20 | 97,71 |
| IC03 | test | 94,95 | 97,31 |
| IC13 | test | 95,62 | 98,13 |
| IC15 | test | 84,40 | 93,30 |
| SVTP | test | 87,44 | 94,32 |
| CUTE80 | test | 92,71 | 96,72 |
| SVHN | test | 80,00 | 80,42 |
| COCO-Text-V2 | valid | 72,28 | 84,27 |
| TextZoom | test | 91,40 | 95,11 |
| Union14M-L curve | benchmark_curve | 72,84 | 89,67 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 40,69 | 60,89 |
| Union14M-L artistic | benchmark_artistic | 60,78 | 84,03 |

No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales de LLM, ya que la tarea es image-to-text.

## Requisitos de hardware

- VRAM estimada: no disponible (no se declaran parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: modelo "hosted" en la plataforma tysirai; no se documentan vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|
| tysirai/GOT-OCR-2.0-STR | VLM STR (hosted) | Apache 2.0 | Hugging Face (API/plataforma) | IIIT5K 96,73 % (no verificado) |
| GOT-OCR 2.0 (base, referencia) | VLM OCR general | Apache 2.0 | Hugging Face | No comparado en esta ficha |
| Otros STR (CRNN, PARSeq) | Especificos STR | Variable | Múltiples | No disponible |

No se dispone de comparativas oficiales con modelos de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y no verificados (`"verified": false`); deben tratarse como orientativos.
- Rendimiento bajo en texto multiforientado (40,69 %) y artistico (60,78 %), con alta probabilidad de errores en esos dominios.
- SVHN con 80,42 % en 1 - NED sugiere limitaciones con digitos en escena.
- Datos de entrenamiento no revelados ("undisclosed"): no se puede auditar composicion ni sesgos.
- Riesgo de alucinacion de texto plausible en imagenes ruidosas, tipico de VLM.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- Licencia Apache 2.0 permite uso comercial de codigo y pesos, pero no cubre la incertidumbre sobre los datos de entrenamiento.
- Despliegue sujeto a la plataforma "hosted": no se garantiza descarga de pesos offline pese a la etiqueta safetensors.
- Repositorio de 0,0 GB: no se evidencia que los pesos completos esten alojados publicamente.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/GOT-OCR-2.0-STR
- Paper GOT-OCR 2.0 (arXiv): https://arxiv.org/abs/2409.01704
- Resultados STR-Leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results
