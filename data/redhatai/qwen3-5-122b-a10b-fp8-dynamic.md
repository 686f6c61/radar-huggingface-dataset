# RedHatAI/Qwen3.5-122B-A10B-FP8-dynamic

## Resumen

Qwen3.5-122B-A10B-FP8-dynamic es una version cuantizada del modelo multimodal Qwen/Qwen3.5-122B-A10B, desarrollado originalmente por Alibaba Cloud y optimizado por RedHatAI para inferencia eficiente con vLLM. Se trata de un modelo Mixture-of-Experts (MoE) de gran escala que acepta entradas de texto e imagen y genera texto, lo que lo situa en la categoria de modelos multimodales de proposito general orientados a razonamiento, codigo y matematicas.

La intervencion de RedHatAI consiste en una cuantizacion FP8 dinamica de pesos y activaciones aplicada con LLM Compressor sobre los operadores lineales de los bloques transformer, manteniendo en precision original el encoder visual, la atencion lineal (Gated DeltaNet), las compuertas del router MoE, los expertos compartidos y los embeddings. El resultado reduce aproximadamente un 50 por ciento el espacio en disco y los requisitos de memoria GPU respecto al modelo en BF16, con una recuperacion de precision practicamente completa en los benchmarks evaluados.

El modelo es relevante ahora porque permite desplegar un MoE de 125.086.497.008 parametros totales con solo una fraccion activa por token en infraestructura de una sola GPU de 80 GB o en configuraciones multi-GPU mas economicas, manteniendo capacidades de razonamiento avanzado, tool calling y decodificacion especulativa mediante Multi-Token Prediction. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (Gated DeltaNet) y encoder visual |
| Parametros totales | 125.086.497.008 |
| Parametros activos | 10B (segun nomenclatura A10B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos y activaciones), esquema FP8_DYNAMIC con cuantizacion channel-wise en pesos y per-token dinamica en activaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B emplea una arquitectura Mixture-of-Experts con 125.086.497.008 parametros totales y aproximadamente 10B parametros activos por token, combinando capas de atencion lineal basadas en Gated DeltaNet con capas de atencion estandar y un encoder visual para entrada de imagenes. La cuantizacion de RedHatAI se aplica exclusivamente sobre los operadores lineales de los bloques transformer: el encoder visual, las capas de atencion lineal, las compuertas del router MoE, los expertos compartidos y los embeddings permanecen en su precision original, lo que preserva los componentes mas sensibles del modelo.

El proceso de cuantizacion se realizo con LLM Compressor mediante el esquema FP8_DYNAMIC, con cuantizacion channel-wise de pesos y per-token dinamica de activaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo base en la informacion proporcionada.

La innovacion tecnica destacable es el soporte de Multi-Token Prediction (MTP) para decodificacion especulativa en vLLM mediante el metodo `qwen3_next_mtp` con `num_speculative_tokens` configurable, que acelera la generacion al predecir varios tokens por paso.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con soporte de modo de razonamiento configurable mediante el parser `qwen3`.
- Entrada multimodal: procesa texto e imagenes y genera texto, con pipeline `image-text-to-text`.
- Razonamiento matematico avanzado, incluyendo problemas de competicion (AIME 25, Math 500) y aritmetica de nivel escolar (GSM8K).
- Generacion y comprension de codigo, evaluada en LiveCodeBench v6.
- Tool calling y function calling, con soporte en vLLM mediante `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Capacidades de agente y razonamiento multi-paso a traves del modo de razonamiento y el uso de herramientas.
- Decodificacion especulativa con Multi-Token Prediction para reducir latencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento tecnico: el modelo puede resolver problemas de matematicas y logica complejos en entornos de investigacion o educacion, aprovechando su rendimiento en AIME 25 (92,50) y Math 500 (85,13) para generar explicaciones paso a paso con el modo de razonamiento activado.
- Generacion de codigo en produccion: con soporte de tool calling y el parser `qwen3_coder`, puede integrarse en pipelines de CI/CD como revisor de codigo o generador de parches, invocando herramientas externas para ejecutar tests o consultar repositorios.
- Analisis de documentos con imagenes: al aceptar entradas de texto e imagen, sirve para extraer informacion de capturas, diagramas o documentos escaneados en flujos de digitalizacion, con la opcion de desactivar el encoder visual si solo se necesita texto.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento y llamadas a herramientas para consultar estado de pedidos o bases de conocimiento, desplegado con vLLM y el parser de tool calling.
- Agentes autonomos multi-paso: la combinacion de modo de razonamiento, tool calling y decodificacion especulativa MTP permite construir agentes que planifican, ejecutan acciones y verifican resultados con latencia reducida.
- Evaluacion y benchmarking interno: al estar validado en vLLM 0.18.0, RHAIIS 3.4 y RHOAI 3.4, es adecuado como modelo de referencia para comparar pipelines de cuantizacion o para reproducir evaluaciones con lm-evaluation-harness y lighteval.
- Despliegue en infraestructura Red Hat: la disponibilidad como ModelCar en `oci://registry.redhat.io/rhai/modelcar-qwen3-5-122b-a10b-fp8-dynamic:3.0` facilita su integracion en clusters OpenShift AI con almacenamiento OCI.

