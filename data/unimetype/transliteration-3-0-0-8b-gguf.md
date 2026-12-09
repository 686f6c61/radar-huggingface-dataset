# UnimeType/Transliteration-3.0-0.8B-GGUF

## Resumen

UnimeType Transliteration 3.0 0.8B es un modelo de lenguaje especializado en transliteración para métodos de entrada (IME), desarrollado por UnimeType. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (752 millones de parámetros) orientado a convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas, incluyendo pinyin chino, romaji japonés, hinglish hindi, arabizi árabe, cirílico ruso, griego, vietnamita, español, francés, portugués, alemán e italiano. El modelo se distribuye en formato GGUF con cuantizaciones Q4_K_M y Q8_0, pensado para inferencia local en dispositivos de borde.

La propuesta central es un motor de transliteración determinista que preserva términos en inglés, menciones con arroba, URLs, fragmentos de código, rutas de archivo, números y saltos de línea, permitiendo al usuario mantener una distribución ASCII limpia y convertir texto a escritura nativa solo cuando lo desee. La versión 3.0 introduce una arquitectura de entrenamiento "capability-first anti-crutch" con representación equilibrada en cuatro vías y soporte opcional de una red de palabras bigrama (word-lattice).

Este repositorio concreto corresponde a la variante de 0.8B en GGUF, la más ligera de la familia oficial (que también incluye 2B, 4B y 9B), orientada a ejecución en móvil, navegador mediante WebAssembly y equipos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant), Q8_0 (8-bit casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existen variantes MLX 6-bit y BF16 Safetensors en otros repos) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parámetros, ajustado mediante SFT (supervised fine-tuning) con una estrategia que el autor denomina "4-Way Capability-First Anti-Crutch Hybrid SFT". El entrenamiento combina cuatro representaciones: un 47,5% de casos con entrada romanizada pura sin hanzi (bare) o con segmentación silábica determinista ("seg"), un 24,2% de casos con lattice ruidoso o conflictivo para forzar la corrección, y un 28,3% de casos con lattice bigrama limpio ("lattice"). Este diseño busca que el modelo funcione de forma autónoma sin diccionario externo, a la vez que aprovecha una red de palabras bigrama local (0,3 ms de latencia) cuando está disponible en los clientes de escritorio de UnimeType.

