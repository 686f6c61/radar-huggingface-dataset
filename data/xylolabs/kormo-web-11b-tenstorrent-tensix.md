# Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix

## Resumen

KORMo-Web-11B-Tenstorrent-Tensix es una version cuantizada del modelo KORMo-Web-11B (desarrollado por KORMo-VL) preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix. El modelo base es un transformer de aproximadamente 11.000 millones de parametros orientado a generacion de texto, y esta variante redistribuye sus pesos en formato de coma flotante por bloques (block-floating-point) alineado con las primitivas de cuantizacion nativas de TT-NN (`bfloat8_b` y `bfloat4_b`).

La relevancia de esta publicacion es que no se trata de una cuantizacion generica tipo GPTQ o AWQ destinada a GPUs, sino de un empaquetado especifico para el stack `tt-metal`/`ttnn` de Tenstorrent. Segun la model card, las matrices lineales cuantizadas caen de forma bit-exacta en la rejilla de `ttnn.bfloat8_b`, de modo que el runtime TT-NN las empaqueta sin perdida adicional de cuantizacion. Esto permite desplegar el modelo en hardware Tensix sin pasar por una conversion intermedia.

El repositorio ocupa 22,4 GB y contiene una unica carpeta (`bfp8/`) de 13,262 GB empaquetados, con capas lineales del decoder en `bfloat8_b` y normas y embeddings en `bf16`. La licencia declarada es Apache 2.0. No se especifican idiomas soportados ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base KORMo-Web-11B); pesos cuantizados para Tensix |
| Parametros totales | 11B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (block-floating-point) en capas lineales; `bf16` en normas y embeddings; se menciona tambien `bfloat4_b` como formato soportado por TT-NN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla `bfloat8_b`) |
| Tamano del repo | 22,4 GB (carpeta `bfp8/`: 13,262 GB empaquetados) |
| Modelo base | KORMo-VL/KORMo-Web-11B (revision `ea9be463`) |
| Hardware objetivo | Tenstorrent Tensix (stack tt-metal / TT-NN) |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el proceso de cuantizacion, no el entrenamiento del modelo base. KORMo-Web-11B es un transformer de 11B parametros; no se detalla en la model card si emplea atencion densa, MoE u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF/DPO.

La innovacion tecnica documentada es el metodo de cuantizacion: segun el autor, se aplico GPTQ con estimador OBS basado en Hessiano mas descenso por coordenadas (coordinate descent) para calibrar los pesos, y el resultado se ajusto para que las matrices lineales encajen de forma bit-exacta en la rejilla de block-floating-point de TT-NN. La model card reporta para la carpeta `bfp8/` una divergencia media KL respecto a BF16 de 0,001044 y un Top-1 del 98,48%.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`.
- El modelo base se denomina "Web", lo que sugiere orientacion a contenido y tareas web, aunque la model card no detalla capacidades concretas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion; el prefijo "VL" del autor del modelo base podria sugerir vision-lenguaje, pero no se confirma.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` con TT-NN para servir generacion de texto en hardware Tensix sin cuantizacion adicional en el runtime.
- Inferencia de bajo coste energetico: usar la variante `bfloat8_b` para reducir el ancho de banda de memoria frente a BF16 en entornos con aceleradores Tenstorrent.
- Evaluacion de fidelidad de cuantizacion: emplear la metrica reportada (KL 0,001044, Top-1 98,48%) como referencia para validar pipelines de cuantizacion BFP en produccion.
- Prototipado con `transformers`: cargar los safetensors directamente con la libreria estandar para pruebas funcionales antes de migrar a TT-NN.
- Investigacion en cuantizacion block-floating-point: servir como caso de estudio de GPTQ con OBS Hessiano y descenso por coordenadas aplicado a rejillas de hardware especificas.
- Integracion en pipelines de generacion de contenido web: si el modelo base esta orientado a texto web, usarlo para resumen o generacion de contenido en infraestructura Tensix.

## Benchmarks y rendimiento

La model card solo proporciona metricas de fidelidad de cuantizacion respecto a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 (`bfp8/`) | 0,001044 |
| Top-1 (`bfp8/`) | 98,48% |
| Tamano empaquetado (`bfp8/`) | 13,262 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix con stack `tt-metal` / TT-NN.
- VRAM/espacio de pesos: la carpeta `bfp8/` ocupa 13,262 GB empaquetados (repo total 22,4 GB).
- GPU: no aplica de forma nativa; el modelo esta empaquetado para Tensix. Podria cargarse en GPU via `transformers`, pero sin las ventajas del formato BFP nativo.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 11B en BF16 requiere aproximadamente 22 GB, fuera del alcance de GPUs de 8-12 GB sin cuantizacion adicional.
- Opciones de despliegue: TT-NN (`ttnn.bfloat8_b`), `transformers`, y las herramientas `tensix-bfp-gptq` y `tensix-runner` del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base ni de alternativas comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| KORMo-Web-11B-Tenstorrent-Tensix | 11B | no disponible | Apache 2.0 | Tenstorrent Tensix |
| KORMo-Web-11B (base) | 11B | no disponible | no disponible | GPU/CPU generico |
| Alternativas de 11B en BFP para Tensix | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a `bfloat8_b` introduce una divergencia medible frente a BF16 (KL 0,001044, Top-1 98,48%); no es una copia exacta del modelo base.
- El modelo esta empaquetado para Tensix; su uso en GPU o CPU no aprovecha el formato BFP y puede requerir conversion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del modelo base.
- No se especifica la longitud de contexto, lo que impide planificar cargas de contexto largo.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base KORMo-Web-11B antes de uso comercial, ya que la model card no la detalla.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales, pese al prefijo "VL" del autor del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
