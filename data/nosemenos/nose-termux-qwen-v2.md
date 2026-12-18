# Nosemenos/nose-termux-qwen-v2

## Resumen

`nose-termux-qwen-v2` es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario Nosemenos en Hugging Face. Se trata de un modelo de 1.500 millones de parametros orientado a generacion de texto conversacional, entrenado mediante SFT (supervised fine-tuning) con la libreria TRL de Hugging Face sobre el checkpoint instructivo oficial de Qwen2.5.

El modelo se distribuye en formato safetensors y es compatible con la libreria `transformers`, lo que permite cargarlo directamente con `pipeline("text-generation")` o con el resto del ecosistema Hugging Face. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere pesos en precision reducida (probablemente bf16 o fp16) para un modelo de 1,5B.

La relevancia de esta ficha es limitada: se trata de un modelo comunitario sin descargas ni likes en el momento de la consulta, sin model card detallada sobre datos de entrenamiento, licencia explicita ni evaluaciones publicadas. Es util como referencia de un fine-tune ligero sobre Qwen2.5-1.5B-Instruct, pero no hay evidencia publicada de que mejore el rendimiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1,5B), segun el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible en el repositorio; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible; el modelo base Qwen2.5 soporta multitud de idiomas, pero el fine-tune no declara idiomas |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba con un corpus multilingue de gran escala y posteriormente alineado mediante instrucciones. No se dispone de detalles sobre la arquitectura interna especifica del fine-tune, mas alla de que es identica a la del base.

El entrenamiento del fine-tune se realizo con SFT (supervised fine-tuning) usando TRL 1.20.0, Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni hiperparametros. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El nombre del modelo (`nose-termux-qwen-v2`) sugiere un uso orientado a entornos Termux/Android, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional en formato chat (el ejemplo de la model card usa el formato de mensajes `role`/`content`).
- Razonamiento y respuesta a preguntas generales, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base (no verificadas especificamente en el fine-tune).
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; el modelo base Qwen2.5-1.5B-Instruct si lo soporta.
- Soporte de agentes y razonamiento multi-paso: no documentado en el fine-tune.
- Capacidades multilingues: no documentadas en el fine-tune; el base es multilingue.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Compatibilidad con `endpoints_compatible` (etiqueta del repositorio), lo que indica que puede desplegarse en Hugging Face Inference Endpoints.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el modelo cabe en una GPU consumer y puede cargarse con `transformers` en pocas lineas, lo que lo hace util para experimentar con fine-tunes comunitarios sobre Qwen2.5-1.5B.
- Despliegue en dispositivos con recursos limitados (movil, Termux, Raspberry Pi): con cuantizacion a 4 bits (GGUF Q4) el modelo ocupa alrededor de 1 GB, lo que permite inferencia en CPU o en GPUs integradas.
- Evaluacion comparativa de fine-tunes: sirve como caso de estudio de un SFT ligero sobre Qwen2.5-1.5B-Instruct para medir el impacto de un ajuste comunitario frente al modelo base.
- Generacion de texto en pipelines de bajo coste: al ser un modelo de 1,5B, el coste por token es bajo y puede usarse para tareas de clasificacion, resumen o reescritura en entornos con presupuesto reducido.
- Educacion y experimentacion con TRL: el repositorio documenta las versiones exactas de TRL, Transformers y PyTorch usadas, lo que lo convierte en una referencia reproducible para aprender a hacer SFT.
- Integracion en Hugging Face Inference Endpoints: la etiqueta `endpoints_compatible` permite desplegarlo como endpoint gestionado sin infraestructura propia.
- Base para nuevos fine-tunes: al estar en safetensors y ser compatible con `transformers`, puede usarse como punto de partida para ajustes posteriores con LoRA o QLoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con el modelo base Qwen2.5-1.5B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en fp16/bf16 para 1,5B parametros; alrededor de 1 GB en cuantizacion 4 bits (GGUF Q4_K_M) y unos 1,5-2 GB en 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (GTX 1650, RTX 3050, RTX 4060, etc.); para cuantizacion 4 bits basta con 2 GB, por lo que cabe en GPUs integradas y en muchos moviles via Termux.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPUs de portatil con 4 GB o mas.
- Opciones de despliegue: `transformers` (pipeline), vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI y Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones. Para un modelo de 1,5B en una RTX 4090 se espera un throughput del orden de centenares de tokens por segundo en fp16, pero es una estimacion generica no verificada para este fine-tune concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nose-termux-qwen-v2 | 1,5B | no disponible (base: 32.768) | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | benchmarks publicados por Alibaba (MMLU, HumanEval, GSM8K, etc.) | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | benchmarks publicados por Google | Gemma Terms of Use | Hugging Face, ampliamente usado |

La comparativa muestra que `nose-termux-qwen-v2` no aporta datos verificables frente a alternativas consolidadas de tamano similar; su interes es principalmente como ejemplo de fine-tune comunitario.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen2.5-1.5B-Instruct, es previsible que arrastre sesgos del corpus de entrenamiento original, pero no hay evaluacion publicada.
- Riesgo de alucinacion: no evaluado; los modelos de 1,5B tienden a alucinar en tareas de conocimiento factual y razonamiento complejo, y el fine-tune no documenta mitigaciones.
- Limitaciones de contexto o idioma: la model card no declara idiomas ni contexto; el contexto efectivo depende del modelo base (hasta 32.768 tokens en Qwen2.5-1.5B-Instruct), pero no se ha verificado que el fine-tune lo preserve.
- Restricciones de licencia para uso comercial: la licencia no esta especificada en el repositorio (`licence: license` sin detalle), lo que impide determinar si el uso comercial es legalmente seguro. El modelo base Qwen2.5-1.5B-Instruct es Apache 2.0, pero el fine-tune no declara herencia de licencia.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no tiene benchmarks publicados, no documenta datos de entrenamiento ni hiperparametros, y la model card es una plantilla autogenerada por TRL. No se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El nombre del modelo sugiere un uso en Termux/Android, pero no hay documentacion tecnica que respalde esa orientacion ni instrucciones de despliegue en ese entorno.

## Enlaces

- Hugging Face: https://huggingface.co/Nosemenos/nose-termux-qwen-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
