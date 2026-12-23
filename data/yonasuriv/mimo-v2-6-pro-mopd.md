# yonasuriv/MiMo-V2.6-Pro-MOPD

## Resumen

MiMo-V2.6-Pro-MOPD es un modelo multimodal de lenguaje de gran escala desarrollado por Xiaomi (familia MiMo), publicado en el repositorio `yonasuriv/MiMo-V2.6-Pro-MOPD` como réplica del checkpoint oficial `XiaomiMiMo/MiMo-V2.6-Pro-MOPD`. Se trata de un transformer de arquitectura MoE dispersa con 1,02 billones de parámetros totales y 42.000 millones activados por token, con una ventana de contexto de 1 millón de tokens y soporte de texto, imagen, vídeo y audio.

El modelo es la versión MOPD (Multi-teacher On-Policy Distillation) del checkpoint MiMo-V2.6-Pro-RL: destila varios profesores especializados por dominio (mixRL y SFT) en un único estudiante, e incorpora una corrección específica del fallo de "repetición de llamadas a herramientas" detectado en entornos agénticos. Esta actualización es relevante porque aborda un modo de fallo silencioso en agentes (bucles de tool calling que consumen contexto sin avanzar) y extiende el entrenamiento a dominios con verificación difícil, como desarrollo de juegos de largo horizonte, investigación científica e inteligencia encarnada.

La ficha se basa en la información disponible en el repositorio y en la model card; el recuento de parámetros del repositorio no está verificado y no se infiere tamaño de pesos ni VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (Mixture of Experts) con backbone híbrido SWA/GA y decodificador especulativo MTP |
| Parametros totales | 1,02 T (1.02T) |
| Parametros activos | 42 B (42B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8-bit, FP8 (según tags del repositorio) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El backbone LLM tiene 70 capas (60 de atención de ventana deslizante, SWA, y 10 de atención global, GA), tamaño oculto de 6144 y 128 cabezas de consulta frente a 8 cabezas KV en las capas SWA. A esto se suman tres componentes multimodales: un codificador de visión MiMo ViT de 681 M de parámetros (28 capas: 24 SWA + 4 Full), un codificador de audio de 308 M (AudioTokenizer) más un patch encoder de audio de 127 M, y un decodificador especulativo Multi-Token Prediction (MTP) de 5 capas. La combinación de SWA y GA permite escalar el contexto hasta 1 M de tokens sin coste cuadrático completo.

El entrenamiento MOPD2 combina tres flujos en una única actualización: MOPD estándar (profesores mixRL supervisan rollouts autónomos completos), Teacher-Prefix OPD (prefijos extraídos de rollouts del profesor, con una trayectoria de *k* turnos del asistente que genera *k* prefijos de historial) y SFT-Prefix OPD (prefijos de demostraciones sintéticas para tareas abiertas donde la recompensa es difícil de definir). Los profesores se dividen en dos familias: mixRL (tareas verificables) y SFT (demostraciones sintéticas). El checkpoint incluye además una pasada corta de profesor especializado que reduce la tasa de repetición de llamadas a herramientas.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1 M de tokens.
- Comprensión de imagen y vídeo mediante el codificador MiMo ViT (681 M).
- Comprensión de audio mediante AudioTokenizer (308 M) y patch encoder (127 M).
- Capacidades agénticas: soporte de tool calling / function calling y razonamiento multi-paso, con mitigación específica de la repetición de llamadas a herramientas.
- Decodificación especulativa mediante MTP de 5 capas para acelerar la generación.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Modo conversacional y etiquetas think (según los tags de la model card).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy largo gracias a su ventana de 1 M de tokens, manteniendo coherencia en sesiones extensas sin truncar el contexto.
- Agentes autónomos con tool calling: la corrección de repetición de llamadas a herramientas lo hace adecuado para pipelines agénticos donde el modelo encadena búsquedas, ejecuciones de código y consultas a API sin entrar en bucles improductivos.
- Análisis de vídeo y audio: al aceptar vídeo y audio como entrada, puede transcribir y resumir reuniones grabadas, revisar material audiovisual o extraer eventos de clips.
- Desarrollo de juegos de largo horizonte: el entrenamiento MOPD2 cubre explícitamente dominios con verificación difícil como el desarrollo de juegos, donde el modelo puede planificar y ejecutar tareas de varias horas.
- Investigación científica asistida: el modelo puede integrarse en flujos de revisión de literatura, generación de hipótesis y análisis de datos con contexto largo (artículos completos, múltiples PDFs).
- Generación de código en producción: con tool calling y contexto de 1 M, puede integrarse en pipelines de CI/CD para revisión de cambios, generación de tests y depuración con acceso al repositorio completo.
- Asistentes multimodales de escritorio: la familia MiMo incluye MiMo Desktop, por lo que el modelo puede servir de base para asistentes que combinan pantalla, audio y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una figura sobre la tasa de repetición de llamadas a herramientas antes y después de MOPD, pero no se proporcionan valores numéricos en el texto extraído.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1,02 T de parámetros totales y 42 B activos, el peso completo en FP8/8-bit ronda el terabyte, por lo que la inferencia requiere múltiples GPUs de alta gama; no se dan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del checkpoint (573,5 GB en el repositorio) se requiere un clúster multi-GPU (clase H100/A100), pero no hay confirmación en la model card.
- ¿Cabe en consumer GPU? No disponible; por el tamaño descrito, no es viable en GPUs de consumo individuales.
- Opciones de despliegue: la model card indica `transformers` con `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas oficiales en la información disponible. Como referencia estructural, el propio repositorio lista los checkpoints hermanos de la familia MiMo-V2.6:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiMo-V2.6-Pro-MOPD | 1,02 T totales / 42 B activos | 1 M | MIT | Hugging Face, ModelScope |
| MiMo-V2.6-Pro-RL | 1,02 T totales / 42 B activos (no confirmado en el extracto) | 1 M (no confirmado) | MIT | Hugging Face, ModelScope |
| MiMo-V2.6-Flash-RL | no disponible | no disponible | MIT | Hugging Face, ModelScope |
| MiMo-V2.6-Flash-MOPD | no disponible | no disponible | MIT | Hugging Face, ModelScope |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Qwen, DeepSeek o Llama) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM de gran escala, requiere verificación en tareas factuales.
- La repetición de llamadas a herramientas era un fallo conocido en MiMo-V2.6-Pro; este checkpoint lo mitiga, pero la model card no cuantifica la tasa residual.
- El repositorio `yonasuriv/MiMo-V2.6-Pro-MOPD` es una réplica de terceros (0 descargas, 0 likes); para producción conviene usar el checkpoint oficial `XiaomiMiMo/MiMo-V2.6-Pro-MOPD`.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos de los componentes multimodales y del checkpoint base.
- El tamaño del repositorio (573,5 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yonasuriv/MiMo-V2.6-Pro-MOPD
- Checkpoint oficial: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
- Checkpoint base RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Informe técnico (PDF): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- Blog de MiMo-V2.6: https://mimo.xiaomi.com/mimo-v2-6
- Blog sobre repetición de tool calls: https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition
- Plataforma API de Xiaomi MiMo: https://platform.xiaomimimo.com
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Xiaomi MiMo Desktop: https://mimo.xiaomimimo.com/desktop/
- Repositorio GitHub de MiMo: https://github.com/XiaomiMiMo/MiMo
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
- ModelScope (Pro-MOPD): https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
