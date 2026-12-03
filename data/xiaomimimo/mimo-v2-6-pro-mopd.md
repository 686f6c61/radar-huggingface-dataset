# XiaomiMiMo/MiMo-V2.6-Pro-MOPD

## Resumen

MiMo-V2.6-Pro-MOPD es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) disperso desarrollado por XiaomiMiMo, el equipo de investigación en IA de Xiaomi. Con 1,02 billones de parámetros totales y 42.000 millones activados por token, se posiciona en la categoría de modelos frontera open source, compitiendo directamente con propuestas como DeepSeek-V3 o Qwen. El checkpoint MOPD es una actualización del MiMo-V2.6-Pro-RL que aplica una técnica de destilación multi-profesor on-policy (MOPD2) para fusionar varios modelos especializados por dominio en un único estudiante.

La relevancia de esta versión concreta reside en dos frentes: por un lado, extiende las capacidades del modelo a dominios donde la verificación automática durante el entrenamiento es difícil, como el desarrollo de videojuegos de largo horizonte, la investigación científica o la inteligencia encarnada (embodied intelligence). Por otro, corrige un fallo específico detectado en entornos agénticos: la repetición de llamadas a herramientas (tool-call repetition), un modo de fallo silencioso en el que el modelo emite llamadas idénticas o muy similares sin avanzar en la tarea.

El modelo maneja cuatro modalidades (texto, imagen, vídeo y audio) y ofrece una ventana de contexto de 1 millón de tokens. Se distribuye con licencia MIT, lo que facilita su uso comercial, y está disponible en formato safetensors con soporte para transformers, además de pesos en 8 bits y fp8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sparse MoE (Mixture of Experts) con backbone híbrido SWA/GA y codificadores omni (visión, audio) |
| Parámetros totales | 1.024.216.603.392 (≈1,02 T) |
| Parámetros activos | 42.000 millones (42B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | 8-bit, fp8 (según tags del repo); no se detallan otras variantes |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 573,5 GB), custom_code |
| Capas (total / SWA / GA) | 70 / 60 / 10 |
| Hidden size | 6144 |
| Cabeceras SWA (Q/KV) | 128 / 8 |
| Codificador de visión | MiMo ViT de 681M parámetros (28 capas: 24 SWA + 4 Full) |
| Codificador de audio | AudioTokenizer de 308M + patch encoder de 127M |
| Decodificador especulativo | Multi-Token Prediction (MTP) de 5 capas |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El backbone del modelo es un transformer MoE disperso de 70 capas, de las cuales 60 emplean atención de ventana deslizante (SWA) y 10 emplean atención global (GA). Esta combinación híbrida permite gestionar contextos de hasta 1 millón de tokens manteniendo un coste de atención manejable en la mayor parte de las capas, reservando la atención global para un subconjunto reducido. El modelo incorpora además un decodificador especulativo MTP de 5 capas, que acelera la generación mediante predicción multi-token. La parte multimodal se resuelve con un codificador visual propio (MiMo ViT, 681M parámetros) y un codificador de audio compuesto por un AudioTokenizer de 308M y un patch encoder de 127M.

El entrenamiento de esta variante MOPD parte del checkpoint MiMo-V2.6-Pro-RL y aplica MOPD2, una destilación on-policy multi-profesor. Los profesores se dividen en dos familias: profesores mixRL, entrenados sobre tareas verificables, y profesores SFT, entrenados con demostraciones sintéticas para dominios abiertos donde diseñar una recompensa fiable es complicado. Cada actualización combina tres flujos: MOPD estándar (los profesores mixRL supervisan rollouts autónomos completos), Teacher-Prefix OPD (se generan prefijos a partir de rollouts del profesor y el estudiante continúa cada turno, siendo puntuado por el profesor) y SFT-Prefix OPD (los prefijos provienen de demostraciones SFT y el modelo escribe su propia continuación). Adicionalmente, una pasada corta con un profesor especializado corrige la repetición de llamadas a herramientas, un fallo que el equipo documenta en detalle en su blog técnico.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 1M tokens.
- Comprensión de imagen y vídeo mediante el codificador MiMo ViT (vision-language, video-understanding).
- Comprensión de audio mediante AudioTokenizer y patch encoder dedicados.
- Soporte de tool calling / function calling, con mitigación específica de la repetición de llamadas en entornos agénticos.
- Capacidades agénticas: razonamiento multi-paso, rollouts autónomos y ejecución de tareas de largo horizonte.
- Destilación orientada a dominios especializados: desarrollo de videojuegos de largo horizonte, investigación científica e inteligencia encarnada.
- Multilingüe limitado a inglés y chino.
- Modo de decodificación especulativa MTP para acelerar la inferencia.

## Casos de uso

