# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es la version cuantizada en formato GGUF de la torre de texto (text tower) del modelo nvidia/Cosmos3-Nano, publicada por Xylolabs. El repositorio ofrece cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M e IQ4_XS) listas para ejecutarse en llama.cpp sobre CUDA, Metal o CPU, con un total de 8.190.735.360 parametros en los pesos completos. El modelo base parte de Qwen3-VL-8B segun indica la propia model card.

La relevancia de esta publicacion radica en que permite desplegar localmente la parte conversacional y de generacion de texto del modelo Cosmos3-Nano sin necesidad de GPU de datacenter, ya que la cuantizacion Q8_0 (8,71 GB) cabe en una GPU de 16 GB con una ventana de contexto de 32K. Incluye calibracion con imatrix propia y metricas de divergencia KL frente a BF16 en texto en ingles y coreano, lo que facilita evaluar la perdida de precision por cuantizacion antes de llevarlo a produccion.

El repositorio acumula 10.406 descargas desde su creacion el 14 de noviembre de 2026 y se distribuye bajo licencia OpenMDW-1.1, con la Apache 2.0 de Qwen para los componentes derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto extraida de un modelo multimodal, base Qwen3-VL-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K segun la model card (`-c 8192` en el ejemplo de arranque) |
| Tipos de cuantizacion | Q8_0 (8,71 GB), Q6_K (6,73 GB), Q5_K_M (5,85 GB), IQ4_XS (4,56 GB) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | OpenMDW-1.1 (componentes derivados bajo Apache 2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una torre de texto perteneciente a nvidia/Cosmos3-Nano. Xylolabs extrajo esa torre, la convirtio a GGUF y la cuantizo con calibracion imatrix propia (fichero `Cosmos3-Nano-Text.imatrix`). La model card indica que el punto de partida es Qwen3-VL-8B, por lo que la arquitectura subyacente es la de un transformer de ~8B parametros orientado a generacion de texto y conversacion, del que se ha retirado la parte de vision.

No se han publicado detalles en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas del modelo base. La model card remite a la ficha original de nvidia/Cosmos3-Nano y a su informe tecnico para esos datos.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Configuracion compatible con plantillas de chat via `--jinja` en llama.cpp.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen3-VL-8B.
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion sobre CUDA, Metal y CPU mediante llama.cpp y compatibilidad con `llama-server` y endpoints compatibles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito para esta variante GGUF.

## Casos de uso

- Atencion al cliente en ingles y coreano: el modelo gestiona conversaciones multi-turno con una ventana de hasta 32K tokens, lo que permite mantener historiales largos de sesion en un servidor con `llama-server`.
- Ejecucion local en estaciones de trabajo: con la cuantizacion IQ4_XS (4,56 GB) o Q5_K_M (5,85 GB) puede ejecutarse en GPU de consumo, util para prototipados sin conexion.
- Generacion de texto interno en entornos con restricciones de privacidad: al ser pesos GGUF descargables, los datos no salen de la infraestructura propia.
- Servido de endpoint compatible en aplicaciones existentes: la etiqueta `endpoints_compatible` y `llama-server` permiten exponer el modelo como API estilo OpenAI.
- Aplicaciones bilingues ingles-coreano de bajo coste: el modelo esta pensado expresamente para esos dos idiomas segun los metadatos.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 frente a BF16 permiten decidir el equilibrio entre tamano y calidad para despliegues en produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16 en texto en ingles y coreano:

| Cuantizacion | Tamano | KL media vs BF16 | Top-1 identica vs BF16 |
|---|---|---|---|
| Xylolabs Q8_0 | 8,71 GB | 0,0013 | 97,84% |
| Xylolabs Q6_K | 6,73 GB | 0,0044 | 96,10% |
| Xylolabs Q5_K_M | 5,85 GB | 0,0090 | 94,79% |
| Xylolabs IQ4_XS | 4,56 GB | 0,0222 | 92,26% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 8,71 GB solo para pesos; con 32K de contexto debe reservarse memoria adicional para la cache KV (la model card indica que cabe en una GPU de 16 GB con 32K de contexto). Q6_K (6,73 GB), Q5_K_M (5,85 GB) e IQ4_XS (4,56 GB) reducen el requisito proporcionalmente.
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4080, RTX 4090, RTX 5080, A10, L4) para Q8_0 con contexto largo; GPU de 8-12 GB para las cuantizaciones IQ4_XS y Q5_K_M con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080 y modelos equivalentes de 16 GB o mas para Q8_0; en GPUs de 8-12 GB con cuantizaciones menores.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con soporte CUDA, Metal y CPU; la ejecucion requiere la version `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-GGUF | ~8,19B | 32K | GGUF | OpenMDW-1.1 | Torre de texto cuantizada, ingles y coreano |
| nvidia/Cosmos3-Nano | No disponible | No disponible | No disponible | No disponible | Modelo base original del que procede esta variante |
| Qwen3-VL-8B | ~8B | No disponible | No disponible | Apache 2.0 | Punto de partida arquitectonico segun la model card |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias de calidad frente a estos u otros modelos.

## Limitaciones y advertencias

- Solo se documentan los idiomas ingles y coreano; el rendimiento en castellano u otros idiomas no esta garantizado.
- Es una torre de texto extraida de un modelo multimodal: las capacidades de vision del modelo original no estan disponibles en esta variante.
- Las cuantizaciones agresivas introducen degradacion medible: IQ4_XS presenta una KL media de 0,0222 y un 92,26% de coincidencia top-1 frente a BF16, frente al 97,84% de Q8_0.
- Riesgo de alucinacion no cuantificado en la informacion disponible; conviene evaluar con datos propios antes de usar en produccion.
- La licencia OpenMDW-1.1 incluye ademas la Apache 2.0 de Qwen en el fichero `APACHE_LICENSE`; deben revisarse ambos terminos antes de uso comercial.
- Requiere una version concreta de llama.cpp o posterior; versiones anteriores pueden no cargar correctamente los ficheros.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibracion imatrix: `Cosmos3-Nano-Text.imatrix` (incluido en el repositorio)
- Benchmarks detallados: `BENCHMARKS.md` (incluido en el repositorio)
- Repositorio del proyecto Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
