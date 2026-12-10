# UnimeType/Transliteration-2.0-4B-Safetensors

## Resumen

UnimeType Transliteration 2.0 4B es un modelo de lenguaje especializado en transliteración para teclados de entrada (IME, *input method editor*), desarrollado por UnimeType. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B que convierte texto escrito en alfabeto latino (romanizado o ASCII) a la escritura nativa de 12 idiomas, cubriendo 13 modos de salida. Su propósito es permitir al usuario mantener una única distribución de teclado ASCII y convertir el texto en el lugar solo cuando lo desee, sin cambiar de teclado entre aplicaciones ni a mitad de frase.

El modelo se distribuye en formato BF16 safetensors estándar, con 4.205.751.296 parámetros totales (aproximadamente 4,2 B), y forma parte de una familia oficial que incluye variantes de 0,8B, 4B y 9B, con versiones MLX, safetensors y GGUF. La versión documentada aquí corresponde a la release `v2.6`, entrenada sobre `dataset_v5.1`, que amplía el soporte desde los 4 idiomas iniciales (chino, japonés, hindi y árabe) hasta 12 idiomas, e incorpora recuperación de errores tipográficos por tecleo a ciegas (teclas adyacentes).

La relevancia actual del modelo radica en su enfoque determinista y de bajas prestaciones: funciona en local, sin dependencia de la nube, con un protocolo compacto (`unimetype-convert-short-v3`) que no consume tokens de system prompt y es compatible de forma directa con los clientes existentes de la familia Transliteration-2.0. Está pensado para integrarse en aplicaciones de teclado en macOS, Windows, Linux, iOS, Android y ChromeOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); la familia incluye MLX 6-bit y GGUF Q4_K_M y Q8_0 en repos separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen/Qwen3.5-4B, partiendo de pesos BF16 sin cuantizar. La arquitectura concreta (número de capas, dimensiones, mecanismos de atención) no se detalla en la información disponible; el tag `qwen3_5_text` indica que hereda la pila textual de Qwen3.5. El entrenamiento se realizó sobre `dataset_v5.1`, que cubre 12 idiomas y 13 modos de salida, e incluye ejemplos de recuperación de errores tipográficos propios del tecleo rápido (transposiciones de teclas adyacentes).

