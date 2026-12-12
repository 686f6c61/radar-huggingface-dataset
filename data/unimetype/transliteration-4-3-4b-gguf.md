# UnimeType/Transliteration-4.3-4B-GGUF

## Resumen

UnimeType Transliteration 3.0 4B es un modelo de lenguaje especializado en transliteración para métodos de entrada (IME, *input method editor*), desarrollado por UnimeType. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, orientado a convertir texto romanizado o ASCII en escritura nativa para 12 idiomas y 13 modos de salida, incluyendo pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, ruso, griego, vietnamita y lenguas europeas como español, francés, portugués, alemán e italiano.

El modelo resuelve un problema concreto de producto: permitir una única distribución de teclado ASCII que sirva para todos los idiomas, convirtiendo el texto romanizado *in situ* solo cuando el usuario lo desea, y preservando términos en inglés, menciones `@handle`, URLs, rutas de fichero y saltos de línea. Está pensado para inferencia local en el dispositivo (on-device), con variantes cuantizadas GGUF Q4_K_M y Q8_0 que caben en equipos de consumo.

Esta versión 3.0 introduce una arquitectura de entrenamiento "capability-first anti-crutch" con representación balanceada en cuatro vías, mejora la precisión en +16 puntos porcentuales respecto a la 2.0 en el tier 4B, y añade soporte opcional de una retícula de bigramas (lattice) para mejorar el recuerdo de homófonos. El repositorio ocupa 7,2 GB e incluye los pesos en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-4B), ajustado para transliteración determinista |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el repo hermano del mismo tier) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B en BF16 sin cuantizar y se ajusta mediante SFT con un protocolo denominado `unimetype-convert-short-v3`, que emplea 0 tokens de system prompt y trabaja con entrada desnuda o segmentada por sílabas, con soporte opcional de retícula de bigramas. El entrenamiento usa una representación balanceada en cuatro vías: un 47,5% de casos sin Hanzi (entrada romanizada pura o segmentación silábica determinista), un 24,2% de casos con lattice ruidoso o conflictivo, y un 28,3% de casos con lattice limpio de bigramas.

