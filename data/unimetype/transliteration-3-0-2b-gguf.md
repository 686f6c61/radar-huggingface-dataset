# UnimeType/Transliteration-3.0-2B-GGUF

## Resumen

UnimeType Transliteration 3.0 2B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME) que funciona en local. Lo desarrolla UnimeType y se construye mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-2B en BF16 sin cuantizar. Su función es convertir texto escrito en ASCII o en forma romanizada a la escritura nativa de 12 idiomas (13 modos de salida): pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano, preservando términos en inglés, menciones, URL, fragmentos de código, rutas y saltos de línea.

El modelo resuelve un problema concreto de productividad: permitir una sola distribución de teclado ASCII para atajos de una tecla, comandos LaTeX, controles WASD o flujos de terminal, y convertir el texto romanizado a escritura nativa solo cuando el usuario lo desee. Esta versión 3.0 introduce una mejora de precisión de hasta 16 puntos porcentuales en la suite ciega de 648 casos respecto a la 2.0, una arquitectura "capability-first anti-crutch" que rinde de forma autónoma o con una red de bigramas opcional, y una nueva talla de 2B dentro de una familia de cuatro niveles (0.8B, 2B, 4B y 9B).

El repositorio contiene únicamente pesos GGUF en dos cuantizaciones (Q4_K_M y Q8_0), con un tamaño total de 3,3 GB. Está pensado para inferencia en dispositivo, desde portátiles hasta runtimes móviles y WebAssembly, con una latencia mediana de 106 ms en un Apple M5 Pro para la talla 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits k-quant) y Q8_0 (8 bits casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 disponible en repositorio separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 1,88 mil millones de parámetros, y se ajusta con SFT sobre esa base en BF16. El entrenamiento de la versión 3.0 emplea una representación equilibrada en cuatro vías: un 47,5 % de casos sin Hanzi (forma romanizada pura) y segmentación silábica determinista, un 24,2 % de casos con red de bigramas ruidosa o conflictiva que debe ser anulada, y un 28,3 % de casos con bigramas limpios. Este diseño permite que el modelo funcione de forma autónoma, sin diccionario externo, y que a la vez aproveche una red de bigramas local de 0,3 ms cuando el cliente de escritorio la proporciona, con una ganancia declarada de 13 a 16 puntos porcentuales en recuperación de homófonos.

El protocolo de conversión se denomina `unimetype-convert-short-v3` y opera con 0 tokens de system prompt, sobre entrada desnuda o segmentada por sílabas, con soporte opcional de red de bigramas. El modelo se entrena con datos auténticos de code-switching de desarrollador y entorno laboral, incluye contexto circundante bidireccional (coma inicial y pares "before … after"), un léxico personal con aciertos positivos y recuperación de intercambios de teclas adyacentes (por ejemplo, "zhegn" a 正, "kaung" a 框, "xign" a 性, "naincha" a 奶茶). También maneja pinyin difuso nativo para pares como in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l y ü/u. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Transliteración determinista de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino con manejo de pinyin difuso (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y recuperación de teclas adyacentes intercambiadas.
- Romaji japonés en dos modos: natural y kana.
- Hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés intercalados, menciones con arroba, URL, fragmentos de código, rutas de archivo, números y saltos de línea.
- Soporte de contexto circundante bidireccional (coma inicial y pares "before … after") para desambiguar homófonos.
- Soporte opcional de red de bigramas local para mejorar la recuperación de homófonos en clientes de escritorio.
- Léxico personal con aciertos positivos para adaptar la transliteración al vocabulario del usuario.
- Generación de texto (pipeline text-generation) y uso conversacional según las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una distribución ASCII y convierte in situ el texto romanizado a pinyin, romaji o árabe cuando lo necesita, sin cambiar de teclado ni de aplicación, gracias a la latencia mediana de 106 ms en la talla 2B.
- Flujos de desarrollo con atajos de una tecla: al conservar el layout ASCII, el modelo permite seguir usando atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf y controles WASD en juegos, y transliterar solo el texto que se quiera.
- Mensajería en múltiples aplicaciones: integración en Slack, Mail, WhatsApp, WeChat o LINE para escribir en la lengua nativa partiendo de entrada romanizada, con preservación de menciones, URL y números.
- Entrada en terminal e IDE: el modelo preserva rutas de archivo, fragmentos de código y saltos de línea, por lo que puede usarse para comentarios o cadenas en escritura nativa sin romper comandos ni sintaxis.
- Aplicaciones móviles y web: la cuantización Q4_K_M, con un peso de aproximadamente 1,4 a 2,1 GB para la talla 2B, permite despliegue en runtimes móviles y WebAssembly, según la tabla de la familia.
- Corrección de errores de tecleo en romanización: la recuperación de intercambios de teclas adyacentes ("zhegn" a 正, "naincha" a 奶茶) resulta útil en teclados físicos donde los errores de transposición son frecuentes.
- Adaptación a vocabulario propio: el léxico personal con aciertos positivos permite que nombres propios, marcas o jerga del usuario se transliteren de forma consistente.

## Benchmarks y rendimiento

La model card reporta resultados de la suite ciega propia de 648 casos con cero solapamiento y de la suite Holdout-Unspaced 41 para pinyin chino continuo sin espacios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos | Transliteration-3.0-4B | 81,0 % |
| Suite ciega 648 casos | Transliteration-3.0-4B (MLX 6-bit, P50 173 ms) | 80,7 % |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70,7 % |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65,0 % |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68,7 % |
| Holdout-Unspaced 41 (pinyin sin espacios) | Transliteration-3.0-9B | 43,9 % |
| Holdout-Unspaced 41 (pinyin sin espacios) | Transliteration-3.0-4B | 41,5 % |
| Holdout-Unspaced 41 (pinyin sin espacios) | DeepSeek V4.1 Flash (nube) | 29,3 % |

No se proporcionan resultados específicos de la talla 2B en la información disponible. La latencia mediana reportada para la talla 2B es de 106 ms en un Apple M5 Pro.

## Requisitos de hardware

- VRAM estimada para la talla 2B: aproximadamente 1,4 a 2,1 GB según la tabla de la familia, dependiendo de la cuantización (Q4_K_M o Q8_0).
- GPU recomendadas: no se especifican modelos concretos de GPU en la información disponible; la familia se documenta para Apple Silicon con MLX 6-bit, PyTorch/vLLM con safetensors BF16 y llama.cpp/LM Studio/Ollama con GGUF.
- Cabe en GPU de consumo: sí, por el tamaño de 1,88 mil millones de parámetros y el peso de 1,4 a 2,1 GB en las cuantizaciones incluidas; también se orienta a runtimes móviles y WebAssembly.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles publicados en el repositorio de GitHub), vLLM y PyTorch con safetensors BF16, además de MLX 6-bit en Apple Silicon.
- Latencia y throughput: latencia mediana de 106 ms en Apple M5 Pro para la talla 2B; no se proporcionan cifras de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Suite ciega 648 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-3.0-2B | 1,88 B | No disponible | No disponible para esta talla | Apache 2.0 | GGUF Q4_K_M y Q8_0 en este repositorio; MLX y safetensors en repositorios separados |
| UnimeType Transliteration-3.0-0.8B | 0,8 B | No disponible | 70,7 % | Apache 2.0 | MLX 6-bit, BF16 safetensors y GGUF |
| UnimeType Transliteration-3.0-4B | 4 B | No disponible | 81,0 % | Apache 2.0 | MLX 6-bit, BF16 safetensors y GGUF |
| UnimeType Transliteration-3.0-9B | 9 B | No disponible | No disponible en la suite de 648; 43,9 % en Holdout-Unspaced 41 | Apache 2.0 | MLX 6-bit, BF16 safetensors y GGUF |

No se dispone de datos de modelos externos comparables de transliteración en la información proporcionada, salvo la referencia a DeepSeek V4.1 Flash en la suite Holdout-Unspaced 41 (29,3 % frente a 43,9 % de la talla 9B).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen3.5-2B, puede heredar sesgos presentes en los datos de la base y del ajuste fino.
- Riesgo de alucinación en la conversión: aunque la tarea es determinista, el modelo puede producir caracteres o palabras no presentes en la entrada, especialmente en pinyin continuo sin espacios, donde la precisión reportada de la familia es del 41,5 al 43,9 %.
- El rendimiento en pinyin continuo sin espacios es bajo en términos absolutos (43,9 % en la mejor talla), por lo que no es adecuado para ese caso sin revisión humana.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas largas en producción.
- Los benchmarks disponibles son propios del autor y no están verificados de forma independiente; no hay resultados de MMLU, HumanEval ni GSM8K.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la base Qwen3.5-2B y de los datos de entrenamiento, no detalladas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- El modelo está especializado en transliteración; no se documentan capacidades de tool calling, agentes, visión o audio, por lo que no debe emplearse como modelo generalista.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de GitHub con toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
- Repositorio MLX 6-bit de la talla 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Repositorio BF16 safetensors de la talla 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Repositorio GGUF de la talla 0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Repositorio GGUF de la talla 4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Repositorio GGUF de la talla 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
