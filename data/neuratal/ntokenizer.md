# Neuratal/ntokenizer

## Resumen

NTokenizer v0.3-polished es un tokenizador byte-level BPE multilingüe desarrollado de forma independiente por Neuratal (creador: Rüzgar Erdem). No es un modelo de lenguaje: es una pieza de infraestructura de tokenización implementada desde cero en Rust, con bindings a Python mediante ctypes, pensada para integrarse en pipelines de entrenamiento e inferencia de modelos de lenguaje. Su propuesta central es un vocabulario grande (262.144 entradas) y una tabla de merges determinista que busca reducir el número de tokens por byte de entrada frente a tokenizadores de referencia como o200k_base o cl100k_base.

El proyecto publica un benchmark propio de compresión (544 ficheros, 207,7 MB de bytes idénticos, sin normalización ni plantillas de chat) en el que NTokenizer alcanza 5,5542 tokens por byte (B/T), frente a 4,0751 de o200k_base, lo que equivale a un 26,63 % menos de tokens sobre el mismo corpus. El autor advierte explícitamente de que B/T mide eficiencia de compresión, no calidad del modelo de lenguaje, y de que no existe todavía una evaluación downstream con un modelo de 50M de parámetros.

La relevancia actual del proyecto es doble: por un lado, ofrece una alternativa de vocabulario amplio y multilingüe (incluyendo turco, árabe, hindi, español, CJK y código) con licencia CC BY-SA 4.0 para los pesos del tokenizador y MIT/Apache-2.0 para el código fuente; por otro, su ecosistema es todavía muy incipiente (0 descargas en Hugging Face, 2 likes), por lo que debe evaluarse como herramienta experimental y no como componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Byte-level Byte Pair Encoding (BPE) con tabla de merges única y determinista; extensión MathSymbolAware en v0.3-polished |
| Parámetros totales | no disponible (no es un modelo neuronal; no aplica) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el tokenizador no impone ventana; depende del modelo que lo use) |
| Tipos de cuantización | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | multilingüe por diseño, con inclusión explícita de código y CJK; el benchmark reporta mejoras en turco, árabe, hindi, español, inglés, STEM y programación |
| Licencia | CC BY-SA 4.0 para el modelo/tokenizador; código fuente MIT/Apache-2.0 |
| Formato de pesos | formato nativo `.ntok` v3 (magic NTOK + CRC32 + payload); bindings Python vía ctypes |
| Vocabulario | 262.144 (256 tokens base de byte + 261.881 merges aprendidos + 7 tokens especiales) |
| Tokens especiales | `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|unk|>`, `<|system|>`, `<|user|>`, `<|assistant|>` |
| Implementación | Rust (encoder/decoder de referencia) con bindings Python |
| Versión | v0.3-polished (release v0.3.0) |
| Tamaño del repo | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

NTokenizer es un tokenizador byte-level BPE con una única tabla de merges determinista. Parte de 256 tokens base correspondientes a los bytes individuales, sobre los que aplica 261.881 merges aprendidos hasta alcanzar un vocabulario de 262.144 entradas, al que se añaden 7 tokens especiales de control de conversación (`<|bos|>`, `<|eos|>`, `<|pad|>`, `<|unk|>`, `<|system|>`, `<|user|>`, `<|assistant|>`). La implementación de referencia está escrita en Rust y se expone a Python mediante ctypes; el formato nativo es `.ntok` v3, con cabecera mágica NTOK, CRC32 de integridad y payload de la tabla.

La innovación declarada en v0.3-polished es la extensión MathSymbolAware, orientada a mejorar la tokenización de expresiones matemáticas y símbolos STEM, junto con un vocabulario amplio que cubre de forma explícita código y CJK. No se detallan en la información disponible el corpus de entrenamiento del tokenizador (número de tokens, composición del dataset, proporción por idioma), ni si hubo fases de RLHF/DPO (no aplicables a un tokenizador), ni detalles sobre la construcción de la tabla de merges más allá de la mención a MathSymbolAware. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, que no corresponden a este tipo de componente.

## Capacidades

