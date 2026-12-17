# Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix

## Resumen

CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix es una version cuantizada en formato block-floating-point de pesos para hardware Tenstorrent Tensix del modelo nvidia/CodonFM-Encodon-5B-CDWT-v1, un encoder tipo masked language model especializado en genomica y biologia. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y redistribuye los pesos en dos carpetas (`bfp8/` y `bfp4/`) compatibles con las grillas numericas `ttnn.bfloat8_b` y `ttnn.bfloat4_b` de la pila tt-metal/ttnn.

El modelo base es un encoder RoPE de 24 capas con dimension oculta de 4096, 32 cabezas de atencion, FFN de 16384 y un vocabulario de solo 69 tokens (codones). Su tarea es fill-mask sobre secuencias de codones, lo que lo hace util para prediccion de codones enmascarados, puntuacion de variantes y modelado de secuencias genomicas. La relevancia de esta publicacion es que permite ejecutar un modelo de 5B parametros en aceleradores Tenstorrent con pesos ya adaptados a la grilla bfloat8_b/bfloat4_b, manteniendo una fidelidad numerica muy alta frente al modelo en FP32.

La cuantizacion se aplica solo a las matrices lineales, mientras que embeddings, layer norms, biases, frecuencias rotatorias y la proyeccion de salida de 69 codones permanecen en FP32. El repo ocupa 19.4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder RoPE (masked language model) |
| Parametros totales | 5B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point: `bfloat8_b` (bfp8/) y `bfloat4_b` (bfp4/) con OBS/GPTQ; embeddings, layer norms, biases, frecuencias rotatorias y proyeccion de salida en FP32 |
| Idiomas soportados | no disponible (dominio genomico, vocabulario de 69 codones) |
| Licencia | nvidia-open-model-license (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 19.4 GB), libreria transformers |

## Arquitectura y entrenamiento

El modelo base es un encoder de 24 capas con atencion RoPE, dimension de modelo 4096, 32 cabezas, FFN de 16384 y vocabulario de 69 codones. La tarea declarada es fill-mask, es decir, masked language modeling sobre secuencias de codones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card de esta publicacion no las detalla y solo referencia el modelo base de NVIDIA.

La innovacion tecnica de esta variante es la cuantizacion block-floating-point orientada a Tenstorrent Tensix: todas las matrices lineales cuantizadas se almacenan como tensores BF16 cuyos valores caen exactamente sobre la grilla `ttnn.bfloat8_b` o `ttnn.bfloat4_b`, de modo que el hardware Tensix puede consumirlas directamente. Segun la model card, la carpeta `bfp8/` usa `bfloat8_b` en capas lineales y en la capa densa MLM (`cls.0`), con una KL de codones enmascarados frente a FP32 de 1.03e-08, 100.00% de acuerdo top-1 y coseno de representacion oculta de 1.000000. La carpeta `bfp4/` usa `bfloat4_b` en capas lineales y `bfloat8_b` en `cls.0`, con KL de 3.39e-07, 100.00% de acuerdo top-1 y coseno de 0.999998. Ambas carpetas ocupan 9.71 GB.

## Capacidades

- Prediccion de codones enmascarados (fill-mask) sobre secuencias genomicas tokenizadas en 69 codones.
- Modelado de lenguaje en dominio biologico/genomico, no de texto general.
- Extraccion de representaciones ocultas (hidden states) para tareas downstream de genomica.
- Puntuacion de secuencias y evaluacion de variantes mediante probabilidades de codones.
- Inferencia en hardware Tenstorrent Tensix mediante tt-metal/ttnn con pesos preadaptados a bfloat8_b y bfloat4_b.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido; es un encoder de enmascarado, no un modelo generativo conversacional.
- Capacidades multilingues: no aplica ni estan documentadas; el vocabulario es de codones.

## Casos de uso

