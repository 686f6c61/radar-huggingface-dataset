# tawkeed-sa/gpt-t1

## Resumen

GPT T1 es la variante de gran tamano de la familia de modelos de Tawkeed, disenada para ejecutarse en el dispositivo Tawkeed T1, un equipo con dos GPU NVIDIA RTX PRO 6000 Blackwell Max-Q que suman 192 GB de memoria. No se trata de un modelo entrenado desde cero: es una copia byte a byte del checkpoint cuantizado de NVIDIA `nvidia/GLM-5.3-Flash-FP4-Local`, a su vez derivado del modelo base `zai-org/GLM-5.3-Flash` de Z.ai mediante destilacion con conciencia de cuantizacion. Tawkeed lo empaqueta, anade las licencias correspondientes y planifica un post-entrenamiento posterior sobre arabe dialectal saudí.

El modelo es un transformer de mezcla de expertos (MoE) con 320 000 millones de parametros totales y 18 000 millones activos por token, combinando atencion dispersa (sparse) y atencion lineal en una arquitectura hibrida. Acepta texto, imagenes y video como entrada, y declara una ventana de contexto de hasta 1 millon de tokens. Su relevancia actual reside en que demuestra la viabilidad de servir un MoE de este tamano en hardware de estacion de trabajo (dos GPU Blackwell Max-Q) gracias a una cuantizacion mixta NVFP4/MXFP8 con perdida de precision minima.

El checkpoint ocupa unos 177,5 GB en disco y requiere aproximadamente 166 GiB de memoria de GPU en uso, por lo que no cabe en una sola GPU consumer. La licencia es la NVIDIA Open Model Agreement, mas restrictiva que la MIT del modelo base, lo que condiciona su uso comercial. El modelo aun no ha sido medido en el dispositivo T1 segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atencion hibrida dispersa y lineal |
| Parametros totales | 341 965 141 662 (~320B declarados en la model card) |
| Parametros activos | ~18B por token |
| Longitud de contexto | Hasta 1 000 000 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (atencion); 4-bit y 8-bit |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | NVIDIA Open Model Agreement (modelo base bajo MIT) |
| Formato de pesos | safetensors |
| Modalidades de entrada | Texto, imagen y video |
| Modelo base | zai-org/GLM-5.3-Flash |
| Checkpoint de origen | nvidia/GLM-5.3-Flash-FP4-Local (revision 76348ddb2be2e35e39ecfc00e75dc07703f4f3d5) |
| Tamano del repositorio | 177,5 GB |
| Libreria | transformers |
| Hardware de referencia | 2x NVIDIA RTX PRO 6000 Blackwell Max-Q (192 GB); 2x NVIDIA DGX Spark |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 320 000 millones de parametros totales y 18 000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incorpora un esquema de atencion hibrida que combina atencion dispersa con atencion lineal, disenado para sostener contextos de hasta 1 millon de tokens sin que el coste cuadratico de la atencion estandar resulte prohibitivo.

El entrenamiento original corresponde a Z.ai (modelo GLM-5.3-Flash, bajo licencia MIT); la model card no detalla el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La contribucion de NVIDIA es una cuantizacion con destilacion con conciencia de cuantizacion (quantization-aware distillation): los expertos enrutados se almacenan en NVFP4 (4 bits) y la atencion en MXFP8 (8 bits), preservando casi intacta la calidad del modelo en BF16. Tawkeed no reentrena ni modifica los pesos: todos los ficheros, salvo la model card y los documentos de licencia, son identicos byte a byte al checkpoint de NVIDIA. Esta previsto un post-entrenamiento sobre arabe dialectal saudí que se publicara en el mismo repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens).
- Razonamiento complejo y resolucion de problemas, con resultados altos en GPQA Diamond (91,3% en 4 bits).
- Comprension de imagenes y video ademas de texto (pipeline image-text-to-text).
- Uso de herramientas y function calling, evaluado con ToolEvalBench (92,4% en 4 bits).
- Capacidades multilingues limitadas a arabe e ingles segun la model card.
- Perfilada para flujos de agentes y razonamiento multi-paso dada su puntuacion en ToolEvalBench.
- Modo de razonamiento extendido: no confirmado en la informacion disponible.

## Casos de uso

