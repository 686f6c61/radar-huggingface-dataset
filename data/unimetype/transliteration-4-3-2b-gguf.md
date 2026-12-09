# UnimeType/Transliteration-4.3-2B-GGUF

## Resumen

UnimeType Transliteration 4.3 2B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) que funciona en local. Lo desarrolla UnimeType y deriva por ajuste fino del modelo base Qwen/Qwen3.5-2B. Su función es convertir texto escrito en ASCII o en versión romanizada a la escritura nativa de 12 idiomas (13 modos de salida), entre ellos pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano, preservando términos en inglés, menciones `@`, URL, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de frase: el usuario mantiene una distribución ASCII limpia para atajos, comandos LaTeX, controles de juegos o terminal, y convierte el texto romanizado a escritura nativa solo cuando lo necesita. La versión 4.3 introduce una arquitectura "capability-first anti-crutch" entrenada con representaciones bare, segmentadas por sílabas y con lattice de bigramas opcional, de modo que el modelo funciona de forma autónoma con recuperación difusa de pinyin y de teclas adyacentes sin diccionario externo, y mejora la recuperación de homófonos cuando se le proporciona el lattice.

Esta ficha corresponde a la variante cuantizada en GGUF (Q4_K_M y Q8_0) del tier de 2B parámetros, pensada para portátiles compactos y equipos de sobremesa con poca RAM. El modelo tiene 1.881.825.088 parámetros reales, licencia Apache 2.0, plantilla de chat sin modo de razonamiento (latencia cero de CoT) y una huella de aproximadamente 1,4 a 2,1 GB según cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 2B parámetros obtenido por ajuste fino supervisado (SFT) a partir de Qwen/Qwen3.5-2B en BF16 sin cuantizar. El entrenamiento de la versión 4.3 emplea una representación equilibrada en cuatro vías: un 47,5 % de ejemplos bare sin hanzi o con segmentación silábica determinista ("seg"), un 24,2 % de ejemplos con lattice ruidoso o conflictivo para forzar la corrección por contexto, y un 28,3 % de ejemplos con lattice de bigramas limpio. Esta mezcla permite que el modelo funcione de forma autónoma (sin diccionario externo) con recuperación difusa de pinyin y de teclas adyacentes, y que además aproveche un lattice local de bigramas de 0,3 ms cuando está disponible, capturando entre 13 y 16 puntos porcentuales adicionales de recuperación de homófonos.

