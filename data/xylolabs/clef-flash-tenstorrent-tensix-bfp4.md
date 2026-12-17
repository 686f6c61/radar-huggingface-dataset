# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Flash Tenstorrent Tensix BFP4 es una version cuantizada del modelo Cloudflare/clef-flash, distribuida por Xylolabs y empaquetada en el formato nativo de tiles de la arquitectura Tensix de Tenstorrent. El modelo original es un "decision-model" orientado a clasificacion de texto, y esta variante aplica cuantizacion en bloque de punto flotante (block floating point, `bfloat4_b`) a las capas de atencion, DeltaNet y MLP, manteniendo el resto de tensores en BF16. El resultado se almacena como tiles Tensix listos para ejecutarse en hardware Tenstorrent Blackhole mediante la herramienta tensix-runner.

La relevancia de esta publicacion es fundamentalmente de despliegue: permite ejecutar el modelo en aceleradores Tensix (configuraciones de 1, 2 y 4 chips) con un impacto medido en calidad de 0,008462 de KL medio frente a BF16 sobre 44 registros y 55 preguntas, y con velocidades de decodificacion sostenida de entre 64 y 132 tokens por segundo segun el numero de chips. No es un modelo de proposito general, sino una pieza de infraestructura para inferencia de clasificacion en hardware no-GPU.

El repositorio ocupa 9,1 GB en su forma empaquetada y se publica bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (derivada de Cloudflare/clef-flash); no se detalla la configuracion completa |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se infiere tamano de pesos a partir de el) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; las comparativas de calidad cubren de 152 a 16.384 tokens |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (4 bits) en atencion, DeltaNet y MLP; tensores restantes en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash emplea una arquitectura que combina mecanismos de atencion con capas DeltaNet, segun se desprende de la descripcion de que las capas cuantizadas incluyen "Attention, DeltaNet, and MLP". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta variante es el esquema de cuantizacion en bloque: los pesos de las capas principales se representan como tiles `bfloat4_b` (punto flotante en bloque de 4 bits) con un factor de escala compartido por bloque, lo que reduce el peso del repositorio a 9,14 GB empaquetados. La calidad se valida mediante divergencia KL media frente a BF16 (0,008462) sobre las distribuciones de opciones permitidas en 44 registros, 55 preguntas y 40 preguntas etiquetadas. En la implementacion en Blackhole, las capas 0, 16 y 31 alcanzan un PCC de al menos 0,999951, y la decodificacion greedy coincide con Transformers en 32 de 32 casos con un chip y en 31+1 de 32 con 2 y 4 chips.

## Capacidades

