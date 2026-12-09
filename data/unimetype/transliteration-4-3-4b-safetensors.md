# UnimeType/Transliteration-4.3-4B-Safetensors

## Resumen

UnimeType Transliteration 4.3 4B es un modelo de traducción fonética (transliteración) para teclados de entrada (IME) de 4.205.751.296 parámetros, desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-4B en precisión BF16. Su función es convertir texto escrito en ASCII o en romanización (pinyin, romaji, hinglish, arabizi, greeklish, etc.) a la escritura nativa de 12 idiomas distintos, preservando en línea términos en inglés, menciones `@handles`, URLs, fragmentos de código, rutas de archivo, números y saltos de línea. Se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse en local, en el propio dispositivo.

El modelo resuelve un problema concreto de los teclados modernos: mantener una distribución ASCII limpia para atajos de una tecla, comandos LaTeX, controles WASD o flujos de terminal, y convertir a escritura nativa solo cuando el usuario lo desea. Frente a los IME tradicionales basados en diccionarios, emplea un modelo generativo determinista con protocolo compacto (`unimetype-convert-short-v3`) que no consume tokens de sistema y funciona con temperatura 0.

La versión 4.3 introduce una arquitectura "capability-first anti-crutch": el modelo rinde de forma autónoma sin diccionario externo y, opcionalmente, aprovecha una retícula de bigramas local de 0,3 ms para mejorar la recuperación de homófonos. La familia completa cubre cuatro tamaños (0,8B, 2B, 4B y 9B) en tres formatos (MLX 6-bit, BF16 safetensors y GGUF), lo que permite desplegarlo desde móviles y navegadores hasta equipos de sobremesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); Q4_K_M y Q8_0 en la variante GGUF; MLX 6-bit en la variante para Apple Silicon |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4B parámetros, y se afina mediante SFT sobre un conjunto de datos bilingüe y multilingüe orientado a la conversión de entrada. El entrenamiento de la versión 4.3 se organiza en torno a una representación equilibrada en cuatro vías: un 47,5% de casos "bare" sin hanzi o con segmentación silábica determinista, un 24,2% de retícula ruidosa o con conflictos para que el modelo aprenda a ignorar candidatos engañosos, y un 28,3% de retícula limpia de bigramas. Esta mezcla permite que el modelo funcione de forma autónoma (sin diccionario externo) y que, cuando se le proporciona una retícula de bigramas, gane entre 13 y 16 puntos porcentuales en recuperación de homófonos y use el contexto circundante para descartar candidatos incorrectos.

Entre las innovaciones destacables están la plantilla de chat no pensante incondicional, que incrusta las etiquetas think vacías directamente en `chat_template.jinja` para que cada runtime emita el texto convertido en el primer token (latencia P50 de unos 185 ms para el 4B en MLX sobre Apple M5 Pro), y el protocolo compacto `unimetype-convert-short-v3`, que envía un único objeto JSON como mensaje de usuario con prompt de sistema vacío y temperatura 0. El modelo también se entrena con contexto circundante bidireccional ("before … after"), léxico personal con resistencia a distractores y reconversión de conjunto cerrado cinco veces (`rejected_outputs`).

## Capacidades

