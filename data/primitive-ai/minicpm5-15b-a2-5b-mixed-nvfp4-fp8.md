# primitive-ai/MiniCPM5-15B-A2.5B-mixed-NVFP4-FP8

## Resumen

MiniCPM5-15B-A2.5B-mixed-NVFP4-FP8 es una compilación cuantizada del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por primitive-ai. Se trata de un transformer MoE (mixture of experts) de 15.000 millones de parámetros totales y 2.500 millones activos, con 28 capas, atención con gated attention (32 cabezas de consulta y 2 de clave-valor), una primera capa densa y 27 capas MoE con 160 expertos enrutados (top 16) más un experto compartido por capa. La compilación reduce el peso de 30,01 GB en BF16 a 9,61 GB mediante cuantización mixta NVFP4/FP8.

El problema que resuelve es el coste de servir un MoE de 15B en producción: los expertos enrutados (las proyecciones gate, up y down de las 27 capas MoE) se almacenan en NVFP4 (E2M1, con una escala E4M3 por cada 16 valores y una escala global FP32) y sus activaciones también en NVFP4, mientras que las proyecciones de atención, los expertos compartidos y la MLP densa de la capa 0 se guardan en FP8 (pesos por canal, activaciones dinámicas por token). Routers, normas, embeddings y LM head permanecen en BF16, idénticos byte a byte a la versión original.

Es relevante porque permite ejecutar el modelo en una única GPU de 96 GB (RTX PRO 6000 Blackwell) con un checkpoint de menos de 10 GB y porque el soporte de MiniCPM5 aterrizó en vLLM main el 29 y 30 de noviembre de 2026 (PRs #69127 y #69128). El modelo está pensado para generación de texto conversacional con modo thinking, tool calling y despliegue vía vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) con gated attention |
| Parametros totales | 15B (8.207.784.160 según safetensors del checkpoint cuantizado) |
| Parametros activos | 2,5B |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | Mixta: NVFP4 W4A4 en expertos enrutados, FP8 W8A8 en atención, expertos compartidos y capa densa, BF16 en routers, normas, embeddings y LM head |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), repositorio de 9,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 28 capas con gated attention (32 cabezas de consulta, 2 cabezas KV), una capa densa inicial y 27 capas MoE con 160 expertos enrutados (top 16) y un experto compartido por capa. Esta compilación no reentrena ni modifica los pesos en BF16: aplica cuantización post-entrenamiento sobre el release de openbmb. Los expertos enrutados usan NVFP4 con formato E2M1, una escala E4M3 por cada 16 valores y una escala global FP32, con activaciones también en NVFP4; las proyecciones de atención, los expertos compartidos y la MLP densa de la capa 0 usan FP8 con pesos por canal y activaciones dinámicas por token.

La innovación técnica principal es la política de cuantización mixta: los módulos más sensibles (routers, normas, embeddings, LM head) se mantienen en BF16 sin alteración, y las proyecciones gate y up de cada experto comparten una única escala global porque vLLM las fusiona en tiempo de ejecución. El checkpoint usa el formato compressed-tensors, con `quantization_config` en `config.json`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Modo thinking (razonamiento explícito) activable mediante `chat_template_kwargs: {"enable_thinking": true/false}`; las trazas usan etiquetas think.
- Tool calling y function calling: el ejemplo de vLLM usa `--tool-call-parser minicpm5 --enable-auto-tool-choice`.
- Razonamiento multi-paso y uso en agentes, con un presupuesto de 16.384 tokens documentado en las mediciones.
- Capacidad de abstención (métrica "abstain" en la suite de evaluación del autor).
- No se documentan capacidades de visión ni audio en la información disponible.
- No se documentan capacidades de código o matemáticas de forma explícita en la model card.

## Casos de uso

- Servicio conversacional de bajo coste: el checkpoint de 9,61 GB permite desplegar un MoE de 15B con 2,5B activos en una sola GPU de 96 GB, reduciendo el coste por token frente al release BF16 de 30,01 GB.
- Agentes con tool calling: el parser `minicpm5` y `--enable-auto-tool-choice` de vLLM permiten integrar el modelo en flujos de agentes que invocan APIs externas, con presupuesto de razonamiento de 16.384 tokens.
- Asistentes bilingües inglés-chino: el modelo soporta ambos idiomas de forma nativa, adecuado para atención al cliente o documentación en entornos con esos dos idiomas.
- Razonamiento con modo thinking en producción: útil para tareas que requieren trazas de razonamiento verificables, con temperatura 1.0 y top_p 0.95 recomendados por openbmb.
- Generación de texto sin modo thinking para baja latencia: con temperatura 0.7, top_p 0.8, top_k 20 y presence_penalty 1.5, orientado a respuestas rápidas en chat.
- Despliegue en infraestructura con una sola RTX PRO 6000 Blackwell: el autor valida el checkpoint en esa GPU con `--gpu-memory-utilization 0.92`, lo que facilita entornos de desarrollo y staging con hardware consumer/prosumer de gama alta.
- Evaluación de la pérdida de calidad por cuantización: el repositorio incluye métricas de drift y top-1 agreement frente al BF16, útil para equipos que comparan builds cuantizados antes de adoptarlos.