- Tokenización de texto multilingüe con vocabulario de 262.144 entradas y cobertura declarada de código y CJK.
- Codificación y decodificación byte-level, lo que garantiza round-trip sobre cualquier secuencia de bytes UTF-8 sin pérdida por tokens desconocidos.
- Extensión MathSymbolAware para símbolos matemáticos y contenido STEM.
- Tokens especiales de rol de conversación (`<|system|>`, `<|user|>`, `<|assistant|>`) que facilitan la construcción de plantillas de chat.
- Formato nativo `.ntok` v3 con verificación de integridad CRC32.
- Bindings Python vía ctypes para integración en pipelines de entrenamiento e inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: no es un modelo de lenguaje y no genera texto.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero: usar NTokenizer como tokenizador del corpus para reducir el número de tokens por documento (26,63 % menos que o200k_base en el benchmark del autor), lo que se traduce en secuencias más cortas y menor coste computacional por época.
- Preprocesado de corpus multilingües: aplicar el tokenizador a datasets con mezcla de turco, árabe, hindi, español, inglés y CJK, donde el autor reporta reducciones de tokens del 35,0 %, 33,8 %, 27,1 %, 12,4 %, 6,9 % y cobertura CJK respectivamente frente a o200k_base.
- Pipelines de código y STEM: emplear la extensión MathSymbolAware y la cobertura de programación (10,2 % menos tokens que o200k_base en la categoría Programming) para tokenizar repositorios y fórmulas en tareas de análisis estático o entrenamiento de modelos de código.
- Investigación en tokenización: comparar el impacto del tamaño de vocabulario y de la tabla de merges sobre la compresión y, eventualmente, sobre el rendimiento downstream, usando el benchmark reproducible publicado por el autor.
- Integración en herramientas de análisis de texto en Rust: aprovechar la implementación nativa para contar tokens, estimar costes de API o validar longitudes de prompt en servicios backend escritos en Rust.
- Construcción de plantillas de chat: usar los tokens especiales de rol para serializar conversaciones multi-turno de forma consistente en experimentos de ajuste fino.
- Evaluación comparativa de tokenizadores: replicar el benchmark de 544 ficheros y 207,7 MB para contrastar B/T frente a o200k_base, cl100k_base, Qwen2.5 o Llama-2 en un corpus propio.

## Benchmarks y rendimiento

El autor publica un benchmark de compresión (B/T, tokens por byte de entrada; menor es mejor) sobre 544 ficheros y 207.712.944 bytes idénticos, sin normalización ni plantillas de chat. Es un conjunto de desarrollo/validación, no una evaluación ciega. La columna "reducción vs o200k" se toma tal cual del informe del autor.

| Tokenizador | Vocabulario | Tokens | B/T global | B/T categoría igualada | Reducción vs o200k |
|---|---:|---:|---:|---:|---:|
| NTokenizer v0.1 | 262.144 | 65.573.261 | 3,1676 | 3,1203 | −28,65 % |
| NTokenizer v0.2 | 262.144 | 42.140.674 | 4,9290 | 4,6855 | +17,32 % |
| NTokenizer v0.3-original | 262.144 | 37.397.108 | 5,5543 | 5,1057 | +26,63 % |
| NTokenizer v0.3-polished | 262.144 | 37.397.319 | 5,5542 | 5,1056 | +26,63 % |
| NTokenizer v0.4-fail (CJK8, archivado) | 262.144 | 37.418.652 | 5,5511 | 5,1031 | +26,59 % |
| NTokenizer v0.4-fail (Han4, archivado) | 262.144 | 37.406.269 | 5,5529 | 5,1081 | +26,61 % |
| o200k_base (tiktoken) | 200.019 | 50.971.306 | 4,0751 | 4,0899 | 0,00 % |
| Bloom-7b1 | 250.680 | 54.773.073 | 3,7922 | 4,1584 | +7,4 % |
| Qwen2.5-7B-Instruct | 151.665 | 62.266.982 | 3,3358 | 3,3236 | −22,16 % |
| cl100k_base (tiktoken) | 100.256 | 75.061.973 | 2,7672 | 2,8566 | −47,2 % |
| Mistral-7B-Instruct-v0.2 | 32.000 | 87.276.011 | 2,3800 | 2,4943 | −71,3 % |
| StableLM-base-alpha-3b | 50.277 | 83.207.383 | 2,4963 | 2,6430 | −63,2 % |
| Llama-2-7b (mirror comunitario) | 32.000 | 91.853.794 | 2,2613 | 2,3985 | −80,2 % |
| CodeLlama-7b | 32.016 | 91.853.791 | 2,2613 | 2,3985 | −80,2 % |
| DeepSeek-LLM-7b-base | 100.015 | 93.334.847 | 2,2255 | 2,4470 | −83,1 % |
| Falcon-7b | 65.024 | 103.640.810 | 2,0042 | 2,3126 | −103,3 % |
| GPT-2 (r50k_base) | 50.256 | 105.229.579 | 1,9739 | 2,1406 | −106,4 % |
| DeepSeek-Coder-6.7b-base | 32.022 | 116.855.033 | 1,7775 | 2,1074 | −129,3 % |
| MosaicML MPT | no disponible | no medido (401/404 en el hub) | — | — | — |
| Gemini 3.8 Flash | no disponible | no medido (sin credencial de API) | — | — | — |

Desglose por categoría reportado por el autor frente a o200k_base: turco +35,0 %, árabe +33,8 %, hindi +27,1 %, español +12,4 %, STEM +17,6 %, programación +10,2 %, inglés +6,9 % menos tokens. NTokenizer gana 10 de las 11 categorías frente a o200k_base y frente a Qwen2.5-7B-Instruct; pierde únicamente el bucket `other_languages` de 0,16 MB. El propio autor subraya que B/T mide compresión, no calidad de modelo, y que no existe evaluación downstream con un modelo de 50M.

