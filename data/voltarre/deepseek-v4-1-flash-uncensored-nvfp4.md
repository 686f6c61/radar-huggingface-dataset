# Voltarre/DeepSeek-V4.1-Flash-UNCENSORED-NVFP4

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-NVFP4 es un checkpoint comunitario no oficial publicado por el usuario Voltarre en Hugging Face. Se construye como un merge hibrido entre el checkpoint cuantizado en NVFP4 de NVIDIA (`nvidia/DeepSeek-V4.1-Flash-NVFP4`) y los pesos abliterated de `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8`, derivados a su vez del modelo original `deepseek-ai/DeepSeek-V4.1-Flash`. El objetivo declarado es conservar la representacion NVFP4 orientada a GPU Blackwell para los expertos enrutados, incorporando a la vez las modificaciones a nivel de pesos que reducen o eliminan el comportamiento de rechazo.

El proceso de merge sustituye unicamente 54 tensores: `layers.10..36.attn.wo_b.weight` y `layers.10..36.ffn.shared_experts.w2.weight`, es decir, 27 capas con 2 tensores por capa. Los expertos MoE enrutados no se reemplazan y permanecen intactos desde el checkpoint NVFP4 de NVIDIA. La configuracion de cuantizacion de NVIDIA excluye las rutas de atencion y de expertos compartidos de la cuantizacion NVFP4, por lo que el merge se realiza directamente sobre esos pesos en su precision de origen.