- Transliteración determinista de entrada romanizada a escritura nativa en 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Recuperación autónoma de pinyin difuso sin diccionario externo (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de intercambios de teclas adyacentes (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶).
- Preservación en línea de términos en inglés, `@handles`, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Soporte opcional de retícula de bigramas local para mejorar la recuperación de homófonos mediante contexto circundante.
- Contexto circundante bidireccional (leading-comma y formato `before … after`) y léxico personal con resistencia a distractores.
- Reconversión de conjunto cerrado cinco veces mediante `rejected_outputs`.
- Plantilla de chat no pensante que elimina la latencia de razonamiento en cadena.
- Capacidades multilingües de código y cambio de registro (code-switching) en entornos de desarrollo y trabajo.
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Teclado IME de escritorio en macOS, Windows y Linux: el modelo convierte pinyin, romaji o hinglish en el lugar del cursor mientras el usuario mantiene una distribución ASCII para atajos de una tecla, comandos LaTeX o controles de juegos. Su latencia P50 de 185 ms en el 4B lo hace adecuado para escritura interactiva.
- Aplicación móvil de teclado en iOS, Android y ChromeOS: la variante de 0,8B o 2B en GGUF o MLX permite ejecutar la conversión completamente en el dispositivo, sin conexión, preservando la privacidad del texto tecleado.
- Edición bilingüe en herramientas de desarrollo: al preservar fragmentos de código, rutas y URLs, el modelo permite escribir comentarios o documentación en árabe, ruso o hindi dentro de un IDE sin romper el código ni los enlaces.
- Comunicación en mensajería multilingüe: usuarios que alternan entre Slack, Mail, WhatsApp, WeChat o LINE pueden escribir en ASCII (arabizi, greeklish, hinglish) y convertir solo el tramo deseado a escritura nativa, manteniendo los términos técnicos en inglés.
- Accesibilidad y normalización de texto: conversión por lotes de corpus romanizados (por ejemplo, mensajes de chat o formularios) a su escritura nativa para su indexación o análisis posterior, con temperatura 0 para resultados reproducibles.
- Integración en pipelines de CI/CD o herramientas de línea de comandos: el protocolo JSON compacto y la ausencia de tokens de sistema permiten invocar el modelo desde scripts para normalizar entradas de usuario o generar fixtures de prueba multilingües.
- Corrección de erratas de tecleo en pinyin: la recuperación de intercambios de teclas adyacentes y de pinyin difuso resulta útil en formularios web donde el usuario teclea rápido y necesita la conversión correcta sin un diccionario externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas operativas: latencia P50 de aproximadamente 185 ms para el 4B en MLX sobre Apple M5 Pro, una retícula de bigramas de 0,3 ms y una mejora de 13 a 16 puntos porcentuales en recuperación de homófonos al usar la retícula. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de precisión de transliteración por idioma.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos, por lo que se recomienda al menos 10-12 GB de VRAM para dejar margen a la caché KV.
- En cuantización Q4_K_M (variante GGUF): huella aproximada de 2,7 a 3,5 GB, según la model card para el tier 4B.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor con vLLM o TGI en BF16; RTX 4090 y RTX 3090 para inferencia local en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti en BF16; en GPUs con 8 GB o menos conviene usar la variante GGUF Q4_K_M.
- Apple Silicon: variante MLX 6-bit con huella de 2,7 a 3,5 GB y latencia P50 de 185 ms en M5 Pro; también funciona en M1, M2, M3 y M4 con memoria unificada suficiente.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama (con Modelfiles publicados en el repositorio de GitHub), LM Studio, MLX y TGI.
- Throughput: no disponible. Solo se documenta la latencia P50 de 185 ms por conversión en el tier 4B con MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 4B | 4,2B | no disponible | Transliteración IME multilingüe | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 4.3 2B | ~2B | no disponible | Transliteración IME multilingüe | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 4.3 9B | ~9B | no disponible | Transliteración IME multilingüe | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| Qwen3.5-4B (modelo base) | 4B | no disponible | LLM generalista | no disponible | HF |

La comparación más directa es con los otros tiers de la propia familia UnimeType (0,8B, 2B y 9B), que comparten licencia, protocolo y cobertura de idiomas pero difieren en huella de memoria y precisión. Frente al modelo base Qwen3.5-4B, el 4.3 está especializado en transliteración determinista y no conserva las capacidades generalistas de generación. No se dispone de datos de benchmarks que permitan comparar su precisión con la de otros motores de transliteración o IME.

## Limitaciones y advertencias

- El modelo está especializado en transliteración: no es un LLM generalista y no debe esperarse de él razonamiento abierto, generación creativa ni respuesta a preguntas fuera del protocolo `unimetype-convert-short-v3`.
- La longitud de contexto no está documentada, lo que impide planificar entradas largas con garantías; conviene limitar el texto a convertir a tramos cortos.
- Riesgo de alucinación en cadenas ambiguas: aunque el entrenamiento incluye resistencia a distractores, la conversión de pinyin difuso o de entradas muy ruidosas puede producir candidatos incorrectos, especialmente sin la retícula de bigramas.
- La mejora de 13 a 16 puntos porcentuales en homófonos depende de la retícula de bigramas local que solo implementan los clientes de escritorio de UnimeType; los usuarios de API, Ollama o LM Studio no la aprovechan.
- La cobertura se limita a los 12 idiomas declarados; otras lenguas o sistemas de escritura no están soportados.
- No se documentan sesgos específicos ni evaluaciones de sesgo; al ser un modelo de conversión de escritura, el riesgo principal es la pérdida de fidelidad en la conversión más que la generación de contenido sesgado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece compromisos de soporte ni de mantenimiento.
- La fecha de creación del repositorio (2026-12-09) y la ausencia de descargas o likes indican que se trata de un lanzamiento reciente sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-4B-Safetensors
- Repositorio de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 6-bit del 4B: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Variante GGUF del 4B: https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF
- Variante safetensors del 0,8B: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors
- Variante safetensors del 2B: https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors
- Variante safetensors del 9B: https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors
