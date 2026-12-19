# Polygl0t/Tucano3-35B-A3B-Base-FP8

## Resumen

Tucano3-35B-A3B-Base-FP8 es la version cuantizada en FP8 (formato E4M3) del checkpoint base Tucano3-35B-A3B-Base, desarrollado por Polyglot (Universidad de Bonn). Se trata de un modelo de lenguaje de tipo decoder-only con arquitectura hibrida Transformer y mezcla de expertos (MoE), derivado de Qwen/Qwen3.6-35B-A3B mediante trasplante de tokenizer y preentrenamiento continuado sobre aproximadamente 136.400 millones de tokens, con especial enfasis en portugues.

El modelo cuenta con 33.854 millones de parametros totales y unos 2,65 mil millones activos por token, con una ventana de contexto de 131.072 tokens. Su principal valor diferencial es un tokenizer disenado para portugues, que mejora la eficiencia de tokenizacion frente a otros tokenizers, junto con mejoras sustanciales en benchmarks en portugues respecto al modelo del que parte. Esta version FP8 reduce aproximadamente a la mitad el almacenamiento respecto al checkpoint BF16 y esta pensada para inferencia en GPU con soporte nativo de FP8.

Al ser un checkpoint base (sin plantilla de chat), no esta alineado para conversacion: su uso previsto es la generacion de texto por completado, el prompting few-shot y como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only hibrida Transformer + MoE (`Qwen3_5MoeForCausalLM`) |
| Parametros totales | 33.854.190.208 (33,9B) |
| Parametros activos | ~2,65B por token |
| Longitud de contexto | 131.072 tokens (RoPE scaling lineal, factor 8, `rope_theta` 10.000.000, factor rotatorio parcial 0,25) |
| Tipos de cuantizacion | FP8 (E4M3, bloques de peso 128x128 con escalas dinamicas de activacion); versiones BF16 y GGUF (BF16, Q8_0, Q4_K_M) en repositorios separados |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); GGUF disponible en repositorio aparte |

Detalles adicionales de arquitectura: 40 capas, hidden size 2.048, 16 cabezas de query y 2 de KV (GQA), head dim 256; atencion completa en 10 capas (una de cada cuatro) y atencion lineal en las otras 30. MoE con 256 expertos enrutados por capa, top-8 por token, tamano de experto 512, mas un experto compartido de tamano 512. Vocabulario de 51.440 tokens con embeddings de entrada y salida no atados. En la cuantizacion FP8 se mantienen en BF16 `lm_head`, `linear_attn.in_proj_a`/`in_proj_b` y `mlp.shared_expert_gate`.

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.6-35B-A3B y se somete a un proceso de trasplante de tokenizer seguido de preentrenamiento continuado sobre aproximadamente 136.400 millones de tokens, usando los datasets Polygl0t/gigaverbo-v2 y Polygl0t/gigaverbo-v3-synth. La arquitectura combina atencion completa en una de cada cuatro capas con atencion lineal en el resto, lo que reduce el coste computacional en contexto largo mientras mantiene capacidad de recuperacion de informacion precisa. El componente MoE, con 256 expertos enrutados y top-8 por token, permite un ratio de parametros activos muy bajo (2,65B de 33,9B), lo que se traduce en un coste de inferencia por token propio de un modelo de ~3B pese a la capacidad total de 34B.

La cuantizacion a FP8 se realizo cargando el checkpoint BF16 con la receta de FP8 de grano fino de Transformers (`FineGrainedFP8Config`), con bloques de peso de 128x128 y escalas dinamicas de activacion. La arquitectura, el tokenizer y los datos de entrenamiento no cambian respecto al modelo base. El autor publica registros de entrenamiento por paso y mediciones de emisiones en la carpeta `logs/` del repositorio base. No se indica en la informacion disponible si hubo fases de RLHF o DPO; al ser un checkpoint base, no se ha aplicado alineacion conversacional.

## Capacidades

- Generacion de texto por completado, prompting few-shot y continuacion de documentos.
- Razonamiento y conocimiento general, con especial rendimiento en portugues.
- Generacion de codigo (el modelo declara soporte de codigo entre sus idiomas).
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y tareas de recuperacion en contexto.
- Tokenizacion eficiente en portugues gracias al tokenizer Tucano.
- Punto de partida para fine-tuning supervisado y adaptacion a tareas concretas.
- No dispone de plantilla de chat ni de modo de razonamiento explicito (etiquetas think) en esta version base.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion disponible.

## Casos de uso

