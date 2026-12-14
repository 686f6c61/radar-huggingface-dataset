# Wa1k3r/LexiSuite

## Resumen

LexiSuite no es un modelo de lenguaje, sino una plataforma completa de inferencia local escrita en Rust desde el nivel del kernel. Incluye un sistema operativo propio (LexiOS), un kernel orientado a la inferencia (LexiKernel), un motor de inferencia nativo (LexiEngine) que ejecuta modelos GGUF sobre Vulkan, CUDA y CPU, y un panel de control web (LexiPanel). Se distribuye como una imagen de USB autoarrancable y no depende de servicios en la nube ni envuelve llama.cpp, Ollama, vLLM o PyTorch: el motor, los kernels de GPU, el planificador, los samplers y las APIs HTTP son código original en Rust y GLSL/CUDA.

El repositorio de Hugging Face aloja la imagen de desarrollo (19,6 GB) y la model card, no pesos de un modelo. La versión actual es `f13f84e` (12/12/2026, Testing Image 29), con 421 cambios respecto a `4431349`, e incluye soporte de drafting exacto para Qwen4, tool calling estable en sesiones largas de agentes y selección de kernels por capacidades de la tarjeta gráfica. El proyecto declara 2,60 millones de líneas de Rust, 553 crates y 23.732 tests superados, y su autor afirma haber invertido 1.000 horas de trabajo directo hasta el 10 de diciembre de 2026.

Es relevante para desarrolladores e investigadores que quieran desplegar LLM en hardware propio con una pila íntegramente local, APIs compatibles con OpenAI y Anthropic Messages, y herramientas de cuantización y entrenamiento incluidas. La licencia es propietaria (`lexisuite-license`): gratuita para uso personal y 100 USD/año para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: plataforma de inferencia (kernel, motor de inferencia, panel). Motor nativo en Rust con kernels GLSL/CUDA |
| Parametros totales | No disponible (no aplica; ejecuta modelos GGUF de terceros) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible como cifra fija; la plataforma está etiquetada como `long-context` y soporta sesiones largas de agentes |
| Tipos de cuantizacion | Cuantización GGUF (herramientas de cuantización propias incluidas); niveles concretos no disponibles |
| Idiomas soportados | Inglés (`en`) declarado en la model card; el multilingüismo depende del modelo GGUF cargado |
| Licencia | `lexisuite-license` (gratuita personal, 100 USD/año comercial) |
| Formato de pesos | GGUF para los modelos que ejecuta; la distribución es una imagen USB `.img.xz` |
| Version actual | `f13f84e` (12/12/2026, Testing Image 29) |
| Tamano del repositorio | 19,6 GB |
| Backends de GPU | Vulkan, CUDA y CPU |
| APIs | Compatible con OpenAI y con Anthropic Messages |
| Kernel Linux | Linux 7.4-rc6 (entrada de arranque Linux) |
| Arranque seguro | Secure Boot soportado (9 comprobaciones de arranque superadas) |

## Arquitectura y entrenamiento

LexiSuite es un stack de software, no un modelo entrenado. Su arquitectura se organiza en cinco componentes: LexiEngine (servidor de inferencia nativo en Rust que carga GGUF y ejecuta sobre Vulkan, CUDA y CPU, con planificador y samplers propios), LexiPanel (plano de control web autenticado con 1.165 funciones y 59 tareas guiadas), LexiAgent (agente propio `lexi-agent` que lee, edita y ejecuta proyectos con el modelo alojado), LexiKernel/LexiOS (kernel y sistema operativo diseñados en torno a la inferencia) y un monitor de máquina virtual propio junto con herramientas de entrenamiento y cuantización. Todo el código es Rust 2024 (1.100.1) y GLSL/CUDA, sin dependencia de frameworks externos de inferencia.

Como innovaciones técnicas destacables, la versión `f13f84e` incorpora drafting exacto para Qwen4 (24 de 24 sesiones de agente produjeron el mismo texto con y sin la cabeza de draft), tool calling y APIs de chat, Messages y Responses estables en sesiones largas de agentes, y selección de kernels de GPU según las capacidades de la tarjeta. No se dispone de información sobre datasets de entrenamiento ni sobre RLHF/DPO, ya que la plataforma no entrena un modelo fundacional propio.

## Capacidades

- Ejecución de modelos GGUF de terceros sobre GPU (Vulkan, CUDA) y CPU.
- Servidor de inferencia con APIs HTTP compatibles con OpenAI y con Anthropic Messages.
- Tool calling y function calling estables en sesiones largas de agentes.
- Agente propio (`lexi-agent`) capaz de leer, editar y ejecutar proyectos con el modelo alojado.
- Soporte de contexto largo y sesiones multi-turno prolongadas.
- Decodificación especulativa mediante cabeza de draft (drafting exacto en Qwen4).
- Herramientas de cuantización y de entrenamiento incluidas en la plataforma.
- Panel de control web autenticado para modelos, instancias, GPUs, almacenamiento, flotas, entrenamiento y máquinas virtuales.
- Monitor de máquina virtual propio.
- Arranque desde imagen USB con Secure Boot.
- Capacidades multilingües dependientes del modelo GGUF cargado (la plataforma declara inglés).

