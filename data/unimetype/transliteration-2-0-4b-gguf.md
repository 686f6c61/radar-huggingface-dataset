# UnimeType/Transliteration-2.0-4B-GGUF

## Resumen

UnimeType Transliteration 2.0 4B (v2.6) es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) que funciona en local, desarrollado por UnimeType. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B (4.205.751.296 parámetros) cuyo objetivo es convertir texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, greeklish, etc.) a la escritura nativa correspondiente, sin necesidad de cambiar de teclado ni de distribución.

El modelo cubre 12 idiomas con 13 modos de salida: chino (pinyin), japonés (romaji en modo natural y kana), hindi (hinglish), árabe (arabizi), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano. Mantiene intactos los términos en inglés insertados en línea, las menciones con arroba, las URL, los fragmentos de código, las rutas de archivo, los números y los saltos de línea, lo que lo hace apto para su uso dentro de aplicaciones reales de escritura.

La relevancia actual del modelo radica en su enfoque determinista y ligero para ejecución en dispositivo: se distribuye en formato GGUF con cuantizaciones Q4_K_M y Q8_0, emplea un protocolo compacto (unimetype-convert-short-v3) con prompt de sistema vacío y está pensado para integrarse en teclados de macOS, Windows, Linux, iOS, Android y ChromeOS. Esta versión v2.6 se conserva por reproducibilidad, ya que el autor ha publicado una versión 3.0 posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin pérdida); también existe versión BF16 safetensors y MLX 6-bit en repos separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors BF16 y MLX en repositorios hermanos |
| Modelo base | Qwen/Qwen3.5-4B |
| Protocolo de conversión | unimetype-convert-short-v3 (0 tokens de system prompt) |
| Versión del dataset | dataset_v5.1 |
| Tamaño del repositorio | 16,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.205.751.296 parámetros, y se ajusta mediante fine-tuning supervisado sobre el dataset interno dataset_v5.1 de UnimeType. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card describe el resultado como un motor de transliteración determinista, lo que sugiere un entrenamiento orientado a producir salidas estables y reproducibles en lugar de respuestas creativas.

La innovación técnica principal es el protocolo unimetype-convert-short-v3: el modelo recibe un mensaje de usuario en JSON compacto de una sola línea con un prompt de sistema vacío, eliminando la sobrecarga de tokens de prefijo y manteniendo compatibilidad total con los clientes de Transliteration-2.0. El modelo respeta elementos que no deben transformarse (términos en inglés, menciones con arroba, URL, código, rutas, números y saltos de línea) y en v2.6 incorpora recuperación de erratas por teclas adyacentes en escritura a ciegas, respeto de léxicos dinámicos (contactos y marcas) sin secuestro homofónico y emisión limpia de la etiqueta UNIMETYPE_NO_ALTERNATIVE cuando se agotan las alternativas de reconversión.

## Capacidades

- Transliteración de pinyin chino a caracteres hanzi, con recuperación de erratas de tecleo adyacente (por ejemplo, shujuuk a 数据库).
- Conversión de romaji japonés a escritura natural o a kana, en dos modos de salida diferenciados.
- Transliteración de hinglish a devanagari para hindi.
- Transliteración de arabizi a escritura árabe.
- Conversión de texto romanizado a cirílico (ruso), griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés insertados en línea, menciones con arroba, URL, fragmentos de código, rutas de archivo, números y saltos de línea.
- Soporte de léxicos dinámicos para contactos y marcas, con control de falsos positivos homofónicos.
- Emisión de la etiqueta UNIMETYPE_NO_ALTERNATIVE cuando no existen alternativas válidas en modo reconvert.
- Generación de texto conversacional (pipeline text-generation) heredada del modelo base.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Teclado IME multilingüe en escritorio: el modelo convierte en el lugar el texto romanizado a escritura nativa dentro de macOS, Windows o Linux, manteniendo una distribución ASCII limpia para atajos de una tecla en Figma o Blender.
- Escritura en aplicaciones de mensajería: permite alternar entre Slack, Mail, WhatsApp, WeChat o LINE sin cambiar de teclado ni de distribución, convirtiendo solo cuando el usuario lo solicita.
- Entornos de desarrollo y terminal: al preservar rutas de archivo, fragmentos de código y comandos LaTeX de Overleaf, el modelo puede convivir con flujos de trabajo en IDE y terminal sin corromper el texto técnico.
- Videojuegos con controles WASD: la distribución ASCII se mantiene para el control del juego y la transliteración se aplica solo al chat, evitando conflictos de teclas.
- Aplicaciones móviles y web sin conexión: las cuantizaciones Q4_K_M (aproximadamente 2,6-3,5 GB de huella) permiten ejecución en runtimes móviles y WebAssembly, útil para teclados que deben funcionar sin red.
- Recuperación de erratas en escritura rápida: la reparación de transposiciones de teclas adyacentes (por ejemplo, yanchanghiu a 演唱会) mejora la experiencia en dispositivos táctiles y en escritura a ciegas.
- Atención al cliente multilingüe en local: el modelo puede normalizar entradas romanizadas de usuarios en 12 idiomas antes de pasarlas a un sistema posterior, sin enviar datos a la nube.
- Integración en pipelines de accesibilidad: conversión determinista de entrada ASCII a escritura nativa para usuarios que dependen de teclados físicos estándar.

