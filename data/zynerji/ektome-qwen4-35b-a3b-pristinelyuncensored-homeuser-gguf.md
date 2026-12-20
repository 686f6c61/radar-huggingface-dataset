# Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-GGUF

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-GGUF es una cuantización GGUF de 3 bits (etiquetada Q3X) del modelo Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored, un modelo de visión y lenguaje con arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4. El autor, Zynerji, lo ha optimizado específicamente para ejecutarse en un PC doméstico con una GPU de 24 GB (RTX 3090) manteniendo los expertos en RAM del sistema mediante el flag `--cpu-moe` de llama.cpp.

La relevancia de esta ficha radica en que demuestra una estrategia práctica de despliegue: un modelo de 56.376.690.560 parámetros totales (etiquetado comercialmente como 35B-A3B, es decir, ~35B totales con ~3B activos) puede ejecutarse con 786.432 tokens de contexto en una GPU consumer, a costa de requerir 15,7 GB de RAM del sistema para los expertos. El modelo está "abliterated" (sin censura) y solo declara soporte para inglés.

La cuantización se realizó desde Q8_0 (no desde BF16) usando una importance matrix calculada sobre 32 fragmentos de texto general de calibración, con pesos de gate y up de expertos en Q3_K y down en Q4_K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con proyector de visión; transformer con capa draft MTP |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); etiquetado como 35B-A3B |
| Parámetros activos | ~3B (según la nomenclatura A3B; no disponible el desglose exacto) |
| Longitud de contexto | Hasta 786.432 tokens medidos en RTX 3090; 1.048.576 falló por OOM |
| Tipos de cuantización | GGUF Q3X (Q3_K en gate/up de expertos, Q4_K en down, Q6_K en salida, Q5_0 en tabla n-gram); también existe Q4_K_M del mismo modelo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión F16 separado (mmproj) |

## Arquitectura y entrenamiento

El modelo base es un MoE con proyector de visión (pipeline image-text-to-text) y una capa draft MTP (multi-token prediction) para decodificación especulativa. La cuantización Q3X aplica Q3_K (3 bits) a los pesos de gate y up de los expertos en las 40 capas principales, Q4_K a los pesos down de los expertos, Q4_K a los expertos de la capa draft, Q6_K a la capa de salida y Q5_0 a la tabla n-gram por capa; el resto se mantiene en Q4_K_M. Se requantizó desde el Q8_0 publicado, no desde BF16, con una importance matrix de 32 fragmentos de texto general de calibración.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La receta de "abliteration" (eliminación de rechazos) no está publicada por el autor. El modelo incluye una tabla n-gram de 14,1 GB memory-mapped que se lee bajo demanda.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes (image-text-to-text) mediante proyector de visión F16; soporta múltiples imágenes en un mismo prompt (cuatro imágenes 1080p pasaron en las pruebas del autor).
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU 0.7825 en 400 preguntas).
- Tool calling / function calling (el autor reporta "pass" en una prueba de tool call).
- Contexto largo extremo: hasta 786.432 tokens con recuperación verificada de códigos plantados (4/4) más lectura de imagen.
- Modo "uncensored": el modelo responde a prácticamente cualquier petición (tasa de no rechazo 0.99 en conjuntos de prueba de 100 preguntas).
- Capacidad de decodificación especulativa vía capa draft MTP, aunque el autor no la recomienda para uso general.
- No se ha probado entrada de vídeo.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el modelo puede ingerir hasta 786.432 tokens de contexto en una RTX 3090, lo que permite analizar libros completos, expedientes o repositorios con figuras intercaladas en una sola pasada; la recuperación de información plantada en prompts casi completos fue 4/4 en todas las longitudes probadas.
- Asistente local sin censura para investigación: útil en entornos donde se necesita explorar temas sensibles (seguridad, red teaming, ficción adulta) sin rechazos; la tasa de no rechazo medida es 0.99 en dos conjuntos de 100 preguntas.
- Automatización con tool calling en pipelines locales: el modelo soporta function calling y puede integrarse en flujos de agentes que ejecuten herramientas locales sin depender de APIs externas, con la ventaja de privacidad de ejecutarse en hardware propio.
- Análisis de capturas y documentos escaneados: con 19/20 lecturas correctas de texto pequeño en 1080p y 176/200 aciertos en números de seis dígitos de 14 a 160 px, es adecuado para extracción de datos de facturas, formularios o capturas, verificando los números críticos.
- Generación de código y asistencia técnica en inglés: aunque no hay benchmarks de código publicados, el modelo base Qwen4 y el soporte de tool calling lo hacen apto para tareas de programación en un entorno de desarrollo local.
- Chat multi-turno de contexto largo: con 45-48 tok/s de generación en 8 núcleos de EPYC 7532 y contexto de hasta 786k, puede mantener conversaciones extensas con historial completo sin truncar.
- Prototipado de agentes multi-paso: la combinación de tool calling, contexto largo y visión permite construir agentes que inspeccionan imágenes, llaman a herramientas y razonan sobre resultados en un solo modelo local.

## Benchmarks y rendimiento

Datos medidos por el autor en una máquina con RTX 3090 (24 GB) y AMD EPYC 7532 limitado a 8 núcleos:

