# Xylolabs/Raon-1-nano-NVFP4

## Resumen

Raon-1-nano-NVFP4 es la version cuantizada en NVFP4 de Raon-1-nano, un modelo de lenguaje denso desarrollado por KRAFTON AI y publicado originalmente bajo licencia Apache-2.0. La cuantizacion la ha realizado Xylolabs mediante modelopt, generando pesos de 4 bits en formato NVFP4 (FP4 con escalas de bloque) que reducen el tamano del repositorio a 6,1 GB manteniendo un acuerdo Top-1 del 92,48 % en evaluacion W4A16 y del 88,36 % en W4A4.

El modelo base emplea una arquitectura hibrida densa de 24 capas que combina 18 capas de atencion lineal Raon Delta Attention (RDA) con 6 capas de Gated MLA. Cuenta con 3,1B de parametros totales (incluyendo una tabla de embeddings por capa de 1,5B) y 1,5B de parametros efectivos, con una ventana de contexto nativa de 262.144 tokens. Esta disenado para conversacion fiel, seguimiento de instrucciones y tool calling en coreano e ingles.

La relevancia de esta variante radica en que permite desplegar un modelo de 3,1B con contexto de 256K en GPUs con soporte de FP4 (Blackwell y posteriores) mediante vLLM, reduciendo el footprint de memoria a ~6 GB y habilitando casos de uso on-device y de servidor con requisitos de VRAM muy contenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido (18 capas RDA + 6 capas Gated MLA) |
| Parametros totales | 3,1B (incluye tabla de embeddings por capa de 1,5B) |
| Parametros activos | No aplica (modelo denso); 1,5B efectivos |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 dinamico) |
| Idiomas soportados | Coreano e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4, modelopt) |
| Tamano del repositorio | 6,1 GB |
| Capas | 24 |
| Hidden size | 1.536 |
| Cabezas de atencion | 16 (RDA) / 32 (Gated MLA) |
| Dimension de cabeza | 128 (RDA) / 192 QK y 128 V (Gated MLA) |
| FFN intermedio | 6.144 |
| Funcion de activacion | SwiGLU |
| Codificacion posicional | NoPE |
| Conexiones residuales | Raon-mHC con 4 streams |
| Embeddings | Tied (LM head comparte embedding de entrada) |

## Arquitectura y entrenamiento

Raon-1-nano utiliza una arquitectura densa hibrida con 24 capas: 18 capas de Raon Delta Attention (RDA) y 6 capas de Gated MLA. RDA es una atencion lineal con regla delta con compuertas de borrado y escritura separadas y estado recurrente de tamano fijo, lo que evita el crecimiento del KV cache en esas capas. Solo las 6 capas MLA mantienen KV cache, aproximadamente 7 KiB por token en BF16. Ademas, incorpora Raon-mHC, una variante optimizada de las manifold-constrained hyper-connections de DeepSeek con 4 streams, que reduce el coste computacional y acelera el entrenamiento. Cada capa dispone de una tabla de embeddings propia de 256 dimensiones por token que se usa tras el MLP para ajustar la salida.

El modelo no emplea codificacion posicional (NoPE), lo que junto al diseno hibrido permite extender el contexto de forma nativa hasta 262.144 tokens. Los embeddings de entrada y la LM head estan atados. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion NVFP4 la ha realizado Xylolabs con modelopt, generando pesos de 4 bits con escalas de bloque; se ofrecen dos modos de evaluacion, W4A16 (pesos 4 bits, activaciones 16 bits) y W4A4 dinamico.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Seguimiento de instrucciones y de contexto en conversaciones multi-turno.
- Tool calling / function calling dentro de conversaciones, orientado a tareas de oficina y control movil.
- Razonamiento multi-paso y uso de herramientas en flujos de agente.
- Ventana de contexto larga de 262.144 tokens nativa.
- Capacidades bilingues con especial fortaleza en coreano y un ingles solido.
- Despliegue on-device mediante formatos GGUF, MLX y LiteRT-LM (disponibles en el modelo base).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo coherencia en hilos extensos de soporte.
- Asistentes de oficina con tool calling: integrado en un agente que invoque funciones de calendario, correo o gestion documental, aprovechando su soporte nativo de function calling en conversacion.
- Control de dispositivos moviles por voz/texto: el modelo base esta orientado a control movil; la variante NVFP4 permite ejecutarlo en hardware con FP4 para reducir latencia y consumo.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos, informes o expedientes de hasta 256K tokens sin necesidad de chunking agresivo.
- Despliegue on-device en Apple silicon y edge: mediante los formatos GGUF, MLX y LiteRT-LM del modelo base, combinados con la cuantizacion NVFP4 para entornos con soporte FP4.
- Generacion de codigo asistida en entornos con restricciones de VRAM: el footprint de ~6 GB permite servir el modelo en GPUs consumer con soporte FP4 para tareas de autocompletado y generacion de scripts.
- Chatbot bilingue coreano-ingles para producto: el modelo lidera benchmarks de conversacion en coreano frente a modelos de tamano similar, segun la model card del modelo base.

