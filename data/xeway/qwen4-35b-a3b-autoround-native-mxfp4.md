# XeWay/Qwen4-35B-A3B-AutoRound-Native-MXFP4

## Resumen

XeWay/Qwen4-35B-A3B-AutoRound-Native-MXFP4 es un empaquetado (pack) de pesos del modelo Qwen4-35B-A3B de Qwen, cuantizado en formato MXFP4 mediante AutoRound y redistribuido por XeWay para su ejecución nativa en GPUs Intel Arc (Alchemist y Battlemage). El modelo base es un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token y una ventana de contexto de hasta 1 millón de tokens, con capacidades nativas de visión, vídeo y decodificación especulativa MTP.

El pack resuelve la distribución de un modelo multimodal de gran tamaño en hardware Intel Arc sin depender de GGUF: además de los 40 expertos enrutados en MXFP4 sin pérdida, incluye las proyecciones densas y la LM head en Q8_0, la tabla PLE (position/layer embedding) recodificada a Q8_0, el borrador MTP (Multi-Token Prediction) y la torre de visión Qwen3-VL. El resultado ocupa 44,7 GB en disco (41,6 GiB) y requiere 21,1 GB residentes (19,6 GiB) durante la inferencia, por lo que cabe íntegramente en una única Intel Arc Pro B70 de 32 GB.

Es relevante porque abre la inferencia local de un MoE multimodal de 35B con contexto de 1M en GPUs de consumo profesional de Intel, con rendimiento medido de 145,5 tok/s (decodificación con MTP, aceptación de borrador del 51,5%) y 20/24 en un conjunto de pruebas de 24 preguntas. Su licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con torre de vision Qwen3-VL |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | MXFP4 BlockX8 (4,25 bpw, expertos), Q8_0 (densas, LM head, PLE, MTP), formato nativo XeWay (`xeway-native-auto-round-v1`) |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack nativo XeWay (sin GGUF): `experts.bin`, `dense.bin`, `ple.bin`, `vision.safetensors`, `mtp-rt/` |
| Tamano del repositorio | 44,7 GB (41,6 GiB) |
| Memoria residente en inferencia | 21,1 GB (19,6 GiB) |
| Base original | Qwen/Qwen4-35B-A3B, cuantizado por intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound (rev. 2e67c19) |
| Libreria / motor | XeWay (runtime local para Intel Arc, API compatible OpenAI y Anthropic) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por step pese al tamaño del checkpoint. El pack incluye 40 capas de expertos enrutados, cuantizadas en MXFP4 (bloque BlockX8 de 256 valores, 4,25 bits por peso) sin recuantización adicional respecto al checkpoint de Intel; las proyecciones densas y la LM head se empaquetan en Q8_0, y la tabla PLE (MXFP8 en el original) se decodifica a Q8_0 en streaming desde `ple.bin`.

La decodificación especulativa se apoya en un borrador MTP (Multi-Token Prediction) propio del checkpoint, también en Q8_0, que en pruebas alcanzó un 51,5% de aceptación de borrador. El pack integra la torre de visión de Qwen3-VL para entrada image-text-to-text, incluyendo soporte de vídeo según la model card. Los datos de entrenamiento del modelo base (tokens, composición del dataset, si hubo RLHF/DPO) y las innovaciones de entrenamiento no se detallan en la información disponible: no disponible.

## Capacidades

- Generación de texto y razonamiento en inglés y otros idiomas (idiomas concretos no disponibles).
- Capacidad multimodal image-text-to-text con torre Qwen3-VL: análisis de una o varias imágenes (verificado con single/multi-image vision PASS).
- Soporte de vídeo según la model card.
- Tool calling / function calling: verificado (tools PASS, 40/40 en la prueba de 40 preguntas de herramientas).
- Razonamiento multietapa y uso en agentes (la model card reporta prueba con 24 preguntas y 20/24 de acierto).
- Decodificación especulativa nativa mediante borrador MTP (Q8_0) con 51,5% de aceptación.
- Contexto largo: hasta 1M tokens; la prueba de núcleo a 131K obtuvo 20/20.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multiturno con contexto de hasta 1M tokens e incorporar capturas o imágenes aportadas por el usuario, lo que permite mantener historiales largos de soporte sin truncar.
- Análisis de documentos extensos con imágenes: procesar informes de cientos de miles de tokens junto a diagramas o gráficas gracias a la ventana de 1M y la torre de visión.
- Asistentes de código en pipelines de CI/CD: integrar tool calling y function calling mediante la API compatible con OpenAI/Anthropic que expone XeWay para automatizar tareas de revisión o generación.
- Agentes locales con privacidad: ejecución íntegra en una GPU Intel Arc Pro B70 sin enviar datos a la nube, adecuada para entornos donde no se permite tráfico externo.
- Procesamiento de vídeo y capturas: análisis de frames o vídeos cortos mediante la entrada image-text-to-text con soporte de vídeo documentado.
- Prototipado de sistemas RAG multimodales: el contexto de 1M permite concatenar muchos fragmentos recuperados junto con imágenes de referencia en la misma prompt.
- Despliegue en estaciones de trabajo con varias Intel Arc: el pack está verificado en 1 tarjeta y documentado para 1–8 tarjetas, lo que permite escalar la ventana de contexto y el paralelismo en entornos corporativos.

