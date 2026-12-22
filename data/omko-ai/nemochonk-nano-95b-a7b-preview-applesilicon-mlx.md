# omko-ai/NemoChonk-Nano-95B-A7B-Preview-AppleSilicon-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-AppleSilicon-MLX es una cuantizacion en formato MLX del modelo Mistral AI NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95,2 mil millones de parametros totales con 6,7 mil millones activos por token, orientado a conversacion y vision (entrada de texto e imagen). La build la publica omko-ai y esta optimizada para ejecutarse en Macs con Apple silicon y al menos 48 GB de memoria unificada mediante el runtime oMLX.

El modelo base pertenece a la familia Mistral Large 5 (segun el tag `mistral_large5`) y soporta una ventana de contexto de 131.072 tokens, decodificacion especulativa mediante MTP (multi-token prediction) que se activa automaticamente y entrada multimodal de imagen. Esta build concreta ocupa 32,1 GB en disco y consigue una deriva media de KLD de 0,279 respecto al modelo original en BF16, lo que la situa como una alternativa de cuantizacion competitiva frente a otras builds publicas del mismo modelo.

Su relevancia radica en que permite ejecutar un modelo MoE de casi 100.000 millones de parametros con capacidades de vision y contexto largo en hardware de consumo Apple (Mac mini con M5 Pro), algo que tradicionalmente requiere GPUs de datacenter. Sin embargo, es una build experimental de un modelo en estado Preview, con muy poca traccion (14 descargas) y una licencia personalizada (OOML) que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; tags indican `mistral_large5` |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Build MLX cuantizada de 32,1 GB (esquema exacto de bits no disponible); existe build GGUF de 25,4 a 41,4 GB |
| Idiomas soportados | No disponible (la model card menciona evaluacion multilingue, pero no lista idiomas) |
| Licencia | OOML (licencia personalizada; `license: other`, nombre `ooml`) |
| Formato de pesos | MLX safetensors (libreria `mlx`); build alternativa en GGUF |
| Pipeline | image-text-to-text |
| Runtime requerido | oMLX 0.8.7 o superior, macOS 15 o superior, Apple silicon |
| Tamano del repo | 32,1 GB |
| Decodificacion especulativa | MTP (multi-token prediction), activada automaticamente |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos con 95,2 B de parametros totales y 6,7 B activos por token, lo que reduce el coste computacional de inferencia a aproximadamente el 7 % del total de parametros. El tag `mistral_large5` sugiere que pertenece a la generacion Mistral Large 5 de Mistral AI, y el pipeline `image-text-to-text` confirma soporte multimodal de imagen y texto.

La build de omko-ai aplica una receta de cuantizacion propia denominada "Omko Fit v1" sobre los pesos del modelo original en BF16. Incluye decodificacion especulativa con MTP, que se activa sin intervencion del usuario en oMLX. La evaluacion de calidad se realizo comparando las respuestas de la build cuantizada con las del modelo original en BF16 sobre 268.593 tokens generados a partir de 200 prompts de dominios de chat, codigo, tool use, matematicas y multilingue, midiendo deriva media de KLD y coincidencia de top token. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con ventana de contexto de 131.072 tokens.
- Razonamiento y resolucion de problemas matematicos (la model card muestra un ejemplo de multiplicacion).
- Generacion de codigo y soporte de tool use (los prompts de evaluacion incluyen datasets de coding y tool-use).
- Vision: acepta imagenes como entrada mediante contenido `image_url` en la API compatible con OpenAI.
- Capacidades multilingues (evaluadas en el conjunto de prompts de la build, aunque no se listan idiomas concretos).
- Decodificacion especulativa automatica mediante MTP para acelerar la generacion.
- Servidor con API compatible con OpenAI en `http://localhost:8000/v1`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto en un Mac con 48 GB de memoria unificada, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de documentos e imagenes: la entrada multimodal (`image_url`) permite procesar capturas, diagramas o documentos escaneados junto con texto en una misma peticion, por ejemplo para extraer informacion de facturas o resumir graficos.
- Generacion de codigo asistida en local: con soporte de tool use y contexto largo, puede integrarse en flujos de edicion de codigo donde se necesita cargar varios ficheros en el contexto, aunque el rendimiento de 25 tokens/s limita su uso interactivo intensivo.
- Razonamiento matematico y resolucion de problemas: el modelo responde a consultas aritmeticas y de razonamiento por pasos, adecuado para herramientas de estudio o validacion de calculos en local.
- Prototipado de agentes con tool calling: el servidor OpenAI-compatible de oMLX permite conectar frameworks de agentes sin adaptadores adicionales, usando el modelo como backend local.
- Evaluacion y experimentacion con cuantizacion: la tabla de KLD publicada permite comparar builds de cuantizacion del mismo modelo, util para investigadores que estudian el impacto de la cuantizacion en la calidad de salida.
- Traduccion y procesamiento multilingue: aunque no se detallan los idiomas, la evaluacion incluye prompts multilingues, por lo que puede emplearse en tareas de traduccion o resumen en varios idiomas con contexto largo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). En su lugar, proporciona una comparativa de calidad de cuantizacion medida como deriva media de KLD respecto al modelo original en BF16:

