# Wa1k3r/LexiSuite

## Resumen

LexiSuite es una plataforma completa y autocontenida para ejecutar modelos de IA en hardware propio, escrita íntegramente en Rust desde el nivel del kernel. El proyecto, desarrollado por el autor Wa1k3r, integra en un único código base un sistema operativo (LexiOS), un kernel diseñado en torno a la inferencia (LexiKernel), un motor de inferencia que ejecuta los modelos en la GPU (LexiEngine) y un panel de control web (LexiPanel), junto con su propio monitor de máquinas virtuales y herramientas de entrenamiento y cuantización. Arranca desde una única imagen USB y no depende de ningún servicio en la nube.

No se trata de un envoltorio sobre llama.cpp, Ollama, vLLM o PyTorch: el motor de inferencia, sus kernels de GPU, el planificador, los muestreadores y las API HTTP son código original en Rust y GLSL/CUDA. El autor lo utiliza a diario como su plataforma principal de IA y, a fecha de diciembre de 2026, declara haber invertido 1.000 horas de trabajo directo en el proyecto. La versión actual es `d85535a` (14/12/2026, Testing Image 30), con 446 cambios desde `f13f84e`, 464.015 líneas adicionales de Rust y 207 crates nuevos.

Es relevante ahora porque propone una alternativa de pila completa (sistema operativo, kernel, motor y panel) para despliegue local de LLM con soporte de GGUF, cuantización, contexto largo, agentes y API compatible con OpenAI, todo en una imagen USB con Secure Boot verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; es una plataforma de inferencia (OS + kernel + motor + panel) escrita en Rust 2024 con kernels GLSL/CUDA |
| Parametros totales | No aplica (plataforma, no modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (etiqueta `long-context`; sin cifra concreta en la información) |
| Tipos de cuantizacion | GGUF y cuantización propia; soporte de "Fit and abliteration from a model of any precision" |
| Idiomas soportados | `en` (segun metadatos de la model card) |
| Licencia | `lexisuite-license` (gratuita personal, 100 USD/año comercial segun el badge de la model card) |
| Formato de pesos | Imagenes USB (`.img.xz`) y GGUF para los modelos que ejecuta |

## Arquitectura y entrenamiento

LexiSuite no es un modelo entrenado, sino una pila de software de inferencia. Su arquitectura se compone de cuatro capas en un mismo repositorio: LexiOS (sistema operativo), LexiKernel (kernel orientado a inferencia), LexiEngine (motor de inferencia con kernels GLSL/CUDA para Vulkan y CUDA) y LexiPanel (panel de control en navegador). Se incluye además un monitor de máquinas virtuales propio y herramientas de entrenamiento y cuantización.

Según la model card, el proyecto acumula 3,08 millones de líneas de Rust, 761 crates y 25.915 tests superados en la versión actual. La versión `d85535a` incorpora un "agent swarm" (un agente líder reparte una tarea entre trabajadores sobre el mismo motor, con una página Swarm que registra y permite cancelar una ejecución), funcionalidades de Knowledge y Tables para LexiAgent (búsqueda sobre documentos propios y respuestas exactas calculadas a partir de ficheros CSV), y una mejora de entre el 10 y el 16 % en velocidad de lectura de prompts largos con Qwen4 respecto a `f13f84e`, con las mismas respuestas. También añade una segunda edición, LexiSuite Developer, con cadena de herramientas Rust offline, almacén de crates y utilidades `lexi-dev` en la imagen.

## Capacidades

- Ejecución local de modelos LLM en formato GGUF sobre GPU con Vulkan o CUDA.
- Motor de inferencia propio con planificador, muestreadores y API HTTP compatibles con OpenAI.
- Soporte de contexto largo (etiqueta `long-context`; sin cifra concreta publicada).
- Soporte de agentes y razonamiento multi-paso, con un sistema de agent swarm que reparte tareas entre trabajadores.
- LexiAgent con Knowledge (búsqueda sobre documentos del usuario) y Tables (respuestas exactas calculadas desde CSV).
- Cuantización y herramientas de entrenamiento; "Fit and abliteration" desde modelos de cualquier precisión, con aviso por debajo de precisión completa.
- Arranque desde imagen USB con Secure Boot; nueve comprobaciones de arranque superadas según el autor.
- Edición Developer con cadena de herramientas Rust offline y utilidades `lexi-dev`.
- Panel de control en navegador (LexiPanel) accesible desde la dirección que muestra la pantalla tras el arranque.
- Monitor de máquinas virtuales propio.

## Casos de uso

- Ejecución local de LLM sin nube: arrancar desde un USB y servir un modelo GGUF con API compatible con OpenAI, útil en entornos con requisitos de soberanía de datos o redes aisladas.
- Despliegue con Secure Boot en equipos corporativos: la imagen pasa las nueve comprobaciones de arranque, incluido Secure Boot, lo que facilita su uso en máquinas con arranque seguro activado.
- Sistemas de agentes multi-paso: el agent swarm permite que un agente líder divida una tarea entre trabajadores sobre el mismo motor, con registro y cancelación de ejecuciones desde la página Swarm.
- Búsqueda y respuesta sobre documentos propios: LexiAgent con Knowledge realiza búsqueda sobre los documentos del usuario y Tables calcula respuestas exactas a partir de ficheros CSV.
- Desarrollo y compilación en el propio equipo: la edición LexiSuite Developer incluye cadena de herramientas Rust offline, almacén de crates y utilidades `lexi-dev` en la imagen.
- Evaluación comparativa de rendimiento de inferencia: el proyecto publica mediciones frente a llama.cpp y Strata con la compilación y la fecha junto a cada cifra, lo que permite reproducir y comparar resultados.
- Cuantización y ajuste de modelos: las herramientas de Fit y abliteration permiten trabajar desde modelos de cualquier precisión, con aviso cuando se opera por debajo de precisión completa.

## Benchmarks y rendimiento

La model card menciona que el motor se mide frente a llama.cpp y Strata, con la compilación y la fecha junto a cada número, y remite a la página de Benchmarks del wiki. Sin embargo, en la información proporcionada no se incluyen cifras concretas de benchmarks.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU con soporte Vulkan o CUDA (el motor usa kernels GLSL/CUDA).
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; la model card indica que el motor está ajustado para determinadas tarjetas, pero no las enumera en la información disponible.
- Imagen base LexiSuite: 1.073.807.148 bytes comprimida (`.img.xz`); imagen Developer: 1.435.193.220 bytes; imagen Developer con Qwen4-35B-A3B: 36.302.652.404 bytes.
- Arranque desde memoria USB; Secure Boot soportado.
- Opciones de despliegue: imagen USB arrancable con LexiOS, LexiKernel, LexiEngine y LexiPanel; API HTTP compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada (se remite al wiki de Benchmarks).

## Comparativa con modelos similares

LexiSuite es una plataforma de inferencia, no un modelo, por lo que la comparación se realiza frente a otras pilas de ejecución local.

| Plataforma | Tipo | Lenguaje | Licencia | API compatible OpenAI | Arranque USB / Secure Boot |
|---|---|---|---|---|---|
| LexiSuite | OS + kernel + motor + panel | Rust (GLSL/CUDA) | Gratuita personal, 100 USD/año comercial | Si | Si |
| llama.cpp | Motor de inferencia | C/C++ | MIT (segun conocimiento general; no verificado en la información) | Parcial (servidor) | No |
| Ollama | Motor y gestor de modelos | Go (segun conocimiento general) | MIT (segun conocimiento general) | Si | No |
| vLLM | Motor de inferencia de alto rendimiento | Python/C++ | Apache 2.0 (segun conocimiento general) | Si | No |

Nota: los datos de licencia y lenguaje de las alternativas no proceden de la información proporcionada y deben verificarse en sus repositorios. La model card de LexiSuite afirma explícitamente que no es un envoltorio sobre llama.cpp, Ollama, vLLM ni PyTorch, y que se mide frente a llama.cpp y Strata.

## Limitaciones y advertencias

- Licencia `lexisuite-license`: gratuita para uso personal, pero 100 USD/año para uso comercial según el badge de la model card; conviene revisar el fichero LICENSE antes de desplegar en producción.
- Idioma declarado únicamente `en` en los metadatos; el soporte multilingüe no está confirmado.
- Longitud de contexto etiquetada como `long-context` pero sin cifra publicada en la información disponible.
- Las cifras de rendimiento se publican con compilación y fecha junto a cada número; los resultados pueden variar entre versiones (la propia model card indica mejoras del 10-16 % entre `f13f84e` y `d85535a`).
- El proyecto declara 25.915 tests superados, pero no se aportan resultados de benchmarks de modelos concretos en la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada, ya que dependen del modelo GGUF que se ejecute sobre la plataforma.
- El tamaño del repositorio es de 58,4 GB, dominado por las imágenes USB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- La versión actual se etiqueta como "Testing Image 30", lo que sugiere un estado de desarrollo activo y cambios frecuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wa1k3r/LexiSuite
- Página de descargas: https://lexipanel.com/download/
- Wiki del proyecto: https://github.com/W61k3r/LexiSuite-Releases/wiki
- Página de benchmarks: https://github.com/W61k3r/LexiSuite-Releases/wiki/Benchmarks
- Imagen all-in-one con Qwen4-35B-A3B: https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image
- Imagen all-in-one con MedGemma 2 26B-A4B: https://huggingface.co/Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image
- Imagen all-in-one con MedGemma 2 E4B: https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image
- Imagen all-in-one con Inkling-2-Mini: https://huggingface.co/Wa1k3r/Inkling-2-Mini-LexiSuite-AIO-Image
