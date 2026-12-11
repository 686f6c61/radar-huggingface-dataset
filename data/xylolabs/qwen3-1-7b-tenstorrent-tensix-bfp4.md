# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo denso Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El modelo base es un transformer denso de 1,7 mil millones de parametros (2.031.739.904 parametros reales segun los safetensors) con soporte nativo de modo de razonamiento y capacidades multilingues, entrenado originalmente por Alibaba. Esta version no reentrena ni modifica la arquitectura: aplica cuantizacion de bloque en coma flotante (block floating point, BFP) sobre determinadas matrices del modelo para reducir el peso en disco y el uso de memoria en el hardware de Tenstorrent.

La innovacion principal es el uso de formatos bfloat4_b y bfloat8_b, propios del formato de tiles de Tensix, aplicados de forma selectiva: en la variante BFP4 las matrices gate y up del MLP se almacenan en bfloat4_b, mientras que la atencion y la proyeccion down del MLP usan bfloat8_b y el resto se mantiene en bf16. Esto produce un checkpoint empaquetado de 1,768 GB con una divergencia media de KL de 0,04263 frente a bf16, y una variante BFP8 de 2,120 GB con KL de 0,0016. El repositorio incluye tambien copias empaquetadas como tiles de Tensix (2,402 GB y 2,758 GB respectivamente) listas para cargar con tensix-runner.

El modelo resulta relevante porque permite desplegar un LLM de 1,7B con razonamiento y contexto largo sobre hardware de inferencia especializado de Tenstorrent, manteniendo la licencia Apache 2.0 del modelo base. Es una pieza practica para quienes trabajan con aceleradores Tensix y necesitan un checkpoint ya cuantizado y verificado tensor a tensor, sin tener que ejecutar el pipeline de cuantizacion por su cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con block floating point para Tensix |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (BFP4 y BFP8), con resto en bf16 |
| Idiomas soportados | en, ko (segun metadatos del repo); el modelo base Qwen3 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-1.7B original: un transformer denso decoder-only con atencion por cabezas y las innovaciones propias de la familia Qwen3, incluyendo el cambio seamless entre modo de razonamiento (thinking) y modo directo dentro del mismo modelo. Xylolabs no aporta entrenamiento adicional; su trabajo consiste en cuantizacion post-entrenamiento mediante block floating point, un esquema en el que los valores se agrupan en bloques que comparten un exponente comun, lo que encaja con el formato de tiles de Tensix y permite operaciones de matriz eficientes en el hardware.

La cuantizacion se aplica de forma selectiva y documentada en el fichero quant4.json: en BFP4, las proyecciones gate y up del MLP usan bfloat4_b, la atencion y la proyeccion down del MLP usan bfloat8_b, y el resto de tensores permanece en bf16. La variante BFP8 aplica bfloat8_b a atencion y MLP completos, dejando el resto en bf16. Las metricas de divergencia se calcularon sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con KL medio de 0,04263 para BFP4 y 0,0016 para BFP8 frente a bf16. Las copias empaquetadas almacenan los mismos valores como bytes de tile de Tensix y se verificaron tensor a tensor contra las carpetas no empaquetadas, con identidad salvo el signo del cero.

## Capacidades

