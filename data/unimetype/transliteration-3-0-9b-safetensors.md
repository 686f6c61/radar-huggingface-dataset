# UnimeType/Transliteration-3.0-9B-Safetensors

## Resumen

UnimeType Transliteration 3.0 9B es un modelo de lenguaje especializado en transliteración y conversión de texto romanizado a escritura nativa, desarrollado por UnimeType como motor de método de entrada (IME) para su teclado multiplataforma. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-9B en precisión BF16 sin cuantizar, con 8.953.803.264 parámetros, orientado a ejecución local en dispositivo y a conversiones deterministas de baja latencia.

El modelo resuelve el problema de la conmutación de teclados entre idiomas: permite escribir en un layout ASCII limpio y convertir el texto romanizado a escritura nativa solo cuando se desea. Cubre 12 idiomas en 13 modos de salida (pinyin chino, romaji japonés en variantes natural y kana, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano), preservando términos en inglés insertados, menciones @, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.

La versión 3.0 introduce una arquitectura de entrenamiento "capability-first anti-crutch" con representación equilibrada en cuatro vías, una plantilla de no-pensamiento incondicional que elimina la latencia de cadena de razonamiento y una familia completa de cuatro tamaños (0.8B, 2B, 4B y 9B). Este repositorio concreto contiene los pesos estándar en BF16 safetensors, pensados para PyTorch y vLLM, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), fine-tune del modelo base Qwen/Qwen3.5-9B |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo); GGUF Q4_K_M y Q8_0 en repositorios hermanos; MLX 6-bit en repositorios hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-9B, ajustado mediante SFT sobre el protocolo propietario `unimetype-convert-short-v3`, que opera con 0 tokens de system-prompt y admite entrada directa (bare) o segmentada por sílabas, con soporte opcional de retícula de palabras bigrama. El entrenamiento emplea una representación equilibrada en cuatro vías: 47.5% de entrada sin hanzi y segmentación silábica determinista, 24.2% de anulación de retícula con ruido y conflictos, y 28.3% de bigrama limpio tipo lattice. Esta mezcla permite que el modelo funcione de forma autónoma sin diccionario externo, recuperando errores de pinyin difuso (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y transposiciones de teclas adyacentes (por ejemplo, zhegn a 正, kaung a 框, xign a 性, naincha a 奶茶).

El ajuste incluye datos de code-switching real en entornos técnicos y de oficina, contexto circundante bidireccional con comas iniciales y construcciones before/after, un lexicon personal con resistencia a distractores y reconversión de conjunto cerrado cinco veces mayor. La plantilla de chat incorpora etiquetas think vacías directamente en `chat_template.jinja`, de modo que el modelo emite el texto convertido en el primer token sin latencia de cadena de razonamiento. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Transliteración de pinyin chino a hanzi, incluyendo pinyin continuo sin espacios y recuperación de errores tipográficos.
- Conversión de romaji japonés a kana y a escritura natural en dos modos distintos.
- Transliteración de hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano a sus escrituras nativas.
- Preservación de términos en inglés insertados, menciones @, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de lexicon personal con hits positivos y resistencia a distractores.
- Reconversión de conjunto cerrado para corregir salidas rechazadas.
- Contexto circundante bidireccional para desambiguar homófonos.
- Funcionamiento autónomo sin diccionario externo, con mejora opcional mediante retícula bigrama local de 0.3 ms.
- Generación determinista de baja latencia (sin modo de pensamiento).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Escritura multilingüe en un único teclado: el modelo convierte in-situ texto romanizado a escritura nativa en 12 idiomas, permitiendo mantener un layout ASCII limpio para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf y controles WASD en juegos, sin cambiar de teclado entre aplicaciones.
- Mensajería y productividad: integrado en clientes de Slack, Mail, WhatsApp, WeChat o LINE, convierte el texto solo cuando el usuario lo solicita, preservando menciones @, URLs y términos en inglés dentro de la misma frase.
- Entrada de pinyin chino en local: el modelo resuelve pinyin difuso y transposiciones de teclas adyacentes sin diccionario externo, adecuado para usuarios que escriben pinyin continuo sin espacios y necesitan conversión fiable sin conexión.
- Flujos de desarrollo con code-switching: al preservar rutas de fichero, fragmentos de código y términos técnicos en inglés, el modelo puede usarse para redactar documentación o mensajes técnicos bilingües sin romper identificadores.
- Despliegue en dispositivo de bajas prestaciones: la variante de 9B en BF16 requiere aproximadamente 5.7 a 7.5 GB según la plataforma, y la familia incluye tiers de 0.8B, 2B y 4B para portátiles, escritorio de baja RAM y navegador WASM.
- Aplicaciones de accesibilidad y localización: el modelo puede integrarse en herramientas que permitan a usuarios escribir en su idioma nativo desde un teclado físico estándar, con latencia P50 de 471 ms en Apple M5 Pro para el tier 9B.
- Corrección de entradas rechazadas: la reconversión de conjunto cerrado permite reintentar conversiones descartadas por el usuario, mejorando la experiencia en editores de texto y campos de entrada.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a la suite ciega de 648 casos sin solapamiento y a la suite Holdout-Unspaced de 41 casos. No se proporcionan resultados para MMLU, HumanEval, GSM8K ni benchmarks estándar de razonamiento o código.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos | Transliteration-3.0-4B | 81.0% |
| Suite ciega 648 casos | Transliteration-3.0-4B (MLX 6-bit) | 80.7% (P50 173 ms) |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65.0% |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70.7% |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68.7% |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-9B | 43.9% |
| Holdout-Unspaced 41 (pinyin continuo) | Transliteration-3.0-4B | 41.5% |
| Holdout-Unspaced 41 (pinyin continuo) | DeepSeek V4.1 Flash (cloud) | 29.3% |

No se han publicado resultados específicos del tier 9B en la suite ciega de 648 casos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5.7 a 7.5 GB para el tier 9B según plataforma; el repo BF16 ocupa 17.9 GB en disco.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el modelo está pensado para ejecución local en dispositivo y Apple Silicon mediante MLX 6-bit.
- Cabe en GPU de consumo: sí, según el rango de 5.7 a 7.5 GB indicado para el tier 9B; los tiers 0.8B, 2B y 4B reducen aún más el requisito.
- Opciones de despliegue: PyTorch y vLLM con BF16 safetensors; llama.cpp, LM Studio y Ollama con GGUF Q4_K_M y Q8_0; MLX 6-bit en Apple Silicon; toolkit de inferencia local y Modelfiles de Ollama disponibles en GitHub.
- Latencia y throughput: P50 de 471 ms en Apple M5 Pro para el tier 9B; P50 de 173 ms para el 4B MLX; P50 de 106 ms para el 2B; P50 de 67 ms para el 0.8B. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite ciega 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-9B | 8.95B | No disponible | No disponible en suite ciega; 43.9% en Holdout-Unspaced | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| UnimeType Transliteration-3.0-4B | No disponible | No disponible | 81.0% | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| UnimeType Transliteration-2.0-9B | No disponible | No disponible | 68.7% | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash | No disponible | No disponible | 29.3% en Holdout-Unspaced | No disponible | Servicio en la nube |

No se dispone de información sobre otros modelos de transliteración comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en transliteración e IME; no se documentan capacidades generales de razonamiento, código o matemáticas, por lo que no debe evaluarse como modelo de propósito general.
- Riesgo de alucinación en la conversión: la model card reporta un 43.9% en pinyin continuo sin espacios para el tier 9B, lo que indica que una parte significativa de las conversiones complejas puede ser incorrecta.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con entradas largas.
- El modelo está entrenado para preservar código, URLs y términos en inglés, pero no se detallan garantías formales sobre estos comportamientos en producción.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar antes de uso comercial.
- El modo de no-pensamiento está forzado en la plantilla de chat, por lo que no se puede activar cadena de razonamiento para tareas que la requieran.
- Los benchmarks publicados son propietarios (suite de 648 casos y Holdout-Unspaced de 41 casos) y no comparables directamente con benchmarks estándar de la industria.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Sitio web de UnimeType: https://unimetype.com/
- Repositorio hermano 9B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Repositorio hermano 9B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
- Repositorio hermano 4B BF16: https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Repositorio hermano 2B BF16: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Repositorio hermano 0.8B BF16: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
