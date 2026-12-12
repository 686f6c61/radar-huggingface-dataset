# UnimeType/Transliteration-4.3-2B-GGUF

## Resumen

UnimeType Transliteration 4.3 2B GGUF es un modelo de transliteración determinista pensado para funcionar como motor de método de entrada (IME) en local. Lo desarrolla UnimeType y deriva por ajuste fino del modelo base Qwen/Qwen3.5-2B en precisión BF16, con un total de 1.881.825.088 parámetros. Su función es convertir texto escrito en alfabeto latino (romanizaciones tipo pinyin, romaji, hinglish, arabizi, greeklish, etc.) a la escritura nativa correspondiente, preservando términos en inglés, menciones, URLs, rutas de fichero, números y saltos de línea.

El modelo cubre 12 idiomas con 13 modos de salida (chino pinyin, japonés romaji en variantes natural y kana, hindi hinglish, árabe arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano). Se distribuye en formato GGUF con dos cuantizaciones, Q4_K_M y Q8_0, lo que permite ejecutarlo en portátiles, escritorios con poca RAM y runtimes WebAssembly. La versión 3.0 introduce una arquitectura de entrenamiento "capability-first anti-crutch" que combina representaciones sin Hanzi, separación silábica determinista y soporte opcional de una retícula de bigramas.

La relevancia actual reside en que unifica el teclado para todos los idiomas del usuario sin cambiar de distribución ni de aplicación, manteniendo una disposición ASCII limpia para atajos, comandos LaTeX, controles de juego o flujos de terminal. La licencia Apache 2.0 facilita su integración comercial y su despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B), ajuste fino supervisado |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4 bits k-quant) y Q8_0 (8 bits casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existen variantes MLX 6-bit y BF16 Safetensors en la familia) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante SFT (supervised fine-tuning) con una estrategia denominada "4-Way Capability-First Anti-Crutch Hybrid". El entrenamiento equilibra cuatro representaciones: un 47,5% de casos sin Hanzi en forma desnuda o con separación silábica determinista ("seg"), un 24,2% de retícula ruidosa o conflictiva que el modelo debe sobrescribir, y un 28,3% de retícula bigrama limpia. Esta mezcla permite que el modelo funcione de forma autónoma, sin diccionario externo, y que además aproveche una retícula local de bigramas de 0,3 ms cuando el cliente de escritorio la proporciona, ganando entre 13 y 16 puntos porcentuales de recall de homófonos.

