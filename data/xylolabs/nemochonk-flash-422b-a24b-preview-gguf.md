# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es la coleccion de cuantizaciones GGUF calibradas del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs para su uso en llama.cpp. El modelo base es un transformer de tipo mixture-of-experts con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, entrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, con una ventana de contexto de 1 millon de tokens y entrada multimodal de texto e imagen.

El problema que resuelve esta publicacion concreta es el de ejecutar un modelo fronterizo de 422B en hardware de inferencia local o de gama alta sin depender de la version oficial en BF16. Xylolabs ofrece siete niveles de cuantizacion calibrados con tecnicas de imatrix, desde IQ1_S (91,7 GB) hasta MXFP4_MOE (233,3 GB), cada uno acompanado de metricas de divergencia KL y acuerdo top-1 frente a la referencia nativa MXFP4 + BF16.

Es relevante ahora porque Mistral 5 Flash Preview esta orientado a cargas de trabajo agenticas y de programacion, con multiples niveles de esfuerzo de razonamiento (low, high y max), y esta publicacion pone ese modelo al alcance de despliegues en equipos como DGX Spark de 128 GB, H200, B200 o Mac Studio de 256 GB, con el repositorio actualizado el 28 de diciembre de 2026 para anadir plantilla de chat a seis de las siete variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 422,1B (422.234.747.987 segun metadatos del Hub) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens en el modelo base; 32K, 64K, 128K o 256K segun la cuantizacion y la memoria disponible |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (llama.cpp); tokenizer n4-v6 de ~262k de vocabulario |
| Modalidades | Texto e imagen como entrada, texto como salida (en el modelo base) |
| Esfuerzo de razonamiento | low, high (por defecto) y max |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura mixture-of-experts que concentra 422,1B de parametros totales con solo 24,1B activos por token, una relacion de activacion aproximada del 5,7% que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. El tokenizer es n4-v6, con un vocabulario de aproximadamente 262.000 entradas, lo que condiciona el tamano del embedding y de la cabeza de salida en los formatos cuantizados. Mistral 5 Flash Preview fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition.

Las cuantizaciones de Xylolabs se han calibrado con imatrix y evaluadas con llama-perplexity sobre 160x512 tokens procedentes de WikiText-2, Mistral v15 chat y texto reservado, comparando cada nivel frente a la referencia nativa MXFP4 + BF16 del GGUF. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de ajuste posterior (RLHF, DPO u otras). Los niveles de esfuerzo de razonamiento (low, high, max) se controlan mediante el parametro `reasoning_effort` en llama-server; no existe un modo sin razonamiento y el valor `none` se resuelve como `low`.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con niveles de esfuerzo de razonamiento low, high y max.
- Entrada multimodal de texto e imagen con salida de texto, en el modelo base.
- Uso de herramientas y function calling, con enfasis declarado en uso multi-paso de herramientas y tareas de horizonte largo.
- Flujos agenticos y razonamiento multi-paso, orientados a copilotos de programacion y automatizacion.
- Generacion de codigo y asistencia en tareas de programacion.
- Ventana de contexto de hasta 1M tokens en el modelo base, para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues: no disponible (el Hub no declara lista de idiomas).
- Formato GGUF compatible con llama.cpp y con endpoints compatibles; las etiquetas incluyen `imatrix` y `endpoints_compatible`.

## Casos de uso

- Copiloto de programacion en el IDE: el modelo puede sostener sesiones de edicion con contexto de 32K a 256K segun la cuantizacion desplegada, y su enfasis en cargas de trabajo de codigo y agenticas lo hace adecuado para tareas de refactorizacion y correccion sobre multiples archivos.
- Agente de razonamiento multi-paso con uso de herramientas: con function calling y niveles de esfuerzo configurables por peticion, se puede fijar `reasoning_effort=low` para consultas simples y `high` o `max` para tareas de planificacion, ajustando latencia y precision.
- Analisis de documentos extensos: la ventana de 1M tokens del modelo base permite cargar contratos, informes o repositorios completos; en despliegue GGUF la ventana efectiva queda limitada por el nivel de cuantizacion elegido (por ejemplo, 256K con IQ1_M en 128 GB).
- Automatizacion de tareas de desarrollo en flujos agenticos: la combinacion de tool calling y horizonte largo permite tareas como ejecutar pruebas, leer resultados y aplicar correcciones de forma iterativa dentro de un bucle de asistencia.
- Asistencia enterprise sobre conocimiento interno: al ejecutarse en infraestructura propia con llama.cpp, se puede desplegar sobre documentacion interna con entrada de imagenes (capturas, diagramas) y salida de texto.
- Evaluacion comparativa de cuantizaciones para seleccion de hardware: el repositorio publica divergencia KL media y acuerdo top-1 por variante, lo que permite elegir el nivel con mejor compromiso calidad/memoria antes de un despliegue en produccion.
- Inferencia en equipos de un solo nodo o workstation: con IQ1_M (104,6 GB) cabe en un DGX Spark de 128 GB y con IQ3_XXS (175,2 GB) en un Mac Studio de 256 GB, habilitando uso local sin versiones BF16.