- Generacion de texto y dialogo multi-turno, con plantilla de chat compatible con apply_chat_template.
- Modo de razonamiento: el modelo escribe por defecto un bloque de pensamiento antes de responder, igual que el modelo base, usando etiquetas think.
- Razonamiento logico, matematicas y generacion de codigo, heredados de Qwen3.
- Capacidades multilingues del modelo base Qwen3; los metadatos del repo declaran en y ko.
- Ejecucion sobre hardware Tenstorrent Tensix mediante ttnn, con conversion directa de tensores a bfloat4_b y bfloat8_b.
- Carga estandar en transformers con dtype bfloat16 y device_map auto.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion concreta (el modelo base Qwen3 lo soporta).
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion proporcionada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: cargar la carpeta bfp4-packed o bfp8-packed con tensix-runner para ejecutar el modelo directamente sobre Tensix, aprovechando el formato de tiles nativo y evitando conversion en tiempo de ejecucion.
- Prototipado de pipelines de razonamiento en hardware especializado: usar el modo thinking por defecto para tareas de matemáticas y lógica en entornos donde la GPU no esta disponible y se dispone de tarjetas Tensix.
- Evaluacion de calidad de cuantizacion: comparar las salidas de bfp4 y bfp8 frente a bf16 usando las metricas KL publicadas y las propias, para decidir el equilibrio entre tamano (1,768 GB frente a 2,120 GB) y fidelidad.
- Generacion de codigo en local: el checkpoint de 1,7B cabe en memoria de aceleradores de gama media y permite asistentes de codigo con contexto de conversacion, cargandolo con transformers en bf16 o en las carpetas cuantizadas.
- Chat multilingue ingles-coreano: el modelo base y la evaluacion KL cubren ambos idiomas, por lo que es adecuado para asistentes en esos mercados.
- Desarrollo y validacion de kernels ttnn: los scripts pack_tensix.py y verify_grid.py sirven como referencia para empaquetar y verificar matrices en formato Tensix, util para ingenieros que portan otros modelos.
- Despliegue de bajo coste en produccion: al ser Apache 2.0 y de 1,7B, se puede integrar en servicios de generacion de texto con requisitos moderados de memoria y sin coste de licencia.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL medio frente a bf16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP gate/up bfloat4_b; atencion y MLP down bfloat8_b; resto bf16 | 1,768 | 0,04263 |
| Xylolabs BFP4 packed | Igual, almacenado como tiles Tensix | 2,402 | 0,04263 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 2,120 | 0,0016 |
| Xylolabs BFP8 packed | Igual, almacenado como tiles Tensix | 2,758 | 0,0016 |

Las metricas KL se calcularon sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BFP4 empaquetado ocupa 1,768 GB en disco; en memoria, con overhead de activaciones y cache KV, se recomienda al menos 4-6 GB para contexto moderado. BFP8 parte de 2,120 GB.
- GPU recomendadas: no especificadas para esta cuantizacion; al ser formatos Tensix, el destino natural es hardware Tenstorrent. Para carga en transformers en bf16 se necesita una GPU con al menos 4 GB de VRAM.
- Consumer GPU: si, el modelo base de 1,7B en bf16 cabe en GPUs consumer con 6-8 GB (RTX 3060, RTX 4060, RTX 4070). Las carpetas BFP estan pensadas para Tensix, no para CUDA.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior) para las carpetas packed; transformers con dtype bfloat16 para las carpetas bfp4 y bfp8; ttnn para cargar tensores individuales en el dispositivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Tenstorrent-Tensix-BFP4 (este) | 2,03B | no disponible | Apache 2.0 | Hugging Face, 123 descargas | Cuantizado BFP para Tensix |
| Qwen/Qwen3-1.7B | 2,03B | no disponible | Apache 2.0 | Hugging Face | Modelo base en bf16, sin cuantizar |
| Otras cuantizaciones de Qwen3-1.7B (GGUF, AWQ, GPTQ) | 2,03B | no disponible | Apache 2.0 | Hugging Face | Formatos para CUDA/CPU, no para Tensix |

No se dispone de datos de rendimiento de tareas para comparar directamente con alternativas; la comparacion se limita a parametros, licencia y formato de destino.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,04263 frente a bf16, notablemente superior a la de BFP8 (0,0016); para tareas sensibles a la fidelidad conviene usar BFP8 o bf16.
- El modelo esta orientado al hardware Tensix de Tenstorrent; las carpetas packed no se cargan en GPUs CUDA ni en CPU sin conversion.
- Los metadatos declaran solo en y ko como idiomas; el rendimiento en castellano no esta verificado en esta cuantizacion.
- Riesgo de alucinacion inherente a un modelo de 1,7B, mayor que en modelos de mayor tamano; no se han publicado evaluaciones de veracidad para esta version.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero los cambios de Xylolabs se documentan en NOTICE y los scripts pack_tensix.py y verify_grid.py tambien son Apache 2.0.
- El repositorio tiene 123 descargas y 0 likes, por lo que la validacion por parte de la comunidad es escasa.
- La fecha de creacion indicada (2026-11-17) y las actualizaciones hasta 2026-12-10 deben tratarse con cautela si se contrastan con el calendario real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- README upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
