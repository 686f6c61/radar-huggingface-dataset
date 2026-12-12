# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix

## Resumen

Xylolabs/gpt-oss-20b-Tenstorrent-Tensix es una cuantizacion del modelo abierto gpt-oss-20b de OpenAI, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de pesos cuantizados en formatos block-floating-point (BFP4 y BFP8) empaquetados como tiles nativos de Tensix, con el objetivo de que el modelo pueda ejecutarse de forma eficiente en hardware de inferencia no-GPU. Lo desarrolla Xylolabs, un estudio independiente, y se publica bajo licencia Apache 2.0.

El modelo base, gpt-oss-20b, es un transformer de tipo mixture-of-experts (MoE) con 21 mil millones de parametros totales y 3,6 mil millones activos por token, disenado por OpenAI para razonamiento, tareas agenticas y casos de uso locales con baja latencia. Esta version cuantizada preserva la arquitectura y el comportamiento del original, pero reduce el espacio en disco y la huella de memoria: la carpeta BFP4 ocupa 13,2 GB y la BFP8 22,8 GB, frente a los aproximadamente 34,2 GB del repositorio completo.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de un modelo abierto de gran tamano sobre aceleradores especializados (no NVIDIA), un nicho en crecimiento para inferencia de bajo coste energetico. La cuantizacion se evalua con divergencia KL respecto a BF16 sobre 8.188 posiciones de texto en ingles y coreano, con valores de 0,0636 (BFP4) y 0,0488 (BFP8), lo que permite cuantificar la perdida de fidelidad de cada formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE) |
| Parametros totales | 21 mil millones (modelo base gpt-oss-20b) |
| Parametros activos | 3,6 mil millones por token |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados, bfloat8_b en atencion y LM head, resto bf16); BFP8 (bfloat8_b en atencion, expertos enrutados y LM head, resto bf16) |
| Idiomas soportados | no disponible (evaluacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | Tensix tile bytes empaquetados (tensix_pack.json, quant4.json); safetensors en el repo; desembalable a bf16 |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b emplea una arquitectura transformer con capas de mezcla de expertos (MoE), con 21B parametros totales y 3,6B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representacion elevada. Fue entrenado por OpenAI sobre el formato de respuesta harmony, y la model card original advierte que debe usarse exclusivamente con dicho formato para funcionar correctamente. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion principal de esta version de Xylolabs es la cuantizacion block-floating-point orientada a las NPU Tensix: los pesos se almacenan como tiles nativos de Tensix (TT-NN), con formatos bfloat4_b y bfloat8_b aplicados selectivamente segun la capa. Los expertos enrutados se cuantizan a BFP4 en la variante ligera, mientras que atencion y LM head usan BFP8; en la variante BFP8 todo el bloque atencion-experto-LM head va a bfloat8_b. El resto de pesos permanece en bf16. Los pesos empaquetados son identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). La carga se realiza con tensix-runner (version e4361257 o posterior) y el desempaquetado a bf16 para Transformers se hace con tensix_bfp.packed del repositorio tensix-bfp-gptq.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base gpt-oss-20b.
- Razonamiento configurable con esfuerzo ajustable (low, medium, high) segun latencia y caso de uso.
- Cadena de pensamiento completa (full chain-of-thought) accesible, con etiquetas think para estructurar el razonamiento.
- Soporte de tareas agenticas y razonamiento multi-paso, segun la model card del modelo base.
- Formato de respuesta harmony obligatorio para el correcto funcionamiento.
- Capacidades multilingues: no detalladas en la informacion proporcionada; la evaluacion de cuantizacion cubre ingles y coreano.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base esta orientado a casos de uso de desarrollador y agenticos.

## Casos de uso

