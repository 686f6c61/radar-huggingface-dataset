# RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic

## Resumen

RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic es una version cuantizada a FP8 del modelo multimodal Qwen3.5-35B-A3B desarrollado originalmente por Alibaba Cloud. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 35.950 millones de parametros totales que acepta entradas de texto e imagen y genera texto. Red Hat lo publica como modelo validado para su plataforma de IA empresarial (RHOAI y RHAIIS), con soporte verificado en vLLM 0.18.0.

La relevancia de esta version radica en la cuantizacion: reduce el peso de 16 a 8 bits por parametro, lo que diminuye a la mitad los requisitos de disco y de memoria en GPU respecto al modelo original, manteniendo un porcentaje de recuperacion de calidad que el autor documenta mediante evaluaciones comparativas. Esto lo hace atractivo para despliegues en produccion donde el coste de VRAM es un factor limitante.

El modelo combina capacidades de razonamiento mejorado, tool calling y vision, y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La cuantizacion se aplica solo a los operadores lineales de los bloques transformer, preservando en precision original el codificador visual, la atencion lineal (Gated DeltaNet), las compuertas del router MoE, los expertos compartidos y los embeddings de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (transformer con mezcla de expertos, atencion lineal Gated DeltaNet y codificador visual) |
| Parametros totales | 35.951.822.704 (~35,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos con cuantizacion por canal; activaciones con cuantizacion dinamica por token) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B emplea una arquitectura MoE dentro de un transformer con atencion lineal del tipo Gated DeltaNet, segun los nombres de capas excluidos de la cuantizacion en la receta (linear_attn). Incluye un codificador visual para entradas de imagen, compuertas de router por capa MoE y expertos compartidos. La version de RedHatAI mantiene en precision original (16 bits) el codificador visual, la atencion lineal, las compuertas del router, los expertos compartidos, los embeddings de tokens y la cabeza lm_head; solo los operadores lineales de los bloques transformer se cuantizan a FP8.

La cuantizacion se realizo con LLM Compressor mediante el esquema FP8_DYNAMIC: pesos con cuantizacion por canal y activaciones con cuantizacion dinamica por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card de esta version cuantizada no los detalla. La model card menciona soporte de Multi-Token Prediction (MTP) para decodificacion especulativa mediante el metodo qwen3_next_mtp, lo que constituye una innovacion tecnica relevante para acelerar la inferencia.

## Capacidades

- Generacion de texto y razonamiento mejorado, segun la descripcion del autor.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta entradas multimodales y genera texto.
- Tool calling y function calling, con soporte de parser qwen3_coder en vLLM.
- Razonamiento multi-paso y modo de razonamiento, con parser de razonamiento qwen3.
- Decodificacion especulativa mediante Multi-Token Prediction (MTP).
- Capacidades de codigo y matematicas, evaluadas en los benchmarks reportados (LiveCodeBench v6, Math 500, GSM8K-Platinum, AIME 25).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen, lo que permite atender consultas con capturas de pantalla o documentos escaneados. El soporte de tool calling facilita la integracion con sistemas de ticketing y CRM.
- Generacion de codigo en produccion: con soporte de tool calling y parser qwen3_coder, puede integrarse en pipelines de CI/CD para generacion de tests, revision de codigo o autocompletado asistido.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, resulta adecuado para extraer informacion de facturas, formularios o diagramas combinados con texto.
- Asistentes de razonamiento tecnico: el modo de razonamiento y las capacidades en matematicas (evaluadas en Math 500 y AIME 25) lo hacen util para tutoria o resolucion de problemas paso a paso.
- Despliegue en infraestructura empresarial: validado en RHOAI 3.4 y RHAIIS 3.4, encaja en plataformas de IA de Red Hat para entornos con requisitos de soporte y validacion.
- Servicio de inferencia de alto rendimiento: la cuantizacion FP8 y el soporte de MTP permiten servir el modelo con vLLM reduciendo memoria y latencia, adecuado para APIs internas de generacion multimodal.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento y vision permite construir agentes que consultan herramientas externas y procesan informacion visual en flujos de trabajo complejos.

## Benchmarks y rendimiento

La model card reporta evaluaciones realizadas con lm-evaluation-harness y lighteval, servidas con vLLM usando la opcion de solo texto (--language-model-only). Los benchmarks evaluados son GSM8K-Platinum, MMLU-Pro, IFEval, Math 500, GPQA Diamond, AIME 25 y LiveCodeBench v6. Sin embargo, los valores numericos concretos de la tabla de precision no estan disponibles en la informacion proporcionada (la tabla aparece truncada). Por tanto, no se presentan cifras para no inventar datos.

| Benchmark | Modelo original | Version FP8 | Recuperacion |
|---|---|---|---|
| GSM8K-Platinum | no disponible | no disponible | no disponible |
| MMLU-Pro | no disponible | no disponible | no disponible |
| IFEval | no disponible | no disponible | no disponible |
| Math 500 | no disponible | no disponible | no disponible |
| GPQA Diamond | no disponible | no disponible | no disponible |
| AIME 25 | no disponible | no disponible | no disponible |
| LiveCodeBench v6 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 39,4 GB en safetensors FP8. En FP8 se requiere aproximadamente esa cantidad de memoria para los pesos, mas la cache KV y el codificador visual si se sirve en modo multimodal. El autor indica una reduccion de aproximadamente el 50% en disco y memoria respecto al modelo de 16 bits.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano, se requiere al menos una GPU con 48-80 GB de VRAM para servir el modelo completo en FP8; no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible en la informacion. Con ~40 GB de pesos en FP8, no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: vLLM (validado en version 0.18.0), con soporte de transformers. La model card documenta comandos para modo solo texto, multimodal, tool calling y decodificacion especulativa MTP. Tambien se distribuye como ModelCar en el registro de Red Hat (oci://registry.redhat.io/rhai/modelcar-qwen3-5-35b-a3b-fp8-dynamic:3.0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic | ~35,95 B (MoE) | no disponible | Apache 2.0 | safetensors FP8 | Version cuantizada, validada en vLLM 0.18.0 y RHOAI/RHAIIS 3.4 |
| Qwen/Qwen3.5-35B-A3B | ~35,95 B (MoE) | no disponible | no disponible | safetensors | Modelo base sin cuantizar, precision original 16 bits |
| Otros modelos de ~35 B MoE multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas comparables en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva esta version. No se dispone de informacion sobre otros modelos de la misma categoria con la que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantizacion FP8 puede introducir una perdida de precision respecto al modelo original; la model card reporta una metrica de "recuperacion" por benchmark, pero los valores no estan disponibles en la informacion proporcionada.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni de esta version cuantizada.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en la model card.
- La longitud de contexto no esta disponible, lo que impide evaluar limitaciones en tareas de contexto largo.
- Los idiomas soportados no estan disponibles; no se puede confirmar el rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3.5-35B-A3B por si existieran condiciones adicionales no reflejadas en esta ficha.
- La cuantizacion solo afecta a operadores lineales; el codificador visual y la atencion lineal se mantienen en precision original, lo que implica que el ahorro de memoria no es uniforme en todas las capas.
- El modelo esta validado para vLLM 0.18.0; otras versiones o backends pueden no ofrecer el mismo comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- README del modelo: https://huggingface.co/RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic/main/README.md
- Licencia: https://huggingface.co/RedHatAI/Qwen3.5-35B-A3B-FP8-dynamic/blob/main/LICENSE
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval: https://github.com/huggingface/lighteval
- Modelos validados de Red Hat: https://www.redhat.com/en/products/ai/validated-models
