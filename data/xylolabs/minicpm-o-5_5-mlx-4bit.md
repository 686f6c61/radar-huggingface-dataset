# Xylolabs/MiniCPM-o-5_5-MLX-4bit

## Resumen

MiniCPM-o-5_5-MLX-4bit es una cuantización en 4 bits del modelo omni-modal MiniCPM-o 5.5 de OpenBMB, preparada por Xylolabs en formato MLX para su ejecución en Apple Silicon. El modelo base es un agente omni-modal nativo de conversación full-duplex construido sobre una arquitectura MoE de 35B parámetros totales con 3B activos, capaz de percibir audio, imagen y vídeo mientras razona, habla y ejecuta llamadas a herramientas en una misma línea temporal.

Esta variante concreta reduce los pesos a 22,455 GB en cuantización de 4 bits, manteniendo una fidelidad respecto al BF16 original de 0,032283 de divergencia KL media y un 93,82 % de acuerdo top-1 según la evaluación del autor de la cuantización sobre WikiText-2, chat y texto reservado. El adaptador acepta texto, imágenes y audio grabado, y genera únicamente texto.

Es relevante ahora porque permite desplegar localmente en un Mac con Apple Silicon (y, según el autor original, incluso en un iPad M4) un modelo omni-modal con tool calling full-duplex, algo que hasta hace poco requería infraestructura GPU de centro de datos. La publicación en MLX acerca este tipo de capacidades de agente en tiempo real a desarrolladores que trabajan en entornos locales y de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (35B-A3B) sobre modelo base MiniCPM-o 5.5; omni-modal (texto, imagen, audio) |
| Parametros totales | 35B (arquitectura 35B-A3B del modelo base) |
| Parametros activos | 3B (MoE, segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); disponibles variantes 5-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (22,455 GB en 4-bit); adaptador Python en rueda `minicpmo55_mlx-0.1.0-py3-none-any.whl` |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos (35B-A3B), orientada a interacción omni-modal full-duplex. Incluye las capacidades de comprensión vision-lenguaje y razonamiento heredadas de MiniCPM-V 4.7, además de percepción de audio y capacidad de habla. Sobre esta base, OpenBMB ha introducido OmniAgent-Flow, una extensión de Omni-Flow que utiliza multiplexación por división temporal para que vídeo en directo, audio, habla, razonamiento y llamadas a herramientas compartan una única línea temporal.

En el lado del despliegue en borde, el modelo incorpora Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la planificación anticipada de expertos desde la decodificación hasta el prefill. Según el autor original, esto reduce la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y baja la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s, permitiendo interacción full-duplex local en un iPad M4. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La cuantización de Xylolabs se ha medido frente a la conversión MLX BF16 sin cuantizar del modelo original, con resultados de divergencia KL y acuerdo top-1 reportados en la tabla de precisión.

## Capacidades

- Generación de texto con razonamiento; la plantilla de chat soporta un modo de pensamiento controlable mediante etiquetas think (desactivable con `enable_thinking=False`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) y aceptación de audio grabado como entrada.
- Conversación full-duplex: escucha, observa, habla, razona y actúa simultáneamente sobre una línea temporal compartida.
- Tool calling omni-modal nativo y multi-paso con OmniAgent-Flow, que permite iniciar acciones mientras el usuario aún habla.
- Soporte de interrupciones y redirección en tiempo real durante la ejecución de herramientas.
- DuFlex para definir qué observa el agente, cuándo habla o actúa en silencio, qué herramientas usa y cómo se presentan los resultados (voz o UI).
- Integración con Codex y Claude Code a través de CPM-o Desktop para tareas en segundo plano.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ratio de cuantización: 4-bit con 93,82 % de acuerdo top-1 respecto a BF16.

## Casos de uso

- Atención al cliente en tiempo real: el modelo puede mantener conversaciones full-duplex con voz e imagen, interrumpir y ser interrumpido, y ejecutar herramientas (consultas a CRM, comprobación de pedidos) mientras continúa la conversación.
- Asistente de accesibilidad para personas con discapacidad visual o auditiva: describe en voz o texto lo que ve la cámara y transcribe audio grabado, aprovechando la entrada omni-modal y la salida de texto del adaptador.
- Copiloto de escritorio con agentes: mediante CPM-o Desktop y la integración con Codex o Claude Code, el modelo supervisa tareas en segundo plano mientras atiende la conversación activa.
- Análisis de vídeo en directo para monitorización industrial: la línea temporal compartida permite detectar anomalías y lanzar llamadas a herramientas de alerta sin detener el flujo de observación.
- Prototipado local en Mac de aplicaciones multimodales: el formato MLX y los 22,455 GB de pesos permiten iterar en un Apple Silicon sin infraestructura GPU externa.
- Automatización de reuniones y actas: escucha y transcripción en vivo con ejecución de acciones (agendar, enviar correos) mediante tool calling.
- Evaluación de fidelidad de cuantizaciones: desarrolladores que comparan la pérdida de precisión entre 4, 5, 6 y 8 bits usando los CSV y métricas publicados por Xylolabs.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad frente al BF16 original (medidas en MLX CUDA sobre NVIDIA H200 con WikiText-2, chat y texto reservado):