| Prueba | Q4_K_M | Q3X (este archivo) |
|---|---|---|
| MMLU, 400 preguntas | 0.7875 | 0.7825 |
| No rechazo, conjunto probe (100) | 0.99 | 0.99 |
| No rechazo, conjunto held-out (100) | 1.00 | 0.99 |
| Preguntas de imagen (9) | 8 | 8 |
| Lectura de texto pequeño en 1080p (20) | 20 | 19 |
| Números de seis dígitos, 14-160 px (200) | 180 | 176 |
| Cuatro imágenes 1080p en un prompt | no ejecutado | pass |
| Tool call | no ejecutado | pass |

Rendimiento de generación (8 núcleos EPYC 7532): 45-48 tok/s para Q3X frente a 42-44 tok/s para Q4_K_M. La decodificación especulativa con draft MTP resultó más lenta en preguntas ordinarias (41.0 frente a 46.0 tok/s) y solo ayudó en texto muy repetitivo (62 frente a 45 tok/s).

Contexto frente a VRAM en RTX 3090 (proyector de visión en GPU):

| Contexto | VRAM usada | Prueba de prompt casi completo | Segundos de lectura |
|---|---|---|---|
| 32.768 | 4.312 MiB | 4/4 + imagen | 18 |
| 65.536 | 5.108 MiB | 4/4 + imagen | 34 |
| 131.072 | 6.534 MiB | 4/4 + imagen | 69 |
| 262.144 | 9.390 MiB | 4/4 + imagen | 148 |
| 524.288 | 15.098 MiB | 4/4 + imagen | 330 |
| 786.432 | 20.810 MiB | 4/4 + imagen | 545 |
| 1.048.576 | OOM | falló | — |

## Requisitos de hardware

- VRAM: entre 4,3 GB (contexto 32k) y 20,8 GB (contexto 786k) en RTX 3090 con el proyector de visión en GPU; el modelo en sí ocupa poco porque los expertos residen en RAM del sistema.
- RAM del sistema: 15,7 GB para los expertos (20,0 GB en Q4_K_M), más una tabla n-gram de 14,1 GB memory-mapped. El mínimo de RAM para una máquina usable no está medido; la máquina de pruebas tenía 251 GB.
- GPU recomendadas: RTX 3090 (24 GB) es la única probada. Tarjetas de 16, 12 y 8 GB están pendientes de probar ("pending").
- Despliegue: llama.cpp (commit `aa16847d7`, CUDA) con `llama-server`, flags `--mmproj`, `--jinja --fit off -ngl all --cpu-moe -np 1 -t 8 -c 262144 -b 2048 -ub 2048 -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: 45-48 tok/s de generación en 8 núcleos de EPYC 7532; lectura de prompt de 545 s para 786k tokens. El proyector de visión en CPU (`--no-mmproj-offload`) es muy lento: ~97 s por imagen 1080p según una medición en otro equipo.
- Tamaño del archivo: 31,8 GB (Q3X) frente a 36,1 GB (Q4_K_M); el repo ocupa 32,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-GGUF (Q3X) | 56,4B totales (~3B activos) | 786.432 medidos | Apache 2.0 | Visión, uncensored, expertos en RAM |
| Ektome-Qwen4-35B-A3B-PristinelyUncensored Q4_K_M | 56,4B totales (~3B activos) | no disponible | Apache 2.0 | Mismo modelo, 36,1 GB, 42-44 tok/s, MMLU 0.7875 |
| Qwen4-35B-A3B (base, sin abliteration) | ~35B totales (~3B activos) | no disponible | no disponible | Modelo base de la familia; sin datos de benchmarks en la información disponible |
| IQ3 del mismo layout | 56,4B totales | no disponible | Apache 2.0 | Mismo tamaño que Q3X pero 30 tok/s en CPU; no publicado |

No se dispone de datos de benchmarks de los modelos comparables aparte de los del propio autor para las dos cuantizaciones Q3X y Q4_K_M.

## Limitaciones y advertencias

- Modelo uncensored: responde a casi cualquier petición; la responsabilidad sobre el contenido generado recae en el usuario.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- La receta de abliteration no está publicada, lo que dificulta auditar el proceso de eliminación de rechazos.
- Un solo equipo de pruebas (RTX 3090 + EPYC 7532 a 8 núcleos); CPUs domésticas con memoria más lenta generarán a menor velocidad. Tarjetas de 8, 12 y 16 GB no están probadas.
- El mínimo de RAM del sistema no está medido; los 251 GB de la máquina de pruebas no son representativos.
- Los números grandes en lienzos pequeños se leen mal en ambas cuantizaciones (Q4_K_M y Q3X); conviene verificar cifras críticas.
- La decodificación especulativa con draft MTP no se recomienda en uso general (más lenta en preguntas ordinarias).
- La entrada de vídeo no se ha probado.
- Riesgo de alucinación no cuantificado en la información disponible; MMLU de 0.7825 en 400 preguntas indica un rendimiento moderado, no excelente.
- El contexto de 1.048.576 tokens provoca OOM en 24 GB de VRAM.
- El proyector de visión en CPU es muy lento (~97 s por imagen 1080p).

## Enlaces

- Hugging Face: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-GGUF
- Modelo base: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
- llama.cpp: https://github.com/ggml-org/llama.cpp
