# tuhoiisa/Qwen4-35B-A3B-OBLITERATED-UD-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-UD-GGUF es una suite de cuantizaciones GGUF de precisión mixta generada con los perfiles dinámicos Unsloth Dynamic v3.1 y la matriz de importancia (imatrix) de `unsloth/Qwen4-35B-A3B-GGUF`, aplicada sobre el modelo derivado `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` (autor `manitcor`), a su vez basado en la arquitectura Qwen4-35B-A3B de Alibaba Cloud. El repositorio lo publica el usuario `tuhoiisa` y su propósito es ofrecer versiones cuantizadas listas para `llama.cpp`, LM Studio, Ollama y Strata v0.2.35+, incluyendo un proyector de visión BF16 opcional para el pipeline image-text-to-text.

El modelo original es un Mixture-of-Experts de 35B parámetros totales con aproximadamente 3B activos por token (de ahí el sufijo A3B), orientado a razonamiento, generación de código, uso agéntico y multimodalidad imagen-texto. Su relevancia práctica reside en que las cuantizaciones UD permiten ejecutar un MoE de 35B con requisitos de VRAM entre 26,76 GiB (UD-IQ3_XXS) y 48,63 GiB (UD-Q6_K_XL) manteniendo las capas densas compartidas en mayor precisión. El repositorio, de 226,4 GB totales, agrupa todos los ficheros de cuantización en un único espacio.

El metadato `safetensors` del Hub indica 56.376.690.560 parámetros de pesos, cifra que no coincide con la nomenclatura "35B" del nombre del modelo; esta discrepancia debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B segun nomenclatura; el metadato del Hub registra 56.376.690.560 parametros de pesos |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | No indicada en la model card; el ejemplo de lanzamiento usa `--ctx-size 32768` |
| Tipos de cuantizacion | UD-IQ3_XXS, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL (4 shards) y proyector vision BF16 |
| Idiomas soportados | Ingles (en) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file excepto UD-Q6_K_XL, dividido en 4 shards; sharding por limite de 50 GB de HF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture-of-Experts de Qwen4 con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste de cálculo por token frente a un modelo denso equivalente. El repositorio es una capa de cuantización, no un modelo entrenado: no se han publicado detalles sobre el dataset de entrenamiento, número de tokens, composición de los datos ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta en la model card si Qwen4-35B-A3B emplea decodificación especulativa, atención lineal u otras innovaciones técnicas.

Las cuantizaciones se han construido con los perfiles por tensor de Unsloth Dynamic v3.1, que asignan mayor precisión a las capas más sensibles, combinados con la matriz de importancia de `unsloth/Qwen4-35B-A3B-GGUF`. En UD-IQ4_NL se indica que las capas densas y compartidas se mantienen en Q8_0, y las etiquetas "obliterated" y "uncensored" describen el modelo base derivado, no una innovación arquitectónica. El repositorio conserva verbatim los ficheros `PROVENANCE.json` y `UPLOAD-MANIFEST.json` del upstream.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think para modo de pensamiento segun los tags "reasoning".
- Generación y asistencia de código (tags "coding").
- Uso agéntico y razonamiento multi-paso (tag "agentic").
- Multimodalidad imagen-texto mediante el proyector `mmproj-Qwen4-35B-A3B-OBLITERATED-BF16.gguf` (pipeline image-text-to-text).
- Multilingüe, con inglés como idioma principal declarado.
- Compatibilidad con `llama-server` mediante `--jinja`, lo que permite aplicar plantillas de chat Jinja y, por extensión, herramientas de chat.
- No se documenta explícitamente soporte de tool calling ni function calling en la model card; debe verificarse con la plantilla del modelo upstream.
- Comportamiento "uncensored" respecto al modelo base original, segun los tags declarados por el autor.

## Casos de uso