El modelo cuenta con 763.205.315.794 parametros totales segun los safetensors del repositorio, que ocupa 738,4 GB. La pipeline declarada es `image-text-to-text`, lo que sugiere capacidades multimodales de entrada imagen y texto, aunque la model card no detalla la arquitectura de vision. Es relevante ahora porque combina cuantizacion de cuarta generacion (FP4) para despliegue en hardware Blackwell con un ajuste de comportamiento que interesa a quienes investigan alineacion, rechazo y evaluacion de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles de capas y dimensiones no disponibles |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona pruebas a 16K, 128K y aproximadamente 300K) |
| Tipos de cuantizacion | NVFP4 (FP4) para expertos enrutados; atencion y expertos compartidos en precision de origen; existe un checkpoint FP8 de referencia |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 738,4 GB |
| Descargas / likes | 76 / 3 |
| Fecha de creacion | 2026-09-22 |
| Ultima actualizacion | 2026-10-18 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun se deduce de la presencia de `ffn.shared_experts.w2.weight` y de la distincion explicita entre expertos enrutados y expertos compartidos en la model card. El checkpoint no entrena el modelo desde cero: es un merge de pesos. La base NVFP4 de NVIDIA aporta los expertos enrutados en formato de cuantizacion FP4 orientado a GPU Blackwell, mientras que el checkpoint abliterated de dealignai aporta los tensores de atencion (`wo_b`) y de expertos compartidos (`w2`) de las capas 10 a 36.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo original empleo RLHF, DPO u otras tecnicas de alineacion. La model card tampoco documenta innovaciones de decodificacion especulativa, atencion lineal u otras optimizaciones. El aspecto tecnico destacable es la estrategia de merge selectivo: en lugar de recuantizar el modelo completo, se sustituyen solo los tensores modificados en el checkpoint abliterated, preservando la configuracion NVFP4 de NVIDIA para el resto de la red. El autor advierte que no se ha validado la equivalencia de comportamiento ni la estabilidad en contexto largo.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base DeepSeek-V4.1-Flash.
- Procesamiento de entrada imagen y texto, segun la pipeline `image-text-to-text` declarada.
- Comportamiento de rechazo reducido o eliminado (abliterated), lo que permite generar contenido que otros modelos filtrarian.
- Soporte de tool calling y razonamiento de multiples pasos: la model card menciona explicitamente la validacion de "reasoning and tool-use behavior", lo que implica que el modelo base dispone de estas capacidades.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo de razonamiento extendido: no confirmado en la informacion proporcionada.
- Inferencia en vLLM: la etiqueta `vllm` y el formato NVFP4 sugieren soporte previsto para este motor, aunque no se detalla la version minima.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el checkpoint permite estudiar como varia el comportamiento de rechazo al sustituir tensores concretos de atencion y expertos compartidos, comparando contra el modelo base NVFP4 sin modificar.
- Evaluacion de salvaguardas y moderacion: util para construir conjuntos de prueba adversarios y medir la eficacia de filtros externos frente a un modelo con rechazo reducido.
- Investigacion en cuantizacion: sirve para analizar el impacto de combinar pesos FP4 en expertos enrutados con tensores en precision de origen en atencion y expertos compartidos, midiendo degradacion en tareas de razonamiento.
- Despliegue local o privado en hardware Blackwell: el formato NVFP4 esta pensado para maximizar el rendimiento en GPU de nueva generacion, lo que facilita inferencia aislada sin dependencia de servicios externos.
- Experimentos de serving en contexto largo: la model card propone validar 16K, 128K y aproximadamente 300K tokens, lo que lo hace adecuado para probar estabilidad de motores de inferencia con ventanas extensas.
- Benchmarking comparativo de checkpoints comunitarios: permite contrastar latencia, throughput y calidad frente al checkpoint FP8 de dealignai y al NVFP4 original de NVIDIA en el mismo hardware.
- Generacion de codigo en entornos controlados: el modelo base soporta tool calling, por lo que puede integrarse en pipelines internos con sandboxing y revision humana, siempre que se asuma el riesgo de codigo inseguro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 738,4 GB en safetensors; con 763.205 millones de parametros en NVFP4, se requiere un nodo multi-GPU de gran capacidad. No se dispone de una estimacion oficial de VRAM pico.
- GPU recomendadas: el formato NVFP4 esta orientado a GPU NVIDIA Blackwell (serie B200 y posteriores). No se garantiza soporte en arquitecturas anteriores sin conversion.
- Cabe en GPU de consumo: no. El tamano del checkpoint y el formato FP4 de NVIDIA estan pensados para centros de datos.
- Opciones de despliegue: vLLM es el motor mencionado en las etiquetas del repositorio. Otros motores como llama.cpp, Ollama o TGI no estan documentados para este checkpoint y requeririan conversion de formato.
- Latencia y throughput: no disponibles. La model card recomienda medir throughput y comportamiento de memoria en el hardware objetivo antes de confiar en el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voltarre/DeepSeek-V4.1-Flash-UNCENSORED-NVFP4 | 763.205.315.794 | no disponible | NVFP4 + precision de origen | MIT | Hugging Face, comunidad |
| nvidia/DeepSeek-V4.1-Flash-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face, NVIDIA |
| dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8 | no disponible | no disponible | FP8 | no disponible | Hugging Face, comunidad |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | pesos originales | no disponible | Hugging Face, oficial |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint no oficial: no procede de DeepSeek, NVIDIA, dealignai, Hugging Face, Modal ni vLLM, y no cuenta con validacion de los autores originales.
- Validacion incompleta: el autor advierte explicitamente que no se ha demostrado equivalencia de comportamiento, ausencia de degeneracion ni estabilidad en contexto largo. Se recomienda probar carga, integridad de checksums, generacion corta, generacion larga, 16K, 128K y aproximadamente 300K tokens antes de usarlo.
- Riesgo elevado de contenido danino: al heredar el comportamiento abliterated, puede generar instrucciones ilegales, contenido explicito, acoso, material grafico, desinformacion medica, legal o financiera, y codigo inseguro o destructivo.
- Alucinacion: la model card advierte de posibles hechos y citas inventados, sin garantia de ausencia de alucinacion.
- Sesgos: no documentados en la informacion disponible, pero el modelo base y el proceso de abliteration pueden amplificar sesgos al eliminar mecanismos de rechazo.
- Idiomas: no se especifica la cobertura linguistica; el comportamiento multilingue no esta verificado.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero el autor declina toda responsabilidad y no garantiza cumplimiento normativo en el despliegue concreto. El operador asume la responsabilidad legal del uso.
- Etiqueta `not-for-all-audiences`: el repositorio esta marcado como no apto para todas las audiencias, lo que puede limitar su visibilidad y uso en plataformas con politicas de contenido.
- Sin garantia de compatibilidad con el stack de inferencia: la model card no asegura funcionamiento con versiones concretas de vLLM u otros motores.
- El aviso de la model card queda truncado en la informacion proporcionada; pueden existir clausulas adicionales de responsabilidad no recogidas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Voltarre/DeepSeek-V4.1-Flash-UNCENSORED-NVFP4
- Checkpoint base NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- Checkpoint abliterated FP8 de dealignai: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Perfil del autor del checkpoint abliterated: https://huggingface.co/dealignai
