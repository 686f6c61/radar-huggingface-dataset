# UnimeType/Transliteration-4.3-9B-GGUF

## Resumen
UnimeType Transliteration 4.3 9B GGUF es la versión cuantizada del modelo de transliteración de la familia UnimeType 3.0, desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-9B. Resuelve un problema muy concreto: convertir texto romanizado o escrito en ASCII (pinyin, romaji, hinglish, arabizi, greeklish, etc.) a escritura nativa en 12 idiomas sin cambiar de teclado, preservando términos en inglés, URLs, rutas de fichero y código inline. Es relevante porque permite un motor de método de entrada (IME) determinista y ejecutable en local, sin depender de la nube.

Arquitectura transformer densa heredada de Qwen3.5-9B, con 8.953.803.264 parámetros totales y distribución en dos cuantizaciones GGUF (Q4_K_M y Q8_0). El repositorio ocupa 15,2 GB e incluye pesos en formato GGUF listos para llama.cpp, Ollama y LM Studio. La licencia es Apache 2.0, lo que facilita su integración comercial.

El modelo se presenta como la variante insignia de precisión offline de la familia (0.8B, 2B, 4B y 9B), con latencia P50 de 471 ms en Apple M5 Pro según la model card. Está pensado para teclados de sistema operativo, editors y terminales donde la latencia y la privacidad importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-9B en BF16 sin cuantizar y se afina mediante SFT con lo que el autor denomina "4-Way Capability-First Anti-Crutch Hybrid SFT". El entrenamiento combina cuatro representaciones balanceadas: un 47,5% de casos sin hanzi (bare) o con segmentación silábica determinista ("seg"), un 24,2% de casos con lattice ruidoso o conflictivo que el modelo debe sobrescribir, y un 28,3% de lattice Bigram limpio. Esta mezcla busca que el modelo funcione tanto de forma autónoma (sin diccionario externo) como acoplado a un lattice Bigram local de 0,3 ms que aporta entre 13 y 16 puntos porcentuales de recall de homófonos.

El protocolo de conversión se denomina `unimetype-convert-short-v3` y opera con 0 tokens de system prompt, admitiendo entrada bare, segmentada por sílabas o con soporte opcional de lattice de palabras Bigram. El entrenamiento incluye code-switching real de entornos de desarrollo, contexto circundante bidireccional (comas iniciales y pares "before … after") y un lexicon personal con coincidencias positivas. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades
- Transliteración determinista de entrada romanizada a escritura nativa en 12 idiomas y 13 modos: pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Recuperación de errores tipográficos y fuzzy pinyin sin diccionario externo: confusión in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u, y corrección de teclas adyacentes intercambiadas (por ejemplo "zhegn" a 正, "kaung" a 框, "xign" a 性, "naincha" a 奶茶).
- Preservación de términos en inglés inline, menciones @handles, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte opcional de lattice Bigram de palabras para mejorar el recall de homófonos cuando se integra en el cliente de escritorio de UnimeType.
- Contexto circundante bidireccional para desambiguar candidatos engañosos del lattice.
- Personalización mediante lexicon de usuario con coincidencias positivas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso
- Teclado de sistema operativo multilenguaje: el modelo se integra en la app UnimeType (macOS, Windows, Linux, iOS, Android y ChromeOS) para convertir pinyin, romaji o hinglish en el lugar del cursor sin cambiar de distribución de teclado, manteniendo atajos ASCII de una tecla en Figma, Blender o juegos con WASD.
- Escritura en terminal y editores de código: al preservar rutas de fichero, comandos y fragmentos de código inline, permite introducir comentarios o mensajes en escritura nativa dentro de VS Code, Neovim o la shell sin romper la sintaxis.
- Mensajería multilingüe en Slack, Mail, WhatsApp, WeChat o LINE: convierte texto romanizado a escritura nativa en el mismo hilo, conservando menciones @handles y URLs, útil para equipos distribuidos que alternan idiomas a media frase.
- Entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, Ollama o LM Studio, el texto del usuario no sale del dispositivo, lo que encaja en sectores regulados o en trabajo con material confidencial.
- Autores de documentación técnica bilingüe: la preservación de code spans y términos ingleses permite redactar manuales en chino, japonés o árabe salpicados de identificadores técnicos sin posprocesado manual.
- Corrección de tipeo en transliteración: la recuperación de teclas adyacentes intercambiadas y de fuzzy pinyin reduce la fricción en dispositivos móviles con teclados compactos.
- Despliegue edge y WebAssembly: la variante Q4_K_M está pensada para runtimes móviles y WASM, lo que habilita IME en navegador o en dispositivos de bajos recursos.

