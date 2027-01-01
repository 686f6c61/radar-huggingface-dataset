# SLM-Records/jhu-clsp__ettin-decoder-150m

## Resumen

Ettin decoder 150M es un modelo de lenguaje causal de 150 millones de parametros desarrollado por el Johns Hopkins Center for Language and Speech Processing (jhu-clsp), distribuido en el repositorio espejo SLM-Records. Forma parte de la suite Ettin, la primera coleccion publica de modelos encoder y decoder emparejados entrenados con datos, arquitectura y receta identicos, lo que permite comparar de forma justa ambos paradigmas.

El modelo resuelve la falta de comparaciones controladas entre arquitecturas encoder-only y decoder-only: elimina las diferencias de datos y receta que invalidaban estudios anteriores. Segun la model card, los decoders Ettin superan a SmolLM2-135M (46,2 frente a 45,2 puntos de media) y, en la variante de 1B, a Llama 3.2-1B (59,0 frente a 56,6).

Es relevante porque todo el entrenamiento es abierto y reproducible: 2T tokens en tres fases, con datasets publicos y registros de orden de entrenamiento por lote. Al estar en el rango de 150M parametros, es apto para investigacion de scaling laws, fine-tuning en hardware modesto y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT decoder (decoder-only transformer de atencion causal) |
| Parametros totales | 150M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision original; sin GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (archivo de 0,6 GB); sin versiones GGUF ni ONNX disponibles |

## Arquitectura y entrenamiento

El modelo es un decoder-only de tipo ModernBERT, es decir, un transformer con atencion causal que emplea las mejoras del backbone ModernBERT (posiblemente atencion con rotacion y capas de activacion modernas; el detalle concreto no se especifica en la informacion disponible). Solo se diferencia del encoder emparejado en el patron de atencion (causal frente a bidireccional) y en el objetivo de entrenamiento (CLM frente a MLM).

Se entrenó con 2T tokens en tres fases: pre-entrenamiento con 1,7T tokens de mezcla diversa, mid-training o extension con 250B tokens filtrados, y fase de decay con 100B tokens de fuentes premium. Los datasets completos estan publicados en Hugging Face, asi como el orden de entrenamiento por lote para los mas de 250 checkpoints intermedios. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante `AutoModelForCausalLM`.
- Relleno de mascaras (`fill-mask`) y tareas generativas basicas, segun el pipeline declarado.
- Investigacion comparativa encoder/decoder con arquitecturas y datos identicos.
- Fine-tuning sobre checkpoints intermedios gracias a los mas de 250 puntos de entrenamiento publicados con su orden de datos.
- Soporte en `transformers` a partir de la version 4.54 (requiere instalacion desde `main` hasta su publicacion; los encoders funcionan desde 4.48).
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponibles explicitamente en la model card.

## Casos de uso

- Estudio de scaling laws y comparativas arquitectonicas: usar los checkpoints intermedios junto con `ettin-data-order` para medir como evoluciona la perdida y el rendimiento de un decoder frente a un encoder entrenados con exactamente los mismos datos.
- Prototipado de modelos de lenguaje en CPU o GPU de consumo: con 150M parametros y 0,6 GB de pesos en fp32, se puede ejecutar inferencia local para validar pipelines de generacion antes de escalar a modelos mayores.
- Experimentos academicos de destilacion: el modelo puede servir como teacher o student al estar emparejado con un encoder del mismo tamano.
- Fine-tuning para tareas de dominio especifico en ingles (clasificacion, resumen, generacion corta) con recursos de una sola GPU.
- Evaluacion de tecnicas de prompting y tokenizacion en modelos pequenos: permite cuantificar el impacto de cambios sin coste elevado.
- Linea base reproducible para benchmarks internos: al ser entrenamiento completamente abierto, actua como referencia auditable.
- Investigacion sobre tecnicas de inferencia (speculative decoding, etc.): por su tamano reducido y licencia MIT se puede modificar y distribuir sin restricciones.

## Benchmarks y rendimiento

La model card reporta resultados agregados, no una tabla detallada por tarea.

| Modelo | Tipo | Resultado | Referencia comparativa |
|---|---|---|---|
| Ettin decoder 150M (tamano aproximado al 135M) | Decoder | 46,2 puntuacion media | SmolLM2-135M: 45,2 |
| Ettin decoder 1B | Decoder | 59,0 puntuacion media | Llama 3.2-1B: 56,6 |
| Ettin encoder Base | Encoder | GLUE 88,9; MTEB v2 Retrieval 45,7 | ModernBERT Base: 88,4; 43,9 |
| Ettin encoder Large | Encoder | GLUE 90,8; MTEB v2 Retrieval 48,4 | ModernBERT Large: 90,4; 47,0 |

Hallazgo clave: un encoder de 400M supera a un decoder de 1B en clasificacion, mientras que un decoder de 400M supera a un encoder de 1B en generacion. No se han publicado resultados individuales de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 0,6 GB en fp32, aproximadamente 0,3 GB en fp16/bf16 y menos de 0,2 GB en int8, sin contar el contexto ni los estados de inferencia.
- GPU recomendadas: cualquier GPU consumer moderna; con este tamano no es necesario A100 ni H100.
- Compatible con GPU consumer: si, incluida cualquier GPU con 2 GB o mas de VRAM y tambien en CPU.
- Opciones de despliegue: `transformers` (requiere 4.54 o instalacion desde `main`), PyTorch directo. vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. Por el tamano, se espera inferencia muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ettin decoder 150M | 150M | no disponible | MIT | Hugging Face y code jhu-clsp |
| SmolLM2-135M | 135M | no disponible en esta ficha | Apache 2.0 (segun su propia model card, no verificada aqui) | Hugging Face |
| Llama 3.2-1B | 1B | no disponible en esta ficha | Llama 3.2 Community License | Meta / Hugging Face |

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion alto al ser un modelo de 150M entrenado principalmente en modelado de lenguaje; no se reportan alineamiento (RLHF/DPO) ni instrucciones.
- Capacidad de razonamiento, matematicas y codigo limitada por el tamano y por la ausencia de evaluaciones especificas.
- Contexto maximo no publicado: no asumir ventanas largas.
- Requiere `transformers` reciente (4.54+ desde `main`) para cargar el decoder; puede dar problemas en entornos con versiones antiguas.
- Licencia MIT permisiva, apta para uso comercial, pero no hay garantias de calidad en produccion sin fine-tuning previo.
- Los pesos en el repo espejo SLM-Records no han sido validados; se recomienda usar el original `jhu-clsp/ettin-decoder-150m`.
- No hay versiones cuantizadas (GGUF, GPTQ, AWQ) publicadas oficialmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/jhu-clsp__ettin-decoder-150m
- Modelo original: https://huggingface.co/jhu-clsp/ettin-decoder-150m
- Paper: https://arxiv.org/abs/2507.11412
- Repositorio GitHub: https://github.com/jhu-clsp/ettin-encoder-vs-decoder
- Datasets de entrenamiento: https://huggingface.co/datasets/jhu-clsp/ettin-pretraining-data
- Dataset mid-training: https://huggingface.co/datasets/jhu-clsp/ettin-extension-data
- Dataset de decay: https://huggingface.co/datasets/jhu-clsp/ettin-decay-data
- Orden de datos: https://huggingface.co/datasets/jhu-clsp/ettin-data-order
- Organizacion jhu-clsp: https://huggingface.co/jhu-clsp
