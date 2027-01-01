# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 es una cuantizacion especifica del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs, destinada a ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo esta empaquetado en formatos de bloque de punto flotante (bfloat8_b y bfloat4_b) y se integra en el stack de software tt-metal, ttNN y tt-forge, ademas del runner propio tensix-runner.

El proposito principal es ofrecer una alternativa de inferencia eficiente en hardware no GPU, permitiendo desplegar un modelo de aproximadamente 4.000 millones de parametros en chips de bajo consumo. La variante BFP8 contenida en la carpeta `bfp8/` cuantiza las capas de MLP y de atencion en bfloat8_b, manteniendo el resto en bf16, con una divergencia de KL media de 0,00091 respecto al modelo en BF16 sobre 16.288 posiciones de texto en ingles y coreano. El modelo solo admite generacion de texto y esta etiquetado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | Aproximadamente 4.000 millones (segun el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4) y bf16 en capas no cuantizadas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados en carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Spark-X2.6-4B, ni los datos de entrenamiento, numero de tokens, composicion del corpus o si hubo procesos de RLHF o DPO. Se conoce unicamente que se trata de un modelo de generacion de texto de tipo transformer con aproximadamente 4.000 millones de parametros, según el identificador del modelo.

El proceso de cuantizacion aplicado por Xylolabs usa un esquema de bloque de punto flotante (block floating point) para adaptar los pesos a las unidades Tensix. Concretamente, las capas de MLP y de atencion se almacenan en bfloat8_b (en la carpeta `bfp8/`) o bfloat4_b (en la carpeta `bfp4/`), mientras que el resto de parametros permanecen en bf16. La cuantizacion BFP8 reduce el tamano empaquetado a 4,685 GB con una divergencia KL media de 0,00091; la BFP4 reduce a 2,798 GB con KL de 0,06221. Este diseno busca minimizar la degradacion de calidad manteniendo una huella de memoria reducida para NPU.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento basico y respuesta a preguntas (capacidades inferidas del pipeline de generacion de texto; sin evaluaciones publicadas en la informacion disponible).
- Despliegue en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner, tt-metal, ttNN y tt-forge.
- Integracion con oTensix bajo el nombre corto `spark-x2.6:4b`.
- Ejecucion con kernels compilados para trazas; el modo traced ofrece coincidencia exacta 32/32 con eager en decodificacion greedy segun la model card.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo consumo en NPU: el modelo BFP8 cabe en una unica placa Tenstorrent Blackhole p300c con 63,2 W de consumo y 1,307 J/token, lo que lo hace adecuado para despliegues con restricciones energeticas.
- Generacion de texto en ingles y chino: util para aplicaciones bilingues de resumen, redaccion o respuesta a preguntas en entornos donde no se dispone de GPU.
- Prototipado en el stack Tenstorrent: permite a desarrolladores evaluar modelos transformer en Wormhole o Blackhole antes de pasar a modelos mayores, usando tensix-runner y los kernels publicos.
- Servicio de chat de un solo usuario con baja latencia: la model card reporta 47,06 tok/s en decodificacion tg128 con 1 chip, suficiente para interacciones interactivas individuales.
- Automatizacion de pipelines de generacion de texto por lotes: con pp512 de 4.096,63 tok/s, el modelo puede procesar prompts largos en escenarios de preprocesado documental.
- Investigacion en cuantizacion de bloque flotante: el par BFP4/BFP8 con metricas KL publicadas sirve como referencia para estudiar el compromiso tamano-calidad en aceleradores Tensix.
- Integracion en oTensix: el identificador `spark-x2.6:4b` facilita el despliegue en aplicaciones construidas sobre esa plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona metricas de rendimiento y calidad de cuantizacion en hardware Blackhole p300c:

| Metrica | bfp8/ |
|---|---|
| Chips | 1 |
| pp512 (tok/s) | 4.096,63 |
| tg128 d0 (tok/s) | 47,06 |
| tg128 d4096 (tok/s) | 45,09 |
| tg512 (tok/s) | 48,33 |
| Potencia de placa | 63,2 W |
| Energia | 1,307 J/tok |

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4/ | MLP y atencion en bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| bfp8/ | MLP y atencion en bfloat8_b; resto bf16 | 4,685 | 0,00091 |

La KL se midio sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole). No esta pensado para GPU.
- VRAM estimada: no aplica; el despliegue se realiza en memoria de la NPU. Como referencia, los pesos empaquetados ocupan 4,685 GB (BFP8) o 2,798 GB (BFP4).
- GPU recomendadas: no disponible; el modelo no esta adaptado a CUDA.
- Compatibilidad con GPU de consumo: no disponible / no aplicable.
- Opciones de despliegue: tensix-runner (v0.4.0 o posterior), kernels de XylolabsInc/tensix-kernels, oTensix, tt-metal, ttNN y tt-forge.
- Latencia y throughput: en un Blackhole p300c, 47,06 tok/s en tg128 d0, 45,09 tok/s en tg128 d4096, 48,33 tok/s en tg512 y 4.096,63 tok/s en pp512, con 63,2 W de potencia de placa.
- La primera ejecucion compila los kernels y tarda mas que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 (este) | ~4 B | No disponible | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| XHToken/Spark-X2.6-4B (base, BF16) | ~4 B | No disponible | Apache 2.0 | GPU/CPU |
| Spark-X2.6-4B Tenstorrent-Tensix BFP4 (variante del mismo repo) | ~4 B | No disponible | Apache 2.0 | Tenstorrent Tensix |

No se han identificado en la informacion disponible otros modelos cuantizados para Tensix directamente comparables. La alternativa mas cercana es el modelo base en BF16 y la variante BFP4 del mismo repositorio, que reduce el tamano a 2,798 GB a costa de una KL de 0,06221 frente a 0,00091 de BFP8.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: BFP8 tiene KL 0,00091 y BFP4 alcanza 0,06221, lo que puede afectar a tareas sensibles a la precision.
- El modelo solo cubre ingles y chino de forma declarada; la evaluacion de KL incluye coreano, pero no hay soporte oficial indicado para ese idioma.
- No esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de esa empresa.
- La longitud de contexto no esta publicada; no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- La calidad en tareas complejas de razonamiento, codigo o matematicas no esta evaluada en la informacion disponible, por lo que existe riesgo de alucinacion no cuantificado.
- El despliegue requiere el stack tenstix; no es directamente portable a GPU o CPU sin recompilar o reconvertir los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el NOTICE del repo documenta los cambios respecto al modelo base, que deben respetarse.
- El recuento de parametros del identificador no ha sido verificado; no se deben inferir tamanos de pesos o memoria a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Repositorio tensix-bfp-gptq (assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
