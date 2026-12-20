# tahamajs/qwen-2.5-0.5b-spectraformer-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-spectraformer-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Mohammad Taha Majlesi, Hoosha AI) ha sustituido quirurgicamente los bloques de atencion del decoder por una implementacion propia llamada `spectraformer_attention`, registrada en el proyecto NeuralOps. El objetivo no es ofrecer un modelo de produccion, sino validar si una atencion subcuadratica de tiempo lineal basada en kernelizacion con random features puede recuperar calidad tras la cirugia mediante destilacion de conocimiento en dos etapas.

El checkpoint se entrena sobre WikiText-2 (`Salesforce/wikitext`, split de validacion) y alcanza una perplejidad de 261,94 en validacion, partiendo de una linea base post-cirugia de 21.824,58. La topologia de sustitucion es hibrida 3:1: 18 de las 24 capas usan `spectraformer_attention` y 6 capas retienen atencion cuadratica completa como anclas.

Es relevante ahora como muestra reproducible de ingenieria de atencion: demuestra que es posible intercambiar el mecanismo de atencion de un transformer pequeno sin reentrenar desde cero, usando solo 405 pasos de optimizacion (180,3 s) y 16,5 GB de VRAM pico. No obstante, la perplejidad final es muy superior a la de un Qwen2.5-0.5B intacto, por lo que debe interpretarse como un artefacto de investigacion, no como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atencion hibrida 3:1 (18/24 capas `spectraformer_attention`, 6/24 capas de atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23]) |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; hidden_size=896, 14 cabezas de query, 2 cabezas KV, head_dim=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento de destilacion uso seq_len=512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 124,03 MB); requiere cargar el modelo base Qwen2.5-0.5B y aplicar la cirugia de atencion antes de cargar los pesos |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atencion mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas de query, 2 cabezas KV, head_dim=64, hidden_size=896) con expansion automatica 7x de cabezas KV cuando es necesario y un contrato de bypass con una unica `o_proj`. La topologia es `hybrid_3_1`: se sustituyen 18 de las 24 capas por `spectraformer_attention` y se conservan 6 capas cuadraticas como anclas. El modulo `SpectraformerAttention` implementa atencion lineal exacta en tiempo lineal mediante kernelizacion con random features; soporta modo causal, bidireccional y cross-attention, pero no soporta GQA nativo ni RoPE (`supports_rope: N/A`).

El entrenamiento consiste en destilacion de conocimiento en dos etapas sobre WikiText-2. La etapa 1 (alineamiento con backbone congelado) ejecuta 123 pasos (54,3 s) con `lm_head` desactivado y perdida de MSE y coseno por capa con peso 0,25. La etapa 2 (destilacion de representacion multicapa) ejecuta 282 pasos (125,7 s) con peso 0,50. En total, 405 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con autocast FP16 y parametros maestros del estudiante en FP32, alcanzando 16.513 MB de VRAM pico. La perplejidad causal pasa de 21.824,58 (post-cirugia, zero-shot) a 261,94 tras la destilacion.

## Capacidades

- Generacion de texto autoregresiva causal en ingles (pipeline `text-generation`).
- Atencion causal, bidireccional y cross-attention a nivel de modulo (`SpectraformerAttention`).
- Recuperacion parcial de la distribucion del modelo base mediante destilacion de representaciones ocultas por capa.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta modo de razonamiento extendido (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en atencion subcuadratica: sirve como banco de pruebas reproducible para medir el coste de calidad de sustituir atencion cuadratica por `spectraformer_attention` en un transformer pequeno, comparando perplejidad antes y despues de la destilacion.
- Validacion de la herramienta NeuralOps: permite probar el flujo `apply_qwen_attention_surgery` y la API `load_surgeried_model` sobre un checkpoint real de 0,5B con pesos de atencion de 124 MB.
- Experimentos de destilacion de conocimiento: la telemetria de dos etapas (alineamiento con backbone congelado y destilacion multicapa) es un ejemplo concreto para disenar pipelines de recuperacion tras modificar bloques internos.
- Prototipado de inferencia de bajo coste en GPU consumer: el modelo base de 0,5B y el checkpoint en FP16 caben en GPUs de gama media, lo que permite iterar rapido en entornos de investigacion.
- Estudio de topologias hibridas de atencion: la configuracion 3:1 con anclas cuadraticas en indices concretos permite analizar el equilibrio entre coste computacional y calidad de representacion.
- Benchmarking de perplejidad en WikiText-2: util como referencia comparativa para otros checkpoints del "attention zoo" que sigan el mismo protocolo de evaluacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplejidad | 261,94 |

Metricas de entrenamiento reportadas por el autor:

| Etapa | Pasos | Tiempo | Perplejidad |
|---|---|---|---|
| Stage 0 (post-cirugia, zero-shot) | - | - | 21.824,58 |
| Stage 1 (alineamiento, backbone congelado) | 123 | 54,3 s | no disponible |
| Stage 2 (destilacion multicapa) | 282 | 125,7 s | 261,94 (final) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el checkpoint de atencion anade 124,03 MB. La carga completa con tokenizer y overhead de runtime se situa en torno a 2-3 GB, aunque no se proporciona una cifra oficial de inferencia.
- VRAM durante el entrenamiento de destilacion: 16.513 MB pico (FP16 autocast con parametros maestros FP32), segun el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para reproducir el entrenamiento se necesita una GPU de 16 GB o superior (por ejemplo, RTX 4080/4090, A100 o H100).
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: la model card documenta carga via `transformers` + `safetensors` con `apply_qwen_attention_surgery`, y via `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no esta disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-spectraformer-attention-wikitext2 | 0,5B | no disponible | 261,94 (validation) | MIT | Hugging Face, pesos de atencion safetensors |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Otros checkpoints del NeuralOps Attention Zoo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de perplejidad del modelo base Qwen2.5-0.5B ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible cuantificar la degradacion relativa.

## Limitaciones y advertencias

- La perplejidad final (261,94) es muy alta para un modelo de 0,5B, lo que indica una degradacion sustancial respecto al modelo base; no es apto para uso en produccion sin validacion adicional.
- El modulo `SpectraformerAttention` no soporta GQA nativo ni RoPE, lo que puede afectar a la calidad de las representaciones posicionales.
- El modelo solo declara soporte de ingles.
- Riesgo elevado de alucinacion y de generacion incoherente por la perdida de calidad tras la cirugia y la destilacion limitada (405 pasos).
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- Los pesos publicados son solo de atencion (`attention_weights.safetensors`); es obligatorio cargar el modelo base y aplicar la cirugia antes de la inferencia, lo que anade fragilidad al despliegue.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- No hay informacion sobre sesgos, datos de entrenamiento mas alla de WikiText-2 ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-spectraformer-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