- Clasificacion de texto: el pipeline declarado es `text-classification` y el modelo se describe como "decision-model", orientado a tareas de decision y clasificacion.
- Generacion de texto: la model card muestra ejemplos de ejecucion con prompts de tipo pregunta-respuesta ("What is the capital of France?"), por lo que el modelo tambien produce texto generativo.
- Razonamiento de opcion multiple: las metricas de calidad se calculan sobre "distribuciones de opciones permitidas", lo que indica soporte para seleccion entre alternativas.
- Multilinguee limitado: ingles y coreano.
- Contexto extenso: las pruebas de calidad abarcan entradas de 152 hasta 16.384 tokens.
- Ejecucion en hardware Tenstorrent: soporte nativo para Blackhole (TT-QuietBox 2) en configuraciones de 1, 2 y 4 chips con tensor parallelism.
- No se indica soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de documentos en produccion sobre hardware Tenstorrent: el modelo puede desplegarse en un TT-QuietBox 2 para clasificar textos cortos y largos (hasta 16.384 tokens) con un coste energetico medido de 1,09 J/token en un solo chip, lo que resulta adecuado para entornos con restricciones de potencia.
- Enrutamiento de consultas en sistemas de atencion al cliente: al ser un decision-model con salida sobre opciones permitidas, puede usarse para asignar tickets o consultas a categorias predefinidas antes de pasarlas a un modelo generativo mayor.
- Filtrado y moderacion de contenido en ingles y coreano: la combinacion de contexto largo y clasificacion permite evaluar mensajes completos o hilos de conversacion sin truncar.
- Evaluacion de opciones multiples en pipelines de investigacion: la validacion por distribucion de opciones permitidas y la coincidencia greedy con Transformers permiten usar el modelo como evaluador reproducible en benchmarks internos.
- Servicio de inferencia de bajo consumo en el borde: con 69,9 W y 64,13 tokens/s sostenidos en un chip, es viable en despliegues donde no hay GPU disponible pero si aceleradores Tensix.
- Escalado horizontal con tensor parallelism: en configuraciones de 2 y 4 chips se alcanzan 94,83 y 131,99 tokens/s sostenidos, adecuado para servir cargas concurrentes de clasificacion en un mismo nodo.
- Prototipado de cuantizacion en bloque: el repositorio incluye herramientas para desempaquetar tiles a BF16 (`tensix_bfp.packed unpack`), util para investigar el impacto de `bfloat4_b` en modelos de decision.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| `bfp4-packed/` | 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| `bfp4-packed/` | 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,008462 |
| Cobertura de evaluacion | 44 registros, 55 preguntas, 40 etiquetadas (152 a 16.384 tokens) |
| PCC minimo en capas 0, 16 y 31 | >= 0,999951 |
| Coincidencia greedy con Transformers | 32/32 (1 chip), 31+1/32 (2 y 4 chips) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible. El modelo no esta pensado para GPU; se ejecuta en aceleradores Tensix.
- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips.
- Consumo: 69,9 W (1 chip), 134,1 W (2 chips) y 236,9 W (4 chips) en decodificacion sostenida.
- No cabe en GPU de consumo: no se distribuye en GGUF ni en formatos para llama.cpp u Ollama.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `ttnn 0.83.0`; desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Throughput: 3.032 a 5.113 tokens/s en prefill (pp512) y 64 a 132 tokens/s en decodificacion sostenida segun numero de chips.
- Eficiencia energetica: de 1,090 a 1,794 J/token; el coste por token aumenta al escalar a mas chips, mientras que el throughput crece de forma sublineal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4 | no disponible | hasta 16.384 tokens en evaluacion | Tiles Tensix `bfloat4_b`, Blackhole | Apache 2.0 | Hugging Face (114 descargas) |
| Cloudflare/clef-flash (base) | no disponible | no disponible | Pesos originales (BF16 y otros) | Apache 2.0 | Hugging Face |
| Xylolabs/clef-flash-Tenstorrent-Tensix | no disponible | no disponible | Tiles Tensix, sin cuantizar a BFP4 | Apache 2.0 | Referenciado en la model card |

No se dispone de datos de parametros ni de benchmarks comparativos con modelos de clasificacion de proposito general, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo especializado en clasificacion y decision: no es un asistente generativo de proposito general y su uso fuera de tareas de clasificacion o seleccion entre opciones no esta validado.
- Cobertura linguistica limitada a ingles y coreano; el rendimiento en castellano no esta documentado.
- La cuantizacion a `bfloat4_b` introduce una divergencia medible frente a BF16 (KL medio de 0,008462); en tareas sensibles a la calibracion de probabilidades conviene validar contra el modelo base.
- Dependencia fuerte de hardware Tenstorrent Blackhole y de versiones concretas de software (`ttnn 0.83.0`, `tensix-runner ce67aea` o posterior); no hay soporte documentado para GPU, CPU ni otros aceleradores.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se debe citar Cloudflare/clef-flash y respetar los avisos de `NOTICE` y `CODE_LICENSE`.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un modelo de decision, la salida debe interpretarse como distribucion sobre opciones y no como texto libre fiable.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar requisitos de memoria.
- El escalado a 4 chips reduce la eficiencia energetica por token (1,794 J/token frente a 1,090 J/token con un chip), lo que debe considerarse en despliegues con restricciones de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
