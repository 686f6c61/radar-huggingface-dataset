# Xylolabs/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1 GGUF es la coleccion de cuantizaciones en formato GGUF de Xylolabs sobre el modelo Aleph-Alpha/Kolibri-1.1, un transformer de tipo mixture-of-experts (MoE) con 75.112.665.344 parametros totales y etiquetas de idioma aleman e ingles. El modelo esta orientado a generacion de texto conversacional y se distribuye en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, pasando por Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M y Q6_K) para ejecutarse en llama.cpp sobre CUDA, Metal o CPU.

La relevancia de esta ficha radica en que el modelo base solo puede cargarse en llama.cpp con la pull request #32891, ya que el master actual de llama.cpp solo admite Kolibri-1. El repositorio ocupa 387.7 GB e incluye cuantizaciones calibradas con un fichero imatrix (839.47 MB), junto con tablas de divergencia KL y top-1 frente a una referencia BF16 dequantizada del original en FP8. La licencia es Apache 2.0 con los terminos adicionales del modelo base, lo que permite uso comercial bajo esas condiciones.

Con 10.935 descargas y 1 like, el repositorio esta disenado para servir como punto de entrada practico para desplegar Kolibri-1.1 en entornos con GPUs de 24, 48, 80 o 96 GB de VRAM, con opciones de contexto de hasta 256K segun la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 75.112.665.344 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor (32K en 24 GB con offload) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 con los terminos del modelo original |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un transformer de tipo mixture-of-experts (MoE) con 75.112.665.344 parametros totales. El modelo base, Aleph-Alpha/Kolibri-1.1, fue convertido a GGUF y cuantizado por Xylolabs; el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos y las tecnicas de alineacion (RLHF, DPO u otras) no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs ha generado un fichero imatrix (`Kolibri-1.1.imatrix`, 839.47 MB) para calibrar las cuantizaciones y ha publicado tablas comparativas de divergencia KL y acuerdo top-1 frente a una referencia BF16 dequantizada desde el FP8 original. Las cuantizaciones Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M y Q2_K se distribuyen como ficheros GGUF, algunos divididos en dos partes (por ejemplo, `Kolibri-1.1-Q6_K-00001-of-00002.gguf`). El modelo requiere una compilacion de llama.cpp con la pull request #32891, ya que el master solo cargaba Kolibri-1.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento y respuesta a preguntas conversacionales multi-turno, con soporte declarado de `conversational` y `endpoints_compatible`.
- Contexto largo: hasta 256K tokens en configuraciones de 48 GB o mas de memoria, y 32K con 24 GB y offload.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU, con template de chat gestionado mediante `--jinja`.
- Capacidad multilingue limitada a aleman e ingles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo ni agentes multi-paso; el modelo base es de tipo MoE, pero los detalles de dichas capacidades no aparecen.

## Casos de uso

- Atencion al cliente en aleman e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, adecuado para historiales largos de clientes y documentacion de producto en entornos de 48 GB o mas.
- Resumen de documentos extensos: con 256K de contexto se pueden procesar contratos, informes o articulos largos completos en una sola pasada sin fragmentacion.
- Asistente de codigo conversacional: aunque no se documenta tool calling nativo, el modelo puede usarse en una interfaz tipo chat con `--jinja` para explicar fragmentos de codigo y generar nuevos en aleman o ingles.
- Despliegue local en estaciones de trabajo: la cuantizacion Q3_K_M (36,0 GB) cabe en GPUs de 48 GB y permite ejecutar el modelo en local con llama.cpp sin dependencia de la nube.
- Traduccion y generacion bilingue aleman-ingles: el modelo esta etiquetado en ambos idiomas y puede usarse en pipelines de traduccion o redaccion tecnica entre los dos idiomas.
- Prototipado rapido con agentes: la model card incluye un prompt de arranque rapido para que un agente de codigo descargue y ejecute el modelo con llama.cpp, lo que permite integrarlo en flujos de desarrollo autonomo.
- Experimentacion en investigacion: las tablas de KL y top-1 permiten evaluar el impacto de cada cuantizacion antes de desplegarla en produccion, util para estudios de compresion de modelos MoE.