- Prediccion de codones enmascarados en pipelines de anotacion genomica: el modelo rellena posiciones ocultas de una secuencia de codones, util para validar marcos de lectura y detectar patrones anomalos en secuencias codificantes.
- Puntuacion de variantes en estudios de asociacion: dado un codon mutado, se comparan las probabilidades asignadas por el modelo a la secuencia original y a la variante para priorizar variantes con mayor efecto sobre el modelo de lenguaje genomico.
- Extraccion de embeddings para modelos downstream: las representaciones ocultas de 4096 dimensiones del encoder pueden alimentar clasificadores de patogenicidad, prediccion de expresion o tareas de etiquetado de secuencias.
- Evaluacion de modelos genomicos en entornos Tenstorrent: al estar los pesos en grilla bfloat8_b/bfloat4_b, permite desplegar el modelo en aceleradores Tensix (Blackhole/Wormhole) sin recuantizar en tiempo de ejecucion.
- Investigacion en cuantizacion de bajo rango: las dos carpetas bfp8 y bfp4 con metricas KL y acuerdo top-1 documentadas sirven como referencia reproducible para estudiar el impacto de block-floating-point en modelos biologicos.
- Filtrado de secuencias sinteticas: el modelo puede puntuar secuencias generadas por modelos generativos de ADN o proteinas para descartar candidatos con baja verosimilitud bajo el modelo de codones.
- Benchmarking de fidelidad numerica: comparar las salidas bfp8/bfp4 frente a FP32 en tareas de fill-mask para validar tolerancias de cuantizacion antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al modelo en FP32:

| Variante | Capas lineales | MLM dense (`cls.0`) | Tamano almacenado | KL de codones enmascarados vs FP32 | Acuerdo top-1 | Coseno oculto |
|---|---|---|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8/`) | `bfloat8_b` (OBS/GPTQ) | `bfloat8_b` | 9.71 GB | 1.03e-08 | 100.00% | 1.000000 |
| Xylolabs BFP4 (`bfp4/`) | `bfloat4_b` (OBS/GPTQ) | `bfloat8_b` | 9.71 GB | 3.39e-07 | 100.00% | 0.999998 |

## Requisitos de hardware

- VRAM estimada: cada carpeta cuantizada ocupa 9.71 GB; el repo completo suma 19.4 GB. La inferencia requiere cargar una sola variante, por lo que el pico de memoria ronda los 10-12 GB segun el framework y el overhead de activaciones.
- GPU recomendadas: no esta pensado para GPU; el objetivo son aceleradores Tenstorrent Tensix (Blackhole y Wormhole, segun las marcas mencionadas en la model card). No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible como dato oficial; por tamano (9.71 GB por variante) seria teoricamente posible en GPUs con 12-16 GB, pero los pesos estan en grilla bfloat8_b/bfloat4_b orientada a Tensix y no se garantiza su uso directo en CUDA.
- Opciones de despliegue: tt-metal/ttnn sobre Tenstorrent Tensix; la libreria declarada es transformers, y el modelo lleva el tag `endpoints_compatible`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix | 5B (base) | no disponible | safetensors, bfloat8_b / bfloat4_b para Tensix | nvidia-open-model-license | Hugging Face, repo de 19.4 GB |
| nvidia/CodonFM-Encodon-5B-CDWT-v1 | 5B | no disponible | safetensors FP32/BF16 (modelo base) | nvidia-open-model-license | Hugging Face |
| Otros modelos genomicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base de NVIDIA, del que esta publicacion es una cuantizacion para hardware Tenstorrent con fidelidad documentada. No se dispone de informacion sobre alternativas de la misma categoria en la busqueda proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de dominio genomico, cualquier sesgo estaria ligado a la distribucion de los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero las predicciones de codones enmascarados son probabilisticas y pueden ser incorrectas en regiones poco representadas del genoma.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el vocabulario es de 69 codones, por lo que no procesa texto natural ni idiomas humanos.
- Restricciones de licencia: NVIDIA Open Model License, heredada del modelo base; es necesario revisar sus terminos antes de uso comercial o redistribucion.
- Caveat importante para produccion: los pesos estan almacenados como tensores BF16 con valores sobre la grilla bfloat8_b/bfloat4_b para Tensix; no se garantiza su ejecucion correcta en GPUs CUDA sin adaptacion. Ademas, es un proyecto comunitario independiente no afiliado ni respaldado por Tenstorrent Inc.
- El repo no registra descargas ni likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se documentan resultados de benchmarks estandar, por lo que el rendimiento en tareas genomicas concretas no esta cuantificado en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Assets del proyecto (logo): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
