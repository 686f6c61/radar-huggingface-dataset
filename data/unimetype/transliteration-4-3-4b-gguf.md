# UnimeType/Transliteration-4.3-4B-GGUF

## Resumen

UnimeType Transliteration 4.3 4B GGUF es un motor de transliteración para métodos de entrada (IME) ejecutado en local, afinado a partir del modelo base Qwen/Qwen3.5-4B. Su función es convertir texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, greeklish, vietnamita romanizado y alfabetos latinizados de lenguas europeas) a la escritura nativa correspondiente, preservando en el mismo paso términos en inglés, menciones con @handles, URL, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo cubre 13 idiomas según los metadatos del repositorio (en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it) y se distribuye únicamente en cuantización GGUF, con un tamaño de repositorio de 7,2 GB y 4.205.751.296 parámetros totales según los metadatos del Hub. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones de atribución adicionales más allá de las del propio texto de la licencia.

La relevancia práctica de esta versión es limitada: la propia model card la marca explícitamente como una release superada conservada por compatibilidad hacia atrás, y recomienda migrar a UnimeType/Transliteration-3.4-4B-GGUF para los 12 idiomas, o a las variantes zh-4B y zh-9B para chino e inglés. Cualquier evaluación nueva debería partir de esas versiones y no de esta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo derivado por fine-tuning de Qwen/Qwen3.5-4B (transformer decoder-only) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q4_K_M y Q8_0 |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (13 según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el repo hermano Transliteration-3.0-4B-Safetensors, no en este) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en precisión BF16 y se somete a un fine-tuning supervisado (SFT) orientado a una tarea determinista de transliteración, no a generación abierta. La model card describe el proceso como "4-Way Capability-First Anti-Crutch Hybrid SFT" con 12 idiomas y 13 modos de salida, apoyado en el protocolo `unimetype-convert-short-v3`, que prescinde de tokens de system prompt y permite trabajar tanto en modo autónomo (entrada romanizada o segmentada por sílabas) como con una retícula de bigramas opcional.

El entrenamiento equilibra cuatro representaciones: un 47,5% de casos sin caracteres Hanzi y con segmentación silábica determinista, un 24,2% de retícula con ruido o conflictos, y un 28,3% de retícula limpia de bigramas. Esta mezcla busca que el modelo recupere errores de pinyin difuso (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) e intercambios de teclas adyacentes (por ejemplo, "zhegn" → 正, "kaung" → 框, "xign" → 性, "naincha" → 奶茶) sin depender de un diccionario externo. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni la existencia de fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Transliteración de pinyin a chino, romaji a japonés (en modos natural y kana), hinglish a escritura devanagari, arabizi a árabe, transliteración de cirílico, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Recuperación de pinyin difuso y de transposiciones de teclas adyacentes sin diccionario externo en modo autónomo.
- Soporte opcional de retícula de bigramas para desambiguación en clientes de escritorio.
- Preservación en línea de términos en inglés, @handles, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Funciona sin tokens de system prompt (protocolo `unimetype-convert-short-v3`).
- Compatible con endpoints conversacionales y text-generation según los metadatos del Hub.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Escritura multilingüe en un solo teclado: un usuario mantiene la distribución ASCII para atajos de una tecla en Figma, Blender, Overleaf o juegos WASD y convierte en el sitio el texto romanizado a la escritura nativa solo cuando la necesita, gracias a que el modelo conserva la distribución original y no requiere cambiar de teclado entre aplicaciones.
- Mensajería con cambio de idioma a mitad de frase: en conversaciones de Slack, Mail, WhatsApp, WeChat o LINE donde se alternan inglés y chino, japonés o árabe, el modelo convierte el segmento romanizado preservando las menciones, URL y números sin romper el formato del mensaje.
- Desambiguación de pinyin segmentado: en chino escrito sin separadores (Holdout-Unspaced), el modo autónomo con recuperación de pinyin difuso permite generar caracteres Hanzi a partir de cadenas continuas, con la salvedad de la tasa de acierto limitada que se detalla en la sección de benchmarks.
- Integración en aplicaciones de IME de escritorio: la disponibilidad de GGUF Q4_K_M y Q8_0 permite embeber el motor en clientes nativos de macOS, Windows, Linux, iOS, Android y ChromeOS a través de llama.cpp, Ollama o LM Studio, con un consumo de memoria de 2,7 a 3,5 GB para el tamaño 4B según la tabla de la familia.
- Edición de código y documentación técnica: al preservar fragmentos de código, rutas de fichero y URL, el modelo es adecuado para transcribir comentarios o documentación romanizada a la escritura nativa sin alterar los identificadores técnicos intercalados.
- Prototipado en local sin conexión: para equipos que no pueden enviar texto de usuario a servicios en la nube, el despliegue GGUF con Q4_K_M ofrece un motor determinista ejecutable en portátil, con latencia P50 de 173 ms en Apple M5 Pro (6-bit MLX) según la documentación de la familia.
- Evaluación comparativa de transliteración: el conjunto ciego de 648 casos sin solapamiento y el subconjunto Holdout-Unspaced de 41 casos sirven como referencia reproducibles para medir mejoras entre versiones del propio modelo.

## Benchmarks y rendimiento

Los datos que aparecen en la model card corresponden a la familia Transliteration 3.0, no a esta versión 4.3. Se reproducen tal cual, sin inferir equivalencias con 4.3:

