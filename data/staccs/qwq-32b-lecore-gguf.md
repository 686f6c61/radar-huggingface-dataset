# staccs/QwQ-32B-lecore-GGUF

## Resumen

QwQ-32B-lecore-GGUF es una cuantizacion GGUF del modelo Qwen/QwQ-32B, publicada por el usuario staccs (Jarett Dunn) bajo el paraguas de su proyecto QwenCoin y su motor TensorFold. El modelo base QwQ-32B es un transformer denso de 32.763.876.352 parametros desarrollado por el equipo Qwen de Alibaba, orientado a razonamiento explicito con modo de pensamiento. Este repositorio no reentrena ni modifica los pesos: solo aplica cuantizacion post-entrenamiento sobre los pesos originales en bf16, por lo que las capacidades del modelo son las del QwQ-32B original.

La particularidad del repo es su esquema de cuantizacion "leCore", que asigna a cada capa lineal un tipo de K-quant GGUF distinto (Q2_K, Q3_K, Q4_K u Q8_0) segun una medida interna de dano KL por tensor, en lugar de aplicar un unico tipo uniforme como hace Q4_K_M. El resultado son dos ficheros: un Q4_K_M estandar de 19,85 GB y un lecore-mix de 13,11 GB que, segun el autor, conserva mejor la calidad a menor tamano.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 32B en GPUs de consumo de 24 GB (RTX 3090/4090) e incluso en Macs de 36 GB, algo imposible con los pesos bf16 originales (~65 GB). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arch qwen2 en llama.cpp), con atencion lineal en parte de las capas segun la model card del autor |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la tabla de ajuste de memoria del autor; la model card del base QwQ-32B no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (estandar) y lecore-mix (mezcla por tensor: Q2_K, Q3_K, Q4_K, Q8_0) |
| Idiomas soportados | en (declarado en la model card; el base QwQ-32B soporta mas idiomas pero no se detalla aqui) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base QwQ-32B es un transformer denso de 32B parametros con modo de razonamiento explicito (etiquetas think). La model card del autor menciona atencion lineal en la configuracion del base, aunque no detalla la proporcion de capas afectadas ni el esquema exacto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del base en la informacion proporcionada.

Este repositorio concreto no entrena: solo cuantiza. El fichero lecore-mix se genera desde los pesos bf16 originales con K-quants de llama.cpp, eligiendo el ancho de bits de cada tensor segun la asignacion medida por leCore (dano KL). El autor advierte que algunos anchos de tensor no son multiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esos tensores. El repo incluye ademas un fichero separado `model-qwencoin-circuits.safetensors` sin manifiesto asociado, y el modo "circuits" figura como pendiente ("pending bake").

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento explicito (etiquetas think).
- Razonamiento matematico y resolucion de problemas tipo GSM8K.
- Generacion de codigo (heredada del base QwQ-32B; no se detalla en la model card).
- Conversacion multi-turno (pipeline_tag text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion en llama.cpp, Ollama y LM Studio; builds HIP, Vulkan y Metal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo texto).
- Capacidades multilingues: la model card solo declara en.

## Casos de uso

- Razonamiento local en GPU de consumo: con el fichero lecore-mix (13,11 GB) cabe en una RTX 4090 de 24 GB junto con KV en fp16 a 8.192 tokens (14,21 GiB totales estimados), lo que permite desplegar un modelo de razonamiento de 32B en una sola tarjeta.
- Asistente de razonamiento en estaciones de trabajo con 36 GB de memoria unificada: el autor indica explicitamente que en un Mac de 36 GB el fichero lecore-mix es el que entra, habilitando inferencia local sin GPU dedicada.
- Sustitucion de API en prototipos offline: al ser GGUF compatible con Ollama (`ollama run hf.co/staccs/QwQ-32B-lecore-GGUF:Q4_K_M`), se puede levantar un endpoint local para desarrollo sin coste por token.
- Evaluacion de tecnicas de cuantizacion: el repo publica numeros de MMLU y GSM8K comparando lecore-mix contra un 3-bit affine simulado, lo que lo hace util como banco de pruebas para investigar mezclas de K-quants por tensor.
- Despliegue en entornos con restricciones de red: al ser pesos locales y licencia Apache 2.0, encaja en pipelines on-premise donde no se permite enviar datos a APIs externas.
- Integracion en LM Studio para equipos de investigacion: el autor documenta la busqueda del repo en el navegador de modelos y la seleccion del fichero segun memoria disponible, lo que facilita la adopcion por perfiles no expertos.
- Fine-tuning posterior: al conservar la licencia Apache 2.0 y ser una mera cuantizacion, los pesos pueden servir de punto de partida para ajuste (aunque el formato GGUF no es el ideal para entrenamiento; habria que partir del base).