Entre las innovaciones técnicas destacables figuran: un protocolo de conversión compacto (`unimetype-convert-short-v3`) con mensaje de usuario en JSON de una sola línea y system prompt vacío (0 tokens de prefijo); una plantilla de chat no pensante incondicional, con las etiquetas think vacías incorporadas en `chat_template.jinja` para que la salida convertida se emita desde el primer token sin latencia de razonamiento; y mecanismos de preservación de términos en inglés, menciones `@`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Transliteración determinista de texto romanizado o ASCII a escritura nativa en 12 idiomas: pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de elementos no transliterables: términos en inglés inline, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Recuperación de errores tipográficos por tecleo a ciegas, incluyendo transposiciones de teclas adyacentes (por ejemplo, `shujuuk` → 数据库, `yanchanghiu` → 演唱会, `yanuhuo` → 验货).
- Soporte de léxico dinámico (`lexicon`) para entradas de contacto o marca, sin secuestro homófono por falsos positivos.
- Emisión limpia de `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas de reconversión de conjunto cerrado.
- Modo conversacional (tag `conversational`) y compatibilidad con endpoints.
- Multilingüe en entrada y salida según los 12 idiomas declarados.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso de agentes.

## Casos de uso

- Teclado de entrada multilingüe en escritorio: el modelo se integra en la aplicación UnimeType para convertir texto romanizado en el lugar sobre macOS, Windows y Linux, manteniendo una distribución ASCII limpia para atajos de una tecla en Figma, Blender, Overleaf o juegos con WASD.
- Escritura en chino con pinyin: un usuario teclea pinyin en ASCII y el modelo genera los caracteres Han correspondientes, con recuperación de erratas de tecleo rápido, adecuado por su precisión en el par pinyin-carácter y su funcionamiento offline.
- Entrada de japonés con romaji: conversión a kana o a escritura natural según el modo seleccionado, útil en aplicaciones de mensajería como LINE o Slack sin cambiar de teclado.
- Comunicación en hindi, árabe, ruso, griego y vietnamita desde teclado latino: el modelo resuelve hinglish, arabizi, cirílico, greeklish y vietnamita romanizado, lo que permite a usuarios bilingües escribir en su script nativo sin instalar distribuciones de teclado adicionales.
- Chat multi-aplicación sin cambio de teclado: al mantener el layout ASCII y convertir solo bajo demanda, el modelo encaja en flujos de Slack, Mail, WhatsApp, WeChat o LINE, preservando menciones, URLs y código inline.
- Despliegue en local para privacidad: al ejecutarse con llama.cpp, LM Studio, Ollama o `mlx-lm` en Apple Silicon, el texto del usuario no sale del dispositivo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Recuperación de erratas en producción de texto: la reparación de transposiciones de teclas adyacentes permite corregir entradas de tecleo rápido antes de enviar el mensaje, reduciendo errores en comunicaciones profesionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para la variante 4B en la información disponible. La model card sí reporta cifras para la variante insignia 9B de la misma familia, que se recogen a continuación como referencia contextual, no como rendimiento del modelo 4B:

| Modelo | Suite / conjunto | Métrica | Resultado |
|---|---|---|---|
| Transliteration-2.0-9B | Suite alineada v4 (708 casos) | Precisión estricta | 92,09 % (+1,27 pp frente a DeepSeek V4.1 Flash con system prompt de ~2.800 tokens) |
| Transliteration-2.0-9B | Core-5 | Precisión estricta | 90,94 % (+0,64 pp frente a la nube) |
| Transliteration-2.0-9B | Dogfood-30 | Precisión | 76,7 % (igual que la nube) |
| Transliteration-2.0-9B | OOD-Unseen-20 (reparación de sonda) | Precisión | 90,0 % (18/20) |

Para el modelo 4B: no disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos (4,2 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda disponer de 10-12 GB de VRAM para contexto moderado.
- La familia documenta un footprint de ~2,6-3,5 GB para la variante 4B en formatos cuantizados (MLX 6-bit y GGUF Q4_K_M), lo que reduce sustancialmente los requisitos.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con throughput alto; RTX 4090 (24 GB) permite BF16 con holgura; GPUs consumer de 8-12 GB pueden ejecutar la versión GGUF Q4_K_M o Q8_0.
- Cabe en GPU consumer: sí, mediante GGUF Q4_K_M/Q8_0 en llama.cpp, LM Studio u Ollama, y mediante MLX 6-bit en Apple Silicon.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (con Modelfiles oficiales), `mlx-lm` en Apple Silicon y WebAssembly en navegador para la variante pequeña.
- Latencia y throughput estimados: no disponibles. La plantilla no pensante elimina la latencia de tokens de razonamiento, emitiendo la conversión desde el primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 4B | ~4,2 B | no disponible | Transliteración IME determinista, 12 idiomas | Apache-2.0 | HF (safetensors, MLX, GGUF) |
| UnimeType Transliteration 2.0 0.8B | ~0,8 B | no disponible | Misma tarea, móvil y WASM | Apache-2.0 | HF (safetensors, MLX, GGUF) |
| UnimeType Transliteration 2.0 9B | ~9 B | no disponible | Misma tarea, máxima precisión offline | Apache-2.0 | HF (safetensors, MLX, GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | LLM generalista | según modelo base | HF |

La comparación con modelos generalistas de propósito similar (por ejemplo, LLMs multilingües usados para transliteración vía prompt) no está disponible con datos cuantitativos en la información proporcionada. La ventaja declarada del modelo frente a soluciones en la nube es la ejecución local determinista y la ausencia de coste por token.

## Limitaciones y advertencias

- Modelo especializado: no es un LLM generalista; su uso previsto es la transliteración IME y el rendimiento fuera de esa tarea no está garantizado.
- La model card advierte de que esta release (2.0) queda preservada por reproducibilidad; la versión 3.0 ofrece hasta +16 pp de precisión ciega y recuperación de pinyin difuso y erratas, por lo que para nuevos despliegues conviene evaluar la actualización.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: aunque el diseño es determinista y de conjunto cerrado, la conversión puede producir homófonos incorrectos en entradas ambiguas; el mecanismo de léxico y la emisión de `UNIMETYPE_NO_ALTERNATIVE` mitigan parcialmente este riesgo.
- Limitaciones de idioma: el soporte se limita a los 12 idiomas declarados; otros idiomas o scripts no están cubiertos.
- Longitud de contexto: no disponible, lo que impide garantizar el comportamiento en entradas muy largas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de los datasets de entrenamiento antes de un despliegue en producción.
- El repositorio ocupa 25,3 GB, muy por encima del tamaño de los pesos, lo que puede complicar la descarga y el almacenamiento en entornos limitados.
- Las cifras de benchmarks publicadas corresponden a la variante 9B, no a este modelo 4B; no deben extrapolarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 3.0 (4B): https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Variante 4B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Variante 0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Variante 9B: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Repositorio GitHub (herramientas de inferencia local, Modelfiles de Ollama, especificación short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Metodología de evaluación y guía de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Sitio web de UnimeType: https://unimetype.com/
