# XiaomiMiMo/MiMo-V2.5

## Resumen

MiMo-V2.5 es un modelo omnímodo nativo desarrollado por XiaomiMiMo (Xiaomi), sucesor de la familia MiMo-V2, que unifica la comprensión de texto, imagen, vídeo y audio en una única arquitectura. Se construye sobre el backbone de lenguaje MiMo-V2-Flash, un transformer disperso de tipo Mixture of Experts (MoE) con 310.000 millones de parámetros totales y 15.000 millones activos, y añade encoders dedicados de visión (ViT de 729M) y audio (transformer de 261M). Su ventana de contexto alcanza 1 millón de tokens, lo que lo sitúa en la categoría de modelos de contexto largo con capacidades multimodales.

El modelo está diseñado específicamente para cargas de trabajo agénticas y de razonamiento multimodal: incorpora atención híbrida (Sliding Window Attention y Global Attention en proporción 5:1), Multi-Token Prediction con tres módulos para decodificación especulativa y un post-entrenamiento basado en SFT, RL agéntico a gran escala y destilación on-policy multi-profesor (MOPD). El pre-entrenamiento se realizó sobre aproximadamente 48 billones de tokens en precisión mixta FP8.

Es relevante ahora porque combina en un solo modelo pesos abiertos bajo licencia MIT, contexto de 1M tokens, cuatro modalidades de entrada y un tamaño activo (15B) manejable en despliegues con múltiples GPU, lo que lo convierte en una alternativa abierta a los modelos omnímodos propietarios para pipelines de agentes, análisis de vídeo y audio, y procesamiento de documentos extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención híbrida (SWA + Global Attention, ratio 5:1, ventana deslizante de 128) y encoders multimodales |
| Parametros totales | 310.756.322.688 (~310B) |
| Parametros activos | 15B |
| Longitud de contexto | Hasta 1.000.000 tokens (la variante Base soporta 256K) |
| Tipos de cuantizacion | FP8 (pre-entrenamiento y pesos publicados); no se detallan otros formatos en la información disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas | 48 (1 densa + 47 MoE) |
| Capas de atención completa | 9 |
| Capas SWA | 39 |
| Cabezas de atención | 64 |
| Cabezas KV | 8 (GQA) |
| Hidden size | 4096 |
| Encoder de visión | ViT de 729M parámetros (28 capas: 24 SWA + 4 full) |
| Encoder de audio | Transformer de 261M parámetros (24 capas: 12 SWA + 12 full) |
| Multi-Token Prediction | 329M parámetros, 3 capas |
| Tokens de pre-entrenamiento | ~48 billones (FP8 mixed precision) |

## Arquitectura y entrenamiento

El backbone lingüístico es un MoE disperso heredado de MiMo-V2-Flash: 48 capas (una densa y 47 MoE), hidden size de 4096, 64 cabezas de atención y 8 cabezas KV con GQA. La innovación central es la atención híbrida que intercala Sliding Window Attention (ventana de 128 tokens) y Global Attention en proporción 5:1, con un sesgo de attention sink aprendible. Según el autor, esto reduce el almacenamiento de KV-cache casi 6× manteniendo el rendimiento en contexto largo, lo que hace viable la ventana de 1M tokens.

Sobre ese backbone se acoplan dos encoders nativos: un ViT de 729M parámetros con atención de ventana híbrida para imagen y vídeo, y un encoder de audio de 261M parámetros inicializado desde los pesos de MiMo-Audio. El modelo incorpora además tres módulos ligeros de Multi-Token Prediction (329M en total, FFN densas) que habilitan decodificación especulativa para acelerar la inferencia y mejorar la eficiencia del entrenamiento por RL. El pre-entrenamiento consumió aproximadamente 48 billones de tokens en FP8. El post-entrenamiento combina SFT, RL agéntico a gran escala y Multi-Teacher On-Policy Distillation (MOPD), orientado a tareas de agente y comprensión multimodal.

## Capacidades

