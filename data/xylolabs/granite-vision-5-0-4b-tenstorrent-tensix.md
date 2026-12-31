# Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix

## Resumen

Granite-vision-5.0-4b-Tenstorrent-Tensix es una cuantizacion comunitaria de los pesos de ibm-granite/granite-vision-5.0-4b (revision `3f336654`) realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole/Wormhole) mediante la pila tt-metal y ttnn. El modelo no es un entrenamiento nuevo: mantiene la arquitectura, el tokenizador y el conocimiento del modelo base de IBM, pero reempaqueta las matrices lineales del transformer en el formato de coma flotante por bloques de Tenstorrent, de modo que cada tensor cuantizado cae de forma exacta a bits en la rejilla de `ttnn.bfloat4_b` o `ttnn.bfloat8_b`.

El problema que resuelve es el de ejecutar un modelo de 4.000 millones de parametros de IBM dentro del ecosistema Tenstorrent, donde no existe soporte nativo para los formatos de cuantizacion convencionales (GPTQ, AWQ, GGUF). Al respecto, el repositorio ofrece dos variantes: `bfp4/` (MLP y expertos en bfloat4_b, atencion en bfloat8_b, normas y embeddings en bf16) y `bfp8/` (capas lineales del decodificador en bfloat8_b). Es relevante ahora porque amplia el catalogo de modelos abiertos ejecutables en hardware alternativo a NVIDIA y porque publica metricas de degradacion (KL medio frente a BF16 y top-1) que permiten decidir entre las dos variantes con criterio cuantitativo.

Se distribuye con licencia Apache 2.0, en safetensors (tamano total del repositorio: 16,0 GB), con el pipeline declarado como text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ibm-granite/granite-vision-5.0-4b; se infiere transformer, no confirmado en la informacion) |
| Parametros totales | 4,0 mil millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block-floating-point, rejilla Tensix); normas y embeddings en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales cuantizadas en la rejilla ttnn.bfloat4_b / ttnn.bfloat8_b) |

Detalle de las variantes publicadas:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4/` (Xylolabs BFP4) | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 3,789 | 0,054906 | 88,72% |
| `bfp8/` (Xylolabs BFP8) | capas lineales del decodificador `bfloat8_b`, normas/embeddings `bf16` | 5,047 | 0,002104 | 97,59% |

## Arquitectura y entrenamiento

El modelo base es granite-vision-5.0-4b de IBM, una variante de vision-lenguaje de la familia Granite, segun se desprende del identificador y del `base_model` declarado. La ficha del repositorio cuantizado no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o instruccion adicional, por lo que todos esos datos deben consultarse en la model card del modelo original.

La innovacion tecnica reside en la capa de cuantizacion. `tensix-bfp-gptq` empaqueta las matrices lineales en teselas `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, lo que permite que los pesos se carguen directamente en la rejilla nativa de los nucleos Tensix sin conversion en tiempo de ejecucion. Las normas y los embeddings permanecen en bf16 para limitar la perdida de precision en capas sensibles. El resultado es una cuantizacion "bit-exact" respecto a la rejilla del hardware: los valores almacenados no requieren recuantizacion al desplegarse en tt-metal/ttnn.

Conviene subrayar que los numeros de KL y top-1 publicados miden la fidelidad frente a los pesos BF16 del modelo base, no la calidad absoluta del modelo en tareas de razonamiento o vision, y que la variante BFP4 introduce una degradacion notablemente mayor (top-1 de 88,72% frente a 97,59%).

## Capacidades

