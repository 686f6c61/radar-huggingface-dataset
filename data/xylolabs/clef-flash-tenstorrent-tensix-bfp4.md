# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Flash para Tenstorrent Tensix es una version cuantizada en formato BFP4 (block floating point de 4 bits) del modelo Cloudflare/clef-flash, preparada por Xylolabs para ejecutarse en hardware Tenstorrent Tensix mediante los paquetes tt-metal y ttnn. El modelo base se presenta como un "decision model" orientado a clasificacion de texto, con soporte declarado para ingles y coreano, e incluye una arquitectura que combina atencion, DeltaNet y capas MLP.

La publicacion es relevante porque demuestra una ruta de despliegue en silicio acelerador de codigo abierto (Tenstorrent Blackhole y Wormhole) con cuantizacion de tiles nativa `bfloat4_b` y un impacto de cuantizacion medido en 0.00846 de divergencia KL media frente a BF16, un dato util para evaluar si la perdida de precision es aceptable en clasificacion y toma de decisiones.

El repositorio pesa 9.1 GB en formato empaquetado, se distribuye con licencia Apache 2.0 heredada del modelo base y depende de codigo personalizado (tensix-runner y tensix-kernels) en lugar de un flujo estandar de Transformers, por lo que la reproducibilidad exige fijar versiones concretas del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, DeltaNet y capas MLP; diseño hibrido segun la model card |
| Parametros totales | No disponible (el recuento de parametros de Hugging Face no esta verificado; la card menciona el alias `clef-flash:9b` en oTensix) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como maximo oficial; las evaluaciones de cuantizacion cubren de 152 a 16.384 tokens |
| Tipos de cuantizacion | BFP4: tiles `bfloat4_b` en atencion, DeltaNet y MLP; resto de tensores en BF16 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados en `bfp4-packed/`; safetensors en el repositorio; conversion a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La model card describe el modelo base Cloudflare/clef-flash como una arquitectura que combina mecanismos de atencion clasica, DeltaNet (un modelo de estado lineal para memoria recurrente) y capas MLP, orientada a tareas de clasificacion y decision. La adaptacion de Xylolabs no reentrena el modelo: cuantiza los tensores de atencion, DeltaNet y MLP a tiles `bfloat4_b` nativos de Tenstorrent Tensix y mantiene el resto de tensores en BF16, almacenando todo como tiles Tensix empaquetados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF o DPO. La cuantizacion se evalua con una metrica de divergencia KL media de 0.00846 frente al referente BF16, calculada sobre distribuciones de opciones permitidas en 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. En hardware Blackhole p300c se reporta una correlacion PCC de al menos 0.999951 en las capas 0, 16 y 31, y una coincidencia de decodificacion greedy de 32/32 con TensorFlow/Transformers en una sola chip, y 31+1/32 en configuraciones de 2 y 4 chips.

## Capacidades

