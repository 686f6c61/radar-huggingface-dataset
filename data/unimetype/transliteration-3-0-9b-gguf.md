# UnimeType/Transliteration-3.0-9B-GGUF

## Resumen

UnimeType Transliteration 3.0 9B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME, *input method editor*) que convierte texto escrito en ASCII o romanizado a escritura nativa en 12 idiomas. Lo desarrolla UnimeType, empresa centrada en teclados unificados multiplataforma, y se distribuye como fine-tune del modelo base Qwen/Qwen3.5-9B, con 8.953.803.264 parámetros totales y licencia Apache 2.0. Esta versión GGUF ofrece dos cuantizaciones (Q4_K_M y Q8_0) pensadas para inferencia local en escritorio, portátil y runtimes WASM.

El problema que resuelve es concreto: evitar el cambio constante de teclado en sistemas operativos y aplicaciones. El modelo transforma pinyin, romaji, hinglish, arabizi, cirílico romanizado, greeklish y texto romanizado vietnamita, español, francés, portugués, alemán e italiano a su script nativo, preservando en línea términos en inglés, menciones `@`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea. La familia 3.0 incluye cuatro tamaños (0.8B, 2B, 4B y 9B) en MLX, safetensors BF16 y GGUF.

La relevancia actual reside en que la versión 3.0 introduce una arquitectura entrenada con representación cuádruple equilibrada (bare, segmentada, lattice ruidoso y lattice limpio) que permite funcionar de forma autónoma sin diccionario externo, manteniendo recuperación de errores tipográficos y pinyin difuso. El modelo 9B es el escalón de máxima precisión offline de la familia, con un P50 de 471 ms en Apple M5 Pro según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4-bit k-quant), Q8_0 (8-bit), además de MLX 6-bit y BF16 safetensors en otros repos de la familia |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors BF16 y MLX 6-bit en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.000 millones de parámetros, y se ajusta mediante SFT (*supervised fine-tuning*) con un protocolo propio denominado `unimetype-convert-short-v3`, que opera con 0 tokens de system prompt y admite entrada desnuda o segmentada por sílabas, con soporte opcional de lattice de bigramas. El entrenamiento de la versión 3.0 emplea una representación cuádruple equilibrada: 47,5 % de casos bare sin hanzi o con segmentación silábica determinista, 24,2 % de casos con lattice ruidoso o conflictivo que el modelo debe sobrescribir y 28,3 % de lattice limpio de bigramas.