## Benchmarks y rendimiento

Los datos publicados corresponden a metricas de cuantizacion (divergencia KL media y acuerdo top-1 frente a la referencia nativa MXFP4 + BF16, medidas con llama-perplexity sobre 160x512 tokens con WikiText-2, Mistral v15 chat y texto reservado). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | Pesos en la card | KL media | Top-1 |
|---|---:|---:|---:|---:|
| Xylolabs MXFP4_MOE | 233,34 GB | 231,8 GB | 0,00255 | 98,20% |
| Xylolabs Q3_K_XL | 196,70 GB | 195,1 GB | 0,07063 | 91,50% |
| Xylolabs IQ3_XXS | 175,21 GB | 173,6 GB | 0,12602 | 88,16% |
| Xylolabs IQ2_XS | 138,22 GB | 136,6 GB | 0,47461 | 75,97% |
| Xylolabs IQ2_XXS | 120,30 GB | 118,7 GB | 0,69238 | 70,43% |
| Xylolabs IQ1_M | 104,62 GB | 103,0 GB | 0,84132 | 67,83% |
| Xylolabs IQ1_S | 91,70 GB | 90,5 GB | 1,13488 | 62,11% |

## Requisitos de hardware

- Recomendaciones por memoria segun la model card: 128 GB (DGX Spark) con `IQ1_M` (104,6 GB) y contexto de 256K; 141 GB (H200) con `IQ2_XS` (138,2 GB) y contexto de 64K; 180 GB (B200) o 256 GB en Mac Studio con `IQ3_XXS` (175,2 GB) y contexto de 128K; 288 GB (B300) o superior con `MXFP4_MOE` (233,3 GB) y contexto de 256K.
- Cada archivo recomendado es el de menor KL media que cabe junto con su cache KV y 1 GB de buffers.
- Hardware del modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300.
- Opciones de despliegue: llama-server de llama.cpp (version b13445 o posterior), con flags `-ngl 99 -fa on -fit off -c 32768` en el ejemplo de arranque y descarga mediante `hf download --include` del subdirectorio de la cuantizacion.
- No se indica que quepa en GPUs de consumo convencionales (por ejemplo, RTX 4090); los requisitos minimos publicados parten de 128 GB de memoria combinada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos frente a otros modelos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. La unica comparacion documentada es interna entre cuantizaciones del propio modelo (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GGUF (esta publicacion) | 422,1B totales, 24,1B activos | 1M en el base; 32K a 256K segun cuantizacion | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 76.112 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales, 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso que deben revisarse en LICENSE.md y NOTICE antes de cualquier despliegue comercial.
- La perdida de calidad es apreciable en cuantizaciones bajas: IQ1_S presenta una KL media de 1,13488 y un acuerdo top-1 del 62,11%, frente a 0,00255 y 98,20% de MXFP4_MOE; IQ2_XS e inferiores degradan notablemente la fidelidad respecto a la referencia.
- La ventana de contexto efectiva depende del nivel de cuantizacion y la memoria disponible; no se alcanzan los 1M tokens del modelo base en ninguno de los escenarios de memoria listados (maximo 256K).
- `reasoning_effort=none` no desactiva el razonamiento: se comporta como `low`, por lo que todas las respuestas consumen tokens adicionales de razonamiento.
- El fichero `IQ1_S` no lleva plantilla de chat incrustada y requiere `--jinja --chat-template-file chat_template.jinja`; sin plantilla, las respuestas no se detienen correctamente, segun el changelog del 28-12-2026.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El repositorio ocupa 1061,4 GB en total, lo que exige seleccionar y descargar unicamente el subdirectorio de la cuantizacion deseada.
- La ficha solo dispone de 4 likes y 76.112 descargas; las metricas publicadas miden fidelidad de cuantizacion (perplexity/KL), no capacidades de la tarea.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/NOTICE
- MANIFEST: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/MANIFEST
- Plantilla de chat: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/chat_template.jinja
