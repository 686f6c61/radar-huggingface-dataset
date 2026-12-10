# staccs/Qwen3-32B-lecore-GGUF

## Resumen

Qwen3-32B-lecore-GGUF es una cuantizacion GGUF del modelo Qwen3-32B, publicado por el usuario staccs (Jarett Dunn) bajo el paraguas de su proyecto QwenCoin y su motor TensorFold. No se trata de un modelo nuevo: los pesos derivan integramente de Qwen/Qwen3-32B, el modelo denso de 32.762 millones de parametros publicado por el equipo Qwen bajo licencia Apache 2.0. El autor solo aplica cuantizacion, sin reentrenamiento ni fine-tuning, y ofrece dos variantes: un Q4_K_M estandar de llama.cpp (19,76 GB) y una mezcla por tensor denominada lecore-mix (13,12 GB) que asigna a cada capa lineal el K-quant GGUF cuyo ancho de bits coincide con la asignacion medida por la herramienta leCore.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 32B en GPUs de consumo de 24 GB e incluso en equipos con 36 GB de memoria unificada, gracias al archivo lecore-mix de 12,22 GiB. Por otro, la model card incluye mediciones de perplexity y benchmarks parciales (MMLU, GSM8K) sobre los pesos ya cuantizados, un dato poco habitual en repositorios de cuantizacion. Sin embargo, esas mediciones presentan anomalias serias que se detallan mas abajo y que obligan a tratar los numeros con cautela.