- Fine-tuning para portugues: el modelo sirve como base para adaptar con SFT a tareas de clasificacion, resumen o generacion en portugues, aprovechando el tokenizer especializado y el preentrenamiento continuado en ese idioma.
- Procesamiento de documentos largos en portugues: con 131.072 tokens de contexto, puede completar o resumir contratos, informes y expedientes extensos sin truncar el contenido.
- Generacion de codigo y completado en editores: al ser un modelo base, se integra en pipelines de autocompletado de codigo mediante prompting de continuacion, con coste de inferencia bajo gracias a los ~2,65B parametros activos.
- Investigacion en eficiencia de tokenizacion: permite evaluar el impacto del trasplante de tokenizer en tareas de portugues comparando con el modelo Qwen original.
- Despliegue en produccion con vLLM sobre GPU con FP8 nativo: la version FP8 reduce el almacenamiento a la mitad y permite servir el modelo con mayor throughput que el checkpoint BF16.
- Generacion aumentada por recuperacion (RAG) en corpus portugueses: el contexto largo y el tokenizer eficiente reducen el numero de tokens por documento, abaratando el coste por consulta.
- Evaluacion comparativa de modelos MoE: util como referencia para estudiar el rendimiento de arquitecturas hibridas con atencion lineal en benchmarks en portugues.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original BF16 (Tucano3-35B-A3B-Base), evaluado en diez benchmarks en portugues en modo zero-shot con puntuacion por verosimilitud (log-likelihood). El autor reporta una media normalizada frente al azar y afirma que supera a todos los modelos de tamano similar comparados, pero en la informacion disponible no se incluyen las cifras numericas de cada benchmark ni la tabla completa de comparacion. Los archivos FP8 de este repositorio no se reevaluaron por separado.

No se han publicado resultados numericos de benchmarks detallados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 34,1 GB, por lo que se necesita al menos ~35-40 GB de VRAM para cargar los pesos completos, mas espacio para la cache KV segun la longitud de contexto.
- GPU recomendadas: GPU con soporte nativo de FP8, como H100, H200, B200 o L40S; el autor indica compatibilidad probada con `vllm>=0.28.0` en GPU con FP8 nativo.
- GPU de consumo: no cabe en GPU consumer de 24 GB en FP8; para equipos consumer se recomienda la version GGUF Q4_K_M del repositorio Tucano3-35B-A3B-Base-GGUF con llama.cpp.
- Opciones de despliegue: vLLM (recomendado para FP8), Transformers con `transformers==5.24.1` para la cuantizacion, y llama.cpp/Ollama mediante los GGUF del repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano3-35B-A3B-Base-FP8 | 33,9B | ~2,65B | 131.072 | Apache 2.0 | Hugging Face (FP8, BF16, GGUF) |
| Qwen/Qwen3.6-35B-A3B | ~35B | ~3B (no confirmado) | no disponible | no disponible | Hugging Face |
| Tucano3-35B-A3B-Base (BF16) | 33,9B | ~2,65B | 131.072 | Apache 2.0 | Hugging Face |

El modelo del que deriva, Qwen/Qwen3.6-35B-A3B, es la comparacion mas directa: misma arquitectura y mismo punto de partida, pero sin el trasplante de tokenizer ni el preentrenamiento continuado en portugues. El autor afirma mejoras sustanciales en benchmarks en portugues frente a el. No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos MoE de tamano similar (por ejemplo, de la familia Qwen3 o Mixtral) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Es un checkpoint base sin plantilla de chat ni alineacion: no debe usarse directamente como asistente conversacional sin fine-tuning o prompting adecuado.
- Los benchmarks publicados corresponden al checkpoint BF16; el rendimiento real de esta version FP8 puede diferir ligeramente y no se ha reevaluado.
- Riesgo de alucinacion propio de un modelo base preentrenado sin RLHF; no se han documentado tasas concretas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en portugues e ingles, el rendimiento en otros idiomas puede ser limitado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen del que deriva puede tener condiciones adicionales que conviene revisar.
- El contexto de 131.072 tokens depende de la configuracion de RoPE scaling; el rendimiento en el extremo de la ventana no esta documentado.
- Requiere GPU con soporte nativo de FP8 para aprovechar esta version; en hardware sin FP8 el modelo puede no ejecutarse o degradarse.
- El modelo tiene muy pocas descargas y likes en el Hub (5 descargas, 0 likes en el momento de la consulta), lo que indica un ecosistema de validacion limitado.

## Enlaces

- Repositorio FP8: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base-FP8
- Repositorio base BF16: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base
- Repositorio GGUF: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base-GGUF
- Modelo de partida: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset gigaverbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset gigaverbo-v3-synth: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-synth
- Registros de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base/tree/main/logs
- Paper (referencia arXiv en metadatos): https://arxiv.org/abs/2603.03543
