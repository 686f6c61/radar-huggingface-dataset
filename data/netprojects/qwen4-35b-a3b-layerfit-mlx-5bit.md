# netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-5bit es una cuantizacion en 5 bits, empaquetada para Apple Silicon (MLX), del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba Group. El modelo original es un mixture-of-experts vision-language con 35.000 millones de parametros totales, unos 3.000 millones activos por token, una tabla de embeddings n-gram de 20.000 millones de parametros y una cabeza MTP nativa. La version que nos ocupa la construye y prueba NetProjects el 4 de diciembre de 2026, partiendo de la revision `849378c8db0d4537b7c6731738147378729d8920` del repositorio original.

El problema que resuelve esta ficha concreta es el despliegue de un modelo MoE multimodal grande en Macs con memoria unificada limitada: la cuantizacion LayerFit 5-bit reduce el peso a 41,9 GB en 9 shards manteniendo rutas criticas en 8 bits y solo los expertos enrutados en 5 bits. Frente a los pesos BF16 originales, el autor reporta un 92,1% de acuerdo top-1 en texto y codigo y un 95,6% en respuestas de chat, con una KL media de 0,027 y 0,054 respectivamente.

Es relevante ahora porque incluye la cabeza MTP actualizada el 8 de diciembre de 2026 con los nuevos pesos publicados por Qwen el 7 de diciembre, cubre texto, imagen, tool calling y la cabeza MTP en un unico paquete, y permite, mediante offload a SSD del n-gram y de expertos MoE, ejecutarlo en equipos Apple Silicon con menos memoria unificada a costa de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con linear-attention, hyper-connections, tabla de embeddings n-gram y cabeza MTP nativa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); no disponible el detalle de parametros del checkpoint cuantizado |
| Parametros activos | ~3B (mas 20B adicionales en la tabla n-gram) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 5-bit: rutas criticas en 8-bit; expertos enrutados en 5-bit grupo 64; tabla n-gram (15,4 GB) en affine 5-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (9 shards), 41,9 GB; libreria `mlx` |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 41,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo MoE multimodal de Qwen: capas de atencion y linear-attention, expertos compartidos y 256 expertos enrutados de los que 8 se activan por token, hyper-connection mixers, proyecciones clave/valor para la tabla n-gram y una cabeza MTP (multi-token prediction) nativa. El checkpoint MLX conserva texto, entrada de imagen, tool calling y la cabeza MTP.

El proceso de cuantizacion es el que aporta valor tecnico a esta ficha: LayerFit 5-bit asignaba mas bits a las rutas de mayor sensibilidad medida (proyecciones de atencion y linear-attention, expertos compartidos, hyper-connection mixers, proyecciones n-gram, tabla de embeddings y cabeza de salida, todas en 8-bit) y 5-bit a los expertos enrutados, que concentran la mayoria de los parametros pero solo activan 8 de 256 por token. La cuantizacion con redondeo por matriz de importancia se calibro con 1.024 muestras x 512 tokens sobre los pesos BF16 originales, capa a capa. La tabla n-gram de 15,4 GB se almacena en affine 5-bit grupo 32 y se puede mapear en memoria. El empaquetado se hizo con oMLX 0.8.5 (`oq`, modo enhanced, calibracion en streaming). No hay informacion disponible sobre dataset de entrenamiento, tokens vistos ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Comprension de imagen (pipeline `image-text-to-text`): el checkpoint incluye entrada de imagen y el proyector necesario, y el autor ha verificado una pregunta sobre imagen.
- Soporte de tool call estructurado: el autor reporta haber superado un tool call estructurado y el uso del resultado de la herramienta.
- Cabeza MTP para decodificacion especulativa (actualizada el 8 de diciembre de 2026; los pesos principales no cambian).
- Razonamiento y generacion de codigo (se evalua en el conjunto de texto y codigo con 92,1% de acuerdo top-1 frente a BF16).
- Capacidades multilingues: no disponible.
- Otros modos (thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Apple Silicon: ejecutar Qwen4-35B-A3B en un Mac con MLX-VLM (> =0.8.6) o con el runner offline `run_qwen4.py` de oMLX para asistentes conversacionales con imagen y texto sin salir del equipo.
- Atencion al cliente multimodal: gestionar conversaciones que adjuntan capturas o fotos (por ejemplo, identificacion de producto o incidencias) y responder con contexto textual y visual en un pipeline `image-text-to-text`.
- Generacion de codigo en local para desarrolladores: usar el modelo cuantizado en 5-bit para autocompletado y explicacion de codigo, apoyandose en el 92,1% de acuerdo top-1 con BF16 en texto y codigo, que acota la deriva introducida por la cuantizacion.
- Agente con uso de herramientas: combinar tool calling estructurado con la cabeza MTP para flujos de agente con varias llamadas encadenadas en local.
- Analisis de documentos con imagen en investigacion reproducible: ejecutar prompts sobre figuras o tablas escaneadas con `mlx-vlm` y registrar las salidas para comparar con la version BF16.
- Pruebas de cuantizacion y evaluacion de fidelidad: reutilizar el paquete como referencia practica para medir deriva (top-1, KL) frente a BF16 y elegir entre las variantes de 2,5, 3, 4, 5, 6 y 8 bits.
- Prototipado en Macs con memoria reducida: activar `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` en oMLX para mantener la tabla n-gram en SSD y solo una fraccion de expertos residentes; la calidad se mantiene y el coste es de velocidad.

## Benchmarks y rendimiento

Fidelidad medida el 4 de diciembre de 2026 por el autor frente a los pesos BF16 originales, con los mismos token ids en ambos lados:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 92,1% | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 95,6% | 0,054 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 41,9 GB; MLX-VLM mantiene la tabla n-gram completa en memoria, de modo que el despliegue completo requiere memoria unificada por encima de esa cifra (no se da un minimo exacto).
- Equipos verificados: el paquete con 5-bit "necesita mas" memoria que la configuracion de 6,8 GB medidos con 25% de residencia de expertos en la variante de 3 bits sobre un M5 Max con limite de memoria MLX de 10 GB; no hay cifra exacta para esta variante.
- Para Macs mas pequenos: oMLX 0.8.5 permite `qwen4_ple_ssd_offload: true`, `moe_expert_offload_enabled: true` y `moe_expert_offload_resident_fraction: 0.25`, manteniendo la tabla n-gram de 15,4 GB en SSD y solo parte de expertos residentes. El enrutamiento no cambia, la calidad se mantiene "dentro del redondeo" y el coste es velocidad.
- GPU NVIDIA / servidores: esta build es MLX y Apple Silicon; no se reporta soporte para A100, H100 o RTX 4090. El autor publica GGUF para llama.cpp con proyector de imagen en 9 tamanos de IQ2_M a Q8_0.
- Opciones de despliegue: MLX-VLM >= 0.8.6 (`python -m mlx_vlm.generate`), oMLX 0.8.5 con el runner `run_qwen4.py` (decodificacion greedy, una peticion a la vez), o llama.cpp via GGUF.
- Latencia y throughput: no disponibles; solo se indica que el runner offline es greedy y de una peticion a la vez, y que el offload a SSD reduce la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-5bit | 35B totales, ~3B activos (+20B n-gram) | no disponible | Apache-2.0 | Apple Silicon (MLX), 41,9 GB |
| LayerFit-MLX-3bit | 35B / ~3B activos | no disponible | Apache-2.0 | Apple Silicon; 6,8 GB pico con 25% de residencia de expertos en M5 Max |
| Qwen4-35B-A3B-GGUF (NetProjects) | 35B / ~3B activos | no disponible | Apache-2.0 | cf. GGUF IQ2_M a Q8_0 con proyector de imagen |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / ~3B activos | no disponible | Apache-2.0 | Pesos originales BF16 en Hugging Face |

Comparativa de rendimiento frente a BF16 solo disponible para esta variante 5-bit (92,1% top-1 en texto y codigo; 95,6% en chat). No hay datos de rendimiento de las otras variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce deriva medible: 92,1% de acuerdo top-1 en texto y codigo y 95,6% en chat frente a BF16, con KL media de 0,027 y 0,054.
- El recuento de parametros del checkpoint cuantizado no esta verificado; no debe inferirse el tamano de pesos ni el consumo de memoria a partir de el.
- La tabla n-gram (15,4 GB) se mantiene en memoria con MLX-VLM; en equipos con poca memoria unificada hay que recurrir a oMLX con offload a SSD, con penalizacion de velocidad.
- El runner `run_qwen4.py` de oMLX hace decodificacion greedy y una peticion a la vez: no es apto para cargas concurrentes.
- No hay informacion disponible sobre sesgos, idiomas soportados, longitud de contexto efectiva ni restricciones especificas de produccion del modelo original.
- Licencia Apache-2.0 heredada del modelo base; incluye `LICENSE`. Los archivos de tokenizer y processor son los originales sin modificar.
- El paquete esta construido y probado por NetProjects, no afiliado a Alibaba Group ni al equipo Qwen; cualquier problema de cuantizacion debe atribuirse a NetProjects, no al modelo original.
- La cabeza MTP se actualizo el 8 de diciembre de 2026; los pesos principales no. Si se necesita trazabilidad, conviene fijar la revision del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP del 7 de diciembre de 2026: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Variante 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Variante 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Variante 2,5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