- Clasificacion de texto y modelos de decision: el pipeline declarado es `text-classification` y la card lo etiqueta como `decision-model` y `classification`.
- Generacion de texto en modo decodificacion greedy y decodificacion trazada (`--trace`), con paridad verificada frente a la implementacion de referencia en Transformers.
- Procesamiento de secuencias largas: las pruebas de cuantizacion cubren hasta 16.384 tokens.
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion nativa en Tenstorrent Blackhole y Wormhole mediante tt-metal y ttnn, con kernels personalizados (tensix-kernels v0.4.0).
- Paralelismo tensor entre 2 y 4 chips (TP2 y TP4) con decodificacion trazada.
- Integracion con oTensix bajo el alias corto `clef-flash:9b`.
- No se declaran capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Clasificacion de documentos en produccion sobre hardware Tenstorrent: al estar cuantizado a `bfloat4_b` y validado con una divergencia KL media de 0.00846 frente a BF16, permite desplegar un clasificador con huella de memoria reducida en Blackhole o Wormhole sin reentrenar.
- Enrutamiento de consultas y toma de decisiones en pipelines internos: el modelo puede usarse como "decision-model" para elegir entre opciones etiquetadas, escenario para el que la propia evaluacion de cuantizacion mide la fidelidad de las distribuciones sobre opciones permitidas.
- Procesamiento de conversaciones o registros largos de hasta 16.384 tokens: la evaluacion de cuantizacion cubre explicitamente ese rango, por lo que es adecuado para clasificar hilos extensos o documentos de varias decenas de paginas.
- Moderacion y triaje multilingue ingles-coreano: el soporte declarado de en y ko permite clasificar contenido en ambos idiomas con un unico modelo.
- Inferencia de bajo consumo en servidores TT-QuietBox 2: con 69.9 W medidos en una sola chip y 1.090 J/token en decodificacion sostenida, encaja en despliegues con restricciones energeticas.
- Escalado horizontal por tensor parallelism: el rendimiento medido pasa de 60.01 tok/s (1 chip) a 118.95 tok/s (4 chips) en tg128 con d=0, lo que permite ajustar coste y latencia segun la carga.
- Evaluacion comparativa de cuantizacion BFP4: el artefacto sirve como referencia reproducible para medir el impacto de `bfloat4_b` frente a BF16 en tareas de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas equivalentes). Los unicos datos numericos disponibles son de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Configuracion | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| BFP4, 1 chip | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| BFP4, 2 chips (TP2) | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| BFP4, 4 chips (TP4) | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (probado en TT-QuietBox 2 con p300c) y Wormhole, segun las menciones de la card sobre tt-metal y ttnn.
- No se han publicado requisitos de VRAM para GPU convencionales; el modelo no esta pensado para GPUs NVIDIA o AMD en su formato `bfp4-packed/`.
- El repositorio empaquetado ocupa 9,14 GB, pero el tamano de los pesos desempaquetados en BF16 no esta disponible de forma verificada.
- Software necesario: `tensix-runner` v0.4.0 o superior, `tensix-kernels` v0.4.0, `ttnn` 0.83.0 y `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- La primera ejecucion compila los kernels y tarda mas que las siguientes.
- Rendimiento medido: hasta 5.112,71 tok/s de prefill (pp512) con 4 chips y 131,99 tok/s en decodificacion sostenida con TP4; en una sola chip, 60,01 tok/s en tg128 con d=0 y 64,13 tok/s sostenidos.
- Consumo medido: 69,9 W (1 chip), 134,1 W (2 chips) y 236,9 W (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4 | No disponible (alias `clef-flash:9b`) | Hasta 16.384 tokens evaluados | BFP4 (`bfloat4_b`) en tiles Tensix; Tenstorrent Blackhole/Wormhole | Apache 2.0 | Hugging Face; 18 descargas; requiere tensix-runner |
| Cloudflare/clef-flash (modelo base) | No disponible | No disponible | Original en BF16/Transformers | Apache 2.0 | Hugging Face |
| Versiones en otros formatos (p. ej. GGUF o BFP4) | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | El repositorio solo incluye `bfp4-packed/` |

No se dispone de datos sobre modelos comparables de terceros en la informacion proporcionada; la comparativa se limita al modelo base y a las variantes del mismo proyecto publicadas en este repositorio.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de 0.00846 KL frente a BF16 y provoca un error de decodificacion greedy de 1 token sobre 32 en configuraciones de 2 y 4 chips (31+1/32); en produccion conviene validar la tolerancia a este desajuste.
- Los parametros totales no estan verificados y el alias `clef-flash:9b` de oTensix no debe interpretarse como el recuento exacto de parametros del artefacto publicado.
- El modelo solo declara ingles y coreano; no hay informacion sobre calidad en castellano ni en otros idiomas.
- No se han publicado benchmarks de tareas (clasificacion, razonamiento, generacion), por lo que la calidad real en tareas del usuario no puede inferirse de la informacion disponible.
- El despliegue exige codigo personalizado con `custom-code` y dependencias de versiones concretas (`tensix-runner` v0.4.0+, `tensix-kernels` v0.4.0, `ttnn` 0.83.0); las mediciones corresponden a compilaciones concretas de diciembre de 2026, por lo que cambios de version pueden alterar el rendimiento.
- La primera ejecucion compila kernels y tiene una latencia inicial notable.
- No es un flujo estandar de la biblioteca `transformers`; la card de referencia enlaza versiones de descarga con nombre distinto al del repositorio (`Xylolabs/clef-flash-Tenstorrent-Tensix` sin sufijo `-BFP4`), lo que puede causar confusion.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo se declara de tipo decision/clasificacion, no de generacion abierta fiable.
- La licencia Apache 2.0 permite uso comercial, pero es necesario conservar el aviso de cambios (`NOTICE`) y la licencia del codigo auxiliar (`CODE_LICENSE`).
- Proyecto comunitario independiente, sin afiliacion, respaldo o patrocinio de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