El ajuste incluye datos de code-switching técnico bilingüe auténtico, contexto circundante bidireccional (coma inicial y formatos "before … after"), un lexicon personal con hits positivos y resistencia a distractores, y reconversión de conjunto cerrado con `rejected_outputs` multiplicada por 5. La plantilla de chat incorpora de forma incondicional las etiquetas think vacías dentro de `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token sin latencia de cadena de pensamiento. El protocolo de inferencia es `unimetype-convert-short-v3`: un único objeto JSON en el mensaje de usuario, system prompt vacío y temperatura 0.

## Capacidades

- Transliteración determinista de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino con recuperación difusa de pares confundibles (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y de teclas adyacentes intercambiadas (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶).
- Romaji japonés en dos modos: `natural` y `kana`.
- Hinglish hindi, arabizi árabe, ruso, griego (greeklish), vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos inline en inglés, menciones `@handles`, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte opcional de lattice de bigramas externo para mejorar la recuperación de homófonos, con capacidad de sobrescribir candidatos engañosos del lattice usando el contexto circundante.
- Contexto circundante bidireccional y lexicon personal con resistencia a distractores.
- Reconversión de conjunto cerrado con `rejected_outputs`.
- Plantilla de chat sin modo de razonamiento (etiquetas think vacías), lo que elimina la latencia de CoT.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una distribución ASCII única y convierte el texto romanizado a escritura nativa solo cuando lo necesita, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Entornos de desarrollo y terminal: al preservar rutas de fichero, fragmentos de código y comandos, el modelo permite escribir en un IDE o terminal con atajos ASCII y convertir únicamente el texto natural que se quiera enviar en escritura nativa.
- Herramientas de diseño y motores 3D: mantiene atajos de una sola tecla en Figma o Blender y controles WASD en juegos, convirtiendo el texto romanizado en el momento de redactar contenido para otros idiomas.
- Edición académica en LaTeX: conserva los comandos LaTeX en Overleaf y translitera solo el texto en prosa, lo que resulta adecuado para autores que redactan en varios idiomas con una sola distribución.
- Mensajería instantánea multilingüe: con contexto circundante bidireccional y lexicon personal, el modelo mantiene la coherencia de nombres propios y jerga del usuario a lo largo de conversaciones multi-turno.
- Aplicaciones móviles y WASM: la cuantización Q4_K_M (aproximadamente 1,4 GB) permite ejecutar el modelo en runtimes móviles y WebAssembly para teclados en local sin conexión.
- Integración en clientes de escritorio UnimeType: los clientes pueden aportar el lattice local de 0,3 ms para ganar entre 13 y 16 puntos porcentuales de recuperación de homófonos, mientras el modelo sobrescribe candidatos engañosos con el contexto.
- Despliegue en portátiles y equipos de sobremesa con poca RAM: el tier de 2B está pensado para este perfil, con huella de 1,4 a 2,1 GB según cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de latencia para el tier de 4B en Apple Silicon (P50 de aproximadamente 185 ms en Apple M5 Pro con MLX), que no son aplicables directamente a esta variante de 2B en GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB con Q4_K_M y aproximadamente 2,1 GB con Q8_0, según la horquilla de huella indicada por el autor para el tier de 2B (1,4 a 2,1 GB).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el perfil objetivo son portátiles compactos y equipos de sobremesa con poca RAM.
- Cabe en GPU de consumo: sí, por el tamaño de la huella; no se detallan modelos concretos de GPU de consumo compatibles.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (el autor publica Modelfiles en el repositorio de GitHub) y runtimes móviles o WebAssembly con Q4_K_M.
- Latencia y throughput estimados: no disponibles para esta variante de 2B; el único dato de latencia publicado corresponde al tier de 4B en MLX sobre Apple M5 Pro (P50 de aproximadamente 185 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 2B (esta ficha) | 1.881.825.088 | no disponible | Q4_K_M, Q8_0 (GGUF); BF16 safetensors y MLX 6-bit en otros repos | Apache 2.0 | GGUF en Hugging Face, playground y toolkit en GitHub |
| UnimeType Transliteration 4.3 0.8B | no disponible | no disponible | Q4_K_M, Q8_0 (GGUF); BF16 safetensors y MLX 6-bit | Apache 2.0 | GGUF en Hugging Face |
| UnimeType Transliteration 4.3 4B | no disponible | no disponible | Q4_K_M, Q8_0 (GGUF); BF16 safetensors y MLX 6-bit | Apache 2.0 | GGUF en Hugging Face |
| UnimeType Transliteration 4.3 9B | no disponible | no disponible | Q4_K_M, Q8_0 (GGUF); BF16 safetensors y MLX 6-bit | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en transliteración para IME; no es un modelo de propósito general y no se documentan capacidades de razonamiento, código, matemáticas o visión.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; el uso con temperatura 0 y protocolo JSON cerrado reduce la variabilidad, pero no se garantiza la ausencia de errores de conversión.
- La longitud de contexto no está especificada, lo que limita la planificación de conversaciones o entradas largas.
- El modelo está entrenado para 12 idiomas y 13 modos de salida; fuera de ese conjunto no hay garantías de calidad.
- El rendimiento de recuperación de homófonos depende del contexto: sin lattice externo, la recuperación difusa es la vía principal; con lattice, se requiere integrar el componente local de 0,3 ms en el cliente.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-2B y de los datos de entrenamiento antes de desplegar en producción.
- La fecha de creación del repositorio (2026-12-09) y el recuento de descargas y likes (0) indican que el modelo es muy reciente y no cuenta aún con validación de la comunidad.
- El protocolo de inferencia exige system prompt vacío, temperatura 0 y un único objeto JSON en el mensaje de usuario; desviarse de este formato puede degradar los resultados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/UnimeType/Transliteration-4.3-2B-GGUF)
- [Modelo base Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3 (GitHub)](https://github.com/UnimeType/transliteration)
- [Playground interactivo en Hugging Face Spaces](https://huggingface.co/spaces/UnimeType/Transliteration-Playground)
- [Descarga de la aplicación de teclado UnimeType](https://unimetype.com/download?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_4_3)
- [Sitio web de UnimeType](https://unimetype.com/?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_4_3)
- [Variante 0.8B (MLX)](https://huggingface.co/UnimeType/Transliteration-4.3-0.8B)
- [Variante 0.8B (BF16 Safetensors)](https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors)
- [Variante 0.8B (GGUF)](https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-GGUF)
- [Variante 2B (MLX)](https://huggingface.co/UnimeType/Transliteration-4.3-2B)
- [Variante 2B (BF16 Safetensors)](https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors)
- [Variante 4B (MLX)](https://huggingface.co/UnimeType/Transliteration-4.3-4B)
- [Variante 4B (BF16 Safetensors)](https://huggingface.co/UnimeType/Transliteration-4.3-4B-Safetensors)
- [Variante 4B (GGUF)](https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF)
- [Variante 9B (MLX)](https://huggingface.co/UnimeType/Transliteration-4.3-9B)
- [Variante 9B (BF16 Safetensors)](https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors)
- [Variante 9B (GGUF)](https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF)
