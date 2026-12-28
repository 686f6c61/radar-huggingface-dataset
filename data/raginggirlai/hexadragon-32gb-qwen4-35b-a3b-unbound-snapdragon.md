# RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon

## Resumen
HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon es una cuantización GGUF de Qwen4-35B-A3B-Unbound (release v2.0), un modelo MoE sin censura de 35.037.607.040 parámetros totales y 3.000 millones activos, desarrollado por nokeep y cuantizado por RagingGirlAI para su ejecución en equipos con 32 GB de memoria, incluyendo portátiles ARM64 con Snapdragon X. El pack no se limita a un peso principal: incluye una tabla n-gram de 11,5 GB que reside en SSD, un proyector de visión de 0,6 GB, un modelo draft MTP de 1,1 GB para decodificación especulativa y el peso principal Q4_K de 20,5 GB.

El objetivo declarado es llevar un modelo MoE grande a dispositivos pequeños con llama.cpp b13489 o superior, mediante una receta de cuantización obtenida por un proceso de auto-mejora recursiva (RSI) desarrollado sobre el modelo hermano Chiseled. El pack expone pipeline image-text-to-text, licencia Apache 2.0, soporte de inglés, chino y multilingüe, y está etiquetado como on-device, arm64 y Linux.

Su relevancia reside en la combinación de tamaño activo reducido (3B por token), cuantización agresiva con imatrix, decodificación especulativa MTP y gestión de memoria que mantiene la tabla n-gram en disco. Es un repositorio recién publicado (27 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP para decodificación especulativa, más tabla n-gram externa tipo PLE |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | 3B (nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server (`-c 32768`) |
| Tipos de cuantizacion | Q4_K (peso principal), IQ4_NL (tabla n-gram), Q8_0 (proyector de visión), Q4_K (draft MTP); cuantización con imatrix |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

Ficheros del repositorio (tamaño total del repo: 33,7 GB):

| Fichero | Función | Tamano (GB) |
|---|---|---|
| HexaDragon-Qwen4-35B-A3B-Unbound-RSI-80-Q4_K.gguf | Modelo principal | 20,5 |
| ngram-HexaDragon-Qwen4-35B-A3B-IQ4_NL.gguf | Tabla n-gram (permanece en SSD) | 11,5 |
| mmproj-Qwen4-35B-A3B-Q8_0.gguf | Proyector de visión | 0,6 |
| mtp-HexaDragon-Qwen4-35B-A3B-Unbound-Q4_K.gguf | Modelo draft MTP | 1,1 |

## Arquitectura y entrenamiento
El modelo base es un MoE de código abierto de la familia Qwen4, con 35B de parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La variante "Unbound" de nokeep es una versión sin censura (uncensored) del release v2.0 de Qwen4-35B-A3B. Se distribuye con componentes adicionales para visión (proyector mmproj) y para decodificación especulativa mediante módulos predictivos multi-token (MTP).

La cuantización no fue manual: se aplicó una receta generada por un proceso de auto-mejora recursiva denominado RSI, en el que un agente construye una versión, la evalúa y produce la siguiente. En este caso se reutiliza la receta del build identificado como RSI-80, medida sobre el modelo hermano Chiseled; según la model card, Unbound solo recibió una comprobación breve por compartir arquitectura. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni etapa de alineación (RLHF/DPO) para el modelo base ni para la cuantización.

## Capacidades
- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento y código implícitos en el modelo base Qwen4-35B-A3B (no se documentan benchmarks en la información disponible).
- Comprensión de imágenes (pipeline image-text-to-text) gracias al proyector mmproj incluido.
- Decodificación especulativa mediante MTP (`--spec-type draft-mtp`), que acelera la generación en llama.cpp.
- Tabla n-gram externa tipo PLE cargada mediante `--ple` y gestionada en disco con `--lazy-mode on`.
- Ejecución en dispositivos ARM64 con Snapdragon X bajo Linux.
- Modo sin censura: respuestas sin guardarraíles (el autor advierte explícitamente de que el modelo no tiene salvaguardas).

## Casos de uso
- Inferencia local en portátiles Snapdragon X: el pack completo (33,7 GB) está dimensionado para equipos con 32 GB de memoria y Linux ARM64; el peso principal Q4_K (20,5 GB) más los ficheros auxiliares caben siempre que la tabla n-gram se mantenga en SSD.
- Asistente conversacional sin filtros para investigación: el modo uncensored permite estudiar respuestas del modelo sin rechazos por contenido, útil para análisis de sesgos, alineación y seguridad.
- Análisis de imágenes en local: el proyector mmproj-Q8_0 (0,6 GB) convierte el modelo en un VLM ligero para describir capturas, revisar documentación escaneada o extraer texto de diagramas en entornos sin conexión.
- Prototipado de aplicaciones MoE: el ratio 35B/3B activo permite iterar en una máquina consumer, evaluando la calidad relativa de un MoE frente a modelos densos equivalentes.
- Agentes de código en el borde: la decodificación especulativa MTP reduce la latencia por token, haciendo viable un asistente de autocompletado o revisión de código en un portátil sin GPU dedicada.
- Evaluación de técnicas de cuantización: el pack sirve como caso de estudio de una receta RSI/imatrix, útil para medir pérdida de calidad frente al checkpoint original.
- Despliegue con llama-server en pipelines CI: el comando de arranque documentado (`llama-server -m ... --ple ... --mmproj ... -md ... --lazy-mode on`) permite levantar un servidor HTTP de inferencia en cualquier máquina ARM64 o x86 con memoria suficiente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones completas se realizaron sobre el modelo Chiseled (el hermano con RSI propio) y que Unbound solo fue comprobado brevemente.

## Requisitos de hardware
- Memoria: 32 GB de RAM o VRAM en total para el pack completo; el peso principal Q4_K pesa 20,5 GB, el proyector 0,6 GB y el draft MTP 1,1 GB. La tabla n-gram (11,5 GB) debe permanecer en SSD con `--lazy-mode on`.
- GPU recomendadas (orientativas para un MoE de 35B en Q4_K con 3B activos): tarjetas con 24 GB o más (RTX 4090, RTX 3090, A5000, L4) pueden alojar el peso principal completo en VRAM. Con menos VRAM, la ejecución será parcialmente en CPU y dependerá del ancho de banda de memoria.
- GPU consumer: el peso principal de 20,5 GB cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) dejando margen para la KV cache a 32K de contexto; en GPU de 16 GB no cabe el peso principal completo y habrá descarga parcial a RAM.
- Dispositivos objetivo: portátiles con Snapdragon X y Linux ARM64, que fue el motivo original del proyecto.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli, versión b13489 o posterior), con soporte de `--ple`, `--mmproj`, `-md` y `--spec-type draft-mtp`. No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon | 35B totales / 3B activos (MoE) | 32.768 tokens (ejemplo) | Apache 2.0 | GGUF en Hugging Face (llama.cpp) |
| Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos (MoE) | no disponible en la información | Apache 2.0 (según derivada) | Hugging Face, pesos sin cuantizar |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B totales / 3B activos (MoE) | no disponible en la información | Apache 2.0 | GGUF en Hugging Face |
| Otros GGUF Q4_K de MoE ~35B | aproximadamente 35B / 3B activos | variable | variable | ecosistema llama.cpp |

