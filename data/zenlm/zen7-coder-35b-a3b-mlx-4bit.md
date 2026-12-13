# zenlm/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder es un modelo de pesos abiertos especializado en ingeniería de software agéntica, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation Inc. bajo el paraguas de la familia Zen LM. Se construye sobre el modelo fundacional Zen 7 (35B-A3B MoDE) mediante destilación multi-profesor de código y entrenamiento por refuerzo anclado a ejecución, orientado a edición real de repositorios multi-fichero verificada contra tests en vivo. La versión aquí descrita es una cuantización MLX de 4 bits en precisión mixta, pensada para ejecución local en Apple Silicon.

La arquitectura es un MoDE (Mixture of Distilled Experts) con 256 expertos enrutados, enrutamiento top-8 más un experto denso compartido, y 40 capas híbridas que combinan Gated DeltaNet con atención dispersa. El modelo incorpora además una tabla n-gram de 20B y un módulo MTP (multi-token prediction) de 2B en el modelo base, aunque la build MLX ejecuta la red estándar de una sola pasada y no el bucle de pasadas recurrentes disponible en Hanzo Engine.

Su relevancia actual radica en dos factores: por un lado, ofrece capacidades de agente de código (tool calling MCP nativo, recuperación AST, disciplina de diff mínimo) en un formato que cabe en hardware de consumo Apple Silicon gracias a los aproximadamente 35,5 GB de la cuantización 4-bit; por otro, se publica bajo licencia Apache 2.0 con un límite de datos explícito (solo OSS público, cero rutas de repositorios internos privados), lo que lo hace apto para uso comercial sin las restricciones habituales de otros modelos de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoDE (Mixture of Distilled Experts): 256 expertos enrutados, top-8 + experto denso compartido, 40 capas híbridas Gated DeltaNet + atención dispersa |
| Parametros totales | 55.518.000.128 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación 35B-A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit en precisión mixta (esta build); el modelo base dispone de versión GGUF y MLX 4-bit |
| Idiomas soportados | en (inglés); lenguajes de programación principales: TypeScript/TSX, Rust, Go, Python, SQL, Solidity, Shell, C/C++ |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, incluidos `model-vision.safetensors` (893 MB) y `model-mtp.safetensors` (544 MB) bit-exactos |

## Arquitectura y entrenamiento

El modelo se apoya en el fundacional Zen 7 (35B-A3B), un MoDE con 256 expertos enrutados y enrutamiento top-8 más un experto denso compartido, distribuido en 40 capas híbridas que alternan Gated DeltaNet (atención lineal recurrente) con atención dispersa. El modelo base incorpora además una tabla n-gram de 20B y un módulo MTP de 2B para predicción multi-token. La build MLX de 4 bits conserva de forma bit-exacta los tensores de visión y MTP, y fusiona 48 módulos de código especializados en las capas 24 a 39, sin necesidad de adaptadores externos.

El entrenamiento combina destilación multi-profesor de código con RL agéntico anclado a ejecución, es decir, optimización sobre trayectorias de edición multi-fichero verificadas contra tests reales. La model card declara que todos los datos provienen exclusivamente de repositorios de código abierto con licencia clara, arneses de ingeniería verificables y benchmarks públicos, con cribado automatizado de fugas que reporta cero rutas de repositorios internos privados. El bucle de pasadas recurrentes (loop) solo está disponible en Hanzo Engine; las builds MLX ejecutan la red estándar de una sola pasada.

## Capacidades

- Generación de código en TypeScript/TSX, Rust, Go, Python, SQL, Solidity, Shell y C/C++, con especial énfasis en edición multi-fichero de repositorios reales.
- Disciplina de diff mínimo: resuelve la causa raíz con el cambio completo y legible más pequeño, evitando abstracciones especulativas, envoltorios innecesarios y código muerto.
- Higiene de repositorio y módulos: aplica límites modulares (objetivo de 1.000 líneas por fichero fuente), convenciones `.ts`/`.tsx` consistentes y verificación de contratos entre APIs, esquemas, tipos, flags de CLI y SDKs.
- Verificación en tiempo de ejecución: prioriza typechecks, tests unitarios, builds y salidas de comandos reales sobre afirmaciones no verificadas, y explicita los riesgos residuales.
- Soporte nativo de tool calling mediante etiquetas tool call, con 19 herramientas del estándar HIP-0300 MCP: `fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `ui`, `kai`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills` y `hanzo`.
- Recuperación AST nativa en combinación con el índice de code intelligence de `hanzo-engine`, para búsqueda exacta de símbolos, esquemas y referencias cruzadas sin números de línea alucinados.
- Soporte de agentes multi-paso y ejecución con arnés mínimo (Freehand) y guardarraíles deterministas de comandos y políticas (Nio).
- Capacidad de visión preservada en el tensor `model-vision.safetensors` bit-exacto.
- Memoria Neuronal y Neural Patch con alcance de repositorio.
- Idiomas naturales: inglés únicamente.

## Casos de uso

