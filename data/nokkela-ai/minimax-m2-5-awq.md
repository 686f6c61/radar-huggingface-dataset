# nokkela-ai/MiniMax-M2.5-AWQ

## Resumen

MiniMax-M2.5-AWQ es una cuantización de 4 bits del modelo MiniMax-M2.5, desarrollada originalmente por MiniMax-AI y cuantizada por QuantTrio (republicada en este repositorio por nokkela-ai como fork independiente). Se trata de un modelo de generación de texto de gran escala, con aproximadamente 228.700 millones de parámetros totales, pensado para despliegues conversacionales y de razonamiento en entornos de servidor.

La cuantización AWQ (Activation-aware Weight Quantization) reduce el peso del repositorio hasta unos 130 GB (122 GiB según la model card), lo que permite servirlo en configuraciones multi-GPU con vLLM. El modelo base emplea la arquitectura propietaria minimax_m2, requiere código personalizado (`trust-remote-code`) y está orientado a inferencia con vLLM 0.13.0 o superior sobre CUDA 12.8.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de clase 200B+ en hardware de datacenter con paralelismo tensorial, manteniendo soporte de tool calling y de parsers de razonamiento integrados en vLLM. La cuantización se realizó sin dataset de calibración (data-free).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minimax_m2 (transformer con código personalizado, requiere trust-remote-code) |
| Parametros totales | 228.689.764.864 (~228,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el comando de arranque de vLLM; el máximo del modelo base no se detalla) |
| Tipos de cuantizacion | AWQ de 4 bits (data-free, sin calibración); el formato del repo es safetensors |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (licencia "other" con nombre modified-mit) |
| Formato de pesos | safetensors (AWQ 4-bit), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base MiniMax-M2.5 emplea la arquitectura propietaria minimax_m2, que requiere código personalizado para su carga (el repositorio incluye la etiqueta `custom_code` y el arranque de vLLM usa `--trust-remote-code`). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se confirma si la arquitectura es densa o de mezcla de expertos (MoE); el flag `--enable-expert-parallel` presente en el comando de arranque sugiere la existencia de tensores de expertos, pero no se aporta confirmación explícita ni el número de parámetros activos.

La innovación técnica destacable de esta variante es la cuantización AWQ de 4 bits realizada sin dataset de calibración (data-free), lo que simplifica el proceso de cuantización y reduce el peso del repositorio a 122 GiB. El despliegue recomendado utiliza vLLM con paralelismo tensorial de 8 GPUs y expert-parallel activado, junto con parsers específicos para tool calling (`minimax_m2`) y razonamiento (`minimax_m2_append_think`).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento: vLLM incluye el parser `minimax_m2_append_think` para gestionar las etiquetas think en la salida.
- Tool calling / function calling: soportado mediante `--enable-auto-tool-choice` y el parser `minimax_m2`.
- Integración con agentes: la combinación de tool calling y parser de razonamiento permite flujos multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.
- Servido como endpoint compatible con la API de OpenAI a través de vLLM (`--host 0.0.0.0 --port 8000`).

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo puede gestionar diálogos multi-turno con una ventana configurada de 32.768 tokens, adecuada para historiales largos de conversación e integración con sistemas de tickets.
- Agentes autónomos con herramientas: gracias a `--enable-auto-tool-choice` y al parser `minimax_m2`, puede invocar APIs externas, consultar bases de datos o ejecutar acciones en pipelines de automatización.
- Razonamiento multi-paso con trazas: el parser `minimax_m2_append_think` permite separar el razonamiento interno de la respuesta final, útil en sistemas que auditan o muestran el proceso de decisión.
- Generación y revisión de código en entornos de desarrollo: desplegado tras un endpoint compatible con OpenAI, puede integrarse en asistentes de IDE o revisiones automatizadas de pull requests.
- Procesamiento de documentos largos: con 32.768 tokens de contexto configurados, es viable resumir contratos, informes técnicos o transcripciones extensas en una sola pasada.
- Backend de chatbots de producción: el despliegue con vLLM ofrece batching continuo (`--max-num-seqs 32`), lo que permite atender múltiples peticiones concurrentes con latencia controlada.
- Investigación en evaluación de modelos: al ser una cuantización reproducible y de pesos abiertos, sirve para estudiar el impacto de AWQ 4-bit frente al modelo base en tareas de razonamiento y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 122 GiB, por lo que la inferencia requiere al menos esa cantidad de memoria agregada, más overhead de KV cache y activaciones. Con `--gpu-memory-utilization 0.9` y 8 GPUs, se necesitan GPUs con al menos ~16-20 GB libres cada una en el mejor de los casos, aunque en la práctica se recomiendan 80 GB por GPU para margen suficiente.
- GPUs recomendadas: 8x A100 80 GB, 8x H100 80 GB o 8x H200. El comando de referencia usa `--tensor-parallel-size 8` con expert-parallel.
- GPU de consumo: no cabe en GPUs consumer individuales (RTX 4090, 24 GB). Sería necesario un clúster multi-GPU, lo que descarta su uso doméstico.
- Opciones de despliegue: vLLM >= 0.13.0 con CUDA 12.8 es la vía documentada. No se mencionan llama.cpp, Ollama ni TGI.
- Variables de entorno recomendadas en el arranque: `VLLM_USE_DEEP_GEMM=0`, `VLLM_USE_FLASHINFER_MOE_FP16=1`, `VLLM_USE_FLASHINFER_SAMPLER=0`, `OMP_NUM_THREADS=4`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M2.5-AWQ (este) | ~228,7 mil millones | 32.768 (configurado) | AWQ 4-bit | modified-mit | Hugging Face (fork de nokkela-ai) |
| MiniMaxAI/MiniMax-M2.5 (base) | ~228,7 mil millones | no disponible | BF16/FP16 (original) | modified-mit | Hugging Face (oficial) |
| QuantTrio/MiniMax-M2.5-AWQ (origen del fork) | ~228,7 mil millones | 32.768 (configurado) | AWQ 4-bit | modified-mit | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización AWQ de 4 bits puede degradar la calidad frente al modelo base en tareas sensibles a precisión, como matemáticas o razonamiento complejo; no se aportan métricas comparativas.
- Al ser una cuantización data-free, no se ha calibrado con datos representativos, lo que puede afectar a la fidelidad en dominios específicos.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento uniforme fuera del inglés.
- La licencia modified-mit debe revisarse en el enlace oficial antes de uso comercial; no es una MIT estándar y puede incluir restricciones adicionales.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de desplegar en producción.
- El repositorio es un fork independiente de nokkela-ai con solo 70 descargas y 0 likes; no es la fuente oficial ni la cuantización original, por lo que la trazabilidad y el soporte son limitados.
- El contexto máximo real del modelo base no se especifica; el valor de 32.768 tokens es el configurado en el comando de arranque, no necesariamente el límite arquitectónico.
- El despliegue exige 8 GPUs de datacenter; no es viable en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/MiniMax-M2.5-AWQ
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-M2.5
- Cuantización de origen (QuantTrio): https://huggingface.co/QuantTrio/MiniMax-M2.5-AWQ
- Licencia: https://github.com/MiniMax-AI/MiniMax-M2.5/blob/main/LICENSE
- Guía de vLLM para MiniMax-M2: https://docs.vllm.ai/projects/recipes/en/latest/MiniMax/MiniMax-M2.html
- Repositorio del banner de fork: https://github.com/NokkelaAI/nokkela-huggingface-fork-banner
