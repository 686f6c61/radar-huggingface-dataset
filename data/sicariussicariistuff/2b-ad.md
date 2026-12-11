# SicariusSicariiStuff/2B-ad

## Resumen

2B-ad es un ajuste fino (fine-tune) del modelo google/gemma-2-2b-it desarrollado por el usuario SicariusSicariiStuff, orientado a escritura creativa, generación de ficción y role-play. Aunque se presenta comercialmente como un modelo "2B", el recuento real de parámetros en safetensors es de 3.204.179.712 (aproximadamente 3.200 millones), un sobredimensionamiento que el propio autor atribuye a un comportamiento de versiones antiguas de mergekit al gestionar la lm_head durante una fusión previa de modelos. Se distribuye en bfloat16 y FP32 según la model card, con un repositorio de 12,8 GB.

El modelo parte de la arquitectura Gemma 2 de Google (transformer decoder-only con atención local/global alternada y soft-capping de logits), heredando la ventana de contexto y el tokenizador del modelo base. Su propuesta de valor es ofrecer capacidades de role-play y narrativa sorprendentemente sólidas para su reducido tamaño, con un nivel de censura bajo (el autor lo puntúa con 7,3 sobre 10, donde 10 equivale a completamente sin censura). Está pensado para despliegue en hardware modesto, incluyendo GPUs de consumo e incluso dispositivos ARM mediante cuantizaciones Q4_0.

La relevancia actual del modelo radica en su relación calidad/tamaño para tareas creativas y de rol, junto con un ecosistema amplio de cuantizaciones (GGUF, EXL2, FP8, ARM) que facilitan su integración en llama.cpp, Ollama, ExLlamaV2 y otros runners. No obstante, se trata de un modelo de nicho, sin benchmarks publicados y con licencia Gemma, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), fine-tune de google/gemma-2-2b-it |
| Parámetros totales | 3.204.179.712 (≈3,2 B; el autor lo comercializa como "2B") |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 2 2B; el autor no la especifica) |
| Tipos de cuantización | FP32 (base), FP16, FP8, GGUF (estáticas, iMatrix, High-Attention, iMatrix-High-Attention), EXL2 (3.0, 4.0, 5.0, 6.0, 7.0, 8.0 bpw), Q4_0 y Q4_0_High-Attention para ARM |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (bfloat16/FP32); GGUF, EXL2 y FP8 en repos derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 2 de Google: un transformer decoder-only con atención por ventanas alternadas entre capas locales y globales, normalización RMSNorm, activación GeGLU y soft-capping de logits para estabilizar el entrenamiento. El modelo base google/gemma-2-2b-it fue entrenado por Google con un corpus multilingüe masivo y posteriormente alineado mediante instrucción y preferencias (RLHF/DPO según la documentación oficial de Gemma 2). Sobre esa base, SicariusSicariiStuff aplicó una fusión previa (merge) con versiones antiguas de mergekit y después un fine-tune orientado a escritura creativa y role-play.

El autor no detalla en la model card el volumen de tokens de fine-tune, la composición del dataset ni si empleó RLHF o DPO en esta etapa. Sí menciona que el sobredimensionamiento a ~3,2 B parámetros proviene de cómo mergekit gestionaba la lm_head en fusiones de Gemma 2, y que la base se distribuye en FP32. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las propias de Gemma 2. La model card incluye presets de generación recomendados para "assistant mode" (Debug Deterministic y min_p) y un widget de ejemplo, pero sin parámetros numéricos reproducibles en el texto extraído.

## Capacidades

- Generación de texto creativo: ficción, narrativa, diálogos y descripciones con estilo literario.
- Role-play multi-turno: mantiene personajes y contexto conversacional, con nivel de censura bajo (7,3/10 según el autor).
- Escritura de historias y "story generation": el autor lo etiqueta explícitamente para adventure, fiction y creative writing.
- Tareas generales de asistente: la model card indica "all use cases" y ofrece ajustes recomendados para "assistant mode".
- Capacidades heredadas de Gemma 2 2B-it: comprensión lectora básica, resumen y respuesta a instrucciones en inglés.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la model card (aunque el base Gemma 2 es multilingüe, el fine-tune declara solo en).
- Capacidades especiales: sin modo "thinking", sin visión ni audio documentados; el autor no menciona etiquetas think.

## Casos de uso

