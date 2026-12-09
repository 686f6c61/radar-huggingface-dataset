# omegalausanne/Ergo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mezcla de expertos (MoE) desarrollado por Amazon Frontier Model Research (FMR), orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional y economico contenido. Su ventana de contexto alcanza 1.048.576 tokens (1M).

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La ficha que nos ocupa, `omegalausanne/Ergo`, es una cuantizacion de 8 bits en formato MXFP4 derivada del checkpoint base `Amazon-FMR/Ergo-bf16`. Esta disponible tanto en Amazon Bedrock como en infraestructura propia mediante SGLang y vLLM desde el primer dia.

Su relevancia actual radica en que compite directamente con modelos frontera de pesos abiertos en benchmarks de ingenieria de software, con resultados que superan a alternativas como Kimi K3.1 Pro, GLM 5.3, Mistral Large 4 o Nemotron 3 Ultra en las evaluaciones internas reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 (esta ficha: 8-bit MXFP4) |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |
| Tokens maximos de salida | 131.072 (128K) |
| Parametros de muestreo | temperature 1.0, top_p 0.99 |
| Tamano del repositorio | 626,1 GB |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mezcla de expertos con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que implica que solo una fraccion de la red se activa en cada paso de inferencia. Esta relacion entre parametros totales y activos (aproximadamente 20:1) es la que permite combinar una capacidad de representacion propia de un modelo frontera con un coste de computo por token mas cercano al de un modelo de decenas de miles de millones de parametros. La ventana de contexto de 1M tokens esta pensada para tareas de ingenieria de software de largo horizonte, donde el modelo debe mantener el estado de un repositorio, multiples archivos y el historial de una sesion agentica extensa.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de atencion (como atencion lineal o decodificacion especulativa) mas alla de las menciones a modos de alta velocidad en Bedrock (mas de 400 tokens de salida por segundo, y 2.200 en modo Turbo en vista previa limitada). El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: resolucion de tareas de programacion de largo horizonte, con resultados reportados de 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0.
- Flujos de trabajo agenticos: disenado explicitamente para tareas complejas y de larga duracion con razonamiento multi-paso.
- Calidad de codigo evaluada mediante rubrica (puntuacion de 32,1 en FMR-Bench Code Quality).
- Capacidades de terminal y entornos de linea de comandos (Terminal-Bench 4.0).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el enfoque agentico del modelo lo hace esperable; se debe verificar en la documentacion de SGLang y vLLM.
- Multilingue: limitado al ingles segun los metadatos del modelo.
- Modo de alta velocidad en Bedrock: mas de 400 tokens de salida por segundo, con modo Turbo de 2.200 tokens por segundo en vista previa limitada.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede mantener el estado de un repositorio completo y ejecutar tareas de refactorizacion o correccion de errores de varios pasos gracias a su contexto de 1M tokens y a su entrenamiento orientado a SWE.
- Automatizacion de terminal y CI/CD: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que interpretan salidas de comandos, diagnostican fallos de build y aplican parches en pipelines de integracion continua.
- Revision de codigo a gran escala: la ventana de 1M tokens permite analizar pull requests con muchos archivos y contexto historico sin truncar, evaluando calidad y coherencia con la rubrica interna del modelo.
- Asistencia conversacional tecnica: atencion a desarrolladores en entornos de soporte, con conversaciones multi-turno que retienen el contexto de sesiones largas.
- Migraciones de codigo y tareas de largo horizonte: el benchmark Ultra Long Horizon (20,5% pass@1) sugiere capacidad para tareas que requieren decenas de pasos encadenados, como actualizaciones de dependencias o migraciones de frameworks.
- Despliegue en produccion con vLLM o SGLang: al estar soportado desde el primer dia por ambos motores, se puede integrar en infraestructura propia con el checkpoint MXFP4 de 626 GB para inferencia a gran escala.
- Evaluacion comparativa de modelos frontera: util como referencia en investigacion sobre modelos MoE de gran escala y su comportamiento en tareas de codigo.

## Benchmarks y rendimiento

Resultados reportados en la model card (FMR-Bench es un benchmark interno de Amazon):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB, por lo que requiere al menos 8 GPU de 80 GB (H100 o A100) para cargar los pesos en memoria, mas margen para el contexto KV. El checkpoint MXFP8 (1,17 TB) y el BF16 (2,22 TB) multiplican los requisitos.
- GPU recomendadas: H100 80 GB o A100 80 GB en configuraciones multi-GPU (8 o mas unidades). El modelo no cabe en GPU de consumo.
- GPU de consumo: no es viable. Ni siquiera la RTX 4090 (24 GB) ni configuraciones multi-GPU de consumo pueden alojar 626 GB de pesos.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Hugging Face Transformers para inferencia y ajuste fino usando el checkpoint BF16 (`Amazon-FMR/Ergo-bf16`); Amazon Bedrock como opcion gestionada.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo Turbo con 2.200 tokens por segundo en vista previa limitada. No se dispone de cifras de throughput para despliegue propio.
- Precio en Bedrock: 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | 4,1 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada. La comparativa se limita a los resultados de FMR-Bench AI SWE reportados por el autor.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles, lo que limita su uso en castellano u otros idiomas sin evaluacion adicional.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al ser un modelo entrenado principalmente para codigo, puede heredar sesgos de los datos de entrenamiento de software.
- Alucinacion: no hay datos especificos sobre tasas de alucinacion; en tareas de codigo, el riesgo se manifiesta como APIs inventadas o suposiciones incorrectas sobre el repositorio.
- Licencia: la amazon-ergo-open-weight-license es una licencia propia de Amazon; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales respecto a licencias permisivas.
- Contexto: aunque la ventana es de 1M tokens, el rendimiento efectivo en contextos muy largos no esta documentado mas alla del benchmark Ultra Long Horizon.
- Benchmarks internos: FMR-Bench es un benchmark propio de Amazon, por lo que los resultados pueden no ser directamente comparables con evaluaciones externas.
- Despliegue: el tamano del checkpoint (626 GB en MXFP4) exige infraestructura multi-GPU de gama alta, lo que descarta el uso en entornos de desarrollo convencionales.
- Seguridad: el informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion en el momento de redactar esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegalausanne/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