- Comprensión y generación de texto con razonamiento de contexto largo (hasta 1M tokens).
- Comprensión de imagen mediante el ViT de 729M parámetros integrado.
- Comprensión de vídeo, con atención de ventana híbrida en el encoder visual.
- Comprensión de audio mediante el encoder dedicado de 261M parámetros.
- Capacidades agénticas: el post-entrenamiento incluye RL agéntico y el modelo está etiquetado como "agent" en Hugging Face.
- Razonamiento multi-paso y flujos de trabajo de agente (según las etiquetas y la descripción del autor).
- Generación de código y tareas de coding evaluadas en los benchmarks del autor.
- Decodificación especulativa mediante Multi-Token Prediction (3 módulos MTP) para acelerar la inferencia.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling / function calling: no se detalla explícitamente en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, apoyándose en la atención híbrida para contener el coste de KV-cache.
- Agentes autónomos multi-paso: el entrenamiento con RL agéntico y las etiquetas de "agent" lo orientan a tareas de planificación y ejecución encadenada, integrándose en orquestadores de agentes que requieran razonamiento sobre observaciones multimodales.
- Comprensión de vídeo para moderación o análisis: el encoder visual con atención de ventana híbrida permite procesar secuencias de vídeo y extraer descripciones, resúmenes o alertas sobre contenido.
- Transcripción y análisis de audio: el encoder de audio inicializado desde MiMo-Audio permite tareas de comprensión de habla y sonido combinadas con razonamiento textual en la misma conversación.
- Asistentes de atención al cliente multimodales: conversaciones multi-turno donde el usuario adjunta capturas, audios o vídeos, aprovechando la ventana de contexto larga para mantener el historial completo de la sesión.
- Generación y revisión de código en pipelines: las capacidades de coding evaluadas por el autor permiten integrarlo en revisión automatizada de PRs o generación de parches, con la ventaja del contexto largo para repositorios completos.
- Procesamiento de documentación técnica con imágenes y diagramas: combinación de OCR implícito vía ViT y razonamiento textual sobre manuales, planos o esquemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia gráficas de resultados (multimodal, coding/agent y long-context) en formato imagen, pero no incluye los valores numéricos en texto, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 310B parámetros totales, los pesos en FP8 requieren aproximadamente 310 GB, a los que hay que sumar el coste de KV-cache y activaciones. No cabe en una sola GPU de consumo.
- GPU recomendadas: despliegue multi-GPU con A100 80GB, H100 80GB o H200; se necesitan al menos 4× A100/H100 80GB en FP8 para alojar los pesos, y más para contexto largo.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta consumer. Solo sería posible con cuantizaciones agresivas no documentadas en la información disponible.
- Opciones de despliegue: transformers (librería declarada, con custom_code). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles. Los módulos MTP están diseñados para acelerar la inferencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| MiMo-V2.5 | 310B / 15B | 1M | Texto, imagen, vídeo, audio | MIT |
| MiMo-V2.5-Pro | 1,02T / 42B | no disponible en la información | Texto, imagen, vídeo, audio (misma familia) | MIT |
| MiMo-V2.5-Base | no disponible | 256K | no disponible | MIT |

No se dispone de datos de benchmarks ni de especificaciones de modelos de otros fabricantes en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino según la model card; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni tasas de alucinación en la información disponible.
- Sesgos: no se detallan análisis de sesgo en la model card.
- Actualización de configuración: el autor advierte que `config.json` y `tokenizer_config.json` se actualizaron tras el lanzamiento inicial (commit 4da2748); usar versiones antiguas puede degradar el rendimiento. Es necesario volver a descargar esos ficheros.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de los datos de entrenamiento, no detalladas.
- Contexto largo: aunque se anuncia 1M de tokens, el rendimiento efectivo a esa longitud no está cuantificado en la información disponible.
- Tool calling: no se confirma explícitamente el soporte de function calling en la información proporcionada.
- Despliegue: el tamaño (310B) exige infraestructura multi-GPU; no hay confirmación de soporte en motores de inferencia de alto rendimiento como vLLM o TGI.
- Multimodalidad: los benchmarks multimodales se publican solo como imágenes, sin cifras verificables en texto.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.5
- Variante Base: https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Base
- ModelScope (Base): https://modelscope.cn/models/XiaomiMiMo/MiMo-V2.5-Base
- ModelScope (V2.5): https://modelscope.cn/models/XiaomiMiMo/MiMo-V2.5
- Blog: https://mimo.xiaomi.com/mimo-v2-5
- Plataforma API: https://platform.xiaomimimo.com
- Studio: https://aistudio.xiaomimimo.com
- Repositorio MiMo-V2-Flash: https://github.com/XiaomiMiMo/MiMo-V2-Flash
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
