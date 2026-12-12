# ShamelesAbyss/SmolLM2-1.7B-Instruct-QMF

## Resumen

SmolLM2-1.7B-Instruct-QMF es un paquete de investigación publicado por el usuario ShamelesAbyss bajo el paraguas de "Quantum Morph Laboratory" (QML), que redistribuye el modelo SmolLM2-1.7B-Instruct de HuggingFaceTB en un formato propietario denominado QMF (Quantum Morph Format). No se trata de un modelo nuevo ni de un fine-tuning: es una compresión post-entrenamiento (calibración GPTQ/Hadamard con reconocimiento de activaciones) del modelo original, empaquetada en tres artefactos: una referencia BF16 y dos derivados cuantizados (INT3 General y QMR-300 General).

El modelo base, SmolLM2-1.7B-Instruct, es un transformer decoder-only de 1.700 millones de parámetros desarrollado por Hugging Face, orientado a generación de texto conversacional y con una ventana de contexto de 8.192 tokens. Sobre él, este paquete aplica compresión nativa que reduce el tamaño de 3,42 GB (BF16) a 696 MB (INT3) o 642 MB (QMR-300), con ratios de perplejidad nativa de 1,71 y 2,18 respectivamente respecto al control BF16.

La relevancia de esta ficha es acotada y debe entenderse en su contexto: los artefactos son explícitamente experimentales, no son cargables directamente por Transformers ni llama.cpp, y requieren el runtime propietario Q-Core de QML (versión nativa 0.11.0 o superior con las correcciones de admisión WAVE II). El propio autor declara que no establecen un asistente de programación fiable ni preservan inteligencia general. Es, por tanto, un objeto de estudio sobre compresión extrema de pesos, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct); empaquetado en formato QMF propietario |
| Parametros totales | 1.700 millones (modelo base); el paquete QMF redistribuye los pesos originales comprimidos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens en la configuración de runtime incluida (runtime-config.json); el modelo base SmolLM2 soporta hasta 8.192 tokens |
| Tipos de cuantizacion | BF16 de referencia, INT3 General (3,25 bpp), QMR-300 General (3,00 bpp); compresión GPTQ/Hadamard con calibración sobre 6 documentos y 196 tokens |
| Idiomas soportados | No disponible en la información proporcionada (el modelo base SmolLM2 es multilingüe, pero el paquete no declara idiomas) |
| Licencia | Apache-2.0 para los derivados del modelo fuente; el software QML y los fixtures originales tienen licencia MIT separada |
| Formato de pesos | QMF (Quantum Morph Format), formato nativo propietario; no es Safetensors ni GGUF, no cargable por Transformers ni llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-1.7B-Instruct original: un transformer decoder-only denso con atención multi-cabeza estándar, entrenado por Hugging Face sobre un corpus multilingüe de billones de tokens (el detalle exacto de la composición no se incluye en la información disponible). Sobre esa base se aplicó un proceso de compresión post-entrenamiento descrito como "activation-aware calibrated GPTQ/Hadamard compression", que no constituye entrenamiento ni fine-tuning. La calibración usó únicamente 6 documentos originales con un total de 196 tokens, un conjunto extremadamente reducido que el propio autor reconoce como limitado.

El empaquetado QMF incluye tres artefactos con identidades SHA-256 publicadas: original-bf16.qmf (3.422.990.473 bytes), int3-general.qmf (695.676.779 bytes) y qmr-300-general.qmf (641.744.690 bytes). La innovación técnica no reside en el modelo sino en el contenedor y el runtime: Q-Core ejecuta los pesos comprimidos con caché KV INT8, backend GPU-híbrido (Vulkan) y decodificación voraz. Las mediciones se realizaron en Windows 11 sobre un i9-14900HX con 32 GiB de RAM y una RTX 4070 Laptop, con límites de diez workers y diez CPU lógicas. El autor advierte que la equivalencia de reconstrucción determinista no está establecida por esta publicación.

