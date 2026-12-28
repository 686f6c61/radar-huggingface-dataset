# Sariel00/Cecilia_srv

## Resumen

Cecilia es un sistema completo de inferencia local para placas Rockchip RK3588, publicado por el usuario Sariel00 en Hugging Face. Más que un modelo individual, es un despliegue integral que empaqueta varios modelos base (Ling-3.0-tiny, Ming-3.0-audio-tiny, M5-TTS-50M-VoiceClone, WeMM-Embedding-Omni-0.9B, EmbeddingGemma 2, PP-OCRv6) junto con servicios propios para conversación, transcripción, síntesis de voz, visión, búsqueda web, memoria local y animación facial.

El objetivo es ofrecer un asistente multimodal completamente offline sobre una placa de desarrollo de bajo consumo mediante el acelerador NPU RKNPU. El repositorio expone interfaces OpenAI-compatibles para chat, embeddings y TTS, además de un framework de agentes con tool calling, MCP y gestión de conocimiento documental. El proyecto se actualiza activamente (última revisión en diciembre de 2026) y combina modelos en formato ONNX y safetensors optimizados para inferencia edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multimodal con múltiples componentes: LLM transformer (Ling-3.0-tiny), audio-LLM (Ming-3.0-audio-tiny), TTS (M5-TTS-50M-VoiceClone), embeddings (WeMM-Embedding-Omni-0.9B y EmbeddingGemma 2), OCR (PP-OCRv6) y detección de objetos |
| Parametros totales | No disponible (depende del componente; M5-TTS declarado con 50M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (RKNPU); safetensors |
| Idiomas soportados | zh, en |
| Licencia | Component-specific (Apache-2.0 para código propio, AGPL-3.0-only para backend NPU, CC BY-NC 4.0 para Ling, MIT para Ming Audio) |
| Formato de pesos | ONNX, safetensors, custom-format |

## Arquitectura y entrenamiento

Cecilia no es un modelo entrenado desde cero, sino un orquestador que compone varios modelos preentrenados publicados por terceros. El núcleo lingüístico es inclusionAI/Ling-3.0-tiny y el módulo de audio es inclusionAI/Ming-3.0-audio-tiny. Sobre Ling se aplica un LoRA denominado JEV para tareas de decisión (selección entre opciones, verdadero/falso, ranking). La síntesis de voz combina dos rutas: M5-TTS-50M-VoiceClone (base de ASLP-lab) y una variante denominada Hojo.

Los pesos se ejecutan mayoritariamente en formato ONNX sobre el NPU RK3588 (RKNPU), con un backend C++ para las inferencias y un gateway en Python que coordina los servicios por IPC. El proyecto incluye un framework de agentes con memoria persistente, base de conocimiento local (zvec), búsqueda web opcional, gestión de archivos y capacidades de generación de animación facial y esquelética. La información sobre datos de entrenamiento y metodología específica del LoRA JEV no está disponible en la model card.

## Capacidades

- Generación de texto en chino e inglés mediante `cecilia-ling3-tiny`.
- Comprensión de audio y conversación a partir de grabaciones mediante `cecilia-ming3-audio-tiny`.
- Reconocimiento automático de voz con marcas de tiempo (`cecilia-sbf-asr`).
- Síntesis de voz y clonación de timbre con subtítulos alineados y marcas de boca para animación facial (`cecilia-hojo-tts`, `cecilia-m5-tts`).
- Detección de objetos, segmentación y OCR en chino e inglés (`cecilia-vision`).
- Embeddings multimodales para búsqueda entre texto, imagen, audio y vídeo (`cecilia-wemm-embedding-omni-0.9b`, `cecilia-embeddinggemma-2`).
- Framework de agentes con tool calling, MCP, skills y delegación de tareas (`cecilia-agent`).
- Búsqueda web opcional (`cecilia-web`) y consulta a base de conocimiento documental (`cecilia-documents`).
- Memoria persistente entre sesiones (`cecilia-memory`).
- Generación de animación esquelética Core27 y curvas de expresión facial ARKit (`cecilia-ardy-core8`, `cecilia-ardy-mini`, `cecilia-express4d`).
- Reconocimiento de intenciones mediante el LoRA JEV con probabilidades de candidato.
- Lectura de PDF, imágenes y texto como adjuntos en la conversación.
- Interfaz de chat en streaming con conexión WebSocket para conversación bidireccional continua con interrupción.

## Casos de uso

- Terminal de voz de escritorio: combinando ASR, agente y TTS se construye un asistente por voz que funciona íntegramente en local, sin envío de audio a servicios externos, útil en entornos de privacidad estricta.
- Transcripción de reuniones con marcas de tiempo: `cecilia-sbf-asr` produce transcripciones offline alineadas temporalmente, aptas para actas o búsqueda posterior mediante la base de conocimiento.
- Generación de voz personalizada con clonación: aplicaciones de accesibilidad o doblaje pueden registrar una voz y sintetizar texto en tiempo real con subtítulos sincronizados.
- Atención en puntos de información físicos: un dispositivo montado en una placa RK3588 puede responder consultas de manuales y documentos usando `cecilia-documents` con citas a la fuente.
- Análisis de documentos escaneados: la ruta de visión + OCR extrae texto de manuales o placas fotografiadas y permite al agente consultarlos en conversaciones posteriores.
- Búsqueda multimodal en archivos multimedia: `cecilia-wemm-embedding-omni-0.9b` permite buscar imágenes o audio describiendo con texto lo que se quiere encontrar.
- Personajes animados interactivos: la combinación de TTS con marcas de boca y los módulos de animación (`cecilia-ardy-core8`, `cecilia-express4d`) permite generar un avatar que habla y se mueve en sincronía.
- Prototipos de agentes autónomos en edge: el framework de agentes con memoria y MCP permite desplegar flujos multi-paso localmente sin depender de nube.
- Experimentación con inferencia NPU: útil como referencia de proyecto completo sobre RK3588/RKNPU para medir latencias y consumos (`benchmark.md`) antes de diseñar productos propios.

## Benchmarks y rendimiento

La model card incluye un documento separado (`benchmark.md`) con mediciones por placa (NanoPC-T6 LTS, M6 y otras), contexto, cuantización y recursos. Esos datos no se reproducen en la información proporcionada, por lo que:

No se han publicado porcentajes de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El proyecto reporta únicamente métricas de latencia y throughput dependientes del hardware, que no se incluyen aquí.

## Requisitos de hardware

- Hardware objetivo: Rockchip RK3588 con NPU (RKNPU). Ejemplos citados: NanoPC-T6 LTS y placas M6.
- El repositorio completo ocupa 20,1 GB, y la inferencia se reparte entre NPU y CPU.
- No está pensado para GPU convencional; es un sistema de inferencia edge.
- Requisitos de sistema: sesión de usuario systemd, permisos de acceso DRM a RKNPU, rsync, sudo para instalación.
- Despliegue mediante `deploy/install.sh` con perfiles `lts` (y otros perfiles para distintas placas).
- Modos de rendimiento configurables: «performance» (restringido a cuatro núcleos grandes, DVFS activado), «balanced» (todos los núcleos, DVFS activado) y «power saving» (DVFS dinámico).
- Consumo, VRAM/RAM exactos y latencias concretas: consulte el documento `benchmark.md` del propio repositorio (no reproducido en esta ficha).

## Comparativa con modelos similares

No existe una categoría directa equivalente, ya que Cecilia es un sistema compuesto y no un modelo único. Como referencia de los modelos base:

| Aspecto | Cecilia (sistema) | Ling-3.0-tiny | Ming-3.0-audio-tiny | M5-TTS-50M-VoiceClone |
|---|---|---|---|---|
| Tipo | Sistema multimodal edge | LLM base | Audio-LLM | TTS |
| Parámetros | No disponible | No disponible | No disponible | 50M |
| Idiomas | zh, en | No disponible | No disponible | No disponible |
| Licencia | Component-specific | CC BY-NC 4.0 | MIT | No disponible |
| Formato | ONNX, safetensors, custom | No disponible | No disponible | No disponible |
| Despliegue | RKNPU offline | No disponible | No disponible | No disponible |

Para alternativas comparables de extremo a extremo en edge, no se dispone de datos verificables en la información proporcionada ("no disponible").

## Limitaciones y advertencias

- Licencia heterogénea por componente: la licencia de Ling (CC BY-NC 4.0) **prohíbe uso comercial** en ese componente. Para producción comercial, verifique la compatibilidad de cada módulo en `runtime/NOTICES.md`.
- El código propio es Apache-2.0, pero el backend NPU es AGPL-3.0-only, lo que puede condicionar proyectos propietarios si se redistribuye.
- Idiomas limitados a chino e inglés; no conviene usarlo para castellano, catalán, euskera, gallego u otros.
- La gateway y el panel de control **no tienen autenticación incorporada**; están pensados para entornos de confianza de un solo usuario. Exponerlos al público requiere añadir un proxy de autenticación.
- Como cualquier sistema compuesto por modelos LLM, hay riesgo de alucinación en respuestas generadas y en citas a documentos; conviene validar referencias.
- Los modelos están optimizados para NPU RK3588; en otras plataformas el rendimiento, los formatos y la disponibilidad de operadores pueden variar.
- La memoria entre sesiones se comparte por agente, lo que conviene tener en cuenta si distintos usuarios finales acceden al mismo servicio.
- La ficha del modelo base Ling indica CC BY-NC 4.0 y el autor la declara en la sección de licencias; no se especifican cláusulas adicionales en la información disponible.
- El proyecto se actualiza con frecuencia; la API puede cambiar entre versiones. Versione y ancle el commit antes de llevar a producción.
- No hay garantía explícita de exactitud en OCR ni en detección de objetos; los resultados deben revisarse en contextos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/Sariel00/Cecilia_srv
- Modelos y licencias: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/models/README.md
- Benchmarks de placa: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/benchmark.md
- Documentación de sistema y despliegue: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/SYSTEM.md
- Documentación del agente: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/AGENT.md
- Documentación de LLM y JEV: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/LLM.md
- ASR: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/ASR.md
- Live (voz continua): https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/LIVE.md
- TTS: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/TTS.md
- Animación: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/ANIMATION.md
- Embeddings: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/EMBEDDING.md
- Ficheros y visión: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/FILES.md y https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/VISION.md
- Knowledge base: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/KNOWLEDGE.md
- zvec storage: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/docs/STORAGE.md
- Licencia del proyecto: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/LICENSE
- Avisos de runtime y modelos: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/runtime/NOTICES.md
- Terceros del backend: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/runtime/backend/THIRD_PARTY_NOTICES.md
- Modelos base referenciados: inclusionAI/Ling-3.0-tiny, inclusionAI/Ming-3.0-audio-tiny, ASLP-lab/M5-TTS-50M-VoiceClone, tencent/WeMM-Embedding-Omni-0.9B, google/embeddinggemma-2, Cactus-Compute/mirage, PaddlePaddle/PP-OCRv6_small_det_onnx, PaddlePaddle/PP-OCRv6_small_rec_onnx (todos en Hugging Face).