## Benchmarks y rendimiento

La model card publica tablas de calidad de cuantizacion frente a una referencia BF16 dequantizada del FP8 original. Los resultados son de divergencia KL y acuerdo top-1 en cuatro conjuntos; no son benchmarks estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Aleman KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 79,95 GB | 0,033185 | 93,09% | 0,027771 | 93,78% | 0,033388 | 92,47% | 0,022904 | 93,71% |
| Q6_K | 61,72 GB | 0,037349 | 92,38% | 0,029260 | 93,84% | 0,033871 | 92,59% | 0,023578 | 92,86% |
| Q5_K_M | 53,36 GB | 0,038642 | 92,38% | 0,035284 | 93,35% | 0,036133 | 92,55% | 0,024266 | 93,12% |
| Q4_K_M | 45,48 GB | 0,042334 | 91,57% | 0,039790 | 92,90% | 0,042232 | 91,39% | 0,029751 | 92,49% |
| Q4_K_S | 42,75 GB | 0,043994 | 91,62% | 0,039677 | 92,53% | 0,042005 | 91,45% | 0,033432 | 92,02% |
| IQ4_XS | 40,14 GB | 0,050141 | 90,99% | 0,039278 | 92,88% | 0,045060 | 91,08% | 0,037808 | 91,72% |
| Q3_K_M | 35,96 GB | 0,060112 | 89,98% | 0,047926 | 91,47% | 0,055180 | 89,82% | 0,046146 | 90,92% |
| Q2_K | 27,54 GB | 0,109661 | 85,93% | 0,082128 | 87,53% | 0,100483 | 86,69% | 0,089554 | 85,96% |

Ademas, la model card indica que la referencia BF16 acierta 6 de 7 preguntas de una prueba sencilla (falla en un problema de hermanas), lo que sirve como referencia cualitativa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la tabla del autor: 24 GB con offload para contexto de 32K; 48 GB con Q3_K_M (36,0 GB) para 256K; 80 GB con Q6_K (61,7 GB) para 256K; 96 GB con Q8_0 (80,0 GB) para 256K.
- GPUs recomendadas: A100 80 GB, H100 80/96 GB, RTX 6000 Ada (48 GB) o GPUs de 48 GB o mas para contexto completo.
- Cabe en GPU de consumo con cuantizaciones bajas y offload parcial; con 24 GB de VRAM solo es viable con offload y contexto reducido a 32K.
- Opciones de despliegue: llama.cpp (compilacion con la pull request #32891), `llama-server` con `--jinja`; compatibilidad declarada con endpoints. No se documentan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros modelos en la informacion proporcionada. La model card menciona la existencia de un fichero `BENCHMARKS.md` con "rivals", pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kolibri-1.1 GGUF (Xylolabs) | 75.112.665.344 totales | Hasta 256K segun memoria | Apache 2.0 | GGUF en HF, requiere llama.cpp con PR #32891 |
| Aleph-Alpha/Kolibri-1.1 | Mismo modelo base (no disponible el desglose activo) | no disponible | Apache 2.0 con terminos del modelo original | HF (modelo base) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a aleman e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion Q2_K degrada notablemente la calidad (KL de 0,109661 en WikiText-2 frente a 0,033185 en Q8_0) y no deberia usarse en produccion.
- Requiere una compilacion concreta de llama.cpp (pull request #32891), lo que anade friccion de despliegue y riesgo de incompatibilidad con versiones futuras.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo generativo conversacional, debe validarse en dominios de alta precision.
- La licencia Apache 2.0 se complementa con los terminos del modelo original, por lo que conviene revisar la model card de Aleph-Alpha/Kolibri-1.1 antes de uso comercial.
- El repositorio ocupa 387.7 GB; descargar todos los ficheros es costoso en almacenamiento y ancho de banda.
- El contexto maximo de 256K solo es alcanzable con 48 GB o mas de VRAM; en configuraciones mas modestas se reduce a 32K.
- No se documentan capacidades de tool calling, vision, audio ni agentes multi-paso, lo que limita su uso en flujos que las requieran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kolibri-1.1-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte: https://github.com/ggml-org/llama.cpp/pull/32891
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
