# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.4 es un fine-tune experimental del modelo Llama-3.2-3B-Instruct de Meta, publicado por el grupo de investigacion sympo-paper como artefacto reproducible del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo parte del checkpoint SFT intermedio `Llama-3.2-3B-Instruct-Alpaca-SFT` y aplica una fase de optimizacion de preferencias con DPO sobre los datos de comparacion de Alpaca (GPT-4-LLM), en un escenario controlado en el que el 40 % de las etiquetas de preferencia fueron invertidas aleatoriamente.

El objetivo no es ofrecer un asistente conversacional de proposito general, sino servir como referencia empirica para estudiar la robustez de metodos de optimizacion de politicas (DPO frente a variantes con perdidas simetricas como SymPO) bajo ruido de etiquetas. Su relevancia radica en que permite reproducir y auditar los resultados del paper, comparando directamente el comportamiento del modelo entrenado con DPO estandar frente a las variantes simetricas sobre el mismo conjunto de datos y la misma semilla.

Arquitectonicamente es un transformer decoder-only de 3.212.749.824 parametros con la configuracion estandar de Llama 3.2 3B, contexto de 128.000 tokens en la familia original y pesos en safetensors en bfloat16. El repositorio ocupa 6,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la familia Llama 3.2 3B soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior via llama.cpp, GPTQ, AWQ, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers) |

Hiperparametros de entrenamiento declarados en la model card:

| Parametro | Valor |
|---|---|
| Metodo | DPO |
| Beta | 0,1 |
| Ruido de etiquetas | 40 % de los pares: chosen y rejected intercambiados con probabilidad 0,4 (seed 0) |
| Datos | Alpaca comparison data de GPT-4-LLM (`comparison_data_v2.json`), 2.000 prompts reservados como test |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Max length / max prompt length | 512 / 256 |
| Precision | bfloat16 |
| Seed | 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 3B de Meta: transformer decoder-only con atencion agrupada por consultas (GQA), RoPE y tokenizador Llama 3, con la plantilla de chat original preservada. Sobre el checkpoint SFT `Llama-3.2-3B-Instruct-Alpaca-SFT` se aplica una unica epoca de DPO con beta 0,1 sobre pares de preferencia construidos a partir de las respuestas de tres modelos a cada instruccion de Alpaca, puntuadas por GPT-4; la respuesta mejor y la peor forman el par y los empates se descartan.

La innovacion metodologica no reside en el modelo sino en el protocolo experimental: el 40 % de los pares de entrenamiento tienen las etiquetas chosen/rejected intercambiadas de forma independiente con probabilidad 0,4 y semilla 0, lo que permite medir el degradado inducido por ruido de preferencias y comparar DPO con perdidas simetricas propuestas en el articulo. El entrenamiento se realizo en bfloat16 con batch 64, learning rate 5e-6, 150 pasos de warmup y longitud maxima 512 (prompt maximo 256), lo que limita las muestras a conversaciones cortas.

## Capacidades

- Generacion de texto conversacional en formato chat Llama 3 (la plantilla de chat se mantiene en el tokenizador).
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct y del SFT intermedio sobre Alpaca.
- Generacion de codigo basica, propia de la familia Llama 3.2 3B.
- Capacidad multilingue limitada, heredada del modelo base; no se declara lista de idiomas en la model card.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.
- No dispone de vision ni audio: es un modelo exclusivamente de texto.
- Uso principal como checkpoint de investigacion para evaluar robustez frente a ruido de etiquetas en DPO.

## Casos de uso

- Reproduccion de experimentos del paper SymPO: cargar el checkpoint con el codigo `nissymori/SymPO` (`python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.4 ...`) para replicar las curvas de rendimiento con 40 % de ruido de etiquetas y comparar frente a variantes con perdida simetrica.
- Analisis de robustez de DPO: usar este modelo como linea base "DPO con ruido" y contrastarlo con el mismo entrenamiento sin ruido o con perdidas simetricas, midiendo la degradacion en tareas de instruccion del split de test de 2.000 prompts.
- Investigacion academica sobre optimizacion de politicas: servir de punto de partida para estudiar como el ruido en preferencias afecta a la alineacion de modelos de 3B y disenar metodos de mitigacion.
- Evaluacion comparativa de checkpoints intermedios: al existir el checkpoint SFT `Llama-3.2-3B-Instruct-Alpaca-SFT` como base, permite aislar el efecto de la fase DPO frente a la fase SFT en benchmarks de instruccion.
- Docencia y formacion en RLHF/DPO: ejemplo reproducible y de bajo coste computacional (3B, una epoca, 512 tokens) para ilustrar el pipeline completo de preferencias, incluido el ruido de etiquetas.
- Pruebas de pipelines de transformers y TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en infraestructura estandar de inferencia para validar integraciones antes de usar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos cortos.
- Cuantizacion a 8 bits: aproximadamente 3,5-4 GB de pesos, apto para GPUs de 8 GB.
- Cuantizacion a 4 bits (GGUF Q4, AWQ, GPTQ): aproximadamente 2-2,5 GB de pesos, cabe en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 4070).
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A10G para servir con vLLM o TGI con lotes grandes; RTX 4090 para desarrollo y prototipado.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo documentado), Text Generation Inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.4 | 3,21B | no disponible (familia: 128k) | DPO con 40 % ruido de etiquetas | Llama 3.2 Community License | Hugging Face, 0 descargas |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | no disponible (familia: 128k) | SFT sobre Alpaca | Llama 3.2 Community License | Hugging Face (checkpoint base) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | SFT + RLHF de Meta | Llama 3.2 Community License | Hugging Face (modelo base) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico entre estos checkpoints en la informacion proporcionada. La comparativa se limita a parametros, metodo de entrenamiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo fue entrenado deliberadamente con un 40 % de etiquetas de preferencia invertidas; su calidad de alineacion es previsiblemente inferior a la del modelo base y no debe usarse como asistente de produccion sin evaluacion previa.
- Riesgo de alucinacion y de respuestas incoherentes heredado de un modelo de 3B y acentuado por el ruido de entrenamiento.
- La longitud maxima de entrenamiento fue de 512 tokens (prompt maximo 256), por lo que el comportamiento en contextos largos no esta validado aunque la arquitectura lo soporte.
- No se declara lista de idiomas soportados; el soporte multilingue es incierto y depende del modelo base.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial, obligaciones de atribucion y sujecion a la Acceptable Use Policy de Meta; es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de cualquier despliegue.
- Modelo de investigacion con 0 descargas y 0 likes: no existe validacion comunitaria ni mantenimiento documentado.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines que dependan de esas capacidades.
- El tokenizador conserva la plantilla de chat Llama 3; usarlo sin esa plantilla puede degradar la calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-DPO-noise0.4
- Checkpoint SFT base: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo SymPO: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