## Benchmarks y rendimiento

La model card de la variante NVFP4 reporta metricas de fidelidad de cuantizacion (divergencia KL respecto al modelo base y acuerdo Top-1) sobre WikiText-2 (80x512), chat (30x512) y texto held-out (38x512):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,08 GB | 0,01735 | 0,03349 | 0,01909 | 0,02331 | 92,48 % |
| Xylolabs NVFP4 (W4A4) | 6,08 GB | 0,04936 | 0,07278 | 0,04369 | 0,05528 | 88,36 % |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada. La model card del modelo base menciona que Raon-1-nano lidera benchmarks de seguimiento de instrucciones, seguimiento de contexto y conversacion en coreano frente a modelos comparables de tamano similar, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,1 GB de pesos en NVFP4; con overhead de runtime y KV cache (unos 7 KiB por token en BF16 en las 6 capas MLA), el consumo real depende de la longitud de contexto. Para 256K tokens el KV cache puede suponer varios GB adicionales.
- GPU recomendadas: GPUs con soporte nativo de FP4 (Blackwell, B200/GB200 y posteriores) para aprovechar el formato NVFP4. En GPUs sin FP4 el modelo puede no ser ejecutable o requerir de-cuantizacion.
- Cabe en GPU consumer: si la GPU soporta FP4, el footprint de ~6 GB permite ejecutarlo en tarjetas consumer de gama alta con suficiente VRAM para el KV cache.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Raon-1-nano-NVFP4 --trust-remote-code`), segun la model card. Para el modelo base se mencionan GGUF, MLX y LiteRT-LM, pero no se confirma que estas variantes esten disponibles para la version NVFP4.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Raon-1-nano-NVFP4 (Xylolabs) | 3,1B totales / 1,5B efectivos | 262.144 tokens | Apache-2.0 | safetensors NVFP4, vLLM |
| Raon-1-nano (KRAFTON, base) | 3,1B totales / 1,5B efectivos | 262.144 tokens | Apache-2.0 | safetensors, GGUF, MLX, LiteRT-LM |
| Modelos densos de ~1,5B-3B de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La model card del modelo base afirma que Raon-1-nano supera a modelos abiertos de tamano similar en benchmarks de seguimiento de instrucciones, seguimiento de contexto y conversacion en coreano, pero no se identifican en la informacion proporcionada los modelos concretos de la comparativa ni sus cifras. No se dispone de datos de rendimiento de tarea para la variante NVFP4 que permitan una comparativa numerica con alternativas cuantizadas.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad respecto al modelo base: Mean KL de 0,02331 en W4A16 y 0,05528 en W4A4, con Top-1 del 92,48 % y 88,36 % respectivamente. En tareas sensibles a precision puede ser preferible el modelo base en BF16.
- El modo W4A4 dinamico degrada mas la fidelidad que W4A16; conviene evaluar ambos en el caso de uso concreto antes de desplegar.
- Requiere GPUs con soporte de FP4 para ejecutar el formato NVFP4; en hardware sin esa capacidad el modelo puede no ser utilizable directamente.
- El modelo esta entrenado en coreano e ingles; el rendimiento en castellano no esta documentado y no debe asumirse.
- No se detallan en la informacion disponible los datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos.
- Riesgo de alucinacion inherente a modelos de 1,5B efectivos; en tareas de alta precision factual conviene verificar las salidas.
- El KV cache de las capas MLA crece con el contexto (~7 KiB por token en BF16); con 262.144 tokens el consumo adicional de memoria es significativo y debe dimensionarse.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio para atribuciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face (variante NVFP4): https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pagina de KRAFTON AI: https://krafton.ai/en/
- Perfil de KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4/blob/main/accuracy-by-size.csv
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- X (Twitter) de KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- Paper referenciado en tags (arXiv:2605.28207): https://arxiv.org/abs/2605.28207