El protocolo de conversión es `unimetype-convert-short-v3`, con cero tokens de system prompt y soporte de entrada desnuda, segmentada por sílabas y, opcionalmente, con retícula de palabras bigrama. El modelo está entrenado para recuperar errores de pinyin difuso (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y permutaciones de teclas adyacentes (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶). También incorpora contexto circundante bidireccional, léxico personal y entrenamiento en code-switching técnico bilingüe auténtico de entornos de desarrollo.

## Capacidades

- Transliteración determinista de 12 idiomas a 13 modos de salida (pinyin, romaji natural y kana, hinglish, arabizi, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano).
- Preservación de términos en inglés, menciones `@`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea durante la conversión.
- Recuperación de pinyin difuso y de permutaciones de teclas adyacentes sin diccionario externo.
- Soporte opcional de retícula de bigramas para mejorar el recall de homófonos en clientes de escritorio.
- Contexto circundante bidireccional y léxico personal para desambiguar candidatos.
- Modo de conversión en el lugar ("in-place") sobre texto ya escrito.
- Compatible con endpoints y con el pipeline de text-generation.
- Capacidad conversacional declarada en las etiquetas del modelo.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una distribución ASCII y convierte pinyin, romaji o hinglish a escritura nativa solo cuando lo necesita, sin cambiar de teclado entre Slack, Mail, WhatsApp o WeChat.
- Atajos de una sola tecla en herramientas de diseño: al conservar la disposición ASCII, permite seguir usando atajos de Figma o Blender y comandos LaTeX en Overleaf mientras se escribe en otro idioma.
- Flujos de terminal e IDE: la preservación de rutas, números y fragmentos de código hace que la conversión no rompa comandos ni identificadores.
- Mensajería instantánea en movilidad: con la cuantización Q4_K_M y un peso de aproximadamente 1,4-2,1 GB, puede ejecutarse en portátiles y runtimes WebAssembly para apps de chat.
- Soporte para comunidades de la diáspora: arabizi, greeklish e hinglish se convierten a árabe, griego e hindi respectivamente, cubriendo escritura informal muy extendida en redes.
- Localización de contenido: conversión por lotes de romanizaciones a escritura nativa en pipelines editoriales, manteniendo intactos los términos técnicos en inglés.
- Asistentes de entrada en aplicaciones de escritorio: integración mediante el toolkit local de inferencia y los Modelfiles de Ollama que publica el autor.

## Benchmarks y rendimiento

La model card aporta cifras de la suite ciega de 648 casos del autor, aunque referidas a otros tamaños de la familia (4B, 0.8B, 9B) y no específicamente al 2B:

| Modelo / prueba | Resultado |
|---|---|
| Transliteration-3.0-4B (suite ciega 648 casos) | 81,0% (MLX 6-bit 80,7%, P50 173 ms) |
| Transliteration-2.0-4B (suite ciega 648 casos) | 65,0% |
| Transliteration-3.0-0.8B (suite ciega 648 casos) | 70,7% |
| Transliteration-2.0-9B (suite ciega 648 casos) | 68,7% |
| Transliteration-3.0-9B (Holdout-Unspaced 41, pinyin continuo sin espacios) | 43,9% |
| Transliteration-3.0-4B (Holdout-Unspaced 41) | 41,5% |
| DeepSeek V4.1 Flash (Holdout-Unspaced 41) | 29,3% |

Para el tier 2B la model card solo indica latencia P50 de 106 ms en Apple M5 Pro con MLX 6-bit y un peso de aproximadamente 1,4-2,1 GB. No se han publicado resultados de benchmarks específicos del 2B en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,4-2,1 GB para el tier 2B según la model card (Q4_K_M en el extremo inferior, Q8_0 en el superior).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también en ejecución CPU-only.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para máximo throughput, A100 o H100 en despliegues por lotes.
- Apple Silicon: soportado mediante la variante MLX 6-bit de la familia, con P50 de 106 ms en M5 Pro.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles publicados por el autor), vLLM y PyTorch con la variante BF16 Safetensors, además de runtimes WebAssembly.
- Latencia: P50 de 106 ms en Apple M5 Pro con MLX 6-bit; el throughput para GGUF no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 2B (este) | 1,88 B | no disponible | Transliteración IME 12 idiomas | Apache 2.0 | GGUF, MLX, Safetensors |
| UnimeType Transliteration 3.0 0.8B | 0,8 B (aprox.) | no disponible | Transliteración IME, edge y WASM | Apache 2.0 | GGUF, MLX, Safetensors |
| UnimeType Transliteration 3.0 4B | 4 B (aprox.) | no disponible | Transliteración IME, escritorio | Apache 2.0 | GGUF, MLX, Safetensors |
| UnimeType Transliteration 3.0 9B | 9 B (aprox.) | no disponible | Transliteración IME, máxima precisión offline | Apache 2.0 | GGUF, MLX, Safetensors |

No se dispone de comparación con modelos de transliteración de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración e IME; no es un modelo generalista de razonamiento o generación abierta, aunque las etiquetas indiquen capacidad conversacional.
- Los benchmarks publicados corresponden a otros tamaños de la familia; no hay cifras específicas del 2B, por lo que su precisión real debe validarse en el caso de uso concreto.
- El rendimiento en pinyin continuo sin espacios es bajo incluso en los tiers mayores (43,9% en el 9B), lo que anticipa dificultades en entradas ambiguas sin separadores.
- La mejora de recall de homófonos depende del cliente de escritorio que aporte la retícula de bigramas; en uso autónomo (API, Ollama, LM Studio) se pierden esos 13-16 puntos porcentuales.
- Riesgo de alucinación en entradas muy ruidosas o fuera de distribución, especialmente con mezclas de idiomas no contempladas.
- Sesgos lingüísticos derivados del corpus de entrenamiento (code-switching técnico y de oficina), con posible menor cobertura de registros coloquiales o dialectales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-2B y de la marca UnimeType si se redistribuye.
- El contexto máximo no está documentado; para textos largos debe validarse el comportamiento antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Sitio del autor: https://unimetype.com/
- Variante MLX 6-bit del tier 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Variante BF16 Safetensors del tier 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Tier 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Tier 4B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Tier 9B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