La innovación destacable es el enfoque *capability-first anti-crutch*: el modelo aprende a resolver transliteración difusa (confusiones `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y recuperación de intercambio de teclas adyacentes (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶) sin depender de un diccionario externo, de modo que funciona igual en API, Ollama, LM Studio o en el cliente de escritorio de UnimeType. El ajuste incluye además contexto bidireccional (`before … after`), coma inicial, code-switching técnico bilingüe auténtico y un `lexicon` personal con coincidencias positivas. La model card no especifica el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Transliteración determinista de entrada romanizada a script nativo en 12 idiomas y 13 modos de salida: pinyin chino, romaji japonés (`natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de elementos inline: términos en inglés, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Recuperación de pinyin difuso sin diccionario externo (confusiones `in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`).
- Recuperación de intercambio de teclas adyacentes en la entrada del usuario.
- Soporte opcional de lattice de bigramas para clientes de escritorio, con ganancia declarada de +13 a +16 puntos porcentuales en recuperación de homófonos.
- Manejo de contexto circundante bidireccional y `lexicon` personal.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`), aunque el uso previsto es la transliteración.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se declaran capacidades de visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Teclado unificado multiplataforma: el modelo actúa como motor IME on-device dentro de la aplicación UnimeType (macOS, Windows, Linux, iOS, Android y ChromeOS), convirtiendo texto romanizado en script nativo solo cuando el usuario lo solicita, sin cambiar de distribución de teclado.
- Escritura multilingüe en editores de código y terminales: al preservar fragmentos de código, rutas y comandos, permite escribir comentarios o mensajes en pinyin, romaji o hinglish dentro de VS Code, Overleaf o una terminal sin abandonar la disposición ASCII.
- Mensajería y correo con code-switching: conversaciones en Slack, Mail, WhatsApp, WeChat o LINE donde se alternan términos técnicos en inglés y texto nativo, gracias al entrenamiento con code-switching auténtico de entorno laboral.
- Atajos de teclado en herramientas creativas: mantiene la disposición ASCII para atajos de una tecla en Figma o Blender y controles WASD en juegos, transliterando solo cuando se invoca explícitamente.
- Procesamiento por lotes de texto romanizado: integración vía llama.cpp, LM Studio u Ollama para normalizar corpus de pinyin, arabizi o hinglish a script nativo en pipelines de datos, con la cuantización Q8_0 como opción de máxima fidelidad.
- Despliegue en navegador o dispositivos de recursos limitados: la variante Q4_K_M está orientada a runtimes WASM y móviles, permitiendo transliteración local sin conexión ni envío de texto a la nube.
- Aplicaciones de accesibilidad y productividad: usuarios que trabajan habitualmente en varios alfabetos pueden mantener una sola distribución física y delegar la conversión al modelo, reduciendo errores de cambio de teclado a mitad de frase.

## Benchmarks y rendimiento

La model card reporta resultados sobre una suite ciega propia de 648 casos sin solapamiento y sobre un conjunto de pinyin chino continuo sin espacios (`Holdout-Unspaced 41`):

| Modelo / conjunto | Resultado | Notas |
|---|---|---|
| Transliteration-3.0-4B (suite 648) | 81,0 % | MLX 6-bit 80,7 % a P50 173 ms |
| Transliteration-2.0-4B (suite 648) | 65,0 % | Referencia previa, +16 pp de mejora |
| Transliteration-3.0-0.8B (suite 648) | 70,7 % | Supera a 2.0-9B (68,7 %) |
| Transliteration-3.0-9B (Holdout-Unspaced 41) | 43,9 % | Pinyin continuo sin espacios |
| Transliteration-3.0-4B (Holdout-Unspaced 41) | 41,5 % | Pinyin continuo sin espacios |
| DeepSeek V4.1 Flash (Holdout-Unspaced 41) | 29,3 % | Modelo en la nube comparado por el autor |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo. Los datos anteriores proceden exclusivamente de la evaluación del autor y no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7–7,5 GB según la model card para el tier 9B; Q4_K_M se sitúa en el extremo inferior y Q8_0 en el superior.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 4090 (24 GB) o superior permite ejecutar ambas cuantizaciones con holgura, y una GPU de 8 GB puede alojar Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 8 GB y Q8_0 en tarjetas de 12 GB o más, aunque la model card no detalla requisitos mínimos oficiales.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles propios del proyecto), MLX en Apple Silicon, safetensors BF16 con PyTorch o vLLM, y runtimes WASM para la variante cuantizada.
- Latencia: P50 de 471 ms en Apple M5 Pro para el tier 9B según la model card; no se publican cifras de throughput ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.0 9B | 8,95 B | no disponible | Transliteración IME, 12 idiomas | Apache 2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 3.0 4B | no disponible | no disponible | Transliteración IME, 12 idiomas | Apache 2.0 | GGUF, safetensors, MLX |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | Transliteración IME, 12 idiomas | Apache 2.0 | GGUF, safetensors, MLX |
| DeepSeek V4.1 Flash | no disponible | no disponible | Modelo general en la nube | no disponible | API en la nube |

La comparación más directa es con los otros tiers de la misma familia: el 4B ofrece 81,0 % en la suite de 648 casos frente al 9B, que no reporta cifra sobre esa suite, y el 0.8B alcanza 70,7 % con un footprint de 0,6–0,8 GB. No se dispone de datos de benchmarks de modelos de transliteración comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden de una suite propia del autor (648 casos y 41 casos de pinyin sin espacios) y no han sido verificados de forma independiente; no hay resultados en benchmarks estándar de la industria.
- El modelo está especializado en transliteración: no debe esperarse rendimiento de modelo general en razonamiento, matemáticas o generación libre de texto.
- Riesgo de alucinación en entradas ambiguas o fuera de distribución: la transliteración determinista puede producir candidatos incorrectos en pinyin continuo sin espacios, donde el propio 9B obtiene 43,9 % en el conjunto de holdout.
- La longitud de contexto no se documenta en la información disponible, lo que impide garantizar el comportamiento en entradas largas o conversaciones multi-turno extensas.
- Cobertura lingüística limitada a los 12 idiomas declarados; no se documenta soporte para otras lenguas o escrituras.
- El rendimiento depende del protocolo `unimetype-convert-short-v3`; usos fuera de ese formato de entrada pueden degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene revisar antes de producción.
- La latencia de 471 ms en M5 Pro es elevada para un IME en tiempo real en el tier 9B; para escritura interactiva los tiers 0.8B y 2B son más adecuados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Repos hermanos de la familia 3.0: https://huggingface.co/UnimeType/Transliteration-3.0-9B, https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors, https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF, https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF, https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