No se dispone de benchmarks comparativos publicados en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias
- El modelo es uncensored y carece de salvaguardas: el autor advierte de que las respuestas pueden ser incorrectas, ofensivas o dañinas.
- La cuantización Q4_K puede degradar la precisión frente al checkpoint original; no se han publicado mediciones de perplejidad ni de benchmarks que cuantifiquen la pérdida.
- La receta RSI-80 se validó sobre el modelo Chiseled y solo se aplicó a Unbound con una comprobación breve, por lo que el rendimiento exacto en esta variante no está verificado exhaustivamente.
- La tabla n-gram ocupa 11,5 GB de los 33,7 GB; si se carga en RAM en lugar de mantenerla en SSD con `--lazy-mode on`, se excede el presupuesto de 32 GB.
- Requiere llama.cpp b13489 o superior y flags específicos (`--ple`, `--spec-type draft-mtp`, `--lazy-mode`); versiones antiguas no podrán cargar el pack correctamente.
- Idiomas documentados: inglés, chino y multilingüe; no se detalla el rendimiento en español ni en otras lenguas.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: ecosistema mínimo y sin validación de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los créditos de terceros.
- Longitud de contexto de 32.768 tokens mostrada en el ejemplo de arranque; no se confirma si es el máximo soportado.

## Enlaces
- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo hermano Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Sitio de nokeep: https://nokeep.ai
- Licencia en el repo: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/LICENSE
- Avisos y créditos: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/NOTICE