## Benchmarks y rendimiento
La model card reporta resultados sobre una suite ciega de 648 casos sin solapamiento y sobre un conjunto de pinyin chino continuo sin espacios (Holdout-Unspaced 41):

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos | Transliteration-3.0-4B | 81,0% (MLX 6-bit: 80,7%) |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65,0% |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 (pinyin sin espacios) | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 (pinyin sin espacios) | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 (pinyin sin espacios) | DeepSeek V4.1 Flash (nube) | 29,3% |
| Latencia P50 en Apple M5 Pro | 9B | 471 ms |
| Latencia P50 en Apple M5 Pro | 4B | 173 ms |
| Latencia P50 en Apple M5 Pro | 2B | 106 ms |
| Latencia P50 en Apple M5 Pro | 0.8B | 67 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a la variante 3.0 de la familia; la ficha actual referencia el repositorio 4.3-9B-GGUF, para el que no se aportan métricas propias en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre 5,7 y 7,5 GB según la model card para la variante 9B, dependiendo de la cuantización (Q4_K_M en el extremo inferior, Q8_0 en el superior).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, una RTX 4090 (24 GB) o una A100/H100 pueden alojar Q8_0 con holgura. Para Q4_K_M bastan GPUs consumer con 8 GB o más de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM para Q4_K_M y 10-12 GB para Q8_0.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (el autor publica Modelfiles en GitHub) y el toolkit de inferencia local del repositorio. También hay variantes MLX 6-bit para Apple Silicon y BF16 Safetensors para PyTorch/vLLM en repositorios hermanos.
- Latencia y throughput: P50 de 471 ms en Apple M5 Pro para el 9B según la model card; no se aportan cifras de throughput (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite ciega) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B (este) | 8,95B | no disponible | no disponible para 4.3; 3.0-9B: 43,9% en Holdout-Unspaced 41 | Apache 2.0 | GGUF, MLX, BF16 |
| UnimeType Transliteration 3.0 4B | ~4B | no disponible | 81,0% (suite 648) | Apache 2.0 | GGUF, MLX, BF16 |
| UnimeType Transliteration 3.0 0.8B | ~0,8B | no disponible | 70,7% (suite 648) | Apache 2.0 | GGUF, MLX, BF16 |
| DeepSeek V4.1 Flash (nube) | no disponible | no disponible | 29,3% en Holdout-Unspaced 41 | propietaria | API en nube |

La comparación directa con modelos de transliteración de otros proveedores no está disponible en la información proporcionada. Las alternativas más cercanas son las otras tallas de la propia familia UnimeType, que permiten intercambiar precisión por huella de memoria y latencia.

## Limitaciones y advertencias
- El repositorio corresponde a la versión 4.3 según el identificador, pero la model card describe la release 3.0; conviene verificar la correspondencia exacta entre pesos y documentación antes de producción.
- No se documentan sesgos específicos, pero al derivar de Qwen3.5-9B puede heredar sesgos lingüísticos y culturales del modelo base.
- Riesgo de alucinación en la selección de caracteres o palabras nativas, especialmente en pinyin continuo sin espacios, donde la precisión reportada es del 43,9% en la variante 3.0-9B.
- Cobertura limitada a 12 idiomas y 13 modos; no se garantiza comportamiento correcto fuera de los pares romanización-escritura nativa entrenados.
- La longitud de contexto no está especificada, lo que impide planificar entradas largas con garantías.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse junto con las condiciones del modelo base Qwen3.5-9B y de los componentes del ecosistema UnimeType.
- El rendimiento óptimo en recall de homófonos depende del lattice Bigram local del cliente UnimeType; en despliegues autónomos (Ollama, LM Studio, llama.cpp) se opera en modo standalone con menor recall.
- La latencia P50 de 471 ms en M5 Pro puede ser alta para IME en tiempo real en hardware menos potente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la app UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Variantes de la familia: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B, https://huggingface.co/UnimeType/Transliteration-3.0-2B, https://huggingface.co/UnimeType/Transliteration-3.0-4B, https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Variantes Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Variantes GGUF por talla: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF, https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF, https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
