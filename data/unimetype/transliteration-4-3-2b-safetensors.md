# UnimeType/Transliteration-4.3-2B-Safetensors

## Resumen

UnimeType Transliteration 4.3 2B es un modelo de traducción fonética (transliteración) para teclados de entrada (IME) desarrollado por UnimeType, afinado a partir de Qwen/Qwen3.5-2B en BF16 sin cuantizar. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (13 modos de salida), preservando términos en inglés, menciones con arroba, URLs, rutas de ficheros y saltos de línea. Está pensado para ejecutarse en local, en el dispositivo, sin depender de la nube.

El modelo emplea una arquitectura transformer heredada de Qwen3.5 con 1.881.825.088 parámetros totales (aproximadamente 1,9 miles de millones), lo que lo sitúa en la gama compacta para portátiles y equipos de escritorio con poca RAM. La versión 4.3 introduce un entrenamiento SFT híbrido de cuatro vías orientado a capacidades ("anti-crutch"), con representación bare sin hanzi, segmentación silábica determinista, anulación de retícula ruidosa y retícula Bigram limpia, además de una plantilla de chat sin razonamiento que emite la salida en el primer token.

Es relevante ahora porque cubre un nicho concreto y poco atendido: la conversión determinista de entrada romanizada multilingüe en el propio dispositivo, con latencia baja y sin coste de inferencia en servidor. La familia completa incluye los tamaños 0,8B, 2B, 4B y 9B, distribuidos en MLX 6-bit, safetensors BF16 y GGUF, lo que facilita su integración en aplicaciones de escritorio y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); MLX 6-bit y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con etiqueta de arquitectura `qwen3_5_text`, y se afina mediante SFT sobre el modelo base en BF16 sin cuantizar. El entrenamiento de la versión 4.3 se organiza en un esquema híbrido de cuatro vías con una distribución concreta: 47,5 % de representación bare sin hanzi o segmentación silábica determinista, 24,2 % de anulación de retícula ruidosa o conflictiva y 28,3 % de retícula Bigram limpia. Este reparto busca que el modelo funcione tanto de forma autónoma, sin diccionario externo, como apoyado en una retícula Bigram local de 0,3 ms que aporta entre 13 y 16 puntos porcentuales de recuerdo de homófonos.

Entre las innovaciones técnicas destaca el entrenamiento con contexto circundante bidireccional (comas iniciales y pares "before … after"), la resistencia a distractores en un léxico personal, el conjunto cerrado de reconversión con cinco variantes (`rejected_outputs`) y una plantilla de chat sin razonamiento que incrusta las etiquetas think vacías directamente en `chat_template.jinja`. Esto elimina la latencia de cadena de pensamiento y hace que la salida convertida aparezca en el primer token. El protocolo de inferencia es `unimetype-convert-short-v3`, un objeto JSON compacto en un único mensaje de usuario con prompt de sistema vacío y temperatura 0.

## Capacidades