La innovación técnica principal es el diseño "anti-crutch": el modelo debe funcionar de forma autónoma con recuperación difusa de pinyin nativo (confusiones `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y recuperación de intercambio de teclas adyacentes (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶) sin diccionario externo, mientras que los clientes de escritorio de UnimeType pueden además aprovechar una retícula local de bigramas de 0,3 ms para ganar entre 13 y 16 puntos de recuerdo de homófonos y corregir candidatos engañosos mediante contexto circundante. El entrenamiento incluye code-switching real de desarrollador, contexto circundante bidireccional y un léxico personal (lexicon).

## Capacidades

- Transliteración romanizada a escritura nativa para 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de elementos inline: términos en inglés, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Recuperación difusa de pinyin nativo sin diccionario externo (confusiones vocálicas y consonánticas, intercambio de teclas adyacentes).
- Soporte opcional de retícula de bigramas (lattice) para desambiguación de homófonos mediante contexto circundante.
- Manejo de contexto circundante bidireccional (estilo `before … after`) y comas iniciales.
- Léxico personal (lexicon) con coincidencias positivas.
- Generación de texto determinista orientada a conversión, no a diálogo abierto (pipeline `text-generation`, tag `conversational`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Escritura multilingüe con un único teclado ASCII: el usuario escribe en pinyin, romaji o arabizi y el modelo convierte a escritura nativa in situ, evitando cambiar de distribución de teclado entre aplicaciones o a mitad de frase.
- Integración en editores de código y terminales: al preservar fragmentos de código, rutas de fichero y comandos, el modelo permite escribir en un IDE o terminal sin que la transliteración rompa LaTeX, comandos de shell o atajos de teclas (WASD en juegos, atajos de Figma o Blender).
- Mensajería instantánea entre plataformas (Slack, Mail, WhatsApp, WeChat, LINE): conversión en el lugar de texto romanizado a escritura nativa manteniendo menciones y URLs intactas.
- Autocompletado de IME en escritorio: la variante 4B, con P50 de 173 ms en Apple Silicon M5 Pro, sirve como motor de IME de sobremesa con equilibrio entre velocidad y precisión.
- Desambiguación de homófonos asistida por contexto: los clientes de UnimeType pueden combinar la salida del modelo con la retícula local de bigramas para resolver candidatos ambiguos en pinyin chino.
- Corrección de errores tipográficos por teclas adyacentes: recuperación de entradas como `zhegn` o `kaung` sin necesidad de diccionario externo, útil en entornos con teclados físicos y errores de pulsación.
- Procesamiento por lotes de texto romanizado: conversión determinista de corpus romanizados a escritura nativa en pipelines offline, con Q8_0 para máxima fidelidad de cuantización.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B (BF16) | 81,0% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B (MLX 6-bit) | 80,7% (P50 173 ms) |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-4B | 65,0% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega de 648 casos (zero-overlap) | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | DeepSeek V4.1 Flash (cloud) | 29,3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son propias del autor sobre suites de transliteración.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,7–3,5 GB para el tier 4B según la model card (Q4_K_M en el extremo inferior, Q8_0 en el superior).
- GPU recomendadas: no se especifican GPU discretas concretas; el autor reporta latencias en Apple Silicon (M5 Pro, P50 173 ms para 4B con MLX 6-bit).
- Cabe en GPU de consumo: sí, por el tamaño (2,7–3,5 GB), aunque no se detallan modelos concretos de GPU de consumo en la información disponible.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (Modelfiles en el repositorio de GitHub), MLX en Apple Silicon, PyTorch/vLLM con safetensors BF16, y runtimes WebAssembly para la variante 0.8B.
- Latencia y throughput: P50 de 173 ms en M5 Pro para 4B (MLX 6-bit); no se proporcionan cifras de throughput (tokens/s) ni latencias para Q4_K_M/Q8_0 en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (suite 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.0-4B | ~4,2 B | no disponible | 81,0% (BF16) / 80,7% (MLX) | Apache 2.0 | GGUF, safetensors, MLX |
| Transliteration-2.0-4B | ~4 B (tier previo) | no disponible | 65,0% | Apache 2.0 | GGUF, safetensors, MLX |
| Transliteration-3.0-0.8B | ~0,8 B | no disponible | 70,7% | Apache 2.0 | GGUF, safetensors, MLX |
| Transliteration-3.0-9B | ~9 B | no disponible | 43,9% en Holdout-Unspaced 41 | Apache 2.0 | GGUF, safetensors, MLX |
| DeepSeek V4.1 Flash | no disponible | no disponible | 29,3% en Holdout-Unspaced 41 | no disponible | API cloud |

No se dispone de comparativas con otros modelos de transliteración de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está ajustado para transliteración determinista, no para diálogo abierto, razonamiento general ni generación creativa; su uso fuera de la tarea de conversión puede degradar la calidad.
- Precisión no perfecta: incluso en el mejor caso (81,0% en la suite ciega de 648 casos), aproximadamente uno de cada cinco casos falla, lo que exige revisión o corrección en producción.
- Pinyin continuo sin espacios: el rendimiento cae notablemente (41,5% en Holdout-Unspaced 41 para 4B), por lo que la entrada segmentada o con lattice mejora los resultados.
- Dependencia de la retícula de bigramas: la ganancia de 13–16 puntos en recuerdo de homófonos solo está disponible en los clientes de escritorio de UnimeType; los usuarios de API, Ollama o LM Studio no la obtienen.
- Riesgo de alucinación: al ser un modelo generativo, puede producir conversiones plausibles pero incorrectas en entradas ambiguas o fuera de distribución.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-4B, podría heredar sesgos del modelo base.
- Cobertura lingüística limitada a los 12 idiomas y 13 modos declarados; no se garantiza soporte para otras lenguas o variantes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de los componentes de terceros.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita la planificación para entradas largas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub (toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3): https://github.com/UnimeType/transliteration
- Space de playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio web de UnimeType: https://unimetype.com/
- Tier 0.8B (MLX): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Tier 0.8B (safetensors): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Tier 0.8B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Tier 2B (MLX): https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Tier 2B (safetensors): https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Tier 2B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Tier 4B (MLX): https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Tier 4B (safetensors): https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Tier 9B (MLX): https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Tier 9B (safetensors): https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Tier 9B (GGUF): https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
