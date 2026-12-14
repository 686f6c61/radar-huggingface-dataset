# TSC-pretrain/1.3B-en-swh-tsc

## Resumen

TSC-pretrain/1.3B-en-swh-tsc es un checkpoint de la serie TSC-pretrain 1.3B, un modelo de lenguaje causal de 1.244.760.064 parametros con arquitectura LlamaForCausalLM entrenado para el par de idiomas ingles-swahili (en-swh). Lo publica la organizacion TSC-pretrain en Hugging Face y corresponde a la revision de entrenamiento step 140.000, con checkpoints intermedios etiquetados cada 10.000 pasos desde iter_0010000 hasta iter_0140000.

El modelo emplea 24 capas, una longitud de contexto de 2.048 tokens, un vocabulario de 32.000 tokens (tokenizer de Llama 2) y pesos en BF16 SafeTensors. El repositorio ocupa 34,9 GB, lo que sugiere que almacena multiples revisiones del checkpoint ademas de la rama principal.

Su relevancia es acotada: se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin datos publicados de benchmarks. Resulta util como referencia para experimentos de preentrenamiento o ajuste en escenarios bilingues ingles-swahili de bajo coste computacional, pero no hay evidencia publicada que respalde su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 SafeTensors) |
| Idiomas soportados | ingles (en), swahili (sw) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamano de vocabulario | 32.000 |
| Tokenizer | Llama 2 |
| Revision principal | step 140.000 (iter_0140000) |
| Tamano del repositorio | 34,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM estandar: un transformer decoder-only con 24 capas, atencion causal y 1.244.760.064 parametros totales incluyendo embeddings y cabeza de salida. El vocabulario es de 32.000 tokens y utiliza el tokenizer de Llama 2, compartido con los pares en-fr, en-ja y en-swh de la serie; los pares en-bn y en-hi emplean en cambio el tokenizer de Llama 3.2 con 128.256 tokens, por lo que los IDs de token no son intercambiables entre familias.

La model card indica que este checkpoint pertenece a la serie TSC-pretrain 1.3B y que existen tres variantes por par de idiomas: Baseline, TSC y No Prepend. La revision publicada en la rama main corresponde al step de entrenamiento 140.000, con checkpoints intermedios etiquetados cada 10.000 pasos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se especifica que significa la sigla TSC ni en que consiste la variante TSC frente a Baseline y No Prepend.

## Capacidades

- Generacion de texto autoregresiva en ingles y swahili.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones ni modo de razonamiento explicito.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, sw).
- Capacidades de vision, audio o multimodalidad: no disponibles.
- Longitud de contexto de 2.048 tokens, adecuada para textos cortos y conversaciones breves.

## Casos de uso

- Experimentacion academica en preentrenamiento bilingue: el modelo sirve como punto de partida o linea base para estudiar el comportamiento de modelos de 1.3B en pares de idiomas de bajos recursos como ingles-swahili, comparando las variantes Baseline, TSC y No Prepend de la serie.
- Generacion de texto en swahili para prototipos: con 2.048 tokens de contexto y vocabulario de 32.000 tokens, puede emplearse en tareas de continuacion de texto o generacion de frases cortas en swahili dentro de entornos de investigacion.
- Evaluacion de tokenizers: al compartir el tokenizer de Llama 2 con otros pares de la serie, permite analizar el impacto de la tokenizacion en el rendimiento sobre swahili frente a familias con vocabularios mayores como Llama 3.2.
- Fine-tuning supervisado sobre dominios concretos: su tamano de 1.3B parametros facilita el ajuste en una unica GPU consumer con cuantizacion o en BF16 con GPUs de 24-40 GB, lo que lo hace viable para adaptar a tareas especificas de traduccion o resumen en en-swh.
- Estudio de checkpoints intermedios: la disponibilidad de revisiones cada 10.000 pasos (de iter_0010000 a iter_0140000) permite analizar la evolucion del aprendizaje y la estabilidad del entrenamiento a lo largo del tiempo.
- Base para destilacion o comparativas: puede actuar como modelo profesor o alumno en experimentos de destilacion y en comparativas de eficiencia frente a modelos multilingues mas grandes, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,5 GB solo para pesos (1.244.760.064 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para inferencia con contexto completo de 2.048 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,3-1,5 GB de pesos; en 4 bits, alrededor de 0,7-0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto completo; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, A100 o H100 son suficientes. Cabe holgadamente en GPUs consumer.
- Opciones de despliegue: transformers (formato nativo SafeTensors), text-generation-inference (el tag endpoints_compatible esta presente), vLLM y llama.cpp/Ollama si se convierte a GGUF. No se documenta soporte especifico para TGI mas alla del tag.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-swh-tsc | 1,24B | 2.048 | en, sw | no disponible | no disponible |
| Llama 2 7B | 7B | 4.096 | principalmente en | Llama 2 Community License | benchmarks publicados por Meta |
| Llama 3.2 1B | 1,24B | 128.000 | multilingue | Llama 3.2 Community License | benchmarks publicados por Meta |
| Qwen2.5 1.5B | 1,5B | 32.768 | multilingue | Apache 2.0 (segun variante) | benchmarks publicados |

La comparativa se limita a modelos de tamano y categoria similares; no hay datos de rendimiento del checkpoint TSC que permitan una comparacion cuantitativa. Frente a Llama 3.2 1B o Qwen2.5 1.5B, el modelo TSC ofrece un contexto mucho menor (2.048 frente a 32.768-128.000 tokens) y una cobertura idiomatica restringida a en y sw, pero su vocabulario de 32.000 tokens con tokenizer de Llama 2 puede ser mas eficiente en memoria de embeddings que vocabularios de 128.000 tokens.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican terminos de uso, por lo que no se puede asumir permiso para uso comercial sin consultar al autor.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones, por lo que no es fiable como asistente conversacional sin fine-tuning adicional.
- Contexto limitado a 2.048 tokens: insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Cobertura idiomatica restringida a ingles y swahili; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas de sesgo, toxicidad o fidelidad factual.
- Sin benchmarks: no existen metricas publicadas que permitan estimar su calidad frente a alternativas.
- Repositorio de 34,9 GB con multiples revisiones: la descarga completa es costosa; conviene seleccionar una revision concreta (por ejemplo iter_0140000) y el tokenizer correspondiente.
- Tokenizer de Llama 2 incompatible con los pares en-bn y en-hi de la misma serie, que usan el tokenizer de Llama 3.2; mezclar checkpoints y tokenizers produce IDs incorrectos.
- Adopcion practicamente nula (0 descargas, 0 likes) en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-swh-tsc
- Archivos y revisiones: https://huggingface.co/TSC-pretrain/1.3B-en-swh-tsc/tree/main
- Tokenizer Llama 2 (referencia): https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizer Llama 3.2 (referencia para otros pares de la serie): https://huggingface.co/meta-llama/Llama-3.2-3B