- Transliteración determinista de entrada romanizada a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino con recuperación de errores difusos (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de intercambio de teclas adyacentes (por ejemplo, `zhegn` a 正, `kaung` a 框).
- Romaji japonés en modos `natural` y `kana`.
- Hinglish (hindi), arabizi (árabe), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés intercalados, menciones con arroba, URLs, fragmentos de código, rutas de ficheros, números y saltos de línea.
- Soporte opcional de retícula Bigram y de léxico personal con resistencia a distractores.
- Contexto circundante bidireccional y comas iniciales para desambiguar homófonos.
- Reconversión de conjunto cerrado con cinco variantes.
- Plantilla sin razonamiento: salida directa en el primer token, sin latencia de CoT.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Teclado IME de escritorio: integrado en la aplicación UnimeType para macOS, Windows, Linux, iOS, Android y ChromeOS, convierte texto romanizado en la escritura nativa solo cuando el usuario lo solicita, manteniendo una distribución ASCII limpia.
- Atajos de una sola tecla en herramientas creativas: al conservar la distribución ASCII, permite usar atajos de Figma o Blender, comandos LaTeX en Overleaf y controles WASD en juegos sin cambiar de teclado.
- Flujos de terminal e IDE: el modelo preserva rutas de ficheros, fragmentos de código y números, por lo que puede convertir comentarios o cadenas romanizadas sin romper la sintaxis del código.
- Mensajería multilingüe: en aplicaciones como Slack, Mail, WhatsApp, WeChat o LINE, permite alternar entre idiomas a mitad de frase y convertir en el sitio el texto romanizado.
- Entrada en dispositivos de bajos recursos: con unos 1,4 a 2,1 GB de huella, encaja en portátiles y equipos de escritorio con poca RAM, y la variante 0,8B cubre móvil y WASM en navegador.
- Aplicaciones de productividad para desarrolladores: gracias al entrenamiento con code-switching técnico real, maneja términos de programación intercalados en frases nativas, útil en documentación y revisión de código.
- Despliegue local sin nube: al ser determinista y ejecutarse en el dispositivo, es adecuado para entornos con requisitos de privacidad donde no se desea enviar texto del usuario a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una latencia P50 de aproximadamente 185 ms para la variante 4B en MLX sobre Apple M5 Pro, y una ganancia de 13 a 16 puntos porcentuales de recuerdo de homófonos al usar la retícula Bigram local, sin cifras comparativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 a 2,1 GB para la variante 2B según cuantización (BF16 en este repo; Q4_K_M y Q8_0 en GGUF; 6-bit en MLX).
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPUs de consumo como RTX 4090 y en cualquier GPU con más de 4 GB de memoria.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM; también en Apple Silicon mediante MLX 6-bit.
- Opciones de despliegue: transformers (este repo), vLLM, llama.cpp, LM Studio, Ollama (con Modelfiles publicados en el repositorio de GitHub) y MLX en Apple Silicon.
- Latencia: P50 de aproximadamente 185 ms para la variante 4B en MLX sobre Apple M5 Pro; no se especifica throughput para la variante 2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 2B | ~1,9B | no disponible | Apache 2.0 | safetensors, GGUF, MLX | Transliteración IME en 12 idiomas |
| UnimeType Transliteration 4.3 0.8B | no disponible | no disponible | Apache 2.0 | safetensors, GGUF, MLX | Variante ultraligera para móvil y WASM |
| UnimeType Transliteration 4.3 4B | no disponible | no disponible | Apache 2.0 | safetensors, GGUF, MLX | Punto medio de escritorio, P50 ~185 ms en MLX |
| UnimeType Transliteration 4.3 9B | no disponible | no disponible | Apache 2.0 | safetensors, GGUF, MLX | Máxima precisión offline de la familia |

No se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada; la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- Modelo especializado en transliteración: no es un modelo de propósito general y carece de tool calling, agentes, visión o audio.
- Riesgo de alucinación en entradas ambiguas o fuera de distribución; el diseño determinista con temperatura 0 reduce la variabilidad, pero no la elimina.
- Longitud de contexto no especificada; el protocolo está pensado para mensajes cortos de una sola línea.
- Dependencia del protocolo `unimetype-convert-short-v3` y de un prompt de sistema vacío con temperatura 0 para un comportamiento correcto.
- El rendimiento con retícula Bigram y léxico personal requiere componentes externos de la aplicación UnimeType; el uso autónomo no alcanza esas ganancias.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Para producción, conviene validar el comportamiento en los idiomas y modos concretos que se vayan a usar, dado que no hay benchmarks públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub (toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Variante 0.8B: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B
- Variante 4B: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Variante 9B: https://huggingface.co/UnimeType/Transliteration-4.3-9B
- GGUF de 2B: https://huggingface.co/UnimeType/Transliteration-4.3-2B-GGUF
