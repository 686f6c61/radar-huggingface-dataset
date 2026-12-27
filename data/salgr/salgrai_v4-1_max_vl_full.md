# salgr/SalgrAI_v4.1_Max_VL_Full

## Resumen

SalgrAI v4.1 Max VL Full es un modelo multimodal (texto, visión y audio) en ruso e inglés desarrollado por el usuario Salgr, construido mediante ajuste fino supervisado sobre `google/gemma-4-E2B-it`. La arquitectura base es `Gemma4ForConditionalGeneration`, con 35 capas de texto (30 de ventana deslizante de 512 tokens y 5 de atención completa, 20 con KV compartida), dimensión oculta de 1.536, 8 cabezas de consulta y 1 de clave/valor, FFN de 6.144 (12.288 en las capas de doble ancho), ventana de contexto de 131.072 tokens, y codificadores de visión y de audio (12 capas este último).

El modelo suma 5,12B parámetros totales, de los cuales 2,39B corresponden a Per-Layer Embeddings (PLE), 1,855B al modelo de lenguaje, 0,403B a embeddings, 0,307B al codificador de audio y 0,169B al de visión, con aproximadamente 2,3B de parámetros activos efectivos en texto. El ajuste se realizó exclusivamente en BF16 sobre `language_model.layers.*`, manteniendo congelados los tensores de visión, audio y PLE (1.413 de 1.413 tensores bit a bit idénticos al modelo base).