## Benchmarks y rendimiento

Evaluacion comparativa entre el modelo base y la version FP8, servida con vLLM usando `--language-model-only`:

| Categoria | Benchmark | Qwen3.5-122B-A10B | FP8-dynamic | Recuperacion |
|---|---|---|---|---|
| Razonamiento | GSM8K-Platinum (0-shot) | 95,59 | 95,70 | 100,1 % |
| Razonamiento | MMLU-Pro (0-shot) | 86,96 | 86,96 | 100,0 % |
| Razonamiento | Math 500 (0-shot) | 85,20 | 85,13 | 99,9 % |
| Razonamiento | AIME 25 (0-shot) | 92,08 | 92,50 | 100,4 % |
| Razonamiento | GPQA Diamond | no disponible | no disponible | no disponible |

Los datos disponibles muestran una recuperacion de precision practicamente completa tras la cuantizacion FP8, con variaciones dentro del ruido estadistico. No se han publicado resultados de IFEval ni LiveCodeBench v6 en la informacion disponible, aunque la model card indica que fueron evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 125 GB en FP8 para pesos, mas memoria para cache KV y activaciones. El modelo en BF16 ocuparia unos 250 GB, por lo que la cuantizacion reduce el requisito a la mitad.
- GPU recomendadas: configuraciones multi-GPU con H100 80 GB (2 unidades), A100 80 GB (2 unidades) o GPUs de mayor capacidad. Una sola H100 de 80 GB no es suficiente para los pesos completos en FP8.
- Cabe en consumer GPU: no. Los 125 GB de pesos en FP8 exceden la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB).
- Opciones de despliegue: vLLM 0.18.0 (validado), RHAIIS 3.4, RHOAI 3.4. Soporte de `--language-model-only` para omitir el encoder visual y liberar memoria para cache KV. Soporte de decodificacion especulativa MTP.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La decodificacion especulativa con `num_speculative_tokens: 2` reduce la latencia respecto a la decodificacion autoregresiva estandar, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| RedHatAI/Qwen3.5-122B-A10B-FP8-dynamic | 125,1B | 10B | no disponible | Apache 2.0 | safetensors FP8 |
| Qwen/Qwen3.5-122B-A10B | 125,1B | 10B | no disponible | Apache 2.0 | safetensors BF16 |
| Alternativas de otros MoE de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es contra el modelo base sin cuantizar, del que se diferencia unicamente en el formato numerico de los pesos y activaciones lineales. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP8 puede introducir degradaciones sutiles en tareas no cubiertas por los benchmarks publicados; la recuperacion del 100 % observada se limita a GSM8K-Platinum, MMLU-Pro, Math 500 y AIME 25.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala, especialmente en tareas de razonamiento abierto o generacion factual sin verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se recomienda evaluar el modelo base para identificar sesgos de genero, etnicos o culturales antes de usos sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible, lo que impide garantizar un comportamiento adecuado en lenguas distintas del ingles o en contextos muy largos.
- El encoder visual se mantiene en precision original, por lo que el despliegue multimodal requiere mas memoria que el modo texto; usar `--language-model-only` si no se necesita vision.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base en el enlace indicado por el autor.
- El modelo ha sido validado unicamente en vLLM 0.18.0, RHAIIS 3.4 y RHOAI 3.4; otros frameworks o versiones pueden no soportar el formato compressed-tensors o el parser `qwen3`.
- No se dispone de datos de latencia ni throughput publicados, por lo que el dimensionamiento de produccion debe realizarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3.5-122B-A10B-FP8-dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- README del modelo: https://huggingface.co/RedHatAI/Qwen3.5-122B-A10B-FP8-dynamic/blob/main/README.md
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval: https://github.com/huggingface/lighteval