- Servidor local de chat multimodal: usar `llama-server` con `--mmproj` y `--ctx-size 32768` para consultas sobre imágenes (capturas, diagramas, documentos escaneados) en un equipo con 24-48 GB de VRAM o RAM.
- Asistente de programación en equipo de desarrollo: el modelo con 3B activos permite respuestas rápidas en IDE o CLI para autocompletar, explicar código y refactorizar, con UD-Q4_K_XL como cuantización de uso diario (33,75 GiB).
- Procesamiento por lotes offline en CPU/RAM: UD-IQ3_XXS (26,76 GiB) permite ejecutar el modelo en servidores sin GPU dedicada, priorizando reducción de memoria sobre calidad.
- Prototipado de agentes: el tag "agentic" y el modo razonamiento permiten experimentar con cadenas multi-paso en local antes de mover cargas a API, con la salvedad de validar el soporte de herramientas.
- Generación de descripciones de imágenes en pipelines de catalogación: el proyector BF16 (861 MiB) añade entrada visual a un flujo de etiquetado automático de productos o documentos.
- Evaluación de sensibilidad a cuantización: al ofrecer seis niveles desde IQ3_XXS hasta Q6_K_XL, el repositorio sirve para medir degradación de calidad frente a tamaño en tareas concretas del propio equipo.
- Investigación sobre modelos "uncensored": útil en estudios de evaluación de seguridad y comportamiento de modelos derivados, siempre con las cautelas que se indican más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tamaños de fichero y comandos de descarga; no incluye MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: UD-IQ3_XXS 26,76 GiB (28,7 GB); UD-IQ4_XS 29,84 GiB (32,0 GB); UD-IQ4_NL 30,83 GiB (33,1 GB); UD-Q4_K_XL 33,75 GiB (36,2 GB); UD-Q5_K_XL 40,23 GiB (43,2 GB); UD-Q6_K_XL 48,63 GiB (52,2 GB). Añadir unos 861 MiB (903 MB) si se activa el proyector de visión BF16.
- Al ser un MoE con unos 3B activos, el cuello de botella es la memoria para almacenar todos los expertos, no la potencia de cálculo por token; conviene reservar además espacio para KV cache proporcional al contexto (el ejemplo usa 32 768 tokens).
- No cabe completo en GPU de consumo de 24 GB (RTX 3090/4090) sin descargar expertos a RAM o usar contextos muy reducidos; con 48 GB (RTX 6000 Ada, A6000) o dos GPU consumer en paralelo es viable UD-Q4_K_XL; UD-Q6_K_XL requiere al menos 52 GB, por ejemplo A100 80GB, H100 80GB o configuración multi-GPU.
- Opciones de despliegue documentadas: `llama.cpp` (`llama-server`), LM Studio, Ollama y Strata v0.2.35+ (importación directa de GGUF). vLLM y TGI no se mencionan en la model card para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repo completo ocupa 226,4 GB; no es necesario descargarlo entero, basta traer un fichero de cuantización y el `mmproj` con `hf download --include`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-UD-GGUF (este) | 35B totales, ~3B activos | No indicado (ejemplo de 32768) | No disponible | Apache 2.0 | Hugging Face, GGUF para llama.cpp, Ollama, LM Studio, Strata |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 (segun repo derivado) | Hugging Face, pesos sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face, pesos oficiales de Alibaba Cloud |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face, cuantizaciones Unsloth sin el ajuste "obliterated" |

## Limitaciones y advertencias

- No hay benchmarks publicados que validen la calidad tras la cuantización ni que comparen las variantes UD entre sí; cualquier decisión de nivel de cuantización debe probarse en tareas propias.
- La discrepancia entre el nombre "35B" y el metadato de 56.376.690.560 parámetros sugiere posibles ambigüedades sobre el tamaño real de los pesos; conviene verificar antes de dimensionar hardware.
- El calificativo "uncensored" implica que el modelo derivado puede eludir filtros de seguridad del modelo original; su uso en producción exige controles adicionales y responsabilidad legal sobre el contenido generado.
- El modelo base es una modificación no oficial de Qwen4; no debe atribuirse a Alibaba Cloud ni asumirse paridad de comportamiento con el modelo oficial.
- Riesgo de alucinación no cuantificado: al no existir datos de evaluación pública en esta ficha, debe tratarse como el de cualquier modelo de su clase y verificarse en dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución y los ficheros de procedencia del upstream.
- Soporte multilingüe declarado de forma genérica; el idioma principal documentado es el inglés, y no se especifica calidad en castellano.
- El soporte de tool calling y agentes se sugiere por tags, no por documentación explícita; debe validarse con la plantilla `--jinja` antes de integrarlo en flujos de producción.
- Descargas y likes registrados: 0 en el momento de la consulta; el repositorio es reciente (creado el 26 de diciembre de 2026), sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-OBLITERATED-UD-GGUF
- Modelo base derivado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Arquitectura original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth e imatrix de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