- Agentes autónomos de desarrollo de software: el modelo puede mantener rollouts largos con tool calling fiable gracias a la corrección de la repetición de llamadas, integrándose en pipelines de CI/CD o entornos de codificación agéntica donde el contexto de 1M tokens permite arrastrar todo el historial del repositorio.
- Análisis de vídeo de larga duración: con soporte nativo de vídeo y contexto de 1M tokens, resulta adecuado para resumir reuniones grabadas, auditar material de vigilancia o extraer eventos de grabaciones extensas sin truncar.
- Atención al cliente multimodal: puede procesar conversaciones multi-turno que incluyan capturas de pantalla, audios del usuario o vídeos de incidencias, manteniendo el hilo durante sesiones largas.
- Investigación científica asistida: la destilación MOPD2 incluye profesores especializados en investigación científica, lo que lo hace útil para revisión de literatura, extracción de datos de artículos y generación de hipótesis con razonamiento multi-paso.
- Transcripción y comprensión de audio a gran escala: el codificador de audio permite construir pipelines de análisis de llamadas, podcasts o reuniones combinando ASR implícito con razonamiento sobre el contenido.
- Videojuegos y simulación: el entrenamiento específico en desarrollo de videojuegos de largo horizonte habilita su uso en generación de lógica de juego, scripting y pruebas automatizadas de mecánicas complejas.
- Robótica e inteligencia encarnada: la inclusión de este dominio entre los profesores MOPD2 lo orienta a planificación de tareas físicas y razonamiento sobre instrucciones multimodales en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una comparativa cualitativa de la tasa de repetición de llamadas a herramientas antes y después de la etapa MOPD (figura incluida en el repositorio), sin cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 573,5 GB en safetensors; en fp8 o 8 bits el modelo completo requiere del orden de 1 TB de memoria agregada, por lo que no cabe en una sola GPU convencional.
- GPU recomendadas: despliegue multi-GPU con H100 (80 GB) o A100 (80 GB); se necesitan varias unidades para alojar los 1,02T de parámetros incluso en cuantización de 8 bits.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola tarjeta; se requiere inferencia distribuida.
- Opciones de despliegue: transformers con custom_code (soporte nativo declarado); no se confirman en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El decodificador especulativo MTP de 5 capas está diseñado para reducir la latencia de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| MiMo-V2.6-Pro-MOPD | 1,02 T / 42B | 1M | Texto, imagen, vídeo, audio | MIT |
| DeepSeek-V3 | 671B / 37B | 128K | Texto | MIT (pesos) |
| Qwen2.5-72B | 72B / denso | 128K | Texto | Apache 2.0 |
| Llama 3.1 405B | 405B / denso | 128K | Texto | Llama 3.1 Community |

La comparativa se ofrece a título orientativo de categoría; no se dispone de resultados de benchmarks de MiMo-V2.6-Pro-MOPD que permitan una comparación cuantitativa de rendimiento con estos modelos. La principal diferencia de MiMo radica en su naturaleza omni-modal (texto, imagen, vídeo y audio) y en su contexto de 1M tokens, superior al de las alternativas listadas.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otras lenguas no está garantizado ni documentado.
- Riesgo de alucinación: no se reportan evaluaciones específicas de factualidad; como todo modelo generativo de gran escala, puede producir contenido plausible pero incorrecto.
- Repetición de llamadas a herramientas: aunque esta versión mitiga el problema, se trata de un modo de fallo documentado en la familia MiMo-V2.6; conviene monitorizar los agentes en producción.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Requisitos de infraestructura: el tamaño del modelo (573,5 GB de pesos) hace inviable su despliegue en hardware de consumo y exige clústeres multi-GPU.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene revisar las dependencias de custom_code y los términos de los datasets de entrenamiento, no detallados en la información disponible.
- Contexto largo: aunque se declara 1M de tokens, no se aportan métricas de rendimiento en tareas de recuperación en contextos extremos (needle-in-a-haystack u otras).

## Enlaces

- [Hugging Face: XiaomiMiMo/MiMo-V2.6-Pro-MOPD](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD)
- [Blog del modelo](https://mimo.xiaomi.com/mimo-v2-6)
- [Informe técnico (PDF)](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf)
- [Blog técnico sobre repetición de tool calls](https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition)
- [Plataforma API de Xiaomi MiMo](https://platform.xiaomimimo.com)
- [Xiaomi MiMo Studio](https://aistudio.xiaomimimo.com)
- [Xiaomi MiMo Desktop](https://mimo.xiaomimimo.com/desktop/)
- [Checkpoint base MiMo-V2.6-Pro-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL)
- [MiMo-V2.6-Flash-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL)
- [MiMo-V2.6-Flash-MOPD](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD)
- [ModelScope: MiMo-V2.6-Pro-MOPD](https://www.modelscope.cn/models/XiaomiMiMo/MiMo-V2.6-Pro-MOPD)
- [Discord de la comunidad](https://discord.gg/kKC2kNnQEX)
- [Repositorio GitHub de MiMo](https://github.com/XiaomiMiMo/MiMo)
