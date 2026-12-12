# ShamelesAbyss/SmolLM2-360M-Instruct-QMF

## Resumen

SmolLM2-360M-Instruct-QMF es un paquete de investigación publicado por el usuario ShamelesAbyss bajo el paraguas de su proyecto "Quantum Morph Laboratory" (QML). No se trata de un modelo nuevo entrenado desde cero, sino de una serie de tres artefactos derivados del modelo base HuggingFaceTB/SmolLM2-360M-Instruct: una referencia BF16 y dos variantes cuantizadas (INT3 General y QMR-300 General) en un formato propietario denominado QMF (Quantum Morph Format). El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de 360 millones de parámetros desarrollado por Hugging Face, orientado a generación de texto conversacional en entornos con recursos limitados.

La relevancia de esta publicación es fundamentalmente metodológica y experimental: explora técnicas de compresión activation-aware basadas en GPTQ y transformadas de Hadamard aplicadas sobre un modelo pequeño, midiendo la degradación de capacidades mediante suites de evaluación nativas (TITAN, CHIMERA y SCRIBE). El autor es explícito al señalar que los artefactos son "representaciones de investigación experimental" y que no establecen ninguna recomendación de uso fiable ni paridad con el modelo original en Transformers.

Un aspecto crítico es que los ficheros QMF no son checkpoints GGUF ni Safetensors y no se pueden cargar directamente con Transformers o llama.cpp. Requieren el runtime propietario Q-Core de QML, distribuido exclusivamente a través de GitHub Releases. El repositorio tiene un tamaño de 1,0 GB y, en el momento de la consulta, registra cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base SmolLM2-360M-Instruct); empaquetado en formato QMF propietario |
| Parametros totales | 361.000.000 aproximadamente (heredados del modelo base; el autor no los declara explícitamente en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (configurado en runtime-config.json para las pruebas nativas) |
| Tipos de cuantizacion | BF16 (referencia), INT3 General (~3,27 bpp), QMR-300 General (~3,00 bpp) |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el modelo base SmolLM2 está entrenado principalmente en inglés) |
| Licencia | Apache-2.0 para los derivados del modelo fuente; el software QML y los fixtures originales tienen licencia MIT separada |
| Formato de pesos | QMF (Quantum Morph Format), formato nativo propietario; no es GGUF ni Safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo SmolLM2-360M-Instruct de Hugging Face: un transformer decoder-only denso de aproximadamente 360 millones de parámetros, entrenado originalmente por Hugging Face con datos multilingües (con predominio del inglés) y ajustado por instrucciones. Sobre esta base, el autor aplica un proceso de compresión calibrada activation-aware que combina GPTQ con transformadas de Hadamard. No se trata de entrenamiento ni de fine-tuning: la model card lo describe explícitamente como "compresión calibrada, no entrenamiento".

La calibración se realizó con solo 6 documentos originales y 196 tokens, un conjunto extremadamente reducido que el propio autor reconoce como limitado. El proceso genera tres representaciones: una referencia BF16 sin pérdida (723.815.411 bytes, 16,003829 bpp), una variante INT3 General (147.894.928 bytes, 3,270012 bpp) y una variante QMR-300 General (135.682.695 bytes, 2,999995 bpp). Las pruebas se ejecutaron con decodificación greedy, KV cache en INT8, backend GPU-híbrido, contexto de 2048 tokens y un máximo de 1024 tokens generados, sobre Windows 11 con un i9-14900HX, 32 GiB de RAM y una RTX 4070 Laptop vía Vulkan, limitado a diez workers y diez CPUs lógicas.

El autor advierte que los diagnósticos por capa son reconstrucciones deterministas de filas muestreadas y mediciones espectrales de submatrices truncadas, no rangos de matriz completa ni sensibilidades de activación reales. Los tensores rechazados o no medidos quedan etiquetados explícitamente. La equivalencia de reconstrucción determinista no está establecida por la publicación.

## Capacidades

- Generación de texto conversacional: hereda la capacidad del modelo base SmolLM2-360M-Instruct para mantener diálogos multi-turno, aunque las pruebas nativas muestran degradación significativa en las variantes cuantizadas.
- Razonamiento básico y respuesta a instrucciones: el modelo base está ajustado por instrucciones, pero la model card no reclama ninguna capacidad de razonamiento preservada tras la cuantización.
- Generación de código: la suite SCRIBE incluye 16 tareas con 63 comprobaciones literales, pero el autor aclara que no miden corrección semántica, matemática ni ejecutable.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingües: no disponible (no se especifican idiomas; el modelo base está orientado al inglés).
- Modo thinking, visión o audio: no disponible.
- Capacidades especiales: ninguna reclamada; el autor indica explícitamente que "no se establece ninguna afirmación de asistente de programación fiable ni de inteligencia general preservada".

## Casos de uso

- Investigación en compresión de modelos: el paquete permite reproducir y auditar el pipeline de cuantización GPTQ + Hadamard sobre un modelo pequeño, comparando las tres representaciones con las mismas suites congeladas. Es adecuado porque incluye informes crudos, recetas de campaña y diagnósticos por capa.
- Estudio de degradación por cuantización extrema: las variantes INT3 y QMR-300 permiten analizar cómo afecta una compresión a ~3 bpp a las capacidades de un modelo de 360M, con métricas de perplejidad (ratio 1,64 y 2,34 respectivamente) y fallos de repetición documentados.
- Validación de runtimes alternativos: sirve para probar el runtime Q-Core de QML y verificar la carga, verificación de SHA-256 y ejecución de artefactos QMF en un entorno controlado.
- Reproducción de experimentos: los scripts `qml prepare-publication`, `qml generate` y `qml campaign run` permiten replicar la campaña completa con los mismos parámetros (greedy, INT8 KV, contexto 2048).
- Benchmarking de proxies heurísticos: las suites TITAN y CHIMERA, aunque son proxies heurísticos nativos, permiten estudiar metodologías de evaluación para modelos comprimidos cuando no se dispone de benchmarks estándar.
- Docencia sobre formatos de pesos: el bundle ilustra las diferencias entre formatos propietarios (QMF) y estándares (GGUF, Safetensors), útil para explicar por qué la portabilidad de pesos es un requisito de producción.

