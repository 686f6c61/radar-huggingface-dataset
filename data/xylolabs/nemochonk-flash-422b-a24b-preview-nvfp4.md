# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-NVFP4 es una cuantizacion en formato NVFP4 del modelo Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition. La version cuantizada la publica Xylolabs y reduce el checkpoint original a 269,85 GB repartidos en 13 shards de safetensors, manteniendo los pesos en FP4 E2M1 con escalas de bloque FP8 E4M3.

El modelo base combina 422,1B de parametros totales con 24,1B activos por token y una ventana de contexto de 1M tokens, con entrada multimodal de texto e imagen y salida de texto. Esta orientado a cargas de trabajo agenticas y de programacion, con soporte de multiples niveles de esfuerzo de razonamiento (low, high y max).

Su relevancia actual radica en que permite desplegar un modelo frontier de 422B en hardware Blackwell (4x B200 o 2x B200/B300, segun la model card), algo inviable con el checkpoint en BF16 completo, a cambio de una divergencia KL media de 0,0033 (W4A16) o 0,0302 (W4A4) frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDP y DSA, torre de vision y capa MTP |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`, `group_size=16`); variantes W4A16 y W4A4; tambien disponibles GGUF, MLX 4-bit y Tenstorrent Strata |
| Idiomas soportados | no disponible (la evaluacion menciona texto en ingles y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (13 shards, 269,85 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B de parametros totales y 24,1B activos. La model card upstream describe 36 capas MoE en el tronco, una capa MTP (multi-token prediction) con 512 expertos por capa y 4 bloques FFN densos, ademas de bloques de atencion GDP y DSA, expertos compartidos, proyecciones latentes y una torre de vision. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262k tokens.

En esta version cuantizada, todos los expertos MoE enrutados (las 36 capas del tronco, la capa MTP y los 4 bloques FFN densos) usan pesos FP4 E2M1 con escalas de bloque FP8 E4M3 de tamano 16 y escalas globales calibradas de pesos y activaciones. Permanecen en BF16 la torre de vision, los embeddings de tokens, la cabeza de salida, los bloques de atencion, los routers, las proyecciones latentes, las layer norms, los expertos compartidos y los pesos no-expertos de la capa MTP. El modelo fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition; no se dispone de detalles sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables: low, high (por defecto) y max.
- Programacion y tareas de codigo, con enfasis declarado en cargas agenticas y de coding.
- Uso de herramientas y llamadas a funciones en flujos multi-paso y tareas de horizonte largo.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Capacidades multilingues: no disponible de forma detallada; la evaluacion de la cuantizacion incluye texto en ingles y coreano.
- Modo de razonamiento con etiquetas think, controlable por peticion mediante el nivel de esfuerzo.

## Casos de uso

- Copilotos de programacion: el modelo puede generar, revisar y refactorizar codigo en repositorios grandes gracias a la ventana de 1M tokens, y su soporte de tool calling permite integrarlo en entornos de desarrollo con acceso a terminal y sistema de ficheros.
- Flujos agenticos multi-paso: con niveles de razonamiento high o max y llamadas a herramientas, es adecuado para agentes que ejecutan tareas de horizonte largo como investigacion web, extraccion de datos o automatizacion de procesos internos.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 1M tokens y entrada de imagen permite procesar informes, contratos o manuales tecnicos con figuras y tablas en una sola pasada.
- Atencion al cliente avanzada: conversaciones multi-turno con historial largo, acceso a herramientas de consulta de pedidos o base de conocimiento y control del esfuerzo de razonamiento para equilibrar latencia y precision.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para revision automatica de cambios, generacion de tests o correccion de errores, con el nivel low para tareas simples y high o max para cambios complejos.
- Asistentes de analisis de datos: interpretacion de graficos e imagenes junto con texto para generar resumenes y codigo de analisis, aprovechando la entrada multimodal.
- Migracion y modernizacion de codigo legacy: el contexto largo permite cargar modulos completos y realizar transformaciones coherentes entre ficheros relacionados.

## Benchmarks y rendimiento

La model card de la cuantizacion publica una evaluacion de fidelidad frente al checkpoint original MXFP4 + BF16, medida en NVIDIA H200 sobre WikiText-2, Mistral v15 chat y texto retenido en ingles y coreano (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 269,85 GB | 0,003742 | 0,002165 | 0,003993 | 0,003300 | 97,43% | 97,87% | 7/7 |
| Xylolabs W4A4_NVFP4 | 269,85 GB | 0,040011 | 0,013878 | 0,036830 | 0,030240 | 92,61% | 93,90% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 269,85 GB, por lo que se necesita al menos esa capacidad agregada de memoria de GPU; la model card upstream indica como hardware requerido 8x H100, 4x H200, 2x B200 o 2x B300.
- GPU recomendadas: NVIDIA Blackwell (B200, B300) o H200; la cuantizacion NVFP4 esta pensada para servir con vLLM en GPUs Blackwell.
- No cabe en GPU de consumo (RTX 4090 u similares).
- Opciones de despliegue: vLLM con el fork Mistral5-NemoChonk-Preview (`vllm serve Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4 --tokenizer-mode mistral`); la metadata de cuantizacion esta en `params.json` nativo, por lo que no hace falta `--quantization`. Existen variantes GGUF, MLX 4-bit y Tenstorrent Strata para otros entornos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-NVFP4 (esta ficha) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 269,85 GB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| NemoChonk-Flash-422B-A24B-Preview-GGUF (Xylolabs) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| NemoChonk-Flash-422B-A24B-Preview-MLX-4bit (Xylolabs) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

No se dispone de datos de rendimiento frente a modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al modelo original: la variante W4A4 pierde aproximadamente 7 puntos de acuerdo Top-1 en WikiText-2 frente a W4A16, por lo que conviene validar en la tarea concreta antes de desplegar W4A4.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado datos especificos; como modelo de lenguaje generativo, requiere verificacion en tareas de alta exigencia.
- La model card upstream indica que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other" con atribucion obligatoria (NOTICE); es necesario revisar sus terminos para uso comercial.
- El despliegue requiere hardware de centro de datos (varias GPUs H200 o Blackwell) y el fork de vLLM de Mistral; no es viable en equipos de consumo.
- Los idiomas soportados no estan documentados de forma detallada; la evaluacion solo cubre ingles y coreano.
- El modelo es una version "Preview" del modelo base, por lo que pueden producirse cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante Tenstorrent Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Fork de vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4/blob/main/accuracy-by-size.csv