## Capacidades

- Generación de texto conversacional: hereda las capacidades del SmolLM2-1.7B-Instruct original, incluyendo diálogo multi-turno mediante plantilla de chat (chat_template.jinja incluida).
- Razonamiento y matemáticas básicas: el modelo base está entrenado para tareas de razonamiento de nivel medio, aunque el paquete no establece ninguna garantía de precisión matemática (el propio autor lo indica explícitamente).
- Generación de código: el modelo base soporta generación de código, pero el paquete QMF no reclama ninguna capacidad de asistente de programación fiable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este paquete.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor no reclama capacidades agénticas.
- Capacidades multilingües: no declaradas en el paquete; dependen del modelo base.
- Capacidades especiales: ninguna (sin visión, sin audio, sin modo thinking). El paquete es exclusivamente de compresión y empaquetado.

## Casos de uso

- Investigación sobre compresión extrema de pesos: el paquete sirve para estudiar el impacto de la cuantización a 3 bits sobre un transformer de 1,7B, comparando los ratios de perplejidad nativa (1,71 para INT3, 2,18 para QMR-300) frente al control BF16.
- Evaluación de runtimes alternativos: permite probar el runtime Q-Core de QML con backend GPU-híbrido Vulkan y caché KV INT8, midiendo TTFT y tasas de decodificación en hardware consumer como una RTX 4070 Laptop.
- Reproducción de campañas de benchmark: el paquete incluye recetas de campaña (reproduction/general-campaign.json) y 48 salidas crudas de SCRIBE, útil para replicar las mediciones TITAN, CHIMERA y SCRIBE con suites congeladas.
- Estudio de formatos de contenedor propietarios: QMF como caso de diseño de un formato que incluye sidecars de tokenizer, configuración, runtime-config y manifiestos de recuperación, frente a GGUF o Safetensors.
- Docencia sobre cuantización post-entrenamiento: el paquete documenta calibración GPTQ/Hadamard, diagnósticos de capas y límites de la metodología (196 tokens de calibración), útil como material didáctico sobre las limitaciones de la compresión con calibración escasa.
- Auditoría de licencias y procedencia: los archivos source-provenance.json y SHA256SUMS.txt permiten verificar la cadena de custodia entre el Safetensors original y los pesos redistribuidos en QMF, un caso práctico de trazabilidad de derivados.

## Benchmarks y rendimiento

Los datos publicados son métricas nativas del runtime QML, no benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la advertencia del autor de que TITAN y CHIMERA son proxies heurísticos nativos y SCRIBE mide comprobaciones literales, no corrección semántica.

| Representación | Bytes totales | bpp | TITAN | CHIMERA | Tareas SCRIBE | Comprobaciones literales | Casos capados | Bucles | Ratio PPL nativa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Control BF16 original | 3.422.990.473 | 16,001111 | 6/12 | 5/12 | 6/16 | 50/63 | 0/40 | 0 | 1,000000 |
| INT3 General | 695.676.779 | 3,252011 | 7/12 | 2/12 | 2/16 | 37/63 | 6/40 | 5 | 1,710287 |
| QMR-300 General | 641.744.690 | 2,999900 | 6/12 | 4/12 | 2/16 | 38/63 | 2/40 | 2 | 2,181471 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Una sola ejecución por representación, sin afirmación de superioridad estadística ni de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el control BF16 ocupa 3,42 GB de pesos; INT3 General 696 MB; QMR-300 General 642 MB. A ello hay que sumar la caché KV INT8 y el overhead del runtime híbrido.
- GPU recomendadas: el autor validó con una RTX 4070 Laptop (Vulkan) en un i9-14900HX con 32 GiB de RAM. No se han publicado pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer: sí, las variantes INT3 y QMR-300 caben holgadamente en cualquier GPU consumer con 4 GB o más de VRAM; el BF16 requiere al menos 4 GB solo para pesos.
- Opciones de despliegue: exclusivamente el runtime nativo Q-Core de Quantum Morph Laboratory (versión 0.11.0 o superior con correcciones WAVE II). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato QMF no es Safetensors ni GGUF.
- Latencia y throughput: no disponibles como cifras agregadas; el autor indica que los informes individuales contienen TTFT y tasas de decodificación extremo a extremo, y advierte que la ejecución híbrida incluye trabajo en host. La reproducción pesada debe ejecutarse secuencialmente con diez workers y 6 GiB de RAM libre.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct (original) | 1,7B | 8.192 tokens | Safetensors | Apache-2.0 | Hugging Face, cargable por Transformers, llama.cpp, vLLM, Ollama |
| SmolLM2-1.7B-Instruct-QMF (este paquete) | 1,7B | 2.048 tokens (config. incluida) | QMF propietario | Apache-2.0 (derivados) + MIT (software QML) | Requiere runtime Q-Core; no cargable por herramientas estándar |
| SmolLM2-1.7B-Instruct en GGUF (cuantizaciones comunitarias) | 1,7B | Hasta 8.192 tokens | GGUF | Apache-2.0 | llama.cpp, Ollama, LM Studio |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Safetensors, GGUF | Apache-2.0 | Hugging Face, ecosistema estándar |