## Benchmarks y rendimiento

La model card publica una tabla de medición con celdas marcadas como pendientes; no hay resultados numéricos de precisión ni throughput disponibles todavía.

| Build | Formato | Tamano | Drift (x10^-3 nats/token) | Top-1 agreement | Knowledge | Call | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B BF16 (openbmb) | BF16 | 30,01 GB | 0 (referencia) | 100% | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| FP8 | FP8 W8A8 | 15,60 GB | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| Este repositorio | NVFP4 W4A4 + FP8 | 9,61 GB | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

La metodología declarada usa una suite de conocimiento de 1.170 ítems y una suite de tool calling de 200 ítems, a temperatura 0.6, top_p 0.95, top_k 20, con thinking activado, presupuesto de 16.384 tokens y concurrencia 32, con corrección automática sin juez LLM. El drift se mide sobre 400 trazas de razonamiento generadas por el release BF16. El throughput se mide con 8K de entrada y 512 de salida en una sola tarjeta, sin prefix cache y dos semillas por celda. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 9,61 GB en disco; con overhead de KV cache y activaciones, el autor ejecuta con `--gpu-memory-utilization 0.92` en una GPU de 96 GB y contexto de 32.768 tokens.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), validada por el autor. No se documentan pruebas en A100, H100 ni RTX 4090 en la información disponible.
- GPU consumer: no hay confirmación de que quepa en GPUs consumer de 24 GB o 48 GB; el tamaño del checkpoint (9,61 GB) lo haría teóricamente posible, pero no está verificado en la model card.
- Opciones de despliegue: vLLM (nightly posterior al 30 de noviembre de 2026, imagen `vllm/vllm-openai:nightly-3d7020db2ea8e435eee38150c48bb758d9e34749`). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las celdas de tok/s @1 y tok/s @32 están pendientes en la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (primitive-ai) | 15B / 2,5B | 32.768 | NVFP4 + FP8, 9,61 GB | Apache-2.0 | Hugging Face, vLLM nightly |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B / 2,5B | no disponible | BF16, 30,01 GB | Apache-2.0 | Hugging Face |
| primitive-ai/MiniCPM5-15B-A2.5B-FP8 | 15B / 2,5B | no disponible | FP8 W8A8, 15,60 GB | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas builds en la información proporcionada; las tres comparten la misma arquitectura y licencia, y difieren únicamente en el esquema de cuantización y el tamaño del checkpoint.

## Limitaciones y advertencias

- Solo soporta inglés y chino de forma declarada; el rendimiento en otros idiomas no está documentado.
- No hay resultados de benchmarks publicados: las métricas de precisión, drift, top-1 agreement y throughput están pendientes, por lo que no se puede cuantificar la pérdida de calidad frente al BF16.
- La cuantización NVFP4 en expertos enrutados y FP8 en atención puede degradar tareas sensibles a precisión numérica; el autor no publica aún la comparación.
- Requiere una versión nightly de vLLM posterior al 30 de noviembre de 2026; no funciona con builds estables anteriores.
- El contexto máximo documentado en el ejemplo es de 32.768 tokens; no se confirma una ventana mayor.
- Riesgo de alucinación inherente a los modelos generativos; el autor incluye una métrica de abstención, pero su valor está pendiente.
- Licencia Apache-2.0 permite uso comercial, pero al ser una versión modificada del modelo base, conviene revisar los términos del release original de openbmb.
- El checkpoint está pensado para vLLM; no hay soporte documentado en llama.cpp, Ollama u otros runners.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/MiniCPM5-15B-A2.5B-mixed-NVFP4-FP8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Build FP8 del mismo autor: https://huggingface.co/primitive-ai/MiniCPM5-15B-A2.5B-FP8
- Perfil del autor: https://huggingface.co/primitive-ai
- Web del autor: https://primitive.com
- PR de soporte en vLLM: #69127 y #69128 (vLLM main, 29 y 30 de noviembre de 2026)