| Versión / modelo | Conjunto | Resultado | Latencia P50 (M5 Pro) |
|---|---|---|---|
| Transliteration-3.0-4B | Suite ciega de 648 casos | 81,0% | No disponible |
| Transliteration-3.0-4B (MLX 6-bit) | Suite ciega de 648 casos | 80,7% | 173 ms |
| Transliteration-2.0-4B | Suite ciega de 648 casos | 65,0% | No disponible |
| Transliteration-3.0-0.8B | Suite ciega de 648 casos | 70,7% | 67 ms |
| Transliteration-2.0-9B | Suite ciega de 648 casos | 68,7% | No disponible |
| Transliteration-3.0-9B | Holdout-Unspaced 41 | 43,9% | 471 ms |
| Transliteration-3.0-4B | Holdout-Unspaced 41 | 41,5% | 173 ms |
| DeepSeek V4.1 Flash (nube) | Holdout-Unspaced 41 | 29,3% | No disponible |
| Transliteration-3.4-4B (release recomendada) | No especificado | 74,0% | No disponible |

No se han publicado resultados de benchmarks específicos de Transliteration 4.3 4B en la información disponible. Tampoco hay cifras de MMLU, HumanEval, GSM8K ni evaluaciones de generación abierta, ya que la tarea evaluada es de transliteración determinista.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia del tamaño 4B: aproximadamente 2,7 a 3,5 GB según la tabla de la familia, coherente con Q4_K_M y Q8_0 sobre un modelo de 4,2 mil millones de parámetros.
- Cuantización Q4_K_M recomendada para velocidad y consumo equilibrados en portátiles, runtimes móviles y WebAssembly; Q8_0 para máxima fidelidad en escritorio con LM Studio, llama.cpp y Ollama.
- Cabe en GPU de consumo convencional: cualquier tarjeta con 6 GB o más de VRAM puede alojar la variante Q8_0, y 4 GB bastan para Q4_K_M. No se enumeran modelos concretos de GPU en la información disponible.
- Opciones de despliegue documentadas: llama.cpp, LM Studio, Ollama (con Modelfiles del toolkit de GitHub), runtimes de Apple Silicon mediante MLX 6-bit, y vLLM/PyTorch únicamente con los pesos BF16 safetensors del repositorio hermano Transliteration-3.0-4B-Safetensors.
- Latencia: P50 de 173 ms en Apple M5 Pro con MLX 6-bit para el tamaño 4B de la versión 3.0. No hay mediciones de throughput ni de latencia en GPU x86 para esta versión.
- El repositorio ocupa 7,2 GB, consistente con incluir las dos cuantizaciones GGUF (Q4_K_M y Q8_0) en un mismo repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration 4.3 4B GGUF (esta ficha) | 4.205.751.296 | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face; superada según el autor |
| Transliteration 3.4 4B GGUF | 4B | No disponible | 74,0% en la suite del autor, 0 casos dañados | Apache 2.0 | GGUF en Hugging Face; release recomendada por el autor |
| Transliteration 3.5 zh 4B GGUF | 4B | No disponible | 197 ms por petición (orientada a chino e inglés) | Apache 2.0 | GGUF en Hugging Face |
| Transliteration 3.5 zh 9B GGUF | 9B | No disponible | Por encima de DeepSeek V4.1 Flash según el autor | Apache 2.0 | GGUF en Hugging Face |
| Transliteration 3.0 9B GGUF | 9B | No disponible | 43,9% en Holdout-Unspaced 41 | Apache 2.0 | GGUF en Hugging Face |
| DeepSeek V4.1 Flash | No disponible | No disponible | 29,3% en Holdout-Unspaced 41 | No disponible | Servicio en la nube |

La comparativa es internamente consistente pero poco informativa fuera de la familia: no se han localizado modelos de transliteración comparables de otros autores en la información disponible, y las cifras de la versión 4.3 no aparecen publicadas.

## Limitaciones y advertencias

- Release superada: la model card la declara obsoleta y conservada por compatibilidad hacia atrás; recomienda UnimeType/Transliteration-3.4-4B-GGUF para los 12 idiomas y las variantes 3.5-zh para chino e inglés. No debería usarse en nuevos desarrollos.
- Rendimiento en pinyin chino sin separadores bajo: 41,5% en Holdout-Unspaced 41 para el tamaño 4B de la versión 3.0; la propia versión 9B solo alcanza 43,9%. Es un techo claro en entrada continua sin segmentación.
- Sin datos de evaluación propios de la versión 4.3: no hay métricas publicadas que permitan verificar si mejora o degrada respecto a 3.0, 3.4 o 3.5.
- Tarea restringida: el fine-tuning es determinista y de conversión; no debe esperarse razonamiento, generación libre, matemáticas ni código, aunque el pipeline del Hub figure como text-generation.
- Contexto no documentado: se desconoce la longitud de contexto efectiva y el comportamiento ante entradas largas.
- Riesgo de alucinación en transliteración ambigua: la recuperación de teclas adyacentes y de pinyin difuso puede producir caracteres plausibles pero incorrectos en nombres propios, extranjerismos y jerga.
- Sesgos: no se documentan análisis de sesgo ni evaluación por variante dialectal (por ejemplo, variantes regionales de pinyin o de árabe).
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación; no hay restricciones adicionales declaradas más allá de las obligaciones estándar de la licencia.
- El nombre del repositorio (4.3) no coincide con la model card incrustada, que describe la versión 3.0 y sus archivos GGUF; conviene verificar qué pesos contiene realmente cada fichero antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Release recomendada (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Variante chino e inglés 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Variante chino e inglés 9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicación UnimeType Keyboard: https://unimetype.com/download
- Sitio del fabricante: https://unimetype.com/
- Repositorios de la familia 3.0: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF, https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors, https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF, https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF, https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
