# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP es una distribucion cuantizada del modelo base google/gemma-4-E2B, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la funcionalidad del Gemma 4 de Google, pero sus pesos se han convertido a formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) que el hardware Tensix puede ejecutar de forma nativa a traves de la pila tt-metal/ttnn y tt-forge.

El repositorio contiene dos variantes de cuantizacion en carpetas separadas: una BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16) de 6,778 GB empaquetados y una BFP8 (atencion y MLP en bfloat8_b, resto en bf16) de 7,556 GB. El modelo base declarado tiene 5.525.831.235 parametros segun los safetensors, y el pipeline declarado es any-to-any, lo que sugiere capacidades multimodales heredadas del modelo original.

Es relevante ahora porque permite desplegar un modelo de la familia Gemma 4 en aceleradores Tensix sin reentrenamiento, con una degradacion medida en terminos de divergencia KL frente a BF16 (0,03708 para BFP4 y 0,00151 para BFP8) sobre 8.176 posiciones de texto en ingles y coreano. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-E2B); pesos convertidos a formatos Tensix |
| Parametros totales | 5.525.831.235 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo es una conversion de pesos, no un entrenamiento nuevo. La arquitectura subyacente corresponde a google/gemma-4-E2B, un transformer de la familia Gemma 4. La innovacion tecnica de esta publicacion es el proceso de cuantizacion por bloques de coma flotante (block floating point) aplicado a las matrices del MLP y de la atencion, con el objetivo de que los tensores puedan cargarse directamente en las NPU Tensix mediante ttnn.as_tensor con dtypes bfloat4_b y bfloat8_b en layout TILE_LAYOUT y memoria DRAM.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card indica que se trata del modelo preentrenado, sin plantilla de chat, y que su comportamiento es de continuacion de texto. La evaluacion de fidelidad se realizo mediante KL divergence sobre 8.176 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la KL de referencia Q4_K_M.

## Capacidades

- Generacion de texto por continuacion (modelo preentrenado, sin plantilla de chat).
- Capacidades any-to-any declaradas en el pipeline, heredadas del modelo base (no se detallan modalidades concretas en la informacion disponible).
- Ejecucion nativa en NPU Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.
- Carga y validacion de pesos cuantizados con scripts incluidos (pack_tensix.py, verify_grid.py).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion cubre ingles y coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4 o bfp8 en una NPU Wormhole o Blackhole para ejecutar inferencia de Gemma 4 sin GPU, usando ttnn para empaquetar matrices en DRAM con dtypes bfloat4_b o bfloat8_b.
- Investigacion en cuantizacion de bajo nivel: comparar la divergencia KL de BFP4 (0,03708) y BFP8 (0,00151) frente a BF16 sobre corpus multilingue para estudiar el impacto del block floating point en la calidad.
- Validacion de pipelines de conversion: usar pack_tensix.py y verify_grid.py con la opcion --device para comprobar el round-trip de valores empaquetados antes de desplegar en produccion.
- Generacion de texto en entornos con restricciones de memoria: la variante BFP4 ocupa 6,778 GB empaquetados frente a los 14,8 GB del repo completo, lo que reduce la huella en DRAM de la NPU.
- Prototipado de continuacion de texto: al ser un modelo preentrenado, sirve para tareas de autocompletado o generacion libre en ingles y coreano, idiomas cubiertos por la evaluacion.
- Benchmarking de hardware: medir throughput y latencia de un modelo de 5.500 millones de parametros en Tensix frente a alternativas en GPU, usando las dos variantes de cuantizacion como puntos de comparacion.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Corpus de evaluacion |
|---|---|---|---|
| Xylolabs BFP4 | 6,778 | 0,03708 | 8.176 posiciones (WikiText-2 test, Wikipedia coreano) |
| Xylolabs BFP8 | 7,556 | 0,00151 | 8.176 posiciones (WikiText-2 test, Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa, no incluida en los datos proporcionados.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- VRAM/DRAM: la variante BFP4 requiere 6,778 GB empaquetados y la BFP8 7,556 GB; el repo completo ocupa 14,8 GB.
- GPU consumer: no es el objetivo del modelo; la carga en transformers con dtype bfloat16 y device_map="auto" requiere memoria suficiente para los pesos en bf16 (aproximadamente 11 GB para 5.525 millones de parametros), lo que encaja en GPUs de 16 GB o mas, pero no se confirma compatibilidad optimizada.
- Despliegue: transformers para carga en bf16, y ttnn/tt-metal/tt-forge para ejecucion en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP | 5.525.831.235 | no disponible | Apache 2.0 | Tensix (Wormhole, Blackhole) | Cuantizacion BFP4/BFP8 con KL medida |
| google/gemma-4-E2B | no disponible | no disponible | Apache 2.0 (segun la model card) | GPU/CPU generico | Modelo base sin cuantizar |
| Alternativas de cuantizacion Q4_K_M | no disponible | no disponible | no disponible | GPU/CPU | Referencia de KL usada por el autor (limite 1,5x) |

No se dispone de datos suficientes para comparar con otras distribuciones cuantizadas de Gemma 4 o con modelos de tamano similar en rendimiento de tareas.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no esta ajustado para instrucciones ni dialogos; su uso esperado es continuacion de texto.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03708 frente a BF16, mayor que la de BFP8 (0,00151); puede degradar la calidad en tareas sensibles.
- La evaluacion de fidelidad se limita a 8.176 posiciones de ingles y coreano; no hay garantias sobre otros idiomas ni sobre tareas de razonamiento o codigo.
- El modelo esta disenado para NPU Tensix; su ejecucion en GPU o CPU no esta optimizada ni documentada en la informacion disponible.
- No se detallan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar NOTICE y la licencia del modelo base google/gemma-4-E2B para confirmar obligaciones de atribucion.
- Los scripts pack_tensix.py y verify_grid.py se distribuyen bajo la misma licencia Apache 2.0 por Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
