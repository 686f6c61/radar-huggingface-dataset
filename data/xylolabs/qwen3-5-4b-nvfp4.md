# Xylolabs/Qwen3.5-4B-NVFP4

## Resumen

Xylolabs/Qwen3.5-4B-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de NVIDIA, con pesos redondeados y activaciones en BF16) del modelo Qwen/Qwen3.5-4B de Alibaba Qwen. El modelo base es un modelo causal de lenguaje con codificador de vision, de 4B parametros, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas, y un contexto nativo de 262.144 tokens extensible hasta 1.010.000. Esta variante reduce el peso de los pesos a 4,19 GB, lo que permite servirlo en una sola GPU NVIDIA DGX Spark con vLLM.

La relevancia de esta ficha radica en que cuantiza un modelo multimodal (image-text-to-text) a 4 bits manteniendo una divergencia KL media de 0,02987 y un 92,10% de acuerdo top-1 frente a BF16, con una perplexidad en WikiText-2 de 14,6 frente a 14,0 del modelo sin cuantizar. Es una opcion practica para desplegar un modelo de vision-lenguaje de 4B en hardware de consumo o de borde con requisitos de VRAM reducidos.

El repositorio tiene 219 descargas y 1 like, fue creado el 11 de diciembre de 2026 y actualizado el 22 de diciembre de 2026. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet (atencion lineal) + Gated Attention; 32 capas, layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos 4 bits, activaciones BF16); etiquetado como 8-bit y modelopt en los tags |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); compatible con vLLM, SGLang y KTransformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida: 32 capas con un layout de 8 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de FFN y 1 sub-bloque de Gated Attention seguido de FFN. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. La dimension oculta es 2560, la dimension intermedia del FFN es 9216 y el embedding de tokens es 248320 (con padding), atado a la salida LM. Incluye MTP (multi-token prediction) entrenado con multiples pasos.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (vision-lenguaje unificada) y RL escalado en entornos de millones de agentes. La cuantizacion NVFP4 de Xylolabs redondea unicamente los pesos (W4A16); segun la model card, la version con activaciones tambien en 4 bits empeora la perplexidad en DGX Spark de 14,6/18,8 a 15,3/19,8, por lo que se descartaron las escalas de activacion. La actualizacion del 23 de diciembre de 2026 corrigio la configuracion para que arranque en versiones actuales de vLLM y unifico las escalas de las capas que vLLM fusiona.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado es image-text-to-text y el modelo base integra codificador de vision.
- Razonamiento, codigo, matematicas y comprension visual, segun los benchmarks del modelo base.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada, aunque el modelo base Qwen3.5 esta orientado a agentes.
- Soporte de agentes y razonamiento multi-paso: el modelo base se entrena con RL en entornos de millones de agentes.
- Capacidades multilingues: 201 idiomas y dialectos.
- Modo de razonamiento con etiquetas think: el modelo base Qwen3.5 emplea etiquetas think, segun la model card del modelo base.
- Multi-token prediction (MTP) entrenado con multiples pasos en el modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens nativos, lo que permite mantener historiales largos y documentacion de producto sin truncar.
- Generacion de codigo en produccion: al ser un modelo de 4B cuantizado a 4,19 GB, puede desplegarse en una sola GPU para autocompletado y revision de codigo con baja latencia, integrándose en pipelines de CI/CD.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas combinados con texto largo, util en back-office.
- Asistentes de vision en dispositivos de borde: el peso de 4,19 GB cabe en GPUs de consumo y en DGX Spark, lo que habilita asistentes visuales locales sin depender de la nube.
- Razonamiento multi-paso con agentes: el modelo base se entrena con RL en entornos de agentes, adecuado para tareas de planificacion y uso de herramientas.
- Traduccion y atencion multilingue: con 201 idiomas y dialectos, sirve para clasificacion, resumen y traduccion en entornos globales.
- Prototipado rapido de aplicaciones multimodal: al ser compatible con transformers, vLLM y SGLang, permite validar ideas con un unico comando de servicio.

## Benchmarks y rendimiento

Datos de la model card (cuantizacion NVFP4 W4A16 frente a BF16, 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 4,19 GB |
| WikiText-2 KL | 0,02678 |
| Chat KL | 0,02914 |
| Held-out KL | 0,03368 |
| Mean KL | 0,02987 |
| Top-1 agreement | 92,10% |
| Answers | 5/7 (BF16: 5/7) |

| Servido en vLLM | Redondeo | Perplexidad WikiText-2 | Perplexidad held-out |
|---|---|---|---|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 14,6 | 18,8 |
| BF16, NVIDIA DGX Spark | - | 14,0 | 18,3 |

La model card indica que con activaciones en 4 bits la perplexidad en DGX Spark seria 15,3 y 19,8 en lugar de 14,6 y 18,8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card del modelo base enlaza una figura de resultados que no se detalla en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 4,19 GB; con activaciones BF16 y overhead de vLLM se recomienda al menos 8-12 GB de VRAM para contexto moderado, y mas para contextos largos.
- GPU recomendadas: NVIDIA DGX Spark (validado en la model card con vLLM 0.35.0rc1.dev499); al ser NVFP4, requiere GPUs NVIDIA con soporte de ese formato (Blackwell o superiores).
- Cabe en GPU de consumo: si, en GPUs NVIDIA con soporte NVFP4; en GPUs sin soporte NVFP4 no es directamente desplegable con esta cuantizacion.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768`; el modelo base es compatible con transformers, SGLang y KTransformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-NVFP4 | 4B | 262.144 (ext. 1.010.000) | NVFP4 W4A16 (4,19 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (BF16) | 4B | 262.144 (ext. 1.010.000) | BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-4B | 4B | 262.144 (ext. 1.010.000) | no disponible | Apache-2.0 | no disponible |

La model card menciona "Other quants and raw numbers" en BENCHMARKS.md y accuracy-by-size.csv, pero no se detallan en la informacion proporcionada. No se dispone de comparativas con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de precision medible: Mean KL 0,02987 y 92,10% de acuerdo top-1 frente a BF16, con perplexidad 14,6 frente a 14,0 en WikiText-2.
- Requiere GPUs NVIDIA con soporte NVFP4 (Blackwell o superiores); no es portable a GPUs sin ese formato.
- La model card advierte de que la version anterior no arrancaba en versiones actuales de vLLM por un error de configuracion; conviene usar la version actualizada del 23 de diciembre de 2026.
- Las activaciones en 4 bits empeoran la perplexidad (15,3/19,8 frente a 14,6/18,8), por lo que esta version usa activaciones BF16.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; es un riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y avisos de licencia; no hay restricciones adicionales indicadas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Idiomas: la model card del modelo base declara 201 idiomas y dialectos, pero no se detalla la cobertura por idioma en esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4/blob/main/accuracy-by-size.csv
- Qwen Chat: https://chat.qwen.ai
