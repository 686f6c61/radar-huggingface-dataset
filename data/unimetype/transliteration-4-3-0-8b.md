# UnimeType/Transliteration-4.3-0.8B

## Resumen

UnimeType Transliteration 4.3 0.8B es un modelo de transliteración determinista disenado para funcionar como motor de método de entrada (IME) en local, desarrollado por UnimeType. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (sin cuantizar, BF16) que convierte texto romanizado o escrito en ASCII a escritura nativa en 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (en variantes natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano. El modelo preserva términos en inglés intercalados, menciones con arroba, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.

La relevancia del modelo reside en su enfoque de un solo teclado para todos los idiomas: mantiene una disposición ASCII limpia para atajos de teclado en herramientas como Figma, Blender, Overleaf o terminales, y convierte el texto romanizado a escritura nativa solo cuando el usuario lo solicita. Con 752 millones de parámetros reales (según safetensors) y un repositorio de 0,6 GB, está pensado para inferencia en dispositivo, incluyendo navegador mediante WASM y plataformas móviles.

La versión 4.3 introduce una arquitectura de entrenamiento "capability-first anti-crutch" en cuatro vías, plantilla de no-pensamiento incondicional (latencia cero de CoT) y una familia completa de cuatro escalas (0.8B, 2B, 4B y 9B) distribuidas en MLX 6-bit, BF16 Safetensors y GGUF. Este repositorio concreto contiene los pesos en formato MLX de 6 bits para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5), ajuste fino para transliteración; etiqueta qwen3_5 |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 Safetensors; GGUF Q4_K_M y Q8_0 en repositorios hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 6-bit) |
| Tamano del repositorio | 0,6 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Libreria | mlx |
| Protocolo | unimetype-convert-short-v3 (0 tokens de system prompt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B sin cuantizar en BF16 y se ajusta mediante SFT híbrido en cuatro vías con un enfoque "capability-first anti-crutch". La composición del entrenamiento es la siguiente: un 47,5% de representaciones sin Hanzi (texto romanizado puro) y segmentación silábica determinista ("seg"); un 24,2% de retícula (lattice) ruidosa o con conflictos para forzar la corrección por sobrescritura; y un 28,3% de retícula Bigram limpia. Este equilibrio permite que el modelo funcione de forma autónoma con recuperación difusa de pinyin nativo (confusiones como in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) e intercambio de teclas adyacentes (por ejemplo, "zhegn" a 正, "kaung" a 框, "xign" a 性, "naincha" a 奶茶) sin diccionario externo, mientras que los clientes de escritorio de UnimeType capturan entre 13 y 16 puntos porcentuales adicionales de recall de homófonos mediante una retícula Bigram local de 0,3 ms.

El entrenamiento incluye datos auténticos de code-switching técnico y de oficina, contexto circundante bidireccional (coma inicial y formato "before ... after"), un léxico personal con aciertos positivos y resistencia a distractores, y reconversión de conjunto cerrado cinco veces (rejected_outputs). La plantilla de chat incorpora directamente las etiquetas think vacías en chat_template.jinja para que cada runtime emita texto convertido desde el primer token, eliminando la latencia de razonamiento en cadena. El protocolo de conversión usa un mensaje de usuario JSON de una sola línea, system prompt vacío y temperatura 0.

## Capacidades

- Transliteración determinista de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida (pinyin chino, romaji japonés natural y kana, hinglish, arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano).
- Recuperación difusa de pinyin nativo sin diccionario externo (variaciones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u).
- Corrección de intercambio de teclas adyacentes en la entrada romanizada.
- Preservación de términos en inglés intercalados, menciones con arroba, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de contexto circundante bidireccional (formato "before ... after" y coma inicial) para desambiguar candidatos.
- Soporte de léxico personal con resistencia a distractores.
- Reconversión de conjunto cerrado (rejected_outputs) para evitar salidas no deseadas.
- Plantilla de no-pensamiento incondicional: emisión de texto convertido desde el primer token, sin latencia de CoT.
- Protocolo de conversión JSON compacto (unimetype-convert-short-v3) con selección de idiomas habilitados y idioma primario.
- Capacidades multilingües en 13 idiomas declarados.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Teclado IME de escritorio multiplataforma: el modelo convierte texto romanizado a escritura nativa en macOS, Windows, Linux, iOS, Android y ChromeOS, permitiendo mantener una disposición ASCII limpia y convertir solo cuando el usuario lo solicita.
- Edición en herramientas creativas y de desarrollo: al conservar atajos de una sola tecla en Figma, Blender, Overleaf (comandos LaTeX), juegos (controles WASD) y terminales/IDE, el usuario puede escribir en su idioma nativo sin cambiar de disposición de teclado.
- Mensajería multilingüe: en Slack, Mail, WhatsApp, WeChat o LINE, el modelo translitera mensajes en el idioma del interlocutor preservando handles, URLs y términos técnicos en inglés.
- Escritura de código con comentarios y cadenas en idioma nativo: la preservación de fragmentos de código, rutas y números permite convertir solo el texto natural sin romper el código.
- Procesamiento por lotes de texto romanizado: mediante el protocolo JSON y temperatura 0, se pueden convertir grandes volúmenes de entradas de forma determinista en pipelines automatizados.
- Aplicaciones web sin backend: con el tier 0.8B y su huella de 0,6-0,8 GB, puede desplegarse en navegador mediante WASM para conversión en el cliente.
- Integración en editores de texto y entornos de oficina: el contexto circundante bidireccional y el léxico personal permiten desambiguar homófonos en función del texto que rodea al cursor.
- Uso en dispositivos de bajos recursos: el tier 0.8B está pensado para móvil y edge, con despliegue en Ollama, LM Studio o llama.cpp mediante GGUF Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas internas de entrenamiento (recall de homófonos con ganancia de 13-16 puntos porcentuales con retícula Bigram, latencia P50 de ~185 ms para el tier 4B MLX en Apple M5 Pro y latencia de retícula de 0,3 ms), pero no se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada: el repositorio MLX 6-bit ocupa 0,6 GB; la familia declara huellas de ~0,6-0,8 GB para el tier 0.8B, ~1,4-2,1 GB para 2B, ~2,7-3,5 GB para 4B y ~5,7-7,5 GB para 9B.
- GPU recomendadas: Apple Silicon para el formato MLX (este repositorio); para BF16 Safetensors y GGUF, cualquier GPU compatible con PyTorch, vLLM o llama.cpp. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, el tier 0.8B en MLX 6-bit o GGUF Q4_K_M es apto para hardware de consumo, incluidos dispositivos móviles y navegador WASM.
- Opciones de despliegue: MLX (este repo), PyTorch/vLLM (BF16 Safetensors), llama.cpp, LM Studio y Ollama (GGUF Q4_K_M y Q8_0). Existe un toolkit de inferencia local y Modelfiles de Ollama en el repositorio de GitHub del proyecto.
- Latencia y throughput: la model card reporta P50 de ~185 ms para el tier 4B MLX en Apple M5 Pro y 0,3 ms para la retícula Bigram local; no se proporcionan cifras de throughput ni latencia para el tier 0.8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 0.8B | 0,75B | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF | Motor IME de transliteración en 12 idiomas |
| UnimeType Transliteration 4.3 2B | no disponible | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF | Tier compacto para portátil y escritorio de baja RAM |
| UnimeType Transliteration 4.3 4B | no disponible | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF | Tier intermedio de escritorio (P50 ~185 ms en Apple Silicon) |
| UnimeType Transliteration 4.3 9B | no disponible | no disponible | Apache 2.0 | MLX 6-bit, BF16, GGUF | Tier insignia de precisión offline |

No se dispone de información sobre modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración e IME; no es un modelo de propósito general y no se documentan capacidades de razonamiento, código generativo, matemáticas, visión ni audio.
- La longitud de contexto no está disponible, lo que impide garantizar el comportamiento con entradas largas o conversaciones multi-turno extensas.
- El protocolo requiere temperatura 0 y system prompt vacío; usarlo fuera de ese protocolo puede degradar la calidad de la conversión.
- El rendimiento depende del idioma y del modo de salida; los 13 modos cubren 12 idiomas, por lo que japonés tiene dos variantes (natural y kana).
- La ganancia de recall de homófonos con retícula Bigram (13-16 puntos porcentuales) solo se aprovecha en clientes de escritorio de UnimeType que implementan la retícula local; los usuarios autónomos de API, Ollama o LM Studio no la obtienen.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.
- La fecha de creación declarada (2026-12-09) es posterior a la fecha actual, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Repositorio hermano BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors
- Repositorio hermano GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-GGUF
- Tier 2B MLX: https://huggingface.co/UnimeType/Transliteration-4.3-2B
- Tier 4B MLX: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Tier 9B MLX: https://huggingface.co/UnimeType/Transliteration-4.3-9B