El contexto nativo del modelo base es de 32.768 tokens, ampliable mediante YaRN, y soporta modo thinking con etiquetas think, tool calling y capacidades multilingues. Esta build hereda todas esas capacidades del original, aunque la model card solo declare ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), attention con QK-Norm y RoPE; modo thinking/no-thinking |
| Parametros totales | 32.762.123.264 (32,76B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; ampliable con YaRN (no confirmado en esta build) |
| Tipos de cuantizacion | Q4_K_M (19,76 GB) y lecore-mix por tensor (13,12 GB; Q2_K/Q3_K/Q4_K/Q8_0 segun capa) |
| Idiomas soportados | en (segun model card); el modelo base Qwen3 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 35,9 GB con safetensors auxiliares (model-qwencoin-circuits.safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B: un transformer denso con 64 capas, atencion con QK-Norm, RoPE y un tokenizer multilingue. El modelo base fue entrenado por el equipo Qwen con un pipeline que incluye preentrenamiento a gran escala, SFT y optimizacion por preferencias, e incorpora un modo de razonamiento explicito (thinking) que el usuario puede activar o desactivar. Esta build no modifica ningun peso: el autor declara explicitamente "Only quantization was done here: no retraining".

La innovacion tecnica de este repositorio es el esquema lecore-mix. En lugar de aplicar un unico tipo de cuantizacion a todas las capas, leCore mide el dano KL por tensor y asigna a cada capa lineal el K-quant GGUF correspondiente (2 bits a Q2_K, 3 a Q3_K, 4 a Q4_K, 8 a Q8_0); embeddings y capa de salida siguen la exportacion MLX hermana. El autor advierte que algunos anchos de tensor no son multiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esas capas. El repositorio incluye ademas un archivo model-qwencoin-circuits.safetensors sin manifiesto asociado, y el modo "circuits" figura como "pending bake". El soporte de TensorFold para ROCm, MLX y MPS esta en pull requests abiertos y, segun la propia model card, todavia no se ha generado ningun token desde esos checkpoints.

## Capacidades

- Generacion de texto y razonamiento: hereda el modo thinking de Qwen3 con etiquetas think, activable o desactivable por el usuario.
- Codigo y matematicas: el modelo base rinde de forma solida en generacion de codigo y problemas aritmeticos, aunque la cuantizacion agresiva del archivo lecore-mix degrada estas capacidades de forma notable (ver benchmarks).
- Tool calling y function calling: soportado por el modelo base; requiere plantilla de chat compatible con Qwen3.
- Razonamiento multi-paso y uso como agente: el contexto de 32K tokens permite cadenas de razonamiento y llamadas a herramientas encadenadas.
- Capacidades multilingues: el modelo base cubre decenas de idiomas; la model card solo declara ingles.
- Sin vision ni audio: es un modelo puramente de texto.
- Compatibilidad de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama y LM Studio.

## Casos de uso

- Asistente de codigo en estacion local: con el archivo Q4_K_M (18,40 GiB de pesos) cabe en una GPU de 24 GB y permite autocompletado, revision y generacion de tests sin enviar codigo a la nube; adecuado para entornos con requisitos de privacidad.
- Razonamiento sobre documentacion tecnica larga: los 32K tokens de contexto permiten cargar manuales, especificaciones o actas completas y hacer preguntas multi-turno sobre ellos.
- Agente con tool calling en pipelines internos: el modelo puede orquestar llamadas a APIs y funciones dentro de un flujo de automatizacion, siempre que se use la plantilla de chat de Qwen3 y se valide la salida.
- Despliegue en hardware de consumo con memoria unificada: en un Mac de 36 GB o en un equipo Strix Halo de 128 GB, el archivo lecore-mix (12,22 GiB) deja margen para KV cache y permite ejecutar un 32B alli donde un Q4_K_M no cabria comodamente.
- Prototipado rapido con Ollama o LM Studio: el flujo `ollama run hf.co/staccs/Qwen3-32B-lecore-GGUF:Q4_K_M` permite tener el modelo operativo en minutos para pruebas de prompts y evaluacion cualitativa.
- Generacion de resumenes y extraccion de entidades en ingles: tareas de NLP clasicas donde la degradacion por cuantizacion afecta menos que en matematicas o codigo.
- Base para experimentos de cuantizacion: el esquema lecore-mix y las mediciones publicadas sirven como referencia para quien investigue asignacion de bits por tensor, aunque con las reservas indicadas en la seccion de benchmarks.

## Benchmarks y rendimiento

La model card publica resultados de lm-eval-harness 0.4.9 ejecutados sobre los pesos ya cuantizados, dequantizados a bf16 en GPU. Se trata de subconjuntos: MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias, y GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte de un ruido de muestreo de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 80,0% | 25,0% | 44,0% |
| stock 3-bit affine, group 64 (simulado) | 80,9% | 83,0% | 78,0% |

Estos numeros presentan una incoherencia grave: el archivo lecore-mix obtiene un 25,0% en GSM8K strict frente al 83,0% de una cuantizacion de 3 bits simulada, una caida de 58 puntos que no es compatible con un MMLU practicamente identico (80,0% frente a 80,9%). El autor no ofrece explicacion ni desglose por archivo, y no se publican resultados para el Q4_K_M. Ademas, no se aportan cifras de throughput ni latencia: la model card indica explicitamente "No throughput numbers are published for this checkpoint". Cualquier uso en produccion deberia validar el archivo concreto con una evaluacion propia antes de confiar en estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: lecore-mix, 12,22 GiB de pesos mas KV cache fp16 a 8.192 tokens (2,00 GiB), total 14,22 GiB; Q4_K_M, 18,40 GiB mas 2,00 GiB, total 20,40 GiB. El estado de atencion lineal no esta contabilizado.
- GPU de 24 GB: ambos archivos caben segun la tabla del autor (RTX 3090, RTX 4090, A10, L4).
- GPU de 36 GB: ambos caben con holgura (A6000, RTX 6000 Ada).
- Memoria unificada: el autor cita un pool HIP medido de 107,87 GiB en un Strix Halo de 128 GB, y recomienda el archivo lecore-mix en un Mac de 36 GB.
- GPU de datacenter: A100 y H100 soportan ambos archivos sin problema, aunque el interes de esta build es precisamente el hardware de consumo.
- Cabe en GPU de consumo: si, con el archivo lecore-mix en 24 GB; el Q4_K_M queda justo en 24 GB y requiere gestion cuidadosa de la KV cache.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama y LM Studio. TensorFold (ROCm, MLX, MPS) esta en desarrollo y sin validar.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-32B-lecore-GGUF (este repo) | 32,76B | 32.768 | GGUF Q4_K_M / lecore-mix | Apache 2.0 | Cuantizacion de terceros con esquema por tensor; benchmarks parciales y anomalos |
| Qwen/Qwen3-32B (original) | 32,76B | 32.768 | safetensors bf16 | Apache 2.0 | Referencia de calidad; requiere ~65 GB en bf16 |
| Qwen3-32B GGUF oficiales (Qwen) | 32,76B | 32.768 | GGUF Q4_K_M y otros | Apache 2.0 | Cuantizacion estandar sin asignacion por tensor; sin las anomalias de GSM8K reportadas aqui |
| Gemma 3 27B | 27B | 128K | safetensors, GGUF | Gemma license | Alternativa densa de tamano similar con contexto mayor y capacidades multimodales |

La comparacion directa con los GGUF oficiales de Qwen es la mas relevante: misma base, misma licencia y mismo formato, pero sin el esquema lecore-mix ni las dudas sobre la integridad de los pesos. El ahorro de memoria del archivo lecore-mix (12,22 GiB frente a 18,40 GiB) es su principal ventaja; la falta de validacion independiente, su principal riesgo.

## Limitaciones y advertencias

- Anomalia en benchmarks: la caida de GSM8K de 83,0% a 25,0% con MMLU practicamente intacto sugiere un problema de integridad o de evaluacion en el archivo lecore-mix. No usar estas cifras como garantia de calidad.
- Cuantizacion agresiva: el lecore-mix baja a Q2_K y Q3_K en algunas capas, lo que degrada tareas sensibles a la precision numerica (matematicas, codigo) mas que un Q4_K_M uniforme.
- Fallback de tipos: algunos tensores no son multiplos de 256 y llama.cpp puede sustituirlos por un tipo compatible, alterando el esquema previsto por el autor.
- Artefactos sin manifiesto: el archivo model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto y el modo circuits figura como "pending bake".
- TensorFold sin validar: los loaders para ROCm, MLX y MPS estan en pull requests abiertos y el autor reconoce que no se ha generado ningun token desde esos checkpoints.
- Idiomas: la model card solo declara ingles; el multilingueismo del modelo base no esta verificado en esta build.
- Riesgo de alucinacion: inherente al modelo base, agravado por la cuantizacion en tareas de razonamiento largo.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la integridad de los pesos cuantizados; conviene auditar antes de desplegar en produccion.
- Ecosistema promocional: el repositorio incluye enlaces a QwenCoin, TensorFold y un servicio de pago por inferencia (aichat.fyi); tratar la model card como material promocional ademas de tecnico.
- Sin cifras de rendimiento: no hay datos de throughput ni latencia publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Exportacion MLX hermana: https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
- Build GGUF alternativa (19g): https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Build MLX alternativa (19g): https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Gates HRR: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Perfil del autor: https://huggingface.co/staccs
- Repositorio QwenCoin: https://github.com/staccDOTsol/qwencoin
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Servicio de inferencia del autor: https://aichat.fyi
- GitHub del autor: https://github.com/staccDOTsol
- Espacio de trabajo del autor: https://huggingface.co/spaces/staccs/work