## Benchmarks y rendimiento

Los datos publicados son mediciones nativas del autor, no benchmarks estándar de la industria. Se presentan a continuación tal como aparecen en la model card:

| Representacion | Bytes | bpp | TITAN | CHIMERA | SCRIBE | Comprobaciones literales | Casos capados | Bucles | Ratio PPL nativo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original BF16 (control) | 723.815.411 | 16,003829 | 4/12 | 4/12 | 2/16 | 44/63 | 2/40 | 2 | 1,000000 |
| INT3 General | 147.894.928 | 3,270012 | 2/12 | 2/12 | 2/16 | 36/63 | 14/40 | 10 | 1,643971 |
| QMR-300 General | 135.682.695 | 2,999995 | 1/12 | 1/12 | 2/16 | 39/63 | 17/40 | 15 | 2,340808 |

El autor advierte que TITAN y CHIMERA son proxies heurísticos nativos, que SCRIBE mide comprobaciones literales y no corrección semántica, y que la perplejidad y la fidelidad numérica compuesta son medidas numéricas, no inteligencia retenida. Se realizó una sola ejecución por representación, sin afirmaciones estadísticas ni de superioridad de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta ejecución en una RTX 4070 Laptop (8 GB de VRAM) con backend GPU-híbrido y KV cache INT8, contexto 2048 y hasta 1024 tokens generados.
- GPU recomendadas: el entorno probado es una RTX 4070 Laptop vía Vulkan; no se documentan otras GPU. Dado el tamaño del modelo base (360M), cabría esperar viabilidad en GPUs consumer con 6-8 GB de VRAM, pero el formato QMF requiere el runtime Q-Core y no se ha probado en otras configuraciones.
- ¿Cabe en GPU consumer? Sí, según la única configuración reportada (RTX 4070 Laptop). No hay datos para otras GPU.
- Opciones de despliegue: exclusivamente el runtime nativo Q-Core de Quantum Morph Laboratory, distribuido vía GitHub Releases. No es compatible con vLLM, llama.cpp, Ollama ni TGI, según advierte el autor.
- Latencia y throughput: no disponibles. El autor indica que los tiempos de TTFT y las tasas de decodificación están en los informes individuales, pero no se incluyen cifras en la model card; además, la ejecución híbrida incluye trabajo en host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-QMF (este) | ~360M | 2048 (runtime) | QMF propietario | Apache-2.0 (derivados) / MIT (QML) | Solo vía runtime Q-Core |
| SmolLM2-360M-Instruct (base) | ~360M | 8192 (según model card original de Hugging Face) | Safetensors | Apache-2.0 | Hugging Face, Transformers, llama.cpp |
| Qwen2.5-0.5B-Instruct | ~500M | 32768 | Safetensors, GGUF | Apache-2.0 | Hugging Face, vLLM, llama.cpp, Ollama |
| Llama-3.2-1B-Instruct | ~1,2B | 131072 | Safetensors, GGUF | Llama 3.2 Community License | Hugging Face, vLLM, llama.cpp, Ollama |

La comparación directa con alternativas es limitada porque el paquete QMF no es un checkpoint estándar y no se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para estas representaciones. El modelo base SmolLM2-360M-Instruct sí dispone de benchmarks públicos en su model card original, pero el autor no los reproduce ni los reclama para las variantes cuantizadas.

## Limitaciones y advertencias

- El autor declara explícitamente que los artefactos son "representaciones de investigación experimental" y que no establecen un asistente de programación fiable ni inteligencia general preservada.
- Degradación severa en las variantes cuantizadas: TITAN cae de 4/12 a 2/12 (INT3) y 1/12 (QMR-300); CHIMERA de 4/12 a 2/12 y 1/12; los bucles aumentan de 2 a 10 y 15; los casos capados de 2/40 a 14/40 y 17/40.
- Ratio de perplejidad nativo de 1,64 (INT3) y 2,34 (QMR-300) respecto al BF16, lo que indica pérdida de fidelidad numérica considerable.
- Calibración con solo 6 documentos y 196 tokens, un conjunto extremadamente reducido que limita la representatividad de la compresión.
- Una sola ejecución por representación: sin significación estadística ni afirmaciones de velocidad.
- Formato propietario QMF no compatible con Transformers, llama.cpp, vLLM, Ollama ni TGI; requiere el runtime Q-Core y una build nativa que contenga las correcciones de admisión de WAVE II (la v0.11.0 original puede rechazar metadatos inocuos de SmolLM2).
- Riesgo de alucinación: no evaluado explícitamente; las suites nativas no miden corrección semántica.
- Idiomas: no especificados; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: Apache-2.0 para los derivados del modelo fuente, MIT para el software QML y los fixtures originales; el uso comercial del runtime Q-Core debe verificarse en sus términos separados.
- La equivalencia de reconstrucción determinista no está establecida por la publicación; la reproducibilidad requiere obtener el Safetensors original fijado y verificar las identidades de procedencia.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que refleja una adopción nula y ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/SmolLM2-360M-Instruct-QMF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/a10cc1512eabd3dde888204e902eca88bddb4951
- Repositorio del runtime QML: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Releases del runtime: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
