# primitive-ai/MiniCPM5-15B-A2.5B-mixed-NVFP4-FP8

## Resumen

MiniCPM5-15B-A2.5B-mixed-NVFP4-FP8 es una cuantizacion mixta del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por primitive-ai. Se trata de un transformer MoE de 15B parametros totales y 2.5B activos, con 28 capas, atencion con 32 cabezas de consulta y 2 de clave/valor, una primera capa densa y 27 capas MoE con 160 expertos enrutados (top-16) mas un experto compartido. El build reduce el peso de 30,01 GB en BF16 a 9,61 GB, lo que permite servir el modelo en una sola GPU de 96 GB con un pool KV mucho mayor.

La innovacion del build es la mezcla de precisiones: los expertos enrutados se almacenan en NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32) con activaciones tambien NVFP4, mientras que las proyecciones de atencion, los expertos compartidos y la capa densa 0 usan FP8 (pesos por canal, activaciones dinamicas por token). Routers, normas, embeddings y LM head se mantienen en BF16, byte a byte identicos al release original.

Es relevante ahora porque permite desplegar un MoE de 15B en hardware consumer de gama alta o en una sola GPU profesional, con un drift medido de +49,06e-3 nats por token respecto a BF16 y una tasa de coincidencia top-1 del 92,9 %, a cambio de casi triplicar el throughput en concurrencia (1461 tok/s frente a 884 del BF16). El checkpoint usa el formato compressed-tensors y esta pensado para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe): 28 capas, atencion con 32 cabezas Q y 2 KV, primera capa densa, 27 capas MoE con 160 expertos enrutados (top-16) y 1 experto compartido |
| Parametros totales | 15B (8.207.784.160 segun safetensors del repo cuantizado) |
| Parametros activos | 2.5B |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, W4A4), FP8 (atencion, expertos compartidos, capa densa 0), BF16 (routers, normas, embeddings, LM head) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (quantization_config en config.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion con puerta (gated attention), 32 cabezas de consulta y 2 de clave/valor, una capa inicial densa seguida de 27 capas MoE. Cada capa MoE contiene 160 expertos enrutados con activacion top-16 mas un experto compartido. Los parametros totales son 15B y los activos 2.5B, lo que reduce el coste computacional por token manteniendo la capacidad del modelo.

Este repositorio no entrena el modelo: es una cuantizacion post-entrenamiento del release openbmb. Los expertos enrutados se convierten a NVFP4 con pesos E2M1, escala E4M3 por cada 16 valores y una escala global FP32; las proyecciones de atencion, los expertos compartidos y la capa densa 0 pasan a FP8 con pesos por canal y activaciones dinamicas por token. Los routers, normas, embeddings y LM head se conservan en BF16 sin modificar. Cada experto comparte una escala global entre las proyecciones gate y up porque vLLM fusiona ambas. El soporte de MiniCPM5-15B-A2.5B se incorporo a vLLM main el 29 y 30 de noviembre de 2026 (PRs #69127 y #69128). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO en el material proporcionado.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Modo de razonamiento (thinking mode) activable mediante `chat_template_kwargs: {"enable_thinking": true}`; el parser de razonamiento recomendado en vLLM es `qwen3`.
- Tool calling / function calling, con parser dedicado `minicpm5` y soporte de `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso como agente, segun la suite de tool-calling medida (200 items).
- Capacidad de abstenerse cuando no sabe (metrica "abstain" de 58,3 en la suite de evaluacion).
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto; en una GPU de 96 GB el pool KV de este build admite 2.850.816 tokens, lo que permite muchas sesiones concurrentes en un solo servidor.
- Agentes con tool calling en produccion: el parser `minicpm5` y `--enable-auto-tool-choice` de vLLM permiten integrar el modelo en pipelines de agentes que invocan APIs externas, con una puntuacion de tool calls de 75,0 en la suite de 200 items.
- Generacion de codigo y razonamiento asistido: el modo thinking con presupuesto de 16.384 tokens y temperatura 1,0 / top_p 0,95 es adecuado para tareas de razonamiento paso a paso.
- Despliegue en una sola GPU profesional: con 9,61 GB de pesos cabe en una RTX PRO 6000 Blackwell (96 GB) o en GPUs consumer de 24 GB o mas, dejando espacio para el pool KV y el resto del stack.
- Servicio de alto throughput: 1461 tok/s a concurrencia 32 y 218,2 tok/s en un solo stream en una RTX PRO 6000 Blackwell, adecuado para backends de chat con muchas peticiones simultaneas.
- Clasificacion y extraccion de informacion con contexto largo: la ventana de 32.768 tokens permite procesar documentos extensos en una sola pasada sin trocear.
- Evaluacion de modelos cuantizados: el build sirve como referencia para comparar drift y throughput frente a BF16 y FP8 en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), con thinking activado, temperatura 0,6 / top_p 0,95 / top_k 20, presupuesto de 16.384 tokens y concurrencia 32. La precision procede de una suite de conocimiento de 1.170 items y una suite de tool calling de 200 items. El drift es el exceso de log-verosimilitud negativa por token sobre 400 trazas de razonamiento generadas por el BF16.

| Build | Formato | Tamano | Drift (x10^-3 nats/token) | Coincidencia top-1 | Conocimiento | Tool calls | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B BF16 (openbmb) | BF16 | 30,01 GB | 0 (referencia) | 100 % | 84,8 | 73,8 | 56,7 | 98,6 % | 159,3 | 884 |
| MiniCPM5-15B-A2.5B-FP8 | FP8 W8A8 | 15,60 GB | +20,90 | 94,8 % | 84,7 | 76,0 | 60,0 | 98,5 % | 216,2 | 1215 |
| Este repo | NVFP4 W4A4 expertos + FP8 resto | 9,61 GB | +49,06 | 92,9 % | 85,3 | 75,0 | 58,3 | 98,0 % | 218,2 | 1461 |

El error estandar del drift sobre trazas es de 1,35 para este build. La medicion de tool calling es la media de tres ejecuciones por build; ejecuciones individuales del mismo build pueden diferir hasta 2,5 puntos en la puntuacion agrupada. La metrica de conocimiento es una sola ejecucion por build.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,61 GB de pesos; con contexto de 32.768 tokens y `--gpu-memory-utilization 0.92` en una GPU de 96 GB el pool KV admite 2.850.816 tokens.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB, hardware de referencia del autor); cualquier GPU con soporte de FP8 y NVFP4 en vLLM.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090/5090), aunque el throughput y el pool KV seran menores que en la tarjeta de 96 GB.
- Opciones de despliegue: vLLM (nightly posterior al 30 de noviembre de 2026, imprescindible para el soporte de MiniCPM5 y compressed-tensors); no se documenta soporte en llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 218,2 tok/s en un solo stream y 1461 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, con 8K de entrada y 512 de salida, sin prefix cache y dos semillas por celda.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (NVFP4/FP8) | 15B | 2,5B | 32.768 | 9,61 GB | Apache-2.0 | Hugging Face, vLLM nightly |
| MiniCPM5-15B-A2.5B BF16 | 15B | 2,5B | 32.768 | 30,01 GB | Apache-2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B-FP8 | 15B | 2,5B | 32.768 | 15,60 GB | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en el material proporcionado.

## Limitaciones y advertencias

- El drift respecto a BF16 es de +49,06e-3 nats por token y la coincidencia top-1 es del 92,9 %, por lo que un 7,1 % de las predicciones de siguiente token difieren del release original.
- Solo soporta ingles y chino; no se documentan otros idiomas.
- Riesgo de alucinacion inherente al modelo base; la metrica de abstencion es de 58,3, lo que indica que no siempre reconoce cuando no sabe.
- Requiere una version nightly de vLLM posterior al 30 de noviembre de 2026; versiones anteriores no cargaran el checkpoint.
- El soporte de NVFP4 depende del hardware; en GPUs sin esa capacidad el rendimiento puede degradarse o no estar disponible.
- Licencia Apache-2.0, que permite uso comercial, pero al ser una version modificada del modelo base conviene revisar los terminos del release original de openbmb.
- El checkpoint usa compressed-tensors; herramientas que no lean ese formato (llama.cpp, Ollama) no podran cargarlo directamente.
- Las metricas de tool calling tienen variabilidad de hasta 2,5 puntos entre ejecuciones del mismo build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/primitive-ai/MiniCPM5-15B-A2.5B-mixed-NVFP4-FP8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Build FP8 del mismo autor: https://huggingface.co/primitive-ai/MiniCPM5-15B-A2.5B-FP8
- Web del autor: https://primitive.com
- Mas modelos del autor: https://huggingface.co/primitive-ai
- PRs de soporte en vLLM: #69127 y #69128 (vLLM main, 29 y 30 de noviembre de 2026)
