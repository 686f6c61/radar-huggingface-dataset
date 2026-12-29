# UnimeType/Transliteration-4.3-9B-GGUF

## Resumen
Transliteration-4.3-9B-GGUF es una cuantización GGUF del modelo UnimeType Transliteration 3.0 9B, un motor de transliteración para métodos de entrada (IME) ejecutado en dispositivo, ajustado a partir del modelo base Qwen/Qwen3.5-9B (8.953.803.264 parámetros). Lo publica UnimeType en Hugging Face y convierte texto escrito en ASCII o en romaji a la escritura nativa de 12 idiomas (chino pinyin, japonés romaji en modos natural y kana, hindi hinglish, árabe arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano), repartidos en 13 modos de salida, preservando términos en inglés, menciones @, URL, fragmentos de código, rutas de fichero, números y saltos de línea.

El problema que resuelve es el cambio constante de teclado o de aplicación: permite mantener una distribución ASCII limpia (atajos de una tecla en Figma o Blender, comandos LaTeX, controles WASD, terminal, IDE) y convertir a escritura nativa en el sitio solo cuando el usuario lo desea. Su relevancia ahora radica en que ofrece una alternativa local, sin nube, a los correctores de entrada en la nube, con una precisión reportada por el autor en su suite ciega de 648 casos.