- Inferencia sobre NPU Tenstorrent: despliegue del modelo en aceleradores Wormhole o Blackhole usando tensix-runner, adecuado para entornos que buscan alternativas a GPU con menor consumo energetico y sin depender de CUDA.
- Razonamiento local con baja latencia: la variante BFP4 (13,2 GB) permite ejecutar un modelo de 21B en memoria de NPU reducida, util para asistentes tecnicos en el borde o en estaciones de trabajo con hardware Tensix.
- Prototipado de pipelines agenticos: el acceso a la cadena de pensamiento completa y el esfuerzo de razonamiento configurable facilitan la construccion de agentes multi-paso que necesitan trazabilidad del razonamiento.
- Evaluacion de cuantizacion en produccion: el repo incluye metricas KL frente a BF16, lo que permite a los equipos decidir entre BFP4 y BFP8 segun el equilibrio fidelidad-espacio (0,0636 frente a 0,0488 de KL medio).
- Investigacion en formatos block-floating-point: sirve como referencia para estudiar el impacto de BFP4/BFP8 en modelos MoE de gran tamano sobre hardware especializado.
- Desempaquetado a bf16 para Transformers: mediante tensix_bfp.packed se puede reconstruir un checkpoint bf16 y usar el modelo en ecosistemas estandar para comparaciones o fine-tuning posterior.
- Despliegue en entornos con restricciones de memoria: la variante BFP8 (22,8 GB) ofrece mayor fidelidad que BFP4 manteniendo una huella inferior al repo completo de 34,2 GB.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion (divergencia KL media respecto a BF16 sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 | 13,246 | 0,0636 |
| Xylolabs BFP8 | 22,802 | 0,0488 |

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole); no esta pensado para GPU convencional en su formato empaquetado.
- Memoria necesaria: aproximadamente 13,2 GB para la variante BFP4 y 22,8 GB para BFP8, segun el tamano de carpeta empaquetada.
- GPU recomendadas: no aplica en formato nativo; para uso en GPU habria que desempaquetar a bf16 (aproximadamente 34,2 GB de repo) y usar el modelo base.
- Cabe en consumer GPU: no en formato Tensix nativo; el modelo base bf16 requiere alrededor de 40 GB, fuera del alcance de GPUs de consumo.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para ejecucion nativa; tensix_bfp.packed para desempaquetar a bf16 y usar con Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs gpt-oss-20b-Tenstorrent-Tensix (BFP4/BFP8) | 21B | 3,6B | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| openai/gpt-oss-20b (BF16) | 21B | 3,6B | no disponible | Apache 2.0 | GPU (H100, MI300X, consumer de gama alta) |
| openai/gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | GPU 80 GB (H100, MI300X) |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos cuantizados para Tensix. La diferencia clave entre las tres es el hardware objetivo y la huella de memoria: la version de Xylolabs prioriza ejecucion en NPU con cuantizacion BFP, mientras que las versiones de OpenAI estan pensadas para GPU.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo cargan con tensix-runner (e4361257 o posterior) sobre NPU Tensix; no son utilizables directamente en GPU o CPU sin desempaquetar a bf16.
- Perdida de fidelidad por cuantizacion: la variante BFP4 presenta un KL medio de 0,0636 frente a BF16, superior al 0,0488 de BFP8; puede degradar la calidad en tareas sensibles.
- Formato harmony obligatorio: el modelo base no funciona correctamente fuera del formato de respuesta harmony, lo que condiciona la integracion en pipelines propios.
- Idiomas: no se detalla la cobertura linguistica; la evaluacion de cuantizacion solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se mantiene la USAGE_POLICY del modelo base, que debe revisarse antes de desplegar en produccion.
- Cambios recientes en el repo: el 12 de diciembre de 2026 se eliminaron las carpetas desempaquetadas (bfp4/, bfp8/), dejando solo las empaquetadas; los usuarios que dependian de las anteriores deben actualizar sus rutas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Formato harmony: https://github.com/openai/harmony
- Model card de gpt-oss (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI sobre gpt-oss: https://openai.com/index/introducing-gpt-oss/
- Guias de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Demo de gpt-oss: https://gpt-oss.com