- Role-play conversacional en local: el modelo mantiene personajes y contexto en conversaciones multi-turno, adecuado para aplicaciones de entretenimiento o compañía virtual desplegadas en una RTX 3060/4060 con cuantización GGUF Q4/Q5.
- Generación de ficción y relatos cortos: útil para autores que necesitan borradores rápidos de escenas, diálogos o tramas; su fine-tune específico en creative writing lo hace más adecuado que el base para este fin.
- Motores de escritura creativa asistida: integrable en editores o herramientas de escritura como backend de sugerencias, con latencia baja por su tamaño (~3,2 B) en GPUs de consumo.
- Prototipado de chatbots de personaje: gracias a su bajo nivel de censura y a las cuantizaciones ARM Q4_0, puede ejecutarse en dispositivos móviles o Raspberry Pi para demos de personajes.
- Generación de contenido narrativo para juegos de rol de mesa: el modelo puede improvisar respuestas de PNJ y descripciones de escenarios en sesiones en vivo, con despliegue local sin dependencia de la nube.
- Investigación sobre alineación y censura: al ser un fine-tune con censura reducida sobre un base alineado, sirve como caso de estudio para medir cómo el fine-tuning erosiona las salvaguardas del modelo original.
- Fine-tune posterior especializado: su tamaño contenido y su licencia Gemma permiten usarlo como base para ajustes adicionales en dominios creativos concretos (por ejemplo, un género literario específico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,4 GB en FP16 (3,2 B × 2 bytes); ~12,8 GB en FP32; ~2-3 GB en GGUF Q4; ~3-4 GB en GGUF Q5/Q6; ~3,5-5 GB en EXL2 4.0-6.0 bpw.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; A100/H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥6 GB de VRAM para FP16 y ≥4 GB para cuantizaciones GGUF Q4/Q5; también en iGPU y dispositivos ARM con Q4_0.
- Opciones de despliegue: llama.cpp y Ollama (GGUF), ExLlamaV2 (EXL2), vLLM y TGI (safetensors FP16/FP8), transformers con PyTorch, y runners móviles para ARM.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, se espera throughput alto en GPUs de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2B-ad (este) | ~3,2 B | no disponible | Role-play y ficción, censura baja | Gemma | Hugging Face, cuantizaciones múltiples |
| google/gemma-2-2b-it | ~2,6 B | 8K tokens (según documentación oficial de Gemma 2) | Asistente general alineado | Gemma | Hugging Face, amplio ecosistema |
| Mistral-7B-Instruct | ~7,2 B | 32K tokens | Asistente general | Apache 2.0 | Hugging Face, muy extendido |
| Qwen2.5-3B-Instruct | ~3,1 B | 32K tokens | Asistente general multilingüe | Apache 2.0 | Hugging Face, cuantizaciones GGUF |

La comparativa se limita a parámetros, contexto declarado y licencia; no hay benchmarks públicos de 2B-ad que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Gemma 2 y de un fine-tune creativo, puede reproducir sesgos de género, culturales y de representación presentes en los datos de entrenamiento.
- Riesgo de alucinación: alto en tareas factuales, ya que el fine-tune prioriza creatividad y role-play sobre veracidad; no debe usarse como fuente de datos sin verificación.
- Limitaciones de contexto e idioma: solo declara inglés; la longitud de contexto no está especificada y conviene asumir la del base (~8K) hasta confirmación.
- Restricciones de licencia: licencia Gemma, que impone condiciones de uso (incluida una política de uso aceptable y obligaciones de atribución); revisar los términos antes de uso comercial.
- Caveat de producción: el nivel de censura es bajo (7,3/10), por lo que puede generar contenido no apto para entornos sensibles; requiere filtros adicionales si se despliega de cara al público.
- Tamaño real superior al nominal: el modelo tiene ~3,2 B parámetros pese a etiquetarse como "2B", lo que afecta a las estimaciones de VRAM y latencia.
- Sin benchmarks ni documentación de entrenamiento: no hay métricas objetivas ni detalles del dataset de fine-tune, lo que dificulta evaluar su calidad de forma reproducible.
- Modelo de nicho y mantenimiento incierto: el autor indica que podría reentrenarlo "quizás", sin compromiso; la fecha de actualización del repo (2026) no implica nuevas versiones del modelo.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/SicariusSicariiStuff/2B-ad
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- GGUF estáticas: https://huggingface.co/SicariusSicariiStuff/2B-ad_GGUFs
- GGUF iMatrix: https://huggingface.co/SicariusSicariiStuff/2B-ad_iMatrix
- GGUF High-Attention: https://huggingface.co/SicariusSicariiStuff/2B-ad_GGUF_HA
- GGUF iMatrix-High-Attention: https://huggingface.co/SicariusSicariiStuff/2B-ad_HA_NL
- EXL2 3.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B-ad-EXL2-3.0bpw
- EXL2 4.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B-ad-EXL2-4.0bpw
- EXL2 5.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B-ad-EXL2-5.0bpw
- EXL2 6.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B-ad-EXL2-6.0bpw
- EXL2 7.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B-ad-EXL2-7.0bpw
- EXL2 8.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B-ad-EXL2-8.0bpw
- FP8: https://huggingface.co/SicariusSicariiStuff/2B-ad_FP8
- ARM Q4_0: https://huggingface.co/SicariusSicariiStuff/2B-ad_ARM
- ARM Q4_0 High-Attention: https://huggingface.co/SicariusSicariiStuff/2B-ad_ARM_HA
- Apoyo al autor: https://ko-fi.com/sicarius
