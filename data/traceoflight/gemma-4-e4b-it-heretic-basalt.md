# TraceofLight/Gemma-4-E4B-it-heretic-Basalt

## Resumen

Gemma-4-E4B-it-heretic-Basalt es un empaquetado en formato Basalt (FP8) del modelo TraceofLight/Gemma-4-E4B-it-heretic, a su vez un fine-tune "abliterated" o decensored del Gemma 4 E4B instruct de Google DeepMind. El modelo es multimodal de tipo any-to-any: acepta texto, imagen, vídeo y audio como entrada, e incluye en un único fichero los torres de visión y audio junto con un drafter MTP (multi-token prediction) para decodificación especulativa.

El pack está pensado para el motor Basalt (fork con soporte experimental de Gemma 4 E4B, rama `feature/gemma4-e4b_multimodal`), con atención, MLP y cabeza de salida en FP8 (E4M3), embeddings de tokens y torres de visión/audio en BF16, y proyecciones PLE en FP8 sobre tabla BF16. El fichero `Gemma-4-E4B-it-heretic-F8.basalt` ocupa 11,86 GiB y se sirve con `basalt serve ... --vision dynamic`.

Su relevancia radica en que combina un modelo multimodal pequeño (categoría E4B) con cuantización FP8 y decodificación especulativa, alcanzando 316,5 tok/s en una RTX 5080 con 4 tokens de borrador, y en que aplica una modificación de alineación (heretic) que reduce drásticamente los rechazos. La licencia declarada es Apache-2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) con torres de visión y audio y drafter MTP para decodificación especulativa; detalles internos no disponibles |
| Parámetros totales | no disponible (categoría E4B según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3) en atención, MLP y cabeza de salida; proyecciones PLE en FP8 con tabla BF16; embeddings de tokens, torres de visión y audio y drafter MTP en BF16/FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (license_link apunta a la licencia de Gemma 4 de Google) |
| Formato de pesos | Basalt (fichero único `Gemma-4-E4B-it-heretic-F8.basalt`, 11,86 GiB); repo de 12,7 GB |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E4B-it` (Google DeepMind) y ha pasado por dos etapas de modificación: primero un fine-tune "heretic" (abliterated/decensored) en `TraceofLight/Gemma-4-E4B-it-heretic`, y después una conversión a FP8 en formato Basalt. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica principal del pack es la integración en un solo fichero de las torres de visión y audio (en BF16) y del drafter MTP `google/gemma-4-E4B-it-assistant` (en FP8), lo que permite entrada de imagen, vídeo y audio junto con decodificación especulativa. La cuantización FP8 se aplica a atención, MLP y cabeza de salida, mientras que las proyecciones PLE se mantienen en FP8 sobre una tabla BF16. Según la model card, frente al modelo BF16 del que se convirtió, la divergencia KL media en texto (4.088 posiciones) es de 0,0068, con un 97,4 % de coincidencia en el token top-1 en modo greedy.

## Capacidades

- Generación de texto multimodal: entrada de texto, imagen, vídeo y audio (pipeline `any-to-any`).
- Procesamiento de audio con troceado automático en bloques de 30 segundos para audios más largos.
- Decodificación especulativa mediante drafter MTP incluido en el pack (2 y 4 tokens de borrador).
- Modo "heretic"/abliterated: alineación modificada para reducir rechazos (1 rechazo en los primeros 100 prompts de `mlabonne/harmful_behaviors` según el detector de palabras clave de Heretic sobre los primeros 100 tokens de respuesta).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).
- Modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de vídeo e imagen en local: el pack activa visión con `--vision dynamic` y permite describir o extraer información de fotogramas y vídeos (con FFmpeg instalado) en una GPU de consumo como la RTX 5080, sin depender de APIs externas.
- Transcripción y comprensión de audio: entrada de audio en WAV (u otros formatos con FFmpeg) con troceado de 30 segundos; útil para resúmenes de reuniones o clasificación de llamadas, aplicando VAD previo para evitar segmentos silenciosos.
- Asistentes conversacionales con baja tasa de rechazo: el ajuste heretic reduce los rechazos en dominios sensibles (1 de 100 en el conjunto de prueba), adecuado para entornos de investigación donde se necesita explorar respuestas sin filtros excesivos.
- Generación de texto de alta velocidad en producción: con decodificación especulativa alcanza 316,5 tok/s en RTX 5080 (4 tokens de borrador), lo que lo hace viable para chat interactivo con baja latencia en una sola GPU.
- Evaluación de cuantización FP8: la métrica de KLD (0,0068) y la coincidencia top-1 (97,4 %) permiten usar este pack como referencia para estudiar el impacto de FP8 en modelos multimodales pequeños.
- Prototipado de pipelines any-to-any: al incluir visión, audio y drafter en un único fichero Basalt, simplifica el despliegue de demostraciones que combinan varias modalidades en un solo proceso `basalt serve`.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KLD media (texto, 4.088 posiciones) frente a BF16 | 0,0068 |
| Coincidencia token top-1 (greedy) frente a BF16 | 97,4 % |
| Rechazos en primeros 100 prompts de `mlabonne/harmful_behaviors` | 1 |
| Generación sin drafting (RTX 5080, greedy) | 154,8 tok/s |
| Generación con 2 tokens de borrador | 292,4 tok/s |
| Generación con 4 tokens de borrador | 316,5 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a la del modelo BF16 para la comparación con el `google/gemma-4-E4B-it` original.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 11,86 GiB, por lo que se necesita al menos ~12-14 GiB de VRAM para cargarlo completo en FP8/BF16; la model card no da una cifra oficial de VRAM.
- GPU recomendadas: RTX 5080 (medida en la model card, 316,5 tok/s con drafting); GPUs con 16 GiB o más de VRAM son el mínimo práctico. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~16 GiB de VRAM (la RTX 5080 es el caso medido).
- Opciones de despliegue: motor Basalt (fork `TraceofLight/basalt`, rama `feature/gemma4-e4b_multimodal`), con `basalt serve Gemma-4-E4B-it-heretic-F8.basalt --vision dynamic`. No hay soporte en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 154,8 tok/s sin drafting, 292,4 tok/s con 2 tokens de borrador y 316,5 tok/s con 4 tokens de borrador, en una RTX 5080 con una petición y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-heretic-Basalt (este) | categoría E4B (no disponible) | no disponible | texto, imagen, vídeo, audio | Apache-2.0 (enlace a licencia Gemma 4) | Hugging Face, motor Basalt (rama experimental) |
| google/gemma-4-E4B-it | categoría E4B (no disponible) | no disponible | texto, imagen, vídeo, audio | Apache-2.0 | Hugging Face, ecosistema oficial |
| TraceofLight/Gemma-4-E4B-it-heretic | categoría E4B (no disponible) | no disponible | texto, imagen, vídeo, audio | Apache-2.0 | Hugging Face, formato BF16 |

La comparativa con otros modelos de la misma categoría (por ejemplo, otros modelos any-to-any de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "heretic"/abliterated elimina parte de la alineación de seguridad del modelo base; puede producir contenido que el Gemma 4 original rechazaría. Adecuado solo para investigación y con revisión humana en producción.
- Riesgo de alucinación: no hay datos específicos, pero al ser un modelo de categoría E4B conviene validar salidas en tareas factuales.
- Audio: los audios de más de 30 segundos se trocean en bloques de 30 segundos, lo que puede perder contexto entre segmentos.
- El modelo base puede describir audio silencioso como si contuviera voz; la model card recomienda aplicar VAD antes y enviar solo los segmentos con habla.
- Requiere compilar el fork de Basalt (rama `feature/gemma4-e4b_multimodal`); las versiones oficiales de Basalt no ejecutan Gemma 4 E4B todavía, lo que limita el despliegue en entornos estándar.
- Vídeo y audio distinto de WAV requieren FFmpeg instalado.
- Licencia: se declara Apache-2.0, pero el enlace de licencia remite a los términos de Gemma 4 de Google; verificar las condiciones de uso comercial antes de desplegar.
- Idiomas soportados no declarados; el rendimiento multilingüe no está documentado.
- Contexto máximo no disponible; no se puede planificar el uso en tareas de contexto largo sin verificar el límite real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TraceofLight/Gemma-4-E4B-it-heretic-Basalt
- Modelo base (heretic BF16): https://huggingface.co/TraceofLight/Gemma-4-E4B-it-heretic
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Drafter MTP: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork de Basalt con soporte Gemma 4 E4B: https://github.com/TraceofLight/basalt/tree/feature/gemma4-e4b_multimodal
- Guía de compilación: https://github.com/TraceofLight/basalt/blob/feature/gemma4-e4b_multimodal/docs/building.md
- Heretic: https://github.com/p-e-w/heretic
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README en coreano: ./README.ko.md (relativo al repo)