Conviene señalar que la propia model card marca esta publicación como «superseded release» (versión superada, mantenida pública por compatibilidad hacia atrás): el autor recomienda migrar a Transliteration-3.4-4B-GGUF para los 12 idiomas (74,0 %, aproximadamente la mitad de RAM y 0 casos dañados según el autor) o a Transliteration-3.5-zh-4B-GGUF y 3.5-zh-9B-GGUF para chino e inglés.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-9B, ajuste supervisado SFT); arquitectura interna no detallada en la información disponible |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits k-quant) y Q8_0 (8 bits casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 15,2 GB; también existen variantes MLX 6-bit y BF16 Safetensors en la familia 3.0) |
| Protocolo de inferencia | unimetype-convert-short-v3 (0 tokens de system prompt; entrada segmentada por sílabas y soporte opcional de red de palabras bigram) |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento
El modelo es un ajuste supervisado (SFT) sobre la versión BF16 sin cuantizar de Qwen/Qwen3.5-9B. La model card describe un entrenamiento con representación equilibrada de cuatro vías, orientado a «capacidad primero» frente a dependencias externas: un 47,5 % de entradas «bare» sin caracteres Hanzi (o segmentación silábica determinista, modo «seg»), un 24,2 % de anulaciones de red (lattice) con ruido o conflictos y un 28,3 % de red bigram limpia. El objetivo de esa mezcla es que el modelo recupere pinyin difuso de forma nativa (confusiones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y errores de teclas adyacentes (por ejemplo, «zhegn» → 正, «kaung» → 框, «xign» → 性, «naincha» → 奶茶) sin diccionario externo, y que además pueda aprovechar una red de palabras bigram cuando el cliente la proporciona.

El protocolo unimetype-convert-short-v3 indica que la conversión se plantea como una transformación corta y determinista, sin tokens de system prompt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificación especulativa o atención lineal. La model card menciona datos de evaluación de v3.0 (no de 4.3) sobre una suite ciega sin solapamiento de 648 casos y un conjunto de pinyin chino continuo sin espacios de 41 casos.

## Capacidades
- Transliteración de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos: pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de contenido inline: términos en inglés, menciones @, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Segmentación silábica determinista de la entrada («seg») y soporte opcional de red de palabras bigram («lattice») para ensamblar palabras.
- Recuperación nativa de pinyin difuso y de errores de teclas adyacentes sin diccionario externo.
- Funcionamiento en dispositivo, local y sin dependencia de la nube, pensado para sistemas de entrada (IME).
- Generación de texto conversacional, por su condición de modelo de text-generation basado en Qwen3.5.
- Tool calling, soporte de agentes, razonamiento multi-paso, visión y audio: no disponibles o no documentados en la información proporcionada.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso
- Teclado multilingüe en el escritorio: integrar el modelo como motor de transliteración en la aplicación UnimeType (macOS, Windows, Linux, iOS, Android y ChromeOS) para que el usuario escriba en ASCII y convierta a escritura nativa en el sitio, sin cambiar de distribución.
- Atajos de una tecla en herramientas de diseño y 3D: mantener la distribución ASCII en Figma o Blender (controles WASD, atajos de una tecla) y convertir solo el texto libre que se escribe, evitando interferencias del IME.
- Edición de LaTeX en Overleaf: los comandos y el marcado permanecen en ASCII, mientras el texto en prosa de las 12 lenguas se translitera; el modelo está entrenado para conservar fragmentos de código y rutas.
- Mensajería y correo multiturno: el protocolo de conversión corta (sin tokens de system prompt) permite convertir mensajes individuales en Slack, Mail, WhatsApp, WeChat o LINE con latencia baja en local, sin enviar texto a servicios en la nube.
- Entornos terminal e IDE: escribir comandos, rutas y código en ASCII y transliterar únicamente cadenas de texto, gracias a la preservación de rutas, números y código inline.
- Despliegue offline en portátil o móvil: usar la cuantización Q4_K_M (el autor la recomienda para portátiles, tiempos de ejecución móviles y WebAssembly) en un equipo sin GPU dedicada, con una huella indicada de aproximadamente 5,7–7,5 GB para la familia 9B.
- Evaluación de sistemas de entrada: servir el modelo con llama.cpp, LM Studio u Ollama para medir precisión de transliteración en pinyin chino continuo sin espacios o en entradas con errores tipográficos.
- Investigación en IME y normalización de texto: reproducir la metodología de representación en cuatro vías (bare, seg, anulación de lattice, lattice limpia) y comparar el comportamiento con y sin red bigram.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a la versión v3.0 de la familia, no específicamente a este repo 4.3:

| Benchmark | Modelo / configuración | Resultado |
|---|---|---|
| Suite ciega de 648 casos sin solapamiento | Transliteration-3.0-4B | 81,0 % |
| Suite ciega de 648 casos sin solapamiento | Transliteration-3.0-4B (MLX 6-bit) | 80,7 % (P50 173 ms) |
| Suite ciega de 648 casos sin solapamiento | Transliteration-2.0-4B | 65,0 % |
| Suite ciega de 648 casos sin solapamiento | Transliteration-3.0-0.8B | 70,7 % |
| Suite ciega de 648 casos sin solapamiento | Transliteration-2.0-9B | 68,7 % |
| Holdout-Unspaced 41 (pinyin chino continuo sin espacios) | Transliteration-3.0-9B | 43,9 % |
| Holdout-Unspaced 41 (pinyin chino continuo sin espacios) | Transliteration-3.0-4B | 41,5 % |
| Holdout-Unspaced 41 (pinyin chino continuo sin espacios) | DeepSeek V4.1 Flash (nube) | 29,3 % |
| Suite de 12 idiomas | Transliteration-3.4-4B (según el autor) | 74,0 %, aproximadamente la mitad de RAM, 0 dañados |

No se han publicado resultados de benchmarks para la versión 4.3 ni para el fichero GGUF concreto en la información disponible. Tampoco hay datos de MMLU, HumanEval ni GSM8K, que no son métricas relevantes para esta tarea.

Latencia indicada por el autor para la familia 3.0 en Apple Silicon (M5 Pro, MLX 6-bit): P50 de 67 ms (0.8B), 106 ms (2B), 173 ms (4B) y 471 ms (9B).

## Requisitos de hardware
- VRAM/RAM estimada: el autor indica aproximadamente 5,7–7,5 GB para el tier 9B, según cuantización y tiempo de ejecución. El repo GGUF ocupa 15,2 GB e incluye Q4_K_M (4 bits, recomendado para portátiles, móviles y WebAssembly) y Q8_0 (8 bits, casi sin pérdida, para escritorio).
- GPU recomendadas: no se detallan en la información disponible. Por tamaño, los ficheros GGUF permiten inferencia en CPU y en GPU con memoria unificada o dedicada a partir de la VRAM/RAM indicada en Q4_K_M; las variantes BF16 Safetensors de la familia 3.0 requieren para-trocar/arquitectura distinta y no están caracterizadas aquí.
- Cabe en consumer GPU: sí, según la huella de 5,7–7,5 GB del tier 9B; el modelo concreto de GPU no se especifica en la información disponible.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (con Modelfiles del repositorio GitHub del autor); se publica además un espacio de playground interactivo. La familia ofrece variantes MLX 6-bit para Apple Silicon.
- Latencia: P50 471 ms para el tier 9B en Apple Silicon con MLX 6-bit (M5 Pro). No hay datos de throughput ni de latencia para el fichero GGUF en la información disponible.
- El protocolo unimetype-convert-short-v3 emplea 0 tokens de system prompt, lo que reduce el contexto consumido por conversión.

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas / modos | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-4.3-9B-GGUF (este) | ~8,95 B | 12 idiomas / 13 modos | No disponible para 4.3; tier 9B v3.0: 43,9 % en Holdout-Unspaced 41 | Apache 2.0 | Hugging Face (GGUF Q4_K_M y Q8_0) |
| UnimeType Transliteration-3.4-4B-GGUF (sucesor recomendado por el autor) | 4 B (familia 3.0) | 12 idiomas | 74,0 % en suite de 12 idiomas, 0 dañados (según el autor) | Apache 2.0 (según model card) | Hugging Face |
| UnimeType Transliteration-3.5-zh-4B-GGUF / 3.5-zh-9B-GGUF | 4 B / 9 B | Chino e inglés | 197 ms para la variante 4B; la 9B se describe como «flagship» (según el autor) | Apache 2.0 (según model card) | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | ~8,95 B | Multilingüe general | No aplica (modelo base, no especializado en transliteración) | Apache 2.0 (según metadatos) | Hugging Face |
| DeepSeek V4.1 Flash (servicio en la nube) | No disponible | Chino/inglés | 29,3 % en Holdout-Unspaced 41 | No disponible | Servicio en la nube |

La comparación directa más útil es frente a las versiones 3.4 y 3.5 de la propia UnimeType, ya que el autor señala que 3.4-4B supera a 3.0-9B en los 12 idiomas con aproximadamente la mitad de RAM.

## Limitaciones y advertencias
- Versión superada: la model card declara este lanzamiento como «superseded», mantenido por compatibilidad; para los 12 idiomas recomienda 3.4-4B-GGUF y para chino/inglés 3.5-zh-4B/9B-GGUF. Para despliegues nuevos conviene evaluar esos modelos.
- Precisión: la transliteración de pinyin chino continuo sin espacios es el punto débil conocido (43,9 % en Holdout-Unspaced 41 para el tier 9B, medición del autor); no conviene usarla como única vía sin corrección o red bigram.
- Riesgo de alucinación/alteración: al ser un modelo generativo aplicado a una transformación determinista, puede modificar contenido inline (términos en inglés, código, números); la preservación de estos elementos está entrenada pero no garantizada.
- Sesgos: no hay documentación de sesgos en la información disponible; los datos de entrenamiento y su composición no se detallan.
- Contexto e idiomas: la longitud de contexto no está publicada; el modelo está especializado en 12 idiomas y no debe esperarse cobertura fuera de esa lista.
- Licencia: Apache 2.0 permite uso comercial, según los metadatos; conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B.
- Producción: el ajuste es SFT (sin datos publicados de DPO/RLHF) y no hay benchmarks independientes del repositorio 4.3; las cifras de precisión y latencia provienen del propio autor.
- Cuantización: Q4_K_M introduce pérdida frente a Q8_0 y a BF16; para máxima fidelidad se recomienda Q8_0 o las variantes Safetensors/MLX.
- Dependencia de protocolo: el formato unimetype-convert-short-v3 (entrada segmentada, opcional bigram) está pensado para el cliente de UnimeType; el uso independiente depende de implementar ese protocolo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sucesor recomendado (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Sucesor chino/inglés 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Sucesor chino/inglés 9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Familia 3.0, tier 9B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Familia 3.0, tier 9B BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Familia 3.0, tier 0.8B / 2B / 4B (MLX, Safetensors, GGUF): https://huggingface.co/UnimeType/Transliteration-3.0-0.8B, https://huggingface.co/UnimeType/Transliteration-3.0-2B, https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Repositorio de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com
