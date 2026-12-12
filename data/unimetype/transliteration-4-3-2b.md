# UnimeType/Transliteration-4.3-2B

## Resumen

UnimeType Transliteration 3.0 2B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME, *input method editor*) que convierte texto escrito en alfabeto latino (o ASCII) al script nativo de 12 idiomas, incluyendo pinyin chino, romaji japonés, hinglish, arabizi, cirílico, griego, vietnamita y varias lenguas europeas. Lo desarrolla UnimeType, empresa centrada en teclados unificados multiplataforma, y se distribuye como un *fine-tune* del modelo base Qwen/Qwen3.5-2B, empaquetado principalmente en formato MLX de 6 bits para inferencia local en Apple Silicon.

El modelo resuelve un problema concreto: permitir al usuario mantener una única distribución de teclado ASCII y convertir el texto romanizado en el script nativo solo cuando lo desee, sin cambiar de teclado entre aplicaciones ni a mitad de frase. Está pensado para ejecutarse en el dispositivo (*on-device*), con latencias declaradas de P50 en torno a 106 ms en un Apple M5 Pro para esta variante de 2B.

Con 1.881.825.088 parámetros reales en safetensors, licencia Apache 2.0 y una arquitectura derivada de Qwen3.5, el modelo se posiciona como una pieza de infraestructura de entrada más que como un asistente general. Su relevancia actual radica en la creciente demanda de procesamiento de texto local, privado y de baja latencia para interfaces de escritura multilingüe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (familia qwen3_5) |
| Parámetros totales | 1.881.825.088 (~1,88 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 6-bit (este repo); la familia ofrece BF16 safetensors y GGUF Q4_K_M y Q8_0 en repos separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 6-bit); también BF16 safetensors y GGUF en repos hermanos |
| Modelo base | Qwen/Qwen3.5-2B |
| Librería | mlx |
| Pipeline | text-generation |
| Tamaño del repo | 1,5 GB |
| Protocolo | unimetype-convert-short-v3 (0 tokens de system prompt) |

## Arquitectura y entrenamiento

El modelo es un *fine-tune* supervisado (SFT) del Qwen3.5-2B en precisión BF16 sin cuantizar, posteriormente convertido a MLX 6-bit para su distribución principal. La model card describe el entrenamiento como un «4-Way Capability-First Anti-Crutch Hybrid SFT» con una representación equilibrada en cuatro vías: un 47,5 % de casos sin hanzi (texto romanizado puro) y segmentación silábica determinista («seg»), un 24,2 % de casos con retícula (*lattice*) ruidosa o conflictiva donde el modelo debe sobrescribir candidatos engañosos, y un 28,3 % de casos con retícula Bigram limpia. Esta mezcla busca que el modelo funcione tanto de forma autónoma (sin diccionario externo) como apoyado en una retícula Bigram local de 0,3 ms que aporta entre 13 y 16 puntos porcentuales de recuerdo de homófonos.

