# UnimeType/Transliteration-4.3-0.8B-Safetensors

## Resumen

UnimeType Transliteration 4.3 0.8B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) en dispositivo, desarrollado por UnimeType. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, con 752 millones de parámetros reales en pesos safetensors BF16. Su función es convertir texto romanizado o escrito en ASCII a escritura nativa en 12 idiomas (13 modos de salida), preservando términos en inglés, URLs, rutas de ficheros, código y saltos de línea.

El modelo resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de frase: mantiene una disposición ASCII limpia para atajos de una tecla, comandos LaTeX, controles WASD o flujos de terminal, y convierte el texto romanizado a escritura nativa solo cuando el usuario lo desea. Está diseñado como motor determinista en dispositivo, con latencia baja y sin dependencia de servicios en la nube.

La relevancia actual radica en su enfoque "capability-first anti-crutch": funciona de forma autónoma con recuperación difusa de pinyin y errores de teclas adyacentes, y opcionalmente se beneficia de una retícula (lattice) de bigramas local que aporta recall adicional de homófonos. La familia oficial incluye los tamaños 0.8B, 2B, 4B y 9B, con variantes MLX 6-bit, BF16 Safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B, tag qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); GGUF Q4_K_M y Q8_0 en repo hermano; MLX 6-bit en repo hermano |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only. El entrenamiento emplea una representación balanceada en cuatro vías: un 47.5% de casos "bare" sin hanzi o con segmentación silábica determinista ("seg"), un 24.2% de anulación de retícula ruidosa o conflictiva, y un 28.3% de retícula de bigramas limpia ("lattice"). Esta mezcla busca que el modelo funcione de forma autónoma sin diccionario externo, recuperando pinyin difuso (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y errores de teclas adyacentes (por ejemplo, "zhegn" → 正, "kaung" → 框, "xign" → 性, "naincha" → 奶茶).

El protocolo de conversión es "unimetype-convert-short-v3", con 0 tokens de system-prompt, y admite modo bare o segmentado por sílabas, además de soporte opcional de retícula de palabras por bigramas. El modelo se entrenó con datos de code-switching técnico bilingüe auténtico, contexto circundante bidireccional (coma inicial y formato "before … after"), un léxico personal con aciertos positivos y resistencia a distractores, y reconversión en conjunto cerrado 5×. La plantilla de chat incorpora de forma incondicional las etiquetas think vacías en el turno del asistente, de modo que el modelo emite texto convertido desde el primer token, sin latencia de cadena de pensamiento.

## Capacidades

- Transliteración de pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés intercalados, menciones @handles, URLs, fragmentos de código, rutas de ficheros, números y saltos de línea.
- Recuperación autónoma de pinyin difuso y errores de teclas adyacentes sin diccionario externo.
- Soporte opcional de retícula de bigramas local para aumentar el recall de homófonos y anular candidatos engañosos según el contexto.
- Contexto circundante bidireccional (coma inicial y formato "before … after") para desambiguar.
- Léxico personal con hits positivos y resistencia a distractores.
- Reconversión en conjunto cerrado 5× (rejected_outputs).
- Modo sin cadena de pensamiento: salida en el primer token.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una disposición ASCII y convierte pinyin, romaji o arabizi a escritura nativa solo cuando lo necesita, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Atajos de una tecla en herramientas creativas: al conservar el layout ASCII, permite usar atajos de Figma o Blender, comandos LaTeX en Overleaf y controles WASD en juegos sin que la conversión interfiera.
- Flujos de terminal e IDE: el modelo preserva rutas de ficheros, fragmentos de código y números, por lo que puede integrarse en editores y terminales para convertir comentarios o cadenas sin romper la sintaxis.
- Comunicación en árabe romanizado (arabizi): convierte texto escrito con números y letras latinas a escritura árabe nativa, útil en mensajería donde el teclado árabe no está disponible.
- Entrada en vietnamita y griego: permite escribir con teclado latino y obtener la escritura nativa con diacríticos, adecuado para usuarios ocasionales o en dispositivos sin teclado específico.
- Aplicaciones móviles y web: el tier 0.8B está pensado para edge, móvil y WASM en navegador con un footprint de aproximadamente 0.6–0.8 GB, lo que permite transliteración en dispositivo sin conexión.
- Desambiguación con contexto: gracias al contexto circundante bidireccional y al léxico personal, puede resolver homófonos en frases donde el pinyin aislado es ambiguo.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega de 648 casos (zero-overlap) | Transliteration-3.0-4B | 81.0% |
| Suite ciega de 648 casos (MLX 6-bit) | Transliteration-3.0-4B | 80.7% (P50 173 ms) |
| Suite ciega de 648 casos | Transliteration-2.0-4B | 65.0% |
| Suite ciega de 648 casos | Transliteration-3.0-0.8B | 70.7% |
| Suite ciega de 648 casos | Transliteration-2.0-9B | 68.7% |
| Holdout-Unspaced 41 (pinyin continuo sin espacios) | Transliteration-3.0-9B | 43.9% |
| Holdout-Unspaced 41 | Transliteration-3.0-4B | 41.5% |
| Holdout-Unspaced 41 | DeepSeek V4.1 Flash (nube) | 29.3% |

Los datos corresponden a la familia 3.0; no se han publicado resultados específicos del tier 0.8B en la versión 4.3 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1.5 GB para los pesos (752 M de parámetros a 2 bytes), más overhead de activaciones y KV cache.
- En cuantización GGUF Q4_K_M el footprint baja a un rango aproximado de 0.6–0.8 GB, según la tabla de la familia para el tier 0.8B.
- GPU recomendadas: cualquier GPU consumer con al menos 2–3 GB de VRAM libre para BF16; para Q4_K_M basta con GPU integradas o Apple Silicon.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon vía MLX 6-bit.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (con Modelfiles del toolkit del autor) y MLX en Apple Silicon.
- Latencia: P50 de 67 ms en Apple M5 Pro para el tier 0.8B según la tabla de la familia (medición de la versión 3.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 0.8B | 752 M | no disponible | Transliteración IME en dispositivo | apache-2.0 | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 3.0 2B | no disponible | no disponible | Transliteración IME, tier compacto | no disponible | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | Transliteración IME, tier escritorio | no disponible | HF (safetensors, GGUF, MLX) |
| UnimeType Transliteration 3.0 9B | no disponible | no disponible | Transliteración IME, máxima precisión offline | no disponible | HF (safetensors, GGUF, MLX) |

No se dispone de datos de benchmarks ni especificaciones completas de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración; no es un modelo generalista de razonamiento, código o matemáticas.
- No se menciona soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse para esos usos.
- La longitud de contexto no está documentada; conviene validar el comportamiento en entradas largas antes de producción.
- El rendimiento en pinyin continuo sin espacios es limitado incluso en el tier 9B (43.9% en Holdout-Unspaced 41), lo que sugiere dificultad en ese escenario.
- Los benchmarks publicados corresponden a la familia 3.0 y a tiers superiores; no hay métricas específicas del 0.8B en 4.3.
- Riesgo de alucinación y de conversiones erróneas en entradas ambiguas o fuera de distribución; se recomienda validación humana en flujos críticos.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3.5-0.8B.
- El modelo se distribuye con plantilla de chat que fuerza etiquetas think vacías; integraciones que no respeten esa plantilla pueden alterar la latencia o la salida.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com
- Repo GGUF del tier 0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Repo MLX 6-bit del tier 0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