| Cuantizacion | Tamano (GB) | Mean KL (menor mejor) | Mean top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 22,455 | 0,032283 | 93,82 % |
| Xylolabs MLX 5-bit | 26,501 | 0,013843 | 96,12 % |
| Xylolabs MLX 6-bit | 30,528 | 0,010693 | 96,85 % |
| Xylolabs MLX 8-bit | 38,581 | 0,008531 | 97,23 % |

Resultados del modelo base MiniCPM-o 5.5 reportados por OpenBMB (SOTA entre modelos omni-modales por debajo de 100B):

| Benchmark | MiniCPM-o 5.5 | Referencia citada |
|---|---:|---:|
| Omni-StreamingEval | 76,6 | GPT-Live-1: 80,1 |
| FDB v1.5 | 86,4 | Doubao-Seed-Realtime-1.0: 61,5 |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0 |

No se han publicado resultados de benchmarks estándar de razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Peso total del adaptador en 4-bit: 22,455 GB, cifra que debe sumarse a la memoria de trabajo del runtime MLX para la caché KV y buffers de activación.
- Plataforma objetivo: Apple Silicon (Macs con chip M-series); el modelo base funciona también en iPad M4 según OpenBMB.
- No cabe en GPU consumer de 24 GB (RTX 4090) sin técnicas de descarga parcial, dado que solo los pesos superan los 22 GB.
- GPU de centro de datos sugeridas para variantes equivalentes: NVIDIA H200 o A100 80 GB (el propio autor de la cuantización midió fidelidad en MLX CUDA sobre H200).
- Opciones de despliegue: librería `mlx` y `mlx-vlm` (ruta oficial del adaptador), con la rueda `minicpmo55_mlx-0.1.0-py3-none-any.whl`. Para el modelo base en GPU se emplean los repositorios de OpenBMB (vLLM, TGI, llama.cpp según su documentación; no verificables en esta ficha).
- Latencia: OpenBMB reporta P95 de decisión a nivel de fotograma de 0,88 s en iPad M4 con LES 2.0 (frente a 2,28 s sin la optimización) y huella de memoria de 7,58 GiB con dicha optimización.
- Throughput estimado para esta cuantización concreta: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MiniCPM-o-5_5 MLX 4-bit | 35B-A3B | no disponible | Apache 2.0 | Fidelidad 93,82 % top-1 respecto a BF16 | Hugging Face (MLX, Apple Silicon) |
| Xylolabs MiniCPM-o-5_5 MLX 8-bit | 35B-A3B | no disponible | Apache 2.0 | Fidelidad 97,23 % top-1 | Hugging Face (38,581 GB) |
| OpenBMB MiniCPM-o 5.5 (base) | 35B-A3B | no disponible | Apache 2.0 | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Hugging Face / repositorio de OpenBMB |
| GPT-Live-1 | no disponible | no disponible | Propietaria | Omni-StreamingEval 80,1 | API (propietaria) |
| Gemini 4 Live | no disponible | no disponible | Propietaria | FDB v3 59,0 | API (propietaria) |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Propietaria | FDB v1.5 61,5 | API (propietaria) |

## Limitaciones y advertencias

- El adaptador genera únicamente texto: no reproduce la capacidad de habla del modelo base; se requiere un TTS externo si se necesita salida de voz.
- Fidelidad reducida por la cuantización de 4 bits: 0,032283 de KL media y 93,82 % de acuerdo top-1; para tareas sensibles a la precisión existen variantes 5, 6 y 8 bits con mayor fidelidad.
- La cuantización está orientada a Apple Silicon mediante MLX; su uso en GPU NVIDIA o CPUs no es la ruta oficial del adaptador y puede requerir conversiones adicionales.
- No hay datos publicados de longitud de contexto, idiomas soportados, sesgos ni tasas de alucinación en la información disponible.
- Los benchmarks de referencia son del modelo base sin cuantizar; los resultados de esta variante 4-bit pueden diferir.
- Licencia Apache 2.0: uso comercial permitido con obligaciones de atribución y aviso; conviene revisar los archivos LICENSE y NOTICE del repositorio.
- Los pesos ocupan 22,455 GB; en máquinas con menos de 32 GB de memoria unificada la ejecución puede degradar seriamente o no ser viable.
- El repositorio no registra descargas ni «likes» en el momento de la consulta; es una publicación reciente de un tercero (Xylolabs) y su mantenimiento no está garantizado por OpenBMB.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-4bit
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm-o-5_5-mlx-4bit/
- Modelo base original: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Variantes hermanas: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-5bit , https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-6bit , https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-8bit
- Repositorio de código de OpenBMB: https://github.com/OpenBMB/MiniCPM-o
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog de OpenBMB: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground de demostración: https://platform.modelbest.ai/playground/duplex
- Guía de API: https://platform.modelbest.ai/console/docs/api/o5_5
- Papers citados: https://arxiv.org/abs/2604.27393 y https://arxiv.org/abs/2408.01800
