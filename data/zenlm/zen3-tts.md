# zenlm/zen3-tts

## Resumen

zen3-tts (ID en Hugging Face: `zenlm/zen3-tts`) es un modelo de síntesis de voz (text-to-speech) multilingüe publicado bajo el paraguas del proyecto Zen LM, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. El modelo se presenta como parte de la suite de audio de Zen LM y está marcado por el propio autor como un checkpoint "legacy / archival" dentro del catálogo, no certificado para generación de texto flagship. Su pipeline declarado en el Hub es `text-to-speech`, y los tags incluyen `speech-synthesis`, `voice-cloning` y `12hz`, lo que sugiere un enfoque de tokenización de audio a 12 Hz típico de los codecs neuronales modernos.

El checkpoint tiene 1.928.677.440 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 4,5 GB, publicado en formato safetensors y con integración con la librería `transformers`. Soporta inglés y chino (`en`, `zh`), y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integración en productos propios sin restricciones adicionales más allá de las obligaciones de atribución de la licencia.

Su relevancia ahora es limitada pero concreta: es un modelo abierto con clonación de voz y licencia permisiva, útil para prototipos de doblaje, accesibilidad y pipelines de audio en inglés y chino. Dado que el propio autor lo califica como checkpoint legacy y no ofrece datos de benchmarks ni de entrenamiento en la model card, debe evaluarse como una opción de utilidad más que como un modelo competitivo de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de arquitectura `qwen3_tts` en el Hub; sin detalle de capas en la model card) |
| Parametros totales | 1.928.677.440 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`), chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los únicos indicios técnicos son el tag de arquitectura `qwen3_tts` en el Hub, el pipeline `text-to-speech` y los tags `voice-cloning` y `12hz`. El tag 12 Hz apunta a un esquema de tokenización de audio a 12 tokens por segundo, habitual en codecs neuronales de voz que reducen la tasa de tokens para facilitar la generación secuencial con transformers, pero no se detalla en la información disponible cómo se implementa exactamente ni qué decoder de audio se usa.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de refinamiento como RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa, atención lineal o estrategias de streaming. Todo ello debe considerarse no disponible a partir de la model card publicada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés y chino.
- Clonación de voz, según el tag `voice-cloning` del Hub (sin documentación de cómo se realiza el condicionamiento).
- Generación de audio a 12 Hz de tasa de tokens de audio, según el tag `12hz`.
- Compatibilidad con `transformers` y con endpoints compatibles según el tag `endpoints_compatible`.
- Descarga directa mediante `huggingface_hub.snapshot_download`, con ejemplo oficial en la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, matemáticas ni código.

## Casos de uso

- Doblaje y localización de vídeo en inglés y chino: el modelo puede generar locuciones a partir de guiones de texto en ambos idiomas, aprovechando la clonación de voz para mantener una voz consistente por personaje o por marca.
- Audiolibros y narración accesible: integrado en un pipeline que trocee el texto en párrafos y llame al modelo por fragmentos, permite generar audio narrado con la licencia Apache-2.0 sin coste de licencia por uso comercial.
- Asistentes de voz en aplicaciones bilingües inglés/chino: sirve como capa TTS de un asistente que ya gestione el diálogo con un LLM, dado que el modelo solo cubre la síntesis de voz.
- Prototipos de clonación de voz para accesibilidad: usuarios que hayan perdido la voz pueden usar una muestra propia para generar locuciones personalizadas, siempre que se cumplan las obligaciones legales y éticas de consentimiento.
- Generación de avisos y locuciones para sistemas de megafonía o IVR: con 1,9 mil millones de parámetros y pesos safetensors, es viable desplegarlo en servidores modestos para generar mensajes pregrabados bajo demanda.
- Investigación en síntesis de voz y codecs a 12 Hz: el checkpoint sirve como referencia reproducible para estudiar tokenización de audio de baja tasa con licencia permisiva, dado que el propio autor lo ha marcado como legacy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 7,7 GB solo para pesos (1.928.677.440 × 4 bytes), más activaciones y buffers de audio. Con cuantización a fp16/bf16, alrededor de 3,9 GB para pesos; en int8, cerca de 1,9 GB; en int4, cerca de 1 GB, aunque no se listan cuantizaciones oficiales.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, cabría en RTX 3090/4090 (24 GB) en fp16 sin problemas, y potencialmente en GPUs consumer de 8-12 GB si se cuantiza.
- Cabe en GPU consumer: sí, en fp16 en tarjetas de 8 GB o más con margen, y en cuantizaciones menores en tarjetas de 4-6 GB, aunque esto es una estimación, no un dato del autor.
- Opciones de despliegue: la model card solo muestra `transformers` con `huggingface_hub.snapshot_download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen3-tts | 1.928.677.440 | no disponible | en, zh | Apache-2.0 | Hugging Face (8 descargas, 0 likes en la fecha de consulta) |
| Otros modelos de la familia Zen LM (p. ej. zenlm/zen7-35b-a3b, zenlm/zen6-nano) | 35B-A3B / nano (según IDs) | no disponible | no disponible | no disponible en la información facilitada | Hugging Face, citados por el autor como modelos flagship de texto |
| Modelos TTS open-weight comparables (p. ej. familias de codecs neuronales de baja tasa) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye benchmarks ni inventario de modelos TTS comparables con datos verificables, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El propio autor marca el checkpoint como legacy / archival y no certificado para el estándar flagship de generación de texto de Zen LM, por lo que no debe tratarse como un modelo activo de referencia.
- No hay datos de entrenamiento, ni de composición del dataset, ni de sesgos conocidos; esto impide evaluar riesgos de sesgo de idioma, género o acento.
- Al ser un modelo TTS generativo, existe riesgo de artefactos de audio, prosodia incorrecta y errores de pronunciación, especialmente fuera de los idiomas `en` y `zh`; no se recomienda su uso en idiomas distintos de los declarados.
- La clonación de voz tiene implicaciones legales y éticas: requiere consentimiento explícito de la persona cuya voz se clona y puede estar sujeta a normativa sobre deepfakes en la UE y otros territorios.
- La licencia Apache-2.0 permite uso comercial, pero obliga a conservar avisos de copyright y la licencia en redistribuciones, y a indicar cambios realizados.
- No se han publicado benchmarks, por lo que no hay evidencia pública de calidad objetiva frente a alternativas.
- Con solo 8 descargas y 0 likes en el Hub en la fecha de consulta, el ecosistema y el soporte de la comunidad son muy limitados; no se documenta compatibilidad con frameworks de inferencia optimizada.
- No hay información sobre el tamaño máximo de texto de entrada ni sobre el comportamiento en textos largos o con marcas técnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-tts
- Zen LM: https://zenlm.org
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Modelo flagship Zen LM citado por el autor: https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo Zen LM nano citado por el autor: https://huggingface.co/zenlm/zen6-nano
- Perfiles de liderazgo citados en la model card: https://www.linkedin.com/in/antje-worring/ y https://www.linkedin.com/in/zeekay/
- Paper, blog, repositorio de código y demo: no disponible en la información proporcionada.
