# Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix

## Resumen

CodonFM-Encodon-5B-v1-Tenstorrent-Tensix es una version cuantizada del modelo nvidia/CodonFM-Encodon-5B-v1, un encoder de lenguaje enmascarado (masked language modeling) especializado en codones, preparada por Xylolabs para hardware Tenstorrent Tensix. El modelo original es un transformer de 24 capas con RoPE, dimension oculta de 4096, 32 cabezas de atencion, FFN de 16384 y un vocabulario de 69 codones, orientado a tareas de biologia computacional y genomica.

La contribucion de esta ficha es la cuantizacion en formato block-floating-point nativo de Tenstorrent: las matrices lineales se almacenan como tensores BF16 cuyos valores caen exactamente sobre la rejilla de `ttnn.bfloat8_b` (`bfp8/`) o `ttnn.bfloat4_b` (`bfp4/`), mientras que embeddings, layer norms, biases, frecuencias rotatorias y la proyeccion de salida de 69 codones permanecen en FP32. Segun la model card, ambas variantes mantienen una concordancia top-1 del 100,00 % frente al modelo FP32 y una divergencia KL enmascarada del orden de 3,20e-09 (BFP8) y 7,33e-09 (BFP4), lo que permite desplegar el modelo en aceleradores Tensix con perdida numerica practicamente nula.

El pipeline declarado es `fill-mask`, por lo que el uso previsto es la prediccion de codones enmascarados en secuencias genomicas, no la generacion autoregresiva de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con RoPE (24 capas, d=4096, 32 cabezas, FFN=16384) |
| Parametros totales | ~5B (denominacion del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) sobre rejilla ttnn; embeddings, layer norms, biases, frecuencias rotatorias y proyeccion de salida en FP32; almacenamiento en BF16 |
| Idiomas soportados | no disponible (dominio genomico: vocabulario de 69 codones) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de 24 capas con atencion multi-cabeza de 32 cabezas, embeddings rotatorios (RoPE) y una dimension de FFN de 16384, con vocabulario de 69 codones. La tarea de preentrenamiento es masked language modeling: se enmascaran codones en la secuencia y el modelo predice el codon original en cada posicion enmascarada. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del corpus genomico ni si se aplicaron etapas de ajuste adicionales.

La innovacion de esta version concreta es la cuantizacion para Tenstorrent Tensix: las matrices lineales se cuantizan mediante OBS/GPTQ a los formatos `ttnn.bfloat8_b` y `ttnn.bfloat4_b`, manteniendo los valores exactamente sobre la rejilla numerica del formato. Las capas sensibles (embeddings, layer norms, biases, frecuencias de RoPE y la proyeccion densa de salida `cls.0` en MLM) se conservan en FP32 para preservar la precision. Segun la model card, la capa densa MLM `cls.0` se almacena en `bfloat8_b` en ambas variantes, incluida la BFP4.

## Capacidades

- Prediccion de codones enmascarados (masked language modeling) sobre secuencias genomicas.
- Representaciones contextuales de secuencias de codones mediante el encoder de 24 capas.
- Inferencia cuantizada en hardware Tenstorrent Tensix mediante `tt-metal`/`ttnn`.
- Dos niveles de cuantizacion seleccionables (`bfp8/` y `bfp4/`) con concordancia top-1 del 100,00 % respecto a FP32.
- No se documentan capacidades de generacion autoregresiva, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (dominio genomico).

## Casos de uso

- Prediccion de variantes en secuencias de codones: enmascarar una posicion concreta de una secuencia y consultar la distribucion de probabilidad sobre los 69 codones para priorizar variantes candidatas; el encoder de 24 capas captura dependencias de contexto largo dentro de la secuencia.
- Anotacion funcional asistida de regiones codificantes: usar las representaciones internas del encoder como features para clasificadores posteriores de patogenicidad o conservacion.
- Filtrado de variantes en pipelines bioinformaticos: integrar el modelo como paso de puntuacion en un pipeline existente, aprovechando la concordancia top-1 del 100 % con FP32 para no alterar los umbrales ya calibrados.
- Despliegue en aceleradores Tenstorrent: ejecutar la inferencia en tarjetas Tensix (Wormhole/Blackhole) usando los pesos `bfp8` o `bfp4`, reduciendo el espacio de almacenamiento a 9,71 GB por variante frente a los 19,4 GB del repositorio completo.
- Prototipado de modelos genomicos en entornos con memoria limitada: la variante `bfp4` reduce el ancho de banda de memoria de las matrices lineales manteniendo una divergencia KL enmascarada de 7,33e-09 respecto a FP32.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas (`bfp8/` y `bfp4/`) como referencia reproducible para medir el impacto de la cuantizacion block-floating-point en tareas de MLM genomico.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos disponibles son metricas de fidelidad de la cuantizacion frente al modelo FP32:

| Variante | Capas lineales | Capa MLM `cls.0` | Tamano almacenado | KL enmascarada vs FP32 | Concordancia top-1 | Coseno oculto |
|---|---|---|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8/`) | `bfloat8_b` (OBS/GPTQ) | `bfloat8_b` | 9,71 GB | 3,20e-09 | 100,00 % | 1,000000 |
| Xylolabs BFP4 (`bfp4/`) | `bfloat4_b` (OBS/GPTQ) | `bfloat8_b` | 9,71 GB | 7,33e-09 | 100,00 % | 0,999996 |

No se han publicado resultados de benchmarks de tareas genomicas (por ejemplo, prediccion de variantes o tareas de biologia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el almacenamiento de cada variante cuantizada es de 9,71 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, mas el overhead de activaciones y el modelo en FP32 si se compara.
- GPU recomendadas: no disponibles. El modelo esta preparado especificamente para aceleradores Tenstorrent Tensix (Wormhole/Blackhole) mediante `tt-metal`/`ttnn`.
- Compatibilidad con GPU de consumo: no documentada; el formato de pesos block-floating-point de Tenstorrent no es nativo de CUDA.
- Opciones de despliegue: `ttnn`/`tt-metal` sobre Tenstorrent Tensix; la libreria declarada es `transformers` con pesos en safetensors, por lo que la carga en otros entornos depende de soportar los formatos `bfloat8_b`/`bfloat4_b`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix | ~5B | no disponible | `bfloat8_b` / `bfloat4_b` (Tensix) | NVIDIA Open Model License | Hugging Face |
| nvidia/CodonFM-Encodon-5B-v1 | ~5B | no disponible | FP32/FP16 (modelo base) | NVIDIA Open Model License | Hugging Face |
| Otros modelos genomicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base `nvidia/CodonFM-Encodon-5B-v1`: misma arquitectura y licencia, pero la version de Xylolabs anade cuantizacion block-floating-point para Tensix con perdida numerica despreciable segun las metricas de la model card. No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en codones: el vocabulario de 69 codones y el pipeline `fill-mask` lo restringen a tareas de MLM genomico; no es un modelo de proposito general.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; el dominio genomico puede heredar sesgos de los datos de entrenamiento del modelo base, no disponibles en esta ficha.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre, pero las predicciones de codones deben validarse experimentalmente antes de cualquier uso clinico o biologico.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en secuencias genomicas largas sin consultar la model card del modelo base.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar los terminos completos antes de uso comercial o redistribucion.
- Los formatos `bfloat8_b` y `bfloat4_b` son especificos de Tenstorrent Tensix; su uso fuera de ese hardware requiere conversion o soporte adicional.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- El repositorio ocupa 19,4 GB porque contiene ambas variantes (`bfp8/` y `bfp4/`), cada una de 9,71 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
