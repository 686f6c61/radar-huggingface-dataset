# zenlm/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 (35B-A3B) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Hanzo AI en colaboración con Zoo Labs Foundation, publicado bajo licencia Apache 2.0. La variante documentada aquí es una cuantización de 4 bits en formato MLX, pensada para ejecución nativa en hardware Apple Silicon. El modelo combina 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos sparse de gran tamaño pero coste de inferencia reducido.

La arquitectura es singular: 40 capas híbridas que alternan atención lineal Gated DeltaNet con atención completa dispersa (QSA) en proporción 3:1, sobre una estructura de cuatro flujos Hyper-Connection y 256 expertos enrutados con top-8 más un experto compartido denso. Incorpora además soporte nativo de tool calling sobre 19 herramientas MCP canónicas y un modo de ejecución minimalista denominado Freehand.

Su relevancia actual radica en dos factores: por un lado, apunta a un modelo de razonamiento y coding agéntico ejecutable localmente en estaciones de trabajo Apple; por otro, la alineación de rechazo calibrada (`zen7_align`) busca reducir falsos positivos en tareas técnicas legítimas sin relajar la seguridad ante peticiones dañinas. El repositorio, sin embargo, presenta inconsistencias entre el nombre comercial (35B) y el recuento real de parámetros en safetensors (55.518.000.128), que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE sparse con capas híbridas (Gated DeltaNet linear attention + QSA sparse full attention, ratio 3:1), 4-stream Hyper-Connection, 256 expertos enrutados top-8 + experto compartido denso |
| Parametros totales | 55.518.000.128 segun safetensors; la model card declara 35B (discrepancia no resuelta) |
| Parametros activos | ~3B por token (declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe variante GGUF en repositorio separado |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), GGUF en repo alternativo |

## Arquitectura y entrenamiento

El modelo sigue un diseño MoE sparse con 256 expertos enrutados y enrutamiento top-8, complementado por un experto compartido denso que se activa en todos los tokens. Las 40 capas son híbridas: tres de cada cuatro utilizan atención lineal Gated DeltaNet, mientras que la cuarta emplea atención completa dispersa QSA. Sobre esta pila se superpone una estructura Hyper-Connection de cuatro flujos que, según la model card, actúa como vía de alta capacidad para el flujo de información entre capas. La variante MLX ejecuta la red de una sola pasada; el bucle de pasadas recurrentes solo está disponible en Hanzo Engine.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación posteriores al preentrenamiento. La model card menciona una alineación de rechazo calibrada (`zen7_align`) integrada en los pesos, así como conocimiento del ecosistema Hanzo/Lux/Zoo, pero sin detallar el procedimiento. Entre las innovaciones técnicas declaradas figuran DFlash 2 (decodificación especulativa por difusión de bloques), Latent Sparse Attention (LSA) y kernels Metal generados por DSL, todas ellas dependientes de Hanzo Engine y no de la ruta MLX estándar.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Codificación agéntica con soporte nativo de tool calling sobre 19 herramientas MCP canónicas (`fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `computer`, `ui`, `kai`, `think`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills`, `hanzo`).
- Ejecución en modo Freehand: prompt de runtime de ~165 palabras, timeouts gestionados por el modelo y contexto autogestionado.
- Identidad nativa Zen 7 sin system prompt (según el autor).
- Alineación de rechazo calibrada orientada a reducir sobre-rechazos en tareas técnicas y de seguridad legítimas.
- Multilingüe con foco en inglés y chino.
- Integración con Hanzo Engine para Metal, CUDA y ROCm, con decodificación especulativa DFlash 2 y LSA.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente de coding en local sobre Mac: la cuantización MLX 4-bit (31,5 GB) permite ejecutar el modelo en equipos Apple Silicon de gama alta con memoria unificada suficiente, integrándolo en el flujo de trabajo del desarrollador mediante `mlx_lm.generate` o Hanzo Engine.
- Automatización de tareas de sistema y repositorio: el soporte nativo de herramientas `fs`, `git` y `exec` facilita agentes que lean, modifiquen y versionen código sin adaptadores externos.
- Agentes MCP en pipelines de CI/CD: el tool calling canónico sobre 19 herramientas permite construir agentes que consulten repositorios, ejecuten tests y registren resultados dentro de un flujo de integración continua.
- Investigación y prototipado de arquitecturas híbridas: la combinación de Gated DeltaNet y QSA con Hyper-Connection resulta útil para estudiar el comportamiento de atención lineal frente a atención completa en tareas de contexto largo.
- Asistencia técnica multilingüe en inglés y chino: adecuado para equipos distribuidos que necesiten un modelo local con cobertura de ambos idiomas.
- Evaluación de alineación de rechazo: el ajuste `zen7_align` permite analizar cómo un modelo calibrado gestiona peticiones técnicas sensibles (por ejemplo, análisis de seguridad) sin caer en sobre-rechazos.
- Despliegue en entornos con requisitos de privacidad: al ser ejecutable localmente y con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante MLX 4-bit ocupa 31,5 GB de pesos; el repositorio completo pesa 117 GB.
- En Apple Silicon se requiere memoria unificada superior a 32 GB para cargar el modelo con margen para el contexto y el runtime.
- GPU recomendadas: no se especifican en la información disponible. Hanzo Engine declara soporte Metal, CUDA y ROCm, pero sin cifras de VRAM ni modelos concretos.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos, una RTX 4090 (24 GB) no sería suficiente para la variante de 4 bits sin offloading.
- Opciones de despliegue: Hanzo Engine (`hanzo-engine serve`), `mlx-lm`, y presumiblemente llama.cpp/Ollama a través del repositorio GGUF del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 35B-A3B (MLX 4-bit) | 55,5B (safetensors) / 35B declarados | ~3B | no disponible | Apache 2.0 | Hugging Face, GGUF y MLX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa fiable con modelos de la misma categoría (MoE sparse de ~3B activos). Se recomienda contrastar con modelos abiertos equivalentes antes de tomar decisiones de adopción.

## Limitaciones y advertencias

- Discrepancia entre el nombre comercial (35B) y el recuento real de parámetros en safetensors (55,5B): conviene verificar antes de dimensionar infraestructura.
- La model card no documenta la longitud de contexto, los datos de entrenamiento ni los resultados de evaluación, lo que dificulta validar las capacidades declaradas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados. La cobertura lingüística se limita a inglés, chino y multilingüe genérico, sin garantías para otras lenguas.
- Las innovaciones de rendimiento (DFlash 2, LSA, kernels Metal DSL, bucle recurrente) solo están disponibles en Hanzo Engine; la ruta MLX ejecuta una red de una sola pasada, por lo que el rendimiento real puede diferir del anunciado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte formal.
- El número de descargas (70) y la ausencia de likes sugieren una adopción todavía muy limitada; la madurez del ecosistema y de la documentación debe considerarse incipiente.
- El tamaño del repositorio (117 GB) y la variante de 4 bits (31,5 GB) implican requisitos de almacenamiento y memoria considerables.

## Enlaces

- Hugging Face (MLX 4-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Hugging Face (modelo base): https://huggingface.co/zenlm/zen7-35b-a3b
- Hugging Face (GGUF): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Hanzo Engine: https://github.com/hanzoai/engine
- Repositorio zen7-coder: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- HIPs: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPs: https://zips.zoo.ngo