## Casos de uso

- Despliegue local de LLM en hardware propio: arrancar la imagen USB, cargar un GGUF y servir inferencia sin conexión a la nube, adecuado para entornos con requisitos de privacidad o air-gapped.
- Servicio compatible con OpenAI para integrar en aplicaciones existentes: al exponer APIs compatibles con OpenAI y Anthropic Messages, permite apuntar clientes y SDKs ya escritos hacia el servidor local sin reescribir código.
- Agentes autónomos de desarrollo: `lexi-agent` puede leer, editar y ejecutar un proyecto usando el modelo alojado, con tool calling estable en sesiones largas.
- Cuantización y ajuste de modelos: las herramientas de cuantización y entrenamiento integradas permiten preparar GGUF optimizados para el hardware disponible.
- Gestión de flotas de inferencia: LexiPanel permite administrar modelos, instancias, GPUs y almacenamiento desde un plano de control web autenticado, útil en laboratorios con varios equipos.
- Entornos de investigación reproducibles: la imagen USB con versión fijada (`f13f84e`) y checksums SHA-256 permite replicar el mismo entorno de inferencia en distintas máquinas.
- Aislamiento mediante máquinas virtuales: el monitor de VM propio permite separar cargas de trabajo o modelos dentro de la misma plataforma.

## Benchmarks y rendimiento

La model card indica que el motor se mide contra llama.cpp y Strata en las tarjetas para las que está optimizado, con la compilación y la fecha junto a cada cifra, y remite a la página de Benchmarks del wiki. Sin embargo, no se incluyen cifras concretas en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra fija; depende del modelo GGUF cargado y de su cuantización.
- GPU soportadas: backends Vulkan y CUDA; modelos concretos de GPU no especificados en la información disponible.
- CPU: backend de CPU incluido como alternativa.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo y la cuantización elegidos.
- Opciones de despliegue: imagen USB autoarrancable (LexiSuite `f13f84e`), con imágenes todo-en-uno que incluyen modelo preinstalado (Qwen4-35B-A3B y MedGemma 2 26B-A4B).
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la página de Benchmarks del wiki.
- Almacenamiento: la imagen comprimida ocupa 1.061.664.360 bytes; el repositorio completo, 19,6 GB.

## Comparativa con modelos similares

| Plataforma | Tipo | Backends | APIs | Licencia | Distribución |
|---|---|---|---|---|---|
| LexiSuite | Stack completo (OS + kernel + motor + panel) en Rust | Vulkan, CUDA, CPU | OpenAI y Anthropic Messages | Propietaria (gratis personal, 100 USD/año comercial) | Imagen USB |
| llama.cpp | Motor de inferencia | Vulkan, CUDA, CPU, Metal | Servidor propio compatible OpenAI | MIT | Código fuente / binarios |
| Ollama | Motor + gestor de modelos | CUDA, Metal, CPU | Compatible OpenAI | MIT | Instalador |
| vLLM | Servidor de inferencia de alto rendimiento | CUDA, ROCm | Compatible OpenAI | Apache 2.0 | Paquete Python |

La comparación se limita a la categoría de plataforma de inferencia, ya que LexiSuite no es un modelo. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como tal ni esperar pesos o benchmarks de MMLU, HumanEval o GSM8K.
- Licencia propietaria: el uso comercial requiere pago (100 USD/año); revisar `LICENSE` antes de desplegar en producción.
- Idioma declarado: solo inglés a nivel de plataforma; el soporte multilingüe depende del modelo GGUF cargado.
- Madurez: proyecto de un solo autor con 1.000 horas declaradas; la versión es una "Testing Image", lo que sugiere estabilidad no garantizada para producción.
- Cifras de rendimiento no verificables en esta ficha: los benchmarks están en un wiki externo y no se incluyen datos en la información disponible.
- Dependencia del hardware: el rendimiento y la compatibilidad dependen de los backends Vulkan/CUDA y de las tarjetas para las que está optimizado.
- Riesgo de alucinación y sesgos: heredados del modelo GGUF que se ejecute, no de la plataforma.
- Distribución como imagen USB: requiere flashear un dispositivo y arrancar desde él; no es un paquete instalable convencional.
- Verificar siempre los checksums SHA-256 publicados antes de usar la imagen.

## Enlaces

- Hugging Face: https://huggingface.co/Wa1k3r/LexiSuite
- Descarga: https://lexipanel.com/download/
- Documentación: https://lexipanel.com/docs/
- Wiki: https://github.com/W61k3r/LexiSuite-Releases/wiki
- Benchmarks: https://github.com/W61k3r/LexiSuite-Releases/wiki/Benchmarks
- Engine API: https://github.com/W61k3r/LexiSuite-Releases/wiki/Engine-API
- Panel overview: https://github.com/W61k3r/LexiSuite-Releases/wiki/Panel-Overview
- Releases: https://github.com/W61k3r/LexiSuite-Releases/releases
- Imagen todo-en-uno Qwen4-35B-A3B: https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image
- Imagen todo-en-uno MedGemma 2 26B-A4B: https://huggingface.co/Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image