La comparación relevante es contra el propio modelo base en su formato original: el paquete QMF reduce el tamaño entre 4,9 y 5,3 veces, pero pierde compatibilidad total con el ecosistema, limita el contexto a 2.048 tokens en la configuración incluida y degrada la perplejidad nativa entre un 71 % y un 118 %. Frente a cuantizaciones GGUF comunitarias del mismo modelo base, el paquete QMF no ofrece ventajas de interoperabilidad y sí una dependencia de runtime propietario.

## Limitaciones y advertencias

- Artefactos estrictamente experimentales: el autor declara que no establecen un asistente de programación fiable ni preservan inteligencia general, y no emite recomendación de uso fiable.
- Formato no estándar: los archivos QMF no son Safetensors ni GGUF y no se cargan con Transformers, llama.cpp, vLLM, Ollama ni TGI; requieren el runtime Q-Core de QML.
- Dependencia de versión del runtime: la release original v0.11.0 puede rechazar metadatos inocuos de SmolLM2; es necesario consultar las notas de la release nativa en lugar de eliminar funciones del modelo silenciosamente.
- Calibración muy escasa: solo 6 documentos y 196 tokens para la compresión GPTQ/Hadamard, lo que limita la representatividad de la cuantización.
- Degradación medible: el ratio de perplejidad nativa sube a 1,71 (INT3) y 2,18 (QMR-300) frente al control BF16; SCRIBE cae de 6/16 a 2/16 tareas y aparecen bucles y casos capados (5 y 2 respectivamente).
- Sin garantía de paridad con Transformers: el autor no establece paridad con la implementación upstream del modelo base.
- Una sola ejecución por representación: sin validez estadística ni afirmación de superioridad de velocidad.
- Contexto reducido: la configuración de runtime incluida fija 2.048 tokens, frente a los 8.192 del modelo base.
- Riesgo de alucinación: inherente al modelo base de 1,7B y agravado por la compresión a 3 bits; no se han publicado evaluaciones de sesgo ni de seguridad para este paquete.
- Restricciones de licencia: Apache-2.0 permite uso comercial de los derivados del modelo fuente, pero el software QML es MIT y los fixtures originales tienen licencia separada; conviene revisar los sidecars de licencia incluidos antes de cualquier uso comercial.
- Trazabilidad incompleta: la equivalencia de reconstrucción determinista no está establecida, y la reproducción requiere obtener el Safetensors original fijado y verificar source-provenance.json.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/SmolLM2-1.7B-Instruct-QMF
- Modelo base SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Revisión del modelo base fijada: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/tree/31b70e2e869a7173562077fd711b654946d38674
- Repositorio Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Releases del runtime Q-Core: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
