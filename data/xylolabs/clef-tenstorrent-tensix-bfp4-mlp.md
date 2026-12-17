# Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP

## Resumen

`Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP` es una cuantizacion de los pesos de `Cloudflare/clef` empaquetados en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo mantiene la tarea original de clasificacion de texto y decision sobre opciones permitidas, pero redistribuye la precision por modulo: la MLP se cuantiza a `bfloat4_b`, la atencion y DeltaNet a `bfloat8_b`, y el resto permanece en `bf16`.

El repositorio ocupa 23,4 GB en formato empaquetado y declara una divergencia media de KL de 0,00939 frente a BF16 sobre 44 registros (55 preguntas, entre 152 y 16.384 tokens). En un chip Blackhole p300c con limite de placa de 180 W y batch 1, el autor reporta 972,41 tok/s en prefill pp512, 18,39 tok/s en decode tg128 y 4,116 J/token.

Su relevancia es practica: ofrece un camino reproducible para ejecutar un modelo de decision de Cloudflare sobre hardware Tenstorrent con cuantizacion de bloque, kernels propios y una verificacion de coincidencia greedy 32/32 frente a transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y DeltaNet, empaquetado en tiles Tensix; no se detalla la configuracion completa |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como limite oficial; los registros de evaluacion cubren de 152 a 16.384 tokens |
| Tipos de cuantizacion | MLP `bfloat4_b`; atencion y DeltaNet `bfloat8_b`; resto `bf16`; block floating point empaquetado |
| Idiomas soportados | Ingles (`en`) y coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en `bfp4-packed/`; desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es `Cloudflare/clef`, un modelo de decision y clasificacion de texto. Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento con representacion de bloque (`bfloat4_b` y `bfloat8_b`) y empaqueta los pesos en el formato de tiles que consumen los NPU Tensix de Tenstorrent. La MLP concentra la mayor compresion (4 bits de bloque), mientras que las capas de atencion y DeltaNet se mantienen a 8 bits de bloque para preservar la fidelidad numerica en las operaciones mas sensibles.

No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La innovacion tecnica destacable es el pipeline de cuantizacion y empaquetado (`tensix-bfp-gptq`) junto con los kernels de ejecucion (`tensix-kernels`, `tensix-runner`), que permiten ejecutar el modelo en TT-NN 0.83.0. El autor reporta coincidencia greedy 32/32 con transformers y una PCC por capa igual o superior a 0,999994.

## Capacidades

- Clasificacion de texto y modelo de decision sobre opciones permitidas.
- Generacion de texto condicionada a una pregunta y a un conjunto de opciones, segun el ejemplo de ejecucion de la model card.
- Evaluacion de distribuciones de probabilidad sobre opciones, usada para medir la divergencia KL frente a BF16.
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion en NPU Tenstorrent Blackhole y Wormhole mediante `tensix-runner`.
- Desempaquetado a BF16 para inspeccion o ejecucion fuera del NPU.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de documentos en ingles y coreano: el modelo puede asignar una etiqueta o una opcion permitida a un texto de entrada, aprovechando que la evaluacion cubre entradas de hasta 16.384 tokens.
- Enrutamiento de consultas en un pipeline de atencion al cliente: usar el modelo como clasificador de intencion antes de derivar la peticion a un modelo generativo mayor, reduciendo coste por consulta.
- Moderacion o filtrado de contenido: clasificar textos como permitidos o no permitidos en un flujo de preprocesado, con la ventaja de ejecutarse en hardware de bajo consumo.
- Despliegue en infraestructura Tenstorrent: integrar el modelo en un TT-QuietBox 2 o en un nodo Blackhole para inferencia local con 77,6 W medidos en el escenario reportado.
- Evaluacion comparativa de cuantizacion: servir como referencia reproducible para medir el impacto de BFP4/BFP8 frente a BF16 en tareas de decision, usando la metrica de KL media.
- Investigacion en aceleradores: usar los kernels y el formato empaquetado como base para probar nuevas estrategias de cuantizacion por bloque en Tensix.
- Clasificacion por lotes en entornos con restricciones de energia: el consumo de 4,116 J/token permite estimar el coste energetico de cargas de trabajo de clasificacion a gran escala.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (44 registros, 55 preguntas, 152-16.384 tokens) | 0,00939 |
| Prefill pp512 en Blackhole p300c, 1 chip, batch 1 | 972,41 tok/s |
| Decode tg128 | 18,39 tok/s |
| Decode d4096 | 18,03 tok/s |
| Decode sostenido | 18,86 tok/s |
| Potencia | 77,6 W |
| Energia | 4,116 J/token |
| Coincidencia greedy con transformers | 32/32 |
| PCC por capa | >= 0,999994 |

Las cifras de rendimiento corresponden a Blackhole p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP, `tensix-runner` en el commit `ce67aea`, `tensix-kernels` en `02d7470` y TT-NN 0.83.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta orientado a NPU Tenstorrent, no a GPU convencional.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las mediciones se realizaron en un Blackhole p300c dentro de un TT-QuietBox 2.
- Tamano en disco: 23,4 GB en formato empaquetado `bfp4-packed/`.
- No cabe en GPU consumer en el formato empaquetado; no se documenta una ruta de ejecucion en GPU.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` incluyendo `bfp4-packed/*`.
- Desempaquetado: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para obtener BF16.
- Latencia y throughput: 972,41 tok/s en prefill pp512 y entre 18,03 y 18,86 tok/s en decode, segun las condiciones indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP` | No disponible | No disponible (evaluado hasta 16.384 tokens) | NPU Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face, 118 descargas |
| `Cloudflare/clef` (modelo base) | No disponible | No disponible | GPU/CPU convencional | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de `Cloudflare/clef` | No disponible | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a esta variante cuantizada; no se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo ni los requisitos de VRAM a partir de el.
- La evaluacion de fidelidad se basa en 44 registros y 55 preguntas; es una muestra pequena para garantizar comportamiento en dominios muy distintos.
- Solo se soportan ingles y coreano; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion a `bfloat4_b` en la MLP introduce divergencia numerica respecto a BF16 (KL media de 0,00939), que puede acumularse en tareas sensibles.
- El modelo esta empaquetado para Tensix; no se documenta una ruta de ejecucion en GPU, lo que limita su portabilidad fuera de hardware Tenstorrent.
- Las cifras de rendimiento corresponden a un unico escenario (Blackhole p300c, batch 1, decode sin MTP); no hay datos de batch mayor ni de otros chips.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- Aunque la licencia es Apache 2.0, las modificaciones se documentan en `NOTICE` y los scripts auxiliares bajo `CODE_LICENSE`; conviene revisar ambos antes de uso comercial.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de clasificacion, el riesgo se traslada a etiquetas erroneas en entradas ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `./BENCHMARKS.md` en el repositorio del modelo