## Requisitos de hardware

- No aplica VRAM de inferencia: NTokenizer no es un modelo neuronal, sino una tabla de merges de 262.144 entradas y código Rust. El coste en memoria es el de la tabla de merges y los buffers de trabajo, muy inferior al de un modelo de lenguaje.
- GPU: no requiere GPU. La tokenización es una operación de CPU; puede ejecutarse en cualquier máquina capaz de correr Rust o Python con ctypes.
- Cabe en cualquier equipo de consumo: portátil, Raspberry Pi o contenedor ligero, siempre que se compile la implementación de referencia.
- Opciones de despliegue: uso directo de la librería Rust o de los bindings Python del repositorio de GitHub. No se documenta integración con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad de codificación/decodificación, solo de compresión (B/T).

## Comparativa con modelos similares

Comparación con tokenizadores de referencia de la misma categoría (no son modelos de lenguaje, sino componentes de tokenización). Los datos de propiedades provienen de las model cards públicas citadas por el autor; B/T es el medido en su benchmark.

| Tokenizador | Algoritmo | Vocabulario | B/T medido | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| NTokenizer v0.3-polished | byte-level BPE + MathSymbolAware | 262.144 | 5,5542 | CC BY-SA 4.0 (modelo); MIT/Apache-2.0 (código) | Hugging Face + GitHub |
| o200k_base (tiktoken) | byte-level BPE con regex | 200.019 | 4,0751 | MIT | tiktoken (OpenAI) |
| cl100k_base (tiktoken) | byte-level BPE con regex | 100.256 | 2,7672 | MIT | tiktoken (OpenAI) |
| Qwen2.5-7B-Instruct | byte-level BPE | 151.665 | 3,3358 | Apache-2.0 | Hugging Face |
| Llama-2-7b | SentencePiece BPE con byte fallback | 32.000 | 2,2613 | Llama 2 Community License | Hugging Face |
| Mistral-7B-Instruct-v0.2 | byte-level BPE con byte fallback | 32.000 | 2,3800 | Apache-2.0 | Hugging Face |
| Bloom-7b1 | byte-level BPE (BBPE) | 250.680 | 3,7922 | BigScience Open RAIL-M-1.0 | Hugging Face |

NTokenizer lidera la métrica de compresión del benchmark del autor, pero su adopción es prácticamente nula (0 descargas) y carece de evaluación downstream, mientras que o200k_base, cl100k_base y los tokenizadores de Qwen, Llama y Mistral están integrados en ecosistemas ampliamente probados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso como modelo sería un error de categoría.
- El benchmark de B/T es un conjunto de desarrollo/validación del propio autor, no una evaluación ciega e independiente; los resultados deben tratarse con cautela.
- No existe evaluación downstream con un modelo de lenguaje entrenado sobre este tokenizador; el propio autor lo advierte y pide no interpretar B/T como prueba de superioridad.
- Sesgos conocidos: no documentados en la información disponible. La composición del corpus de merges no se detalla, por lo que no puede auditarse la representación por idioma o dominio.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero un vocabulario grande puede incrementar el coste de la capa de embedding en los modelos que lo adopten y afectar a la eficiencia en vocabularies poco frecuentes.
- Limitaciones de contexto o idioma: el tokenizador no impone ventana de contexto, pero la cobertura real por idioma no está cuantificada más allá del benchmark; el bucket `other_languages` es el único donde pierde frente a o200k_base.
- Licencia CC BY-SA 4.0 para el modelo/tokenizador: impone compartir-igual, lo que puede condicionar el uso comercial y la distribución de derivados. El código fuente es MIT/Apache-2.0, pero la tabla de merges queda bajo CC BY-SA 4.0.
- Proyecto muy incipiente: 0 descargas, 2 likes, repositorio de 0,0 GB, creado en noviembre de 2026 y con versiones archivadas marcadas como "fail" (v0.4-fail CJK8 y Han4), lo que sugiere inestabilidad en la línea de desarrollo.
- Sin soporte documentado para vLLM, llama.cpp, Ollama o TGI; la integración requiere usar la librería Rust o los bindings Python del repositorio.
- El autor declara que Neuratal es un proyecto independiente y no una empresa constituida, lo que afecta a garantías de soporte y mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Neuratal/ntokenizer
- Repositorio GitHub (Rust + bindings Python): https://github.com/Neuratal/neuratal-tokenizer
- Release v0.3.0: https://github.com/Neuratal/neuratal-tokenizer/releases/tag/v0.3.0
- Informe de comparación pública: https://github.com/Neuratal/neuratal-tokenizer/blob/master/reports/public-benchmark/COMPARISON_REPORT.md
- Sitio web de la organización: https://neuratal.com