- Refactorización de repositorios multi-fichero: el modelo está entrenado para editar varios ficheros manteniendo coherencia de contratos entre APIs, tipos y esquemas, y verificar el resultado ejecutando typechecks y tests, lo que encaja en tareas de refactor con red de seguridad.
- Desarrollo agéntico local en Apple Silicon: gracias a los aproximadamente 35,5 GB de la cuantización 4-bit y su integración con `mlx-lm` y `hanzo-engine`, permite sesiones de coding completamente offline sin egress a la nube, adecuado para entornos con requisitos de confidencialidad.
- Automatización de tareas de CI/CD: con tool calling nativo sobre `git`, `exec` y `fs`, puede integrarse en pipelines para aplicar parches, ejecutar tests y reportar resultados verificables antes de fusionar cambios.
- Generación de tests unitarios: su orientación a verificación en vivo y disciplina de diff mínimo lo hace apropiado para generar tests junto al código y validar que pasan realmente, en lugar de producir aserciones plausibles pero no ejecutadas.
- Asistencia en migraciones de lenguaje o framework: su cobertura de TypeScript, Rust, Go, Python y C/C++ permite abordar traducciones entre lenguajes y actualizaciones de SDK manteniendo las convenciones del repositorio destino.
- Agentes de investigación de código con recuperación AST: combinado con `hanzo-engine`, puede localizar símbolos y referencias cruzadas exactas para responder preguntas sobre bases de código grandes sin inventar ubicaciones.
- Automatización de tareas de mantenimiento de repositorio: aplicación de convenciones de estilo, división de ficheros que superan el umbral de 1.000 líneas y verificación de contratos entre CLI, SDK y API.

## Benchmarks y rendimiento

| Benchmark / comprobación | Resultado verificado |
|---|---|
| Benchmark de código independiente (pass@1) | 20/24 (83,33 %) |
| Preservación de visión y MTP | Bit-exacta (`model-vision.safetensors` 893 MB, `model-mtp.safetensors` 544 MB) |
| Adaptadores externos requeridos | Ninguno (pesos de código fusionados en los shards MLX) |
| Fuga de datos privados | 0 rutas de repositorios internos privados |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM/espacio unificado estimado: aproximadamente 33 GiB (35,5 GB) para la build MLX 4-bit, según la model card.
- Hardware objetivo: Apple Silicon con memoria unificada; se requiere un equipo con al menos 48 GB de memoria unificada para acomodar el modelo con margen para contexto y caché KV (estimación; no confirmada en la información disponible).
- GPU NVIDIA (A100, H100, RTX 4090): esta build es específica de MLX y no está pensada para CUDA; para esas plataformas habría que usar otras builds del modelo base (GGUF u otras).
- Cabe en GPU de consumo Apple Silicon de gama alta (M-series Pro/Max/Ultra con memoria suficiente); no cabe en GPUs de consumo NVIDIA de 24 GB en esta cuantización.
- Opciones de despliegue: `mlx-lm`, `hanzo-engine serve` (Metal nativo), Hanzo Desktop y Hanzo CLI/Dev. El bucle de pasadas recurrentes solo está disponible en Hanzo Engine.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| Zen 7 Coder 35B-A3B (esta ficha) | 55,5B totales / 3B activos (MoDE) | no disponible | Apache 2.0 | MLX 4-bit, safetensors | Especializado en coding agéntico; pass@1 83,33 % en benchmark propio |
| Zen 7 35B-A3B (base) | 35B-A3B MoDE + 20B n-gram + 2B MTP | no disponible | Apache 2.0 | MLX 4-bit, GGUF | Modelo fundacional de razonamiento, coding y agente MCP |
| Alternativas de código open weight de tamaño comparable | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica fiable con modelos de la competencia.

## Limitaciones y advertencias

- Idioma natural limitado al inglés: no se declara soporte de castellano ni de otros idiomas, lo que puede degradar la calidad en prompts o documentación en español.
- Longitud de contexto no especificada: no es posible planificar tareas que dependan de ventanas largas sin verificación empírica previa.
- Riesgo de alucinación: aunque el modelo está entrenado para priorizar verificación en vivo, sigue siendo un modelo generativo y puede producir APIs, símbolos o salidas de comandos plausibles pero incorrectas; conviene ejecutar siempre los tests y typechecks.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al entrenarse solo con OSS público, puede heredar sesgos de estilo y ecosistema de los repositorios utilizados.
- Especificidad de plataforma: esta build es MLX y está orientada a Apple Silicon; no es directamente desplegable en CUDA sin recurrir a otras builds del modelo base.
- Diferencia entre nombre y recuento real: la denominación 35B-A3B no coincide con los 55,5B parámetros totales reportados en safetensors (incluye tabla n-gram y MTP); conviene tenerlo en cuenta al estimar memoria.
- El bucle de pasadas recurrentes no está disponible en MLX; el comportamiento en esta build difiere del de Hanzo Engine.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario debe verificar el cumplimiento de las licencias del código OSS de origen en las salidas generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Build MLX 4-bit del modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Issue de seguimiento del proyecto: https://github.com/hanzoai/ml/issues/98
- Hanzo Desktop: https://hanzo.app
- Descarga de Hanzo: https://hanzo.ai/download
- Perfil de Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Perfil de Zach Kelling (CTO fundador): https://www.linkedin.com/in/zeekay/
- Organización Zen LM en Hugging Face: https://huggingface.co/zenlm