Entre las innovaciones técnicas destacadas, la model card menciona el entrenamiento con contexto circundante bidireccional (formato `before … after`), un `lexicon` personal con resistencia a distractores, reconversión cerrada 5× (rejected_outputs) y un *chat template* no-pensante incondicional que incorpora etiquetas think vacías directamente en `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token sin latencia de cadena de pensamiento. El dataset de entrenamiento combina code-switching auténtico de desarrollador y entorno laboral, con preservación de términos en inglés, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea. No se especifica el número total de tokens de entrenamiento ni la composición detallada del corpus.

## Capacidades

- Transliteración determinista de texto romanizado a script nativo en 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish, arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Recuperación de pinyin difuso nativo sin diccionario externo: confusión `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`, y corrección de intercambios de teclas adyacentes (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶).
- Preservación de contenido inline: términos en inglés, `@handles`, URLs, code spans, rutas de fichero, números y saltos de línea.
- Soporte opcional de retícula Bigram de palabras para aumentar el recuerdo de homófonos en clientes de escritorio UnimeType.
- Contexto circundante bidireccional (leading-comma y `before … after`) para desambiguar candidatos.
- `lexicon` personal con hits positivos y resistencia a distractores.
- Reconversión cerrada 5× mediante `rejected_outputs`.
- Plantilla no-pensante incondicional (0 latencia de CoT).
- Capacidades multilingües de code-switching técnico y de entorno laboral.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso; el modelo está orientado a una tarea única de conversión de texto.

## Casos de uso

- Teclado unificado multiplataforma: el modelo actúa como motor de conversión en la app UnimeType (macOS, Windows, Linux, iOS, Android y ChromeOS), permitiendo escribir en ASCII y convertir a script nativo en el lugar, sin cambiar de distribución de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Escritura en chino desde pinyin: un usuario teclea pinyin continuo o segmentado y el modelo lo convierte a hanzi, con recuperación de errores tipográficos adyacentes y pinyin difuso, adecuado para chats y documentos sin depender de un diccionario externo.
- Entrada en japonés desde romaji: conversión a kana o a escritura natural en dos modos, útil para usuarios que prefieren teclado latino y necesitan producir texto japonés en correo o mensajería.
- Comunicación multilingüe en entornos técnicos: preservación de términos en inglés, URLs, rutas y fragmentos de código mientras se translitera el resto, lo que encaja en flujos de trabajo de desarrollo, Overleaf o terminal donde no se quiere perder el layout ASCII.
- Privacidad y cumplimiento en dispositivo: al ejecutarse localmente en Apple Silicon con MLX 6-bit y un footprint de ~1,4–2,1 GB, permite procesar texto sensible (mensajería, documentos internos) sin enviarlo a la nube.
- Integración en pipelines de entrada personalizados: mediante el protocolo `unimetype-convert-short-v3` y los formatos BF16 safetensors o GGUF, se puede desplegar en vLLM, llama.cpp, LM Studio u Ollama para construir editores o herramientas de escritura con conversión bajo demanda.
- Aplicaciones educativas de aprendizaje de escritura: conversión asistida de romanización a script nativo para estudiantes de chino, japonés, hindi, árabe, ruso o griego, con corrección de errores de tecleo.

## Benchmarks y rendimiento

La model card reporta resultados sobre una suite ciega de 648 casos sin solapamiento y sobre un conjunto Holdout-Unspaced de 41 casos de pinyin chino continuo sin espacios. No se aportan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo / variante | Suite ciega 648 casos | Holdout-Unspaced 41 (pinyin continuo) | Latencia P50 (M5 Pro) |
|---|---|---|---|
| Transliteration-3.0-4B (BF16) | 81,0 % | 41,5 % | 173 ms (MLX 6-bit: 80,7 %) |
| Transliteration-3.0-0.8B | 70,7 % | no disponible | 67 ms |
| Transliteration-3.0-9B | no disponible | 43,9 % | 471 ms |
| Transliteration-2.0-4B | 65,0 % | no disponible | no disponible |
| Transliteration-2.0-9B | 68,7 % | no disponible | no disponible |
| DeepSeek V4.1 Flash (nube) | no disponible | 29,3 % | no disponible |

No se han publicado en la información disponible resultados específicos de la variante 2B sobre la suite ciega ni sobre Holdout-Unspaced; solo se indica que la familia completa escala en cuatro niveles y que el 2B ocupa el tramo compacto de portátil con un footprint de ~1,4–2,1 GB y P50 de 106 ms en Apple M5 Pro.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,4–2,1 GB para la variante MLX 6-bit de 2B; el repo ocupa 1,5 GB en disco. Las variantes BF16 y GGUF Q8_0 requieren más memoria; Q4_K_M reduce el footprint.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4/M5) para la ruta MLX; para BF16 safetensors, GPU NVIDIA (A100, H100, RTX 4090) o Apple Silicon vía PyTorch MPS; para GGUF, CPU o GPU con llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2–4 GB de VRAM libre según cuantización (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: MLX (repo principal), PyTorch/vLLM con BF16 safetensors, llama.cpp / LM Studio / Ollama con GGUF Q4_K_M o Q8_0, y la app UnimeType para escritorio y móvil.
- Latencia y throughput: P50 de 106 ms en Apple M5 Pro para el 2B MLX 6-bit; la retícula Bigram local añade 0,3 ms. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.0 2B | ~1,88 B | no disponible | Transliteración IME, 12 idiomas / 13 modos | Apache 2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | Transliteración IME, misma familia | Apache 2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | Transliteración IME, misma familia | Apache 2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 3.0 9B | no disponible | no disponible | Transliteración IME, misma familia | Apache 2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | Modelo de propósito general | no disponible en la información | safetensors, cuantizaciones varias |

No se dispone en la información proporcionada de comparativas con otros motores de transliteración de la competencia (por ejemplo, sistemas IME comerciales o modelos especializados de terceros). La comparación más directa es con las otras tallas de la propia familia 3.0, que permiten escalar entre precisión y footprint.

## Limitaciones y advertencias

- El modelo está especializado en transliteración; no es un asistente general y no se documentan capacidades de razonamiento, código, matemáticas, visión, audio ni tool calling.
- Riesgo de alucinación en la conversión: aunque la tarea es determinista, la retícula Bigram y el contexto circundante pueden introducir candidatos incorrectos en casos ambiguos de homófonos o pinyin continuo sin espacios, donde la precisión reportada es baja (41,5 % en 4B y 43,9 % en 9B sobre Holdout-Unspaced).
- No se documentan sesgos específicos, pero al derivar de Qwen3.5-2B puede heredar sesgos del corpus base; no se detalla la composición del dataset de *fine-tune*.
- Longitud de contexto no disponible: no se especifica la ventana máxima, lo que limita la planificación para entradas largas.
- La variante principal es MLX 6-bit, orientada a Apple Silicon; para otras plataformas hay que recurrir a los repos BF16 safetensors o GGUF, con footprints distintos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B y de los pesos derivados.
- El modelo depende del protocolo `unimetype-convert-short-v3` y de una plantilla no-pensante específica; integraciones fuera de ese protocolo pueden requerir adaptación.
- Los benchmarks reportados son de la familia (4B, 9B, 0.8B) y no de esta variante 2B, por lo que el rendimiento exacto del 2B en la suite ciega no está publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub (toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la app UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
- Variante 0.8B MLX: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Variante 0.8B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Variante 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Variante 2B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Variante 2B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Variante 4B MLX: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Variante 4B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Variante 9B MLX: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Variante 9B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Variante 9B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