## Benchmarks y rendimiento

Datos publicados por el autor con lm-eval-harness 0.4.9 sobre los pesos desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte de un ruido de muestreo de aproximadamente ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 77,2% | 79,0% | 50,0% |
| stock 3-bit affine, group 64 (simulado) | 75,3% | 79,0% | 48,0% |

No se publican numeros de throughput ni latencia para este checkpoint ("No throughput numbers are published for this checkpoint"). No hay benchmarks del base QwQ-32B en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada (pesos + KV fp16 a 8.192 tokens, 2,00 GiB, sin contar el estado de atencion lineal):
  - lecore-mix: 12,21 GiB de pesos, 14,21 GiB totales.
  - Q4_K_M: 18,49 GiB de pesos, 20,49 GiB totales.
- Cabe en GPU de consumo de 24 GB: si, ambos ficheros segun la tabla del autor.
- Cabe en 36 GB (Mac unificada): si, ambos; el autor recomienda lecore-mix.
- Strix Halo de 128 GB: si, con el pool HIP medido de 107,87 GiB.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para lecore-mix; A100/H100 sobradas pero no necesarias.
- Opciones de despliegue: llama.cpp (`llama-cli -hf staccs/QwQ-32B-lecore-GGUF`), Ollama, LM Studio. Builds HIP, Vulkan y Metal soportados.
- TensorFold (ROCm, MLX, MPS): anunciado pero no operativo; los loaders estan en PRs abiertos y el autor reconoce que "no token has been generated from any checkpoint yet".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QwQ-32B-lecore-GGUF (este repo) | 32,76B | 8.192 (tabla de ajuste) | GGUF (Q4_K_M, lecore-mix) | Apache 2.0 | Cuantizacion de terceros; benchmarks parciales publicados |
| Qwen/QwQ-32B (base) | 32,76B | no disponible en la info | safetensors bf16 | Apache 2.0 | Pesos originales; ~65 GB, no cabe en 24 GB |
| staccs/QwQ-32B-lecore-mlx | 32,76B | no disponible | MLX | Apache 2.0 | Mismo autor, formato Apple Silicon, 13,01 GB |
| staccs/QwQ-32B-lecore-hrr | 32,76B | no disponible | gated-HRR | Apache 2.0 | Solo 2,8 MB; fichero auxiliar, no modelo completo |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo los del propio lecore-mix frente a un 3-bit affine simulado.

## Limitaciones y advertencias

- Cuantizacion de terceros: el autor no es el equipo Qwen; no hay garantia de equivalencia con el base mas alla de los benchmarks parciales publicados.
- Benchmarks sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido declarado de ±2-4 puntos; no son comparables directamente con cifras de evaluacion completa.
- El autor advierte que algunos tensores no tienen anchos multiplos de 256 y llama.cpp puede sustituir el tipo, lo que puede degradar la calidad respecto a la asignacion teorica.
- El fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto y el modo circuits figura como pendiente; no debe asumirse funcionalidad de verificacion.
- TensorFold (ROCm, MLX, MPS) no funciona aun: los loaders estan en PRs abiertos y no se ha generado ningun token desde ningun checkpoint.
- Idiomas: solo se declara en en la model card; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: inherentes al base QwQ-32B; no hay evaluacion especifica en este repo.
- Contexto: la tabla de memoria asume 8.192 tokens; no se confirma en la informacion disponible si el base soporta ventanas mayores ni como afecta la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del base Qwen/QwQ-32B por si hubiera condiciones adicionales no reflejadas aqui.
- Proyecto con posible interes comercial (QwenCoin, pago por inferencia via x402 en aichat.fyi); tratar las afirmaciones de rendimiento con cautela y verificar de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Licencia del base: https://huggingface.co/Qwen/QwQ-32B/blob/main/LICENSE
- Export MLX del mismo autor: https://huggingface.co/staccs/QwQ-32B-lecore-mlx
- Fichero HRR: https://huggingface.co/staccs/QwQ-32B-lecore-hrr
- Perfil del autor: https://huggingface.co/staccs
- Espacio "work" del autor: https://huggingface.co/spaces/staccs/work
- QwenCoin: https://github.com/staccDOTsol/qwencoin
- TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- GitHub del autor: https://github.com/staccDOTsol
- Servicio de inferencia: https://aichat.fyi