Su relevancia radica en que, según el autor, mejora de forma sustancial los resultados del modelo base en tareas de conocimiento, matemáticas, lógica, código e instrucciones en ruso, sin añadir datos de censura ni de rechazo, y se distribuye con licencia Apache 2.0 en safetensors y GGUF, lo que facilita su despliegue local con `llama.cpp` y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal: 35 capas de texto, 30 de ventana deslizante de 512 y 5 de atención completa, 20 KV compartidas; codificador de visión y de audio de 12 capas) |
| Parámetros totales | 5,12B (2,39B PLE + 1,855B LM + 0,403B embeddings + 0,307B audio + 0,169B visión) |
| Parámetros activos | Aproximadamente 2,3B efectivos en texto (no es MoE; el dato de activos se refiere a PLE y componentes multimodales) |
| Longitud de contexto | 131.072 tokens (configuración recomendada en ejemplos: 32.768) |
| Tipos de cuantización | BF16 (safetensors), GGUF Q8_0 y GGUF Q4_K_M (5,88 BPW) |
| Idiomas soportados | Ruso e inglés (se preservan capacidades multilingües del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 3 shards, 9,6 GB), GGUF (Q8_0 4,7 GB; Q4_K_M 3,2 GB), proyector multimodal `mmproj` GGUF BF16 (942 MB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y conserva su arquitectura completa: 35 capas de texto con atención híbrida (ventana deslizante de 512 tokens en 30 capas y atención completa en 5), 20 capas con KV compartida, dimensión oculta de 1.536, 8 cabezas de consulta y 1 de clave/valor con `head_dim` de 256/512, y FFN de 6.144 con capas de doble ancho de 12.288. El contexto máximo es de 131.072 tokens. Incluye codificador de visión y codificador de audio de 12 capas, más Per-Layer Embeddings (PLE) que aportan 2,39B parámetros de búsqueda.

El ajuste se realizó mediante LoRA en BF16 estrictamente sobre `language_model.layers.*`, con visión, audio y PLE congelados. Según el autor, el dataset cubre código Python verificado por ejecución (incluyendo depuración y trazado), enciclopedia, literatura y gramática en ruso, matemáticas, lógica y razonamiento sobre tablas, aplicaciones HTML/CSS/JS verificadas, conversación coloquial en ruso y DPO anti-bucle. El autor declara 0,00% de solapamiento con benchmarks y ausencia de filas de censura o rechazo. Los 1.413 tensores de visión, audio y PLE son bit a bit idénticos al modelo base; la diferencia L2 en las capas del LM es de 0,766.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con tono natural y comprensión de jerga rusa.
- Razonamiento y conocimiento enciclopédico (ciencia, historia, geografía, tecnología).
- Matemáticas avanzadas, matemáticas multi-paso, lógica y razonamiento sobre tablas y contexto.
- Generación, depuración y trazado de código Python verificado por ejecución.
- Generación de aplicaciones web de archivo único (HTML/CSS/JS) con DOM y JS funcionales.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante codificador de visión congelado.
- Comprensión de audio mediante codificador de audio de 12 capas.
- Seguimiento de instrucciones (`ifeval_ru`) y gestión de memoria de contexto.
- Capacidades multilingües heredadas del modelo base Gemma 4.
- Modo de razonamiento controlable mediante etiquetas think (los benchmarks se reportan en modo `no_think`).
- Compatibilidad con endpoints y con el renderizador/parser `gemma4` de Ollama.

## Casos de uso

- Atención al cliente en ruso: el modelo gestiona conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener historiales largos y referencias a mensajes previos; su ajuste en ruso coloquial y su política sin rechazos lo hacen adecuado para soporte sin fricciones.
- Asistente de programación en producción: genera, depura y traza código Python; puede integrarse en pipelines de CI/CD para explicar fallos de tests o revisar fragmentos, aprovechando su rendimiento en `code_exec`, `code_trace` y `code_debug`.
- Generación de prototipos web: produce aplicaciones HTML/CSS/JS de archivo único funcionales (calculadora, lista de tareas, snake, temporizador), útil para maquetas rápidas o demos internas.
- Tutoría educativa en matemáticas y lógica: resuelve problemas multi-paso y razonamiento sobre tablas, con buen desempeño en `math_adv` y `math_multi`, adecuado para plataformas de aprendizaje en ruso.
- Análisis multimodal de documentos: al combinar visión y texto, puede describir imágenes o extraer información de capturas y fotografías en flujos de atención al cliente o verificación documental.
- Procesamiento de audio en flujos de voz: el codificador de audio permite transcribir o comprender clips en aplicaciones de asistencia por voz, aunque el autor no detalla métricas específicas de audio.
- Búsqueda y respuesta sobre conocimiento enciclopédico en ruso: útil para asistentes de consulta interna o bases de conocimiento, con buen rendimiento en las categorías `sci`, `geo` e `hist` del benchmark del autor.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF Q4_K_M (3,2 GB) y Q8_0 (4,7 GB) permiten ejecutarlo con `llama.cpp` u Ollama en equipos con GPU de consumo.

## Benchmarks y rendimiento

Los datos provienen del benchmark propio del autor (SBKCB), con verificación determinista multi-verificador y sin juez LLM, en BF16 y modo `no_think`.

| Benchmark | SalgrAI v4.1 Max VL Full | Gemma 4 E2B-it (base) | Diferencia |
|---|---|---|---|
| SBKCB V2.1 (300 tareas) | 267/300 (89,0%) | 234/300 (78,0%) | +33 pts (+11,0 pp) |
| SBKCB V2.1: conocimiento | 88/100 (88,0%) | 76/100 | +12 |
| SBKCB V2.1: matemáticas y lógica | 76/80 (95,0%) | 69/80 | +7 |
| SBKCB V2.1: código | 61/70 (87,1%) | 42/70 | +19 |
| SBKCB V2.1: instrucciones, memoria y límites | 42/50 (84,0%) | no disponible | no disponible |
| SBKCB V2.1: nivel difícil (178 ítems) | 156/178 (87,6%) | no disponible | no disponible |
| SBKCB V2.1: precisión numérica | 93/98 (94,9%) | no disponible | no disponible |
| SBKCB V1.0 (150 tareas) | 137/150 (91,3%) | 128/150 (85,3%) | +9 pts (+6,0 pp) |
| SBKCB V1.0: conocimiento | 83/90 (92,2%) | 76/90 | +7 |
| SBKCB V1.0: código | 20/20 (100,0%) | 18/20 | +2 |
| SBKCB V1.0: conversación | 34/40 (85,0%) | no disponible | no disponible |
| Aplicaciones HTML/CSS/JS (5 pruebas) | 5/5 superadas | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente del benchmark del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 (texto y visión): aproximadamente 5,1 GB según el autor, con PLE en CPU.
- VRAM estimada con GGUF Q8_0: alrededor de 4,7 GB para el modelo más 942 MB del proyector multimodal.
- VRAM estimada con GGUF Q4_K_M: alrededor de 3,2 GB más el proyector.
- GPU recomendadas: no disponibles de forma explícita; por tamaño de pesos, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPU de datacenter como A100 o H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF Q4_K_M y Q8_0; en BF16 requiere al menos 6 GB de VRAM con PLE en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--mmproj`), Ollama 0.34+ con renderizador/parser `gemma4`, y `transformers` (scripts `chat_example.py`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| SalgrAI v4.1 Max VL Full | 5,12B totales (~2,3B activos efectivos) | 131.072 | Apache 2.0 | Hugging Face (safetensors, GGUF) | SBKCB V2.1: 89,0% |
| google/gemma-4-E2B-it | 5,12B (mismo base) | 131.072 | Apache 2.0 | Hugging Face | SBKCB V2.1: 78,0% |
| SalgrAI v4.1 Ultra Full | no disponible | no disponible | no disponible | no disponible | SBKCB V2.1: 218/300 (72,7%) |

La única comparativa directa publicada es frente al modelo base y a la versión Ultra Full del mismo autor; no se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son propios del autor, con verificación determinista pero sin evaluación independiente; deben tratarse con cautela.
- El modelo se ajustó sin datos de seguridad ni de rechazo, lo que puede implicar menor alineación en temas sensibles.
- El ajuste se centró en ruso e inglés; el rendimiento en otros idiomas heredados del modelo base no está medido.
- La cuantización GGUF puede degradar ligeramente el rendimiento frente a BF16, aunque el autor no publica métricas comparativas.
- Se recomienda `repetition_penalty=1.0`; valores iguales o superiores a 1,06 degradan etiquetas HTML y código repetidos.
- El modelo puede autoidentificarse como "SalgrAI 4 Max VL Full" o "SalgrAI v4.1 Max VL Full" en conversación casual.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación de sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El tamaño del repositorio (19,6 GB) incluye múltiples formatos; conviene seleccionar solo los archivos necesarios para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/salgr/SalgrAI_v4.1_Max_VL_Full
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Versión en ruso del README: README_RU.md dentro del repositorio
- Archivos de evaluación: carpeta `eval/` del repositorio (informes JSON de SBKCB V2.1 y V1.0)
- Script de ejemplo: `chat_example.py` en el repositorio
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