## Benchmarks y rendimiento

Resultados de verificación publicados por el autor en la model card, ejecutados sobre 1× Intel Arc Pro B70 de 32 GB con XeWay 2.0.0 (release/xeway-2.0.0, NVMe local). No se publican comparativas contra otros modelos.

| Metrica | Resultado |
|---|---|
| Carga del modelo (load) | 28,0 s |
| Prueba de matemáticas / repetibilidad | PASS (391) |
| Sanity check | 5/5 |
| Tool calling | PASS (40/40 en la prueba de herramientas) |
| Vision single/multi-image | PASS |
| Decodificación con MTP Q8_0 | 145,5 tok/s (aceptación de borrador 51,5%) |
| Throughput c=1 / c=2 | 155,7 / 202,2 tok/s |
| Prueba de 24 preguntas | 20/24 |
| Núcleo 131K tokens | 20/20 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,1 GB (19,6 GiB) residentes por el pack (densas + expertos + PLE + MTP + visión); tamaño total en disco de 44,7 GB (41,6 GiB).
- GPU recomendada según el autor: Intel Arc Pro B70 de 32 GB en una sola tarjeta; soporta de 1 a 8 tarjetas Intel Arc (Alchemist y Battlemage).
- Cabe en GPU de consumo profesional Intel: sí, en una única Arc Pro B70 de 32 GB, con verificación real de carga y decodificación. Compatibilidad con otras tarjetas con al menos 21 GB de VRAM disponibles no está verificada en la información proporcionada.
- Opciones de despliegue: runtime XeWay 2.0.0 o superior, con API compatible con OpenAI y Anthropic (`xeway get qwen4-35b-autoround-native MXFP4`; `xeway start xeway-qwen4-35b-a3b-autoround-native`). No es compatible con llama.cpp, vLLM, Ollama ni TGI según el formato nativo XeWay declarado.
- Latencia y throughput estimados: carga 28,0 s; 145,5 tok/s en decodificación con MTP (51,5% de aceptación); 155,7 tok/s con concurrencia 1 y 202,2 tok/s con concurrencia 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento conocido | Licencia |
|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-AutoRound-Native-MXFP4 (this) | 35B totales / 3B activos | 1M | Pack nativo XeWay; MXFP4 + Q8_0; 44,7 GB | 145,5 tok/s, 20/24, 40/40 tools (B70 32 GB) | Apache-2.0 |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3 | 35B totales / 3B activos | 1M | Pack XeWay; mixto 3,425 bpw; 41,4 GB | No disponible | Apache-2.0 |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2 | 35B totales / 3B activos | 1M | Pack XeWay; mixto 2,425 bpw; 37,3 GB | No disponible | Apache-2.0 |
| intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound | 35B totales / 3B activos | 1M | Cuantización MXFP4/MXFP8 AutoRound (no pack XeWay) | No disponible | Apache-2.0 (según base Qwen4) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- Depende en exclusiva del runtime XeWay 2.0.0 o superior; no es un GGUF ni un checkpoint estándar safetensors, por lo que no es portable a llama.cpp, vLLM, Ollama o TGI.
- Verificado únicamente en 1× Intel Arc Pro B70 de 32 GB; el comportamiento en otras GPUs Intel Arc (Alchemist, Battlemage de menor VRAM u otras tarjetas) no está confirmado en la información disponible.
- La model card no detalla sesgos, riesgos de alucinación ni límites por idioma del modelo base; conviene asumir los sesgos y riesgos habituales de un modelo generativo de 35B sin evaluar específicamente.
- La lista de idiomas soportados no se publica; la prueba de idiomas y calidad multilingüe debe validarse por el usuario.
- El pack ocupa 44,7 GB en disco y 21,1 GB residentes, lo que deja poco margen en GPUs de 24 GB o menos.
- La verificación reportada se basa en pruebas del autor (24 preguntas, sanity 5/5, tools 40/40); no hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) para contrastar.
- Los checksums SHA-256 de cada archivo se documentan en `xeway_model.json`; conviene verificarlos antes de ejecutar en producción.
- Licencia Apache-2.0 en el pack y en el modelo base; el runtime XeWay es MIT. No se indican restricciones adicionales de uso comercial en la información disponible, pero se recomienda revisar la licencia de Qwen4-35B-A3B por si hubiera condiciones específicas no reflejadas aquí.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-MXFP4
- Pack variante INT3: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Pack variante INT2: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de origen: https://huggingface.co/intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound
- Runtime XeWay (GitHub): https://github.com/WelcomeToTheWeb/XeWay
- Playbook de cuantización Intel Arc: https://github.com/WelcomeToTheWeb/XeWay/blob/main/docs/INTEL_QUANTIZATION_PLAYBOOK.md