| Build | Tamano (GB) | Mean KLD (menor es mejor) | Mismo top token |
|---|---|---|---|
| Omko MLX (esta build) | 32,12 | 0,279 | 81,3 % |
| Xylolabs MLX-2bit | 32,50 | 0,281 | 81,6 % |
| dsif2012 oQ2e-mtp | 38,70 | 0,227 | 83,7 % |
| araysuter MLX-2bit-Vision-MTP | 38,70 | 0,594 | 74,9 % |

La evaluacion se realizo sobre 268.593 tokens generados por el modelo original en BF16 a partir de 200 prompts de chat, codigo, tool use, matematicas y multilingue, sin usar esos prompts para construir las builds. Las puntuaciones se calcularon en GPU a partir de copias exactas en BF16 de los pesos, porque un Mac resulta demasiado lento para generar tantas respuestas largas.

Rendimiento de inferencia: 25 tokens por segundo en un Mac mini con Apple M5 Pro (48 GB) ejecutando oMLX 0.8.7 sobre macOS 27.0.

## Requisitos de hardware

- Memoria: Macs con Apple silicon y al menos 48 GB de memoria unificada; los 32,1 GB de pesos permanecen en memoria.
- GPU recomendadas: Apple M5 Pro (48 GB) probado por el autor; no se han publicado pruebas en otras variantes de Apple silicon.
- No cabe en GPU consumer NVIDIA: la build esta en formato MLX y depende de oMLX; para NVIDIA o CPU existe la build GGUF de omko-ai (25,4 a 41,4 GB) para llama.cpp.
- Opciones de despliegue: oMLX 0.8.7 o superior (app de macOS o `omlx-cli serve --port 8000`), con API compatible con OpenAI. Para otros entornos, la build GGUF con llama.cpp.
- Latencia y throughput: 25 tokens/s en Mac mini con M5 Pro (48 GB) con MTP activado; no hay datos de latencia publicados.
- Requisitos de sistema: macOS 15 o superior; la build se probo en macOS 27.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX (esta build) | 95,2 B totales / 6,7 B activos | 131.072 | Mean KLD 0,279 | OOML | MLX para Apple silicon |
| Xylolabs MLX-2bit | 95,2 B / 6,7 B activos (mismo base) | 131.072 | Mean KLD 0,281 | Segun base | MLX |
| dsif2012 oQ2e-mtp | 95,2 B / 6,7 B activos (mismo base) | 131.072 | Mean KLD 0,227 | Segun base | MLX, 38,7 GB |
| araysuter MLX-2bit-Vision-MTP | 95,2 B / 6,7 B activos (mismo base) | 131.072 | Mean KLD 0,594 | Segun base | MLX, 38,7 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B / 6,7 B activos | 131.072 | Referencia BF16 | Licencia original | Hugging Face |

Las cuatro builds comparadas derivan del mismo modelo base, por lo que la comparativa se centra en tamano en disco y fidelidad respecto al original. La build de omko-ai es la mas pequena (32,12 GB) con una deriva de 0,279, mientras que dsif2012 ofrece mejor fidelidad (0,227) a cambio de 6,6 GB adicionales. No se dispone de comparativa con modelos de otras familias.

## Limitaciones y advertencias

- Modelo en estado Preview: el nombre incluye "Preview", por lo que el modelo base puede cambiar o retirarse.
- Licencia OOML personalizada: no es una licencia open source estandar; es necesario revisar el fichero LICENSE antes de cualquier uso comercial o redistribucion.
- Traccion minima: 14 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria extensa.
- Dependencia de oMLX: la build solo funciona con oMLX 0.8.7 o superior en macOS 15+ sobre Apple silicon; no es portable a otros runtimes sin usar la build GGUF.
- Requisito de 48 GB de memoria unificada: no cabe en Macs con menos memoria.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Idiomas no especificados: la model card no lista los idiomas soportados, aunque menciona evaluacion multilingue.
- Sin benchmarks estandar: no hay resultados de MMLU, HumanEval, GSM8K u otros, lo que dificulta comparar con modelos de otras familias.
- Cuantizacion con perdida: la deriva media de KLD de 0,279 implica diferencias medibles respecto al modelo original en BF16; el 81,3 % de coincidencia de top token indica que aproximadamente una de cada cinco predicciones difiere del original.
- Rendimiento limitado: 25 tokens/s en M5 Pro es adecuado para uso interactivo moderado, pero no para cargas de alto throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-AppleSilicon-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build GGUF alternativa: https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF
- Runtime oMLX (GitHub): https://github.com/jundot/omlx
- Descarga oMLX 0.8.7 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos26-27.dmg
- Descarga oMLX 0.8.7 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos15-sequoia.dmg
- Receta de cuantizacion Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