- Generacion de texto sobre un modelo base multimodal (granite-vision), aunque el runner documentado (`tensix-runner`) sirve unicamente el modelo de texto: entrada texto, salida texto.
- Carga de los pesos con `transformers` desde cualquiera de las carpetas (`bfp4/` o `bfp8/`).
- Ejecucion en aceleradores Tenstorrent mediante `tt-metal` y `ttnn`, con compilacion de kernels en el primer arranque.
- Integracion en `oTensix` bajo el nombre corto `granite-vision5.0:4b`.
- Capacidades de vision, tool calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: ejecutar un modelo de 4.000 millones de parametros sobre una unica chip Blackhole con `tensix-runner run .../bfp8`, sin depender de GPUs NVIDIA.
- Prototipado y evaluacion de modelos abiertos en entornos Academicos o de investigacion que dispongan de placas Wormhole/Blackhole y quieran comparar la degradacion entre BFP4 y BFP8 frente a BF16.
- Servicio de generacion de texto en produccion con requisitos de huella de memoria estrictos: la variante BFP4 ocupa 3,789 GB frente a los 5,047 GB de BFP8, lo que reduce el espacio necesario en memoria del dispositivo.
- Despliegue dentro de `oTensix`: el modelo se registra como `granite-vision5.0:4b`, por lo que puede invocarse desde esa capa de orquestacion sin gestionar el empaquetado de pesos.
- Evaluacion comparativa de cuantizacion por bloques: los datos de KL medio y top-1 publicados permiten medir cuantitativamente el coste de bajar de 8 a 4 bits en la rejilla Tensix.
- Integracion en pipelines de agentes de codigo: el repositorio incluye un prompt listo para que un agente de programacion descargue y ejecute el modelo con `tensix-runner`, lo que automatiza la puesta en marcha del entorno.
- Reproduccion de resultados del modelo base en CPU/GPU: al admitir carga con `transformers`, los pesos pueden inspeccionarse o evaluarse fuera del hardware Tenstorrent.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| KL medio frente a BF16 | 0,054906 | 0,002104 |
| Top-1 | 88,72% | 97,59% |
| Tamano empaquetado (GB) | 3,789 | 5,047 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU u otros) en la informacion disponible. Las cifras anteriores son metricas de fidelidad de la cuantizacion respecto a los pesos BF16 del modelo base, no resultados de calidad en tareas.

## Requisitos de hardware

- Huella de pesos: 3,789 GB en la variante BFP4 y 5,047 GB en la BFP8 (peso empaquetado de las carpetas; el repositorio completo ocupa 16,0 GB porque incluye ambas variantes y ficheros adicionales).
- Hardware objetivo: aceleradores Tenstorrent Tensix. El quickstart documenta la ejecucion sobre una unica chip Blackhole.
- GPUs NVIDIA (A100, H100, RTX 4090) o consumer GPU: no hay datos de ejecucion nativa en la informacion proporcionada; los pesos son safetensors con formatos bfloat4_b/bfloat8_b especificos de `ttnn`, no de CUDA.
- Opciones de despliegue: `tensix-runner` v0.4.0 o posterior, `oTensix`, y carga mediante `transformers` para inspeccion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que el primer arranque compila los kernels y tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Granite-vision-5.0-4b-Tenstorrent-Tensix (BFP4/BFP8) | 4,0 mil millones | no disponible | safetensors bfloat4_b/bfloat8_b, Tenstorrent Tensix | Apache 2.0 |
| ibm-granite/granite-vision-5.0-4b (base) | 4,0 mil millones | no disponible | BF16 safetensors, CPU/GPU generico | Apache 2.0 |
| Otras cuantizaciones del modelo base (GGUF, GPTQ, AWQ) | 4,0 mil millones | no disponible | formatos estandar para CUDA/CPU | Apache 2.0 |

Los datos de contexto, rendimiento y disponibilidad de alternativas concretas no estan disponibles en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de pesos y el hardware objetivo; la diferencia frente a cuantizaciones estandar es la rejilla numérica (block-floating-point de Tensix) y la ausencia de conversion en tiempo de ejecucion.

## Limitaciones y advertencias

- Solo cubre la generacion de texto segun el runner documentado; aunque el modelo base es de vision, la ejecucion descrita en el quickstart no procesa imagenes.
- La variante BFP4 pierde precision de forma apreciable: top-1 de 88,72% y KL de 0,054906 frente a 97,59% y 0,002104 de BFP8. Para tareas sensibles a la exactitud conviene usar BFP8 o los pesos BF16 originales.
- Los formatos `bfloat4_b` y `bfloat8_b` son especificos de `ttnn`; fuera de Tenstorrent la portabilidad de los pesos cuantizados no esta documentada.
- El primer arranque compila kernels, por lo que la latencia inicial es elevada.
- Riesgo de alucinacion, sesgos y limitaciones idiomaticas del modelo base: no detallados en esta model card; deben consultarse en la del modelo original.
- El proyecto es una inicativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las pruebas de produccion sobre hardware real dependen de la disponibilidad de placas Blackhole/Wormhole.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar tambien los terminos del modelo base y los avisos de marcas registradas incluidos en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