- Asistencia conversacional en dispositivos T1: el modelo se sirve localmente en el equipo Tawkeed T1 (dos GPU, 192 GB) para atender conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos o documentos completos en memoria sin truncar.
- Analisis de documentos largos con imagenes: al aceptar texto e imagen, puede procesar informes escaneados, capturas o diagramas junto con el texto asociado dentro de una misma ventana de contexto, util para auditoria documental en local.
- Agentes con uso de herramientas: su rendimiento en ToolEvalBench (92,4%) lo hace adecuado para orquestar llamadas a APIs y flujos multi-paso en entornos donde los datos no pueden salir del dispositivo.
- Procesamiento de video para resumenes: la entrada de video permite generar descripciones o resumenes de grabaciones, aplicable a transcripcion asistida o vigilancia con analisis semantico en local.
- Razonamiento tecnico y cientifico: con un 91,3% en GPQA Diamond, es apto para asistir en preguntas de nivel experto en dominios cientificos, siempre con verificacion humana por el riesgo de alucinacion.
- Atencion al cliente en arabe e ingles: pensado para despliegues en Arabia Saudi, con un post-entrenamiento futuro en dialecto saudí que mejorara la naturalidad de las respuestas en ese registro.
- Inferencia en estacion de trabajo sin nube: al caber en dos GPU RTX PRO 6000 Blackwell Max-Q, permite desplegar un MoE de 320B en infraestructura propia con requisitos de soberania de datos.

## Benchmarks y rendimiento

Datos reportados por NVIDIA comparando el checkpoint cuantizado con el modelo base en BF16:

| Benchmark | BF16 (modelo base) | 4 bits (estos pesos) |
|---|---|---|
| GPQA Diamond | 92,1% | 91,3% |
| ToolEvalBench | 91,9% | 92,4% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni mediciones de latencia o throughput en el dispositivo T1.

## Requisitos de hardware

- VRAM estimada: unos 166 GiB de memoria de GPU en uso; repositorio de 177,5 GB en disco.
- GPU de referencia: 2x NVIDIA RTX PRO 6000 Blackwell Max-Q (192 GB en total); tambien probado en 2x NVIDIA DGX Spark.
- No cabe en una GPU consumer individual; requiere configuracion multi-GPU.
- Existe una variante prevista para una sola GPU basada en el GGUF de Unsloth (`unsloth/GLM-5.3-Flash-GGUF`, UD-Q4_K_XL) servida con llama.cpp y parte del modelo en memoria del sistema, pero no esta en este repositorio ni ha sido medida en un T1.
- Despliegue: transformers y vLLM; segun la model card, hasta que vLLM upstream soporte el formato de escala de este checkpoint se necesita un contenedor comunitario de vLLM indicado en la tarjeta del build de origen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-t1 (este) | ~320B (341,9B reales) | ~18B | 1M | NVIDIA Open Model Agreement | Hugging Face, 177,5 GB |
| gpt-t1-max | no disponible | no disponible | no disponible | no disponible | Hugging Face (base DeepSeek-V4.1-Flash-1017) |
| gpt-t1-mini | no disponible | no disponible | no disponible | no disponible | Hugging Face (base Qwen3.8-27B, 32/48 GB) |
| zai-org/GLM-5.3-Flash | ~320B | ~18B | 1M | MIT | Hugging Face (modelo base) |

No se dispone de datos de rendimiento de los modelos de la familia distintos de gpt-t1 ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia NVIDIA Open Model Agreement: mas restrictiva que la MIT del modelo base; revisar condiciones antes de uso comercial o redistribucion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks de razonamiento no garantizan correccion factual.
- Idiomas limitados a arabe e ingles; el post-entrenamiento en dialecto saudí aun no esta publicado, por lo que la calidad en ese registro no esta garantizada.
- La cuantizacion 4-bit introduce una perdida pequena pero real de precision (GPQA 92,1% a 91,3%).
- El modelo no ha sido medido en el dispositivo T1 segun la model card; el rendimiento real en produccion esta por validar.
- Dependencia de un contenedor comunitario de vLLM hasta que el soporte upstream del formato de escala este disponible, lo que anade riesgo operativo.
- Requiere hardware multi-GPU de gama alta; no es desplegable en una sola GPU consumer.
- El checkpoint es una copia sin modificar de NVIDIA; cualquier problema del build original se hereda.

## Enlaces

- Hugging Face: https://huggingface.co/tawkeed-sa/gpt-t1
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint de NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- GGUF de Unsloth: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Variante mini: https://huggingface.co/tawkeed-sa/gpt-t1-mini
- Variante max: https://huggingface.co/tawkeed-sa/gpt-t1-max
- Sitio de Tawkeed: https://tawkeed.ai
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