El protocolo de conversión se denomina `unimetype-convert-short-v3` y opera con 0 tokens de system-prompt, con soporte para entrada bare o segmentada por sílabas y, opcionalmente, para lattice bigrama. El ajuste incluye entrenamiento en code-switching técnico bilingüe auténtico, contexto circundante bidireccional (con comas iniciales y estructuras "before … after") y un lexicon personal. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Transliteración de pinyin chino, incluyendo recuperación de pinyin difuso nativo (in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y corrección de intercambios de teclas adyacentes (por ejemplo, "zhegn" → 正, "kaung" → 框, "xign" → 性, "naincha" → 奶茶).
- Transliteración de romaji japonés en dos modos: natural y kana.
- Transliteración de hinglish (hindi), arabizi (árabe), cirílico ruso, greeklish (griego), vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés inline, menciones con arroba, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Soporte de contexto circundante bidireccional y lexicon personal.
- Capacidad de operar de forma autónoma sin diccionario externo o con lattice bigrama opcional.
- Generación de texto como tarea de pipeline (text-generation).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Entrada de texto multilingüe en escritorio: el usuario mantiene una distribución ASCII limpia y convierte texto romanizado a escritura nativa solo cuando lo necesita, sin cambiar de teclado entre aplicaciones. El modelo de 0.8B en Q4_K_M cabe en memoria de un portátil convencional.
- IME en dispositivos móviles: con un peso de aproximadamente 0,6–0,8 GB en Q4_K_M, puede ejecutarse en runtimes móviles y ofrece una latencia P50 de 67 ms en M5 Pro según el autor, adecuada para conversión en tiempo real mientras se escribe.
- Teclado en navegador mediante WebAssembly: la cuantización Q4_K_M está pensada para runtimes WASM, permitiendo transliteración local sin enviar pulsaciones a la nube.
- Escritura de código y LaTeX: al preservar fragmentos de código, rutas de archivo y comandos, el modelo permite mantener atajos de una sola tecla en editores como Figma, Blender, Overleaf, terminales e IDEs mientras se convierte texto natural a escritura nativa.
- Mensajería multi-aplicación: usuarios que alternan entre Slack, Mail, WhatsApp, WeChat o LINE pueden escribir en ASCII y convertir a la escritura del idioma destino sin cambiar de distribución.
- Corrección de pinyin difuso en chino: el modelo recupera entradas con errores tipográficos comunes o teclas adyacentes sin necesidad de diccionario externo, útil en entradas rápidas o en teclados físicos compactos.
- Procesamiento por lotes de romanización: dado su carácter determinista y su licencia Apache 2.0, puede integrarse en pipelines que normalicen texto romanizado a escritura nativa en 12 idiomas.

## Benchmarks y rendimiento

El autor reporta resultados sobre una suite ciega de 648 casos sin solapamiento y sobre el conjunto Holdout-Unspaced de 41 casos de pinyin chino continuo sin espacios. No se dispone de resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información proporcionada.

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos | Transliteration-3.0-4B | 81,0% |
| Suite ciega 648 casos | Transliteration-3.0-4B (MLX 6-bit) | 80,7% (P50 173 ms) |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65,0% |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 | DeepSeek V4.1 Flash (cloud) | 29,3% |

Latencia reportada por el autor en Apple M5 Pro: P50 de 67 ms para 0.8B, 106 ms para 2B, 173 ms para 4B y 471 ms para 9B. No se han publicado resultados de benchmarks generales de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,6–0,8 GB para Q4_K_M y en torno a 1 GB para Q8_0, según el peso del repositorio (1,3 GB total para ambas cuantizaciones).
- GPU recomendadas: no se especifican; por tamaño, el modelo es apto para CPU y GPU de consumo. No se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1–2 GB de memoria libre; también en Apple Silicon mediante MLX 6-bit (variante separada) y en CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (el autor publica Modelfiles), y runtimes móviles/WASM. Existe una variante BF16 Safetensors para PyTorch/vLLM en otro repositorio.
- Latencia y throughput: P50 de 67 ms en M5 Pro para la variante 0.8B; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite ciega 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.0-0.8B (este) | 752 M | no disponible | 70,7% | Apache 2.0 | GGUF, MLX, Safetensors |
| Transliteration-3.0-2B | no disponible | no disponible | no disponible | Apache 2.0 | GGUF, MLX, Safetensors |
| Transliteration-3.0-4B | no disponible | no disponible | 81,0% | Apache 2.0 | GGUF, MLX, Safetensors |
| Transliteration-3.0-9B | no disponible | no disponible | no disponible (43,9% en Holdout-Unspaced) | Apache 2.0 | GGUF, MLX, Safetensors |
| Transliteration-2.0-4B (versión anterior) | no disponible | no disponible | 65,0% | no disponible | no disponible |
| DeepSeek V4.1 Flash (cloud) | no disponible | no disponible | 29,3% (Holdout-Unspaced) | no disponible | API en la nube |

La comparativa se limita a la propia familia del autor y a la referencia cloud citada; no se dispone de datos de otros modelos de transliteración comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está ajustado para transliteración IME y no para tareas generales de lenguaje, razonamiento o código; su uso fuera de ese dominio no está validado.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3.5-0.8B puede heredar sesgos del corpus base; no hay evaluación publicada al respecto.
- Alucinación: en tareas de transliteración determinista el riesgo es menor, pero no se han publicado métricas de fidelidad fuera de la suite del autor.
- Contexto e idioma: la longitud de contexto no está especificada; el soporte se limita a los 12 idiomas listados y sus modos de escritura.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- Dependencia del lattice: la ganancia de +13–16 pp en recuperación de homófonos requiere el lattice bigrama local de los clientes de escritorio de UnimeType; sin él, el modelo opera en modo autónomo con menor recall.
- Métricas del autor: los benchmarks proceden de una suite propia del desarrollador, no de evaluaciones independientes.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica adopción aún muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Variante BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Sitio del desarrollador: https://unimetype.com/
