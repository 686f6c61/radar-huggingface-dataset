# Vignesh6902/minillm-30m-tinystories

## Resumen

`minillm-30m-tinystories` es un modelo de lenguaje decoder-only de tipo Transformer, desarrollado desde cero en PyTorch puro por el usuario Vignesh6902 (repositorio de codigo: `vignesh277/mini-llm`). Con 26,7 millones de parametros tecnicos (30,9 millones contando pesos completos segun los metadatos del Hub), su proposito es educativo e investigador: demostrar de extremo a extremo el ciclo completo de ingenieria de un LLM moderno (pretraining con enfriamiento WSD, SFT con formato de asistente y evaluacion) sobre una unica GPU de Google Colab.

El modelo fue preentrenado con el corpus TinyStories (65,5 millones de tokens, generado sinteticamente por GPT-3.5/GPT-4) y ajustado mediante SFT con OpenAssistant/oasst2 durante 2 epocas y 640 pasos. Emplea una arquitectura contemporanea compacta: Pre-RMSNorm, QK-Norm por cabeza, RoPE, Grouped-Query Attention (8 cabezas de consulta y 2 de clave/valor), atencion con SDPA/FlashAttention, SwiGLU sin sesgos y embeddings compartidos con vocabulario de 8192 tokens y longitud de contexto de 1024.