## Benchmarks y rendimiento

La model card proporciona resultados del tier 9B de la familia, no del 4B. Se recogen aquí como referencia del ecosistema, indicando explícitamente el modelo evaluado.

| Benchmark | Modelo evaluado | Resultado | Referencia |
|---|---|---|---|
| Suite alineada v4 (708 casos), precisión estricta | Transliteration-2.0-9B | 92,09 % | +1,27 pp frente a DeepSeek V4.1 Flash con system prompt de producción de ~2.800 tokens |
| Core-5 | Transliteration-2.0-9B | 90,94 % | +0,64 pp frente a la nube |
| Dogfood-30 | Transliteration-2.0-9B | 76,7 % | Iguala a la nube |
| OOD-Unseen-20 (reparación de sondas) | Transliteration-2.0-9B | 90,0 % (18/20) | no disponible |

No se han publicado resultados de benchmarks específicos del modelo 4B en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,5 GB de huella para el tier 4B, según la model card (valor agregado para el conjunto de cuantizaciones Q4_K_M y Q8_0).
- La cuantización Q4_K_M está pensada para el mejor equilibrio velocidad/RAM en portátiles, runtimes móviles y WebAssembly.
- La cuantización Q8_0 ofrece máxima fidelidad de cuantización para LM Studio, llama.cpp y Ollama en escritorio.
- Cabe en GPU de consumo: el tamaño reducido permite ejecución en tarjetas consumer, aunque la información disponible no especifica modelos concretos (RTX 4090, etc.).
- Opciones de despliegue documentadas: llama.cpp, LM Studio, Ollama (con Modelfiles incluidos en el repositorio de GitHub), mlx-lm en Apple Silicon y WebAssembly en el espacio de playground.
- Existe un kit de inferencia local con lanzadores de un solo comando y una evaluación local Smoke-60.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas / modos | Licencia | Formato |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 4B (v2.6) | 4,2 B | no disponible | 12 idiomas / 13 modos | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 2.0 9B (v2.6) | no disponible | no disponible | 12 idiomas / 13 modos | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 2.0 0.8B (v2.6) | no disponible | no disponible | 12 idiomas / 13 modos | apache-2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | 12 idiomas, con recuperación de pinyin difuso y erratas | no disponible | GGUF |

La comparativa con modelos de otras familias orientados a transliteración no está disponible en la información proporcionada. Dentro de la propia familia, el 4B ocupa el tier intermedio: el 0.8B está orientado a móvil y navegador, y el 9B es el tier de máxima precisión offline.

## Limitaciones y advertencias

- El repositorio corresponde a la versión 2.6, conservada solo por reproducibilidad; el autor recomienda migrar a Transliteration 3.0 para obtener hasta +16 pp de precisión ciega y recuperación de pinyin difuso y erratas.
- No se han publicado datos sobre sesgos del modelo en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo está diseñado para salidas deterministas, pero al derivar de un LLM generativo puede producir conversiones no deseadas fuera de su dominio.
- La longitud de contexto no está documentada, lo que limita la planificación de cargas con entradas largas.
- El modelo está especializado en transliteración; su uso como generador de texto general no está validado y podría degradar la calidad respecto al Qwen3.5-4B original.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la compatibilidad con la licencia del modelo base Qwen/Qwen3.5-4B.
- El soporte de tool calling y de agentes no está documentado; no debe asumirse en producción.
- Los benchmarks publicados corresponden al tier 9B, no al 4B, por lo que el rendimiento real del 4B en las suites citadas es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Transliteration 3.0 4B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Toolkit de inferencia local y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Metodología de evaluación y guía de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Sitio del autor: https://unimetype.com
- Tier 0.8B (MLX): https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Tier 0.8B (safetensors): https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Tier 0.8B (GGUF): https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Tier 4B (MLX): https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Tier 4B (safetensors): https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors
- Tier 9B (MLX): https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Tier 9B (safetensors): https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
- Tier 9B (GGUF): https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
