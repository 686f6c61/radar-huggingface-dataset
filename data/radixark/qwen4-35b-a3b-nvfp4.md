# RadixArk/Qwen4-35B-A3B-NVFP4

## Resumen

RadixArk/Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, producido por RadixArk mediante NVIDIA Model Optimizer (v0.48.0). No se trata de un modelo entrenado desde cero, sino de una derivacion que aplica cuantizacion NVFP4 W4A4 a los expertos enrutados y FP8-E4M3 al embedding n-gram PLE, manteniendo el resto de componentes en BF16 nativo byte a byte. El objetivo es reducir el coste de despliegue de un MoE multimodal de 35B parametros (~3B activos por token) sin degradar de forma apreciable el rendimiento.

La arquitectura subyacente es un transformer hibrido con atencion dispersa y mezcla de expertos: 40 capas que combinan Gated DeltaNet (atencion lineal) y Qwen Sparse Attention (atencion completa), 256 expertos enrutados por capa con top-8 mas un experto compartido, hiper-conexiones residuales de 4 flujos y un encoder de vision de 27 bloques. El contexto nativo alcanza 1.048.576 tokens, lo que lo situa en la categoria de modelos de contexto largo con capacidades nativas de imagen y video.

La relevancia de este checkpoint es practica: reduce el peso de 113,6 GB (33 shards) a 46,9 GB (11 shards), lo que permite servir el modelo en configuraciones de dos GPU Blackwell (validado en GB300 con SGLang y decodificacion especulativa NEXTN). La licencia Apache 2.0 facilita su uso comercial, y la retencion del MTP en BF16 permite aprovechar la decodificacion especulativa sin configuracion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 30 capas Gated DeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention (atencion completa); MoE con 256 expertos enrutados (top-8) + 1 experto compartido por capa; multimodal nativo (vision y video) |
| Parametros totales | 56.823.261.843 (35B del LM + ~20B de embedding n-gram PLE + 2B de MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (group size 16) en expertos enrutados; FP8-E4M3 en embedding n-gram PLE; resto en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion: de las 40 capas del LM, 30 usan Gated DeltaNet (atencion lineal con estado recurrente) y 10 usan Qwen Sparse Attention (atencion completa con indexer disperso). Cada capa MoE contiene 256 expertos enrutados con activacion top-8 mas un experto compartido. Incorpora hiper-conexiones residuales de 4 flujos con rango de cuello de botella 256, un embedding n-gram PLE de 128 shards (10 millones de bigramas y trigramas en la capa 2) y una capa MTP/NextN nativa para decodificacion especulativa. El encoder de vision consta de 27 bloques.

RadixArk no entreno ni ajusto este checkpoint; la informacion de entrenamiento se hereda del modelo base Qwen4-35B-A3B. La cuantizacion se realizo con NVIDIA Model Optimizer (commit 56e8d564, v0.48.0) sobre 512 muestras de calibracion empaquetadas con zero-padding a longitud 2.048, extraidas de nvidia/Nemotron-Post-Training-Dataset-v3, usando calibracion local_hessian y propagacion QDQ por capas. Se cuantizaron 30.720 entradas lineales correspondientes a los expertos enrutados de las 40 capas MoE, con escalas de bloque FP8-E4M3 y escalas de activacion estaticas por tensor. Los 1.258 tensores restantes (atencion, hiper-conexiones, expertos compartidos, routers, normas, embeddings de tokens, lm_head, encoder de vision y los 31 tensores MTP/NextN) se conservan en BF16. La KV cache no se cuantiza.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking y parametros de muestreo recomendados (temperature=1.0, top_p=0.95, top_k=20).
- Razonamiento matematico: resultados en GSM8K y AIME 2025 en modo thinking.
- Codigo y tareas de terminal: evaluado en Terminal-Bench 2.1 con mini-swe-agent.
- Tool calling y function calling: incluye parser `qwen4` para tool calls en SGLang.
- Flujos agenticos: soporte de razonamiento multi-paso y `reasoning_effort="high"`.
- Capacidades multimodales nativas: entrada de texto, imagen y video (pipeline image-text-to-text).
- Contexto largo: hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa: la capa MTP/NextN se conserva en BF16, por lo que NEXTN funciona sin configuracion adicional.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1 millon de tokens, lo que permite mantener historial completo de interacciones y documentacion de producto sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling y parser `qwen4`, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y ejecucion de tareas de terminal mediante agentes como mini-swe-agent.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada, con razonamiento en modo thinking para extraccion de conclusiones.
- Agentes autonomos de terminal: evaluado en Terminal-Bench 2.1, es adecuado para tareas de automatizacion de sistema, depuracion y ejecucion de comandos en entornos controlados.
- Procesamiento multimodal de video e imagen: el encoder de vision de 27 bloques permite describir, resumir o extraer informacion de contenido visual en aplicaciones de monitorizacion, accesibilidad o analisis de medios.
- Razonamiento matematico y cientifico: los resultados en GSM8K (98,5%) y AIME 2025 (88,33%) lo hacen util para tutoria automatizada, verificacion de calculos y generacion de problemas resueltos.
- Despliegue de bajo coste en Blackwell: la cuantizacion NVFP4 reduce el peso a 46,9 GB, lo que permite servir el modelo en 2 GPU GB300 con SGLang y decodificacion especulativa, abaratando el coste por token frente al BF16.

## Benchmarks y rendimiento

Resultados del checkpoint NVFP4 en 2 GPU NVIDIA GB300 con SGLang (TP=2, NEXTN 3/1/4):

| Benchmark | Protocolo | NVFP4 | Referencia BF16 |
|---|---|---:|---:|
| GSM8K | Subconjunto de 200 ejemplos, thinking mode, max_tokens=16384, temperature=0.0 | 98,5% (197/200) | 99,0% (198/200) |
| AIME 2025 | 30 problemas x 2 rollouts, thinking mode, max_tokens=32768, temperature=0.6 | 88,33% (53/60) | 88,33% (53/60) |
| Terminal-Bench 2.1 | 89 tareas, mini-swe-agent 2.4.6, pass@1, max_tokens=131072, temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=high | no disponible (resultado truncado en la model card) | no disponible |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 46,9 GB en NVFP4; se necesita al menos esa cantidad mas overhead de KV cache y activaciones. La configuracion validada usa 2 GPU GB300 con TP=2.
- GPU recomendadas: NVIDIA Blackwell (GB300 validado). La model card indica compatibilidad con microarquitectura Blackwell; no se menciona soporte para Hopper o anteriores.
- GPU de consumo: no disponible; la cuantizacion NVFP4 y el backend SGLang con flashinfer estan orientados a hardware Blackwell de centro de datos, no se documenta funcionamiento en RTX 4090 u otras consumer.
- Opciones de despliegue: SGLang (unico runtime soportado segun la model card), con flags `--qsa-indexer-dtype fp8_e4m3`, `--linear-attn-prefill-backend flashinfer`, `--linear-attn-decode-backend flashinfer`, `--mamba-ssm-dtype bfloat16`, `--speculative-algorithm NEXTN`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no publica metricas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|---|
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B (35B LM) | ~3B | 1.048.576 | NVFP4 W4A4 + FP8 PLE | Apache 2.0 | Blackwell (GB300) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B LM | ~3B | 1.048.576 | BF16 nativo | Apache 2.0 | no disponible |
| Alternativas de otro fabricante | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base BF16, del que este checkpoint es derivado: misma arquitectura y contexto, pero con peso reducido de 113,6 GB a 46,9 GB y rendimiento casi identico en GSM8K (-0,5 puntos) e identico en AIME 2025. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos, y se remite a la model card del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de gran escala, presenta riesgo inherente de alucinacion, especialmente en modo thinking con temperature alta.
- Limitaciones de contexto o idioma: el contexto maximo es de 1.048.576 tokens, pero no se documentan los idiomas soportados ni el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado, se deben respetar los terminos del modelo base Qwen4-35B-A3B y las licencias de las herramientas de cuantizacion (NVIDIA Model Optimizer).
- Dependencia de hardware: solo validado en NVIDIA Blackwell (GB300) y solo con SGLang; no hay soporte documentado para otras GPU ni otros runtimes, lo que limita la portabilidad.
- La KV cache no esta cuantizada, por lo que el ahorro de memoria en contextos largos es menor que el del peso del modelo.
- El resultado de Terminal-Bench 2.1 aparece truncado en la model card, por lo que no se puede verificar el rendimiento en tareas agenticas de terminal.
- Al ser un checkpoint cuantizado, puede presentar degradacion en tareas no evaluadas (multilingue, vision, tool calling complejo) que no se midieron en la evaluacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de Qwen4 en SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