Su relevancia es acotada pero clara: sirve como referencia reproducible y barata para estudiar dinamicas de entrenamiento, efectos del SFT y comportamiento de decodificacion en modelos pequenos. No es un modelo apto para produccion, razonamiento fiable ni conocimiento factual, como advierte explicitamente su propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Pre-RMSNorm, QK-Norm por cabeza, RoPE, Grouped-Query Attention (8Q/2KV), SDPA/FlashAttention y SwiGLU sin sesgos |
| Parametros totales | 26.748.416 segun model card; 30.942.720 segun metadatos de pesos completos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_seq_len=1024`) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponibles (el corpus TinyStories es predominantemente ingles; no se declara soporte multilingue) |
| Licencia | Apache-2.0 para los pesos; codigo bajo MIT |
| Formato de pesos | `model.pt` en bfloat16, solo pesos (estados del optimizador eliminados); repo en safetensors segun metadatos |

## Arquitectura y entrenamiento

El modelo sigue el diseno de un Transformer decoder-only moderno pero minimizado: normalizacion Pre-RMSNorm, normalizacion de consultas y claves por cabeza (QK-Norm) para estabilizar el entrenamiento, embeddings posicionales rotatorios (RoPE), atencion de grupos de consulta con 8 cabezas Q y 2 KV que reduce el coste de inferencia, kernels SDPA/FlashAttention, capas feed-forward SwiGLU sin terminos de sesgo y pesos de embedding compartidos entre entrada y salida con un vocabulario de 8192 tokens.

El preentrenamiento se realizo sobre `roneneldan/TinyStories` (65,5 millones de tokens, licencia CDLA-Sharing-1.0), con un esquema de enfriamiento WSD (warmup-stable-decay) que alcanzo una validacion de 0,576 bits por byte (BPB) medidos en UTF-8 exacto. Posteriormente se aplico SFT sobre `OpenAssistant/oasst2` (licencia Apache-2.0) durante 2 epocas y 640 pasos, lo que dota al modelo de un formato conversacional de asistente rudimentario. No se documenta el uso de RLHF ni DPO, ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto narrativo corto en estilo TinyStories (cuentos simples en ingles).
- Formato conversacional basico de asistente tras el SFT con oasst2.
- Continuacion de prompts con coherencia local limitada al contexto de 1024 tokens.
- No dispone de razonamiento fiable, aritmetica ni conocimiento factual, segun admite la propia model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es en su mayoria ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Docencia y laboratorio de ingenieria de LLM: el modelo permite reproducir en una sola GPU de Colab todo el pipeline (tokenizacion, pretraining con WSD, SFT, evaluacion con BPB) para ensenar las dinamicas de entrenamiento de un Transformer moderno sin coste de computo relevante.
- Validacion de infraestructura de tokenizacion y decodificacion: util para probar implementaciones propias de sampling (temperatura, top-p, penalizacion de repeticion) con un checkpoint de 30M de parametros que cabe en CPU.
- Experimentos de investigacion sobre efectos del SFT: comparar el checkpoint preentrenado (no publicado) frente al ajustado en tareas de formato conversacional ayuda a aislar el impacto de 640 pasos de SFT en un corpus pequeno.
- Pruebas de cuantizacion y despliegue en entornos embebidos: por su tamano, es candidato para validar flujos de conversion a GGUF o cuantizacion a 8 y 4 bits en placas de bajo consumo, aunque no existen pesos cuantizados oficiales.
- Generacion de cuentos infantiles sinteticos para aumento de datos o tests de pipelines de texto: la naturaleza de TinyStories lo hace adecuado como generador de narrativas simples en ingles para pruebas automatizadas.
- Estudio de degradacion por repeticion en decodificacion greedy: la propia model card advierte de bucles con `temperature=0`, por lo que sirve como caso de estudio de estrategias de mitigacion (top-p, penalizacion de repeticion).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Validacion BPB (pretraining) | 0,576 bits/byte | Exacto en UTF-8, segun model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en bfloat16 (aproximadamente 62 MB de pesos para 30,9 millones de parametros); menos aun si se cuantiza a 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer, incluida CPU; el modelo fue entrenado en una unica GPU de Google Colab, lo que confirma requisitos minimos.
- Cabe en GPU consumer: si, en cualquier tarjeta actual (RTX 3060, RTX 4090, incluso iGPU) y en CPU sin problema.
- Opciones de despliegue: inferencia desde el repositorio de codigo con el script `scripts/chat.py` (PyTorch). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay versiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de pretraining | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minillm-30m-tinystories | 26,7M (26,7M) | 1024 | TinyStories (65,5M tokens) | Apache-2.0 (pesos), MIT (codigo) | Hugging Face y GitHub |
| TinyStories-1M / 33M (Eldan & Li) | 1M-33M | 512-1024 | TinyStories | CDLA-Sharing-1.0 | Hugging Face (roneneldan) |
| Modelos GPT-2 small (referencia) | 124M | 1024 | WebText | MIT | Hugging Face |

La comparacion directa con los modelos TinyStories de referencia es la mas pertinente: comparten corpus y escala, y este checkpoint anade SFT conversacional. Frente a GPT-2 small es tres veces mas pequeno y de proposito educativo, sin datos factuales comparables. No se dispone de benchmarks comparativos oficiales entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente, pero el corpus TinyStories es sintetico y en ingles, con sesgos propios del generador GPT-3.5/GPT-4.
- Riesgo de alucinacion: alto; la model card indica que el modelo no es fiable a nivel factual y no realiza razonamiento ni aritmetica de forma fiable.
- Limitacion de contexto: 1024 tokens, insuficiente para conversaciones o documentos largos.
- Idioma: predominantemente ingles; no se declara soporte multilingue.
- Repeticion: la decodificacion greedy (`temperature=0`) puede entrar en bucles; se recomienda `temperature=0.7`, `top_p=0.9` y `repetition_penalty=1.1-1.2`.
- Restricciones de licencia: pesos bajo Apache-2.0 y codigo bajo MIT, ambos permisivos para uso comercial; el dataset TinyStories (CDLA-Sharing-1.0) no fue redistribuido y su clausula 3.5 no restringe publicar modelos entrenados. oasst2 es Apache-2.0. No obstante, la model card desaconseja explicitamente su uso en produccion o tareas de alto riesgo.
- Proposito educativo: es un checkpoint de investigacion pequeno; cualquier uso mas alla de experimentos o docencia debe evaluarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Vignesh6902/minillm-30m-tinystories
- Repositorio de codigo: https://github.com/vignesh277/mini-llm
- Ledger de licencias de datos: https://github.com/vignesh277/mini-llm/blob/main/DATA_LICENSES.md
- Dataset de pretraining: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset de SFT: https://huggingface.co/datasets/OpenAssistant/oasst2
- Paper TinyStories (Eldan & Li, 2023): https://arxiv.org/abs/2305.07759
