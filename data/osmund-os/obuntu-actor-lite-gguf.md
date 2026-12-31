# osmund-os/obuntu-actor-lite-GGUF

## Resumen

OSmund Actor Lite es un modelo derivado de Qwen/Qwen3-0.6B afinado para actuar como agente de escritorio (computer-use) sobre Linux. Lo desarrolla osmund-os (antes Obuntu) y se distribuye en formato GGUF cuantizado pensado para ejecutarse íntegramente en CPU, sin VRAM. Su función es recibir el árbol de accesibilidad (AT-SPI2) o el DOM de un navegador vía CDP y emitir una única acción JSON compacta por paso, referida a identificadores semánticos de elementos (`b1`, `e4`, `t2`) o a ajustes del sistema operativo.

El modelo no emplea codificador visual: opera sobre la representación textual del árbol de accesibilidad, lo que reduce drásticamente el coste computacional frente a los agentes de escritorio basados en visión. Con 540.147.712 parámetros totales de pesos y un archivo cuantizado Q4_K_M de 332 MiB, está orientado a portátiles y máquinas con poca RAM y sin GPU dedicada.

Es relevante ahora porque propone un patrón de agentes de escritorio totalmente abierto: código y recetas en GitHub, dataset sintético de intenciones publicado en Hugging Face (osmund-os/obuntu-intents-v1) y licencia Apache-2.0, además de compatibilidad con endpoints y llama.cpp. La información pública disponible es escasa (199 descargas, 0 likes, sin ficha de benchmark más allá de una prueba propia de 84 elementos), por lo que esta ficha marca explícitamente qué datos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-0.6B (afinado para acciones JSON); detalles de capas y atención no disponibles |
| Parametros totales | 540.147.712 (metadatos del Hub sobre los pesos; el modelo base declara 0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el archivo de referencia es Q4_K_M (332 MiB); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en); el autor indica vocabulario "podado" para inglés con 97k tokens de vocabulario |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (Apache-2.0) y se ajusta para emitir un objeto JSON de acción por paso sobre un árbol de accesibilidad de escritorio: identificadores semánticos AT-SPI2 / CDP (por ejemplo `b1`, `e4`, `t2`) y acciones de configuración del sistema operativo. El autor no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Sí declara el uso del dataset sintético osmund-os/obuntu-intents-v1 como material de entrenamiento y la publicación de recetas y código en el repositorio osmund-os/obuntu-ai.

Como innovación técnica destacable, el agente evita por completo la codificación visual y la inferencia en GPU: la interfaz con el escritorio es el árbol de accesibilidad textual, y las salidas se limitan a JSON compacto y analizable (el autor reporta 0 salidas JSON mal formadas en su evaluación). También se señala que el vocabulario está podado para inglés (97k tokens), lo que reduce el tamaño del modelo y penaliza otros idiomas.

## Capacidades

- Generación de acciones de escritorio en formato JSON compacto, una por paso, referidas a elementos del árbol de accesibilidad (AT-SPI2) o al DOM de navegador vía CDP.
- Identificación semántica de controles mediante identificadores (`b1`, `e4`, `t2`) sin visión por computador.
- Ejecución de ajustes del sistema operativo mediante acciones dedicadas.
- Operación en CPU únicamente (0 MB de VRAM declarados) con llama.cpp.
- Flujos de varios pasos: al emitir una acción por turno, el bucle del agente reinyecta el estado del árbol y continúa.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Etiquetas `conversational` y `computer-use` en la ficha del Hub.
- Idioma: inglés; no se declara soporte multilingüe.
- Modo "thinking" o etiquetas think: no disponible/no declarado en la información disponible.
- Tool calling genérico, visión, audio y matemáticas: no disponibles/no declarados; el modelo está especializado en acciones de escritorio.

## Casos de uso

- Automatización de pruebas de interfaz en Linux: el modelo selecciona controles del árbol AT-SPI2 para ejecutar secuencias de clics y escritura en un entorno de CI sin GPU, reduciendo el coste frente a agentes basados en visión.
- Asistentes de accesibilidad para portátiles sin GPU: control por voz o texto de aplicaciones GTK/Qt y del escritorio, con la ventaja de operar sobre la misma información que usan los lectores de pantalla (AT-SPI2).
- Agentes de navegación web en entornos con recursos limitados: usando el DOM extraído vía CDP, el modelo emite identificadores de elementos para rellenar formularios o navegar por menús en servidores modestos.
- Automatización de tareas administrativas repetitivas en máquinas de oficina o kioscos: activar ajustes del sistema, cambiar preferencias y abrir o cerrar aplicaciones mediante acciones JSON reproducibles.
- Despliegue en contenedores CPU-only: con 332 MiB en Q4_K_M y llama.cpp, puede incrustarse en imágenes Docker pequeñas en infraestructura sin aceleradores, por ejemplo en pipelines de RPA en la nube.
- Evaluación e investigación de agentes de escritorio: como referencia abierta (código, dataset sintético y pesos) para estudiar la robustez de la selección de elementos a partir de árboles de accesibilidad.
- Prototipado de agentes locales en portátiles con poca RAM: permite probar bucles de acción sobre escritorio en equipos de 4-8 GB de RAM sin depender de servicios externos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Precisión sobre elementos públicos del árbol de accesibilidad (n=84) | 100,0% de precisión | CPU-only, 0 MB VRAM; métrica reportada por el autor |
| Salidas JSON mal formadas (misma prueba) | 0 | CPU-only |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El dato de 100% procede únicamente de la model card del autor y no se ha contrastado con evaluaciones independientes.

## Requisitos de hardware

- VRAM: 0 MB en el archivo Q4_K_M; inferencia íntegra en CPU.
- Espacio en disco/RAM: el archivo pesa 332 MiB (tamaño del repositorio 0,3 GB); se necesita RAM adicional para la ejecución de llama.cpp y el contexto, no especificada.
- GPU recomendadas: ninguna; el modelo está diseñado para CPU. No se declaran requisitos de A100, H100 ni RTX.
- GPUs de consumo: cabe en cualquier equipamiento al no requerir GPU; incluso se prevé su uso en portátiles y máquinas de baja RAM.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (por ejemplo, Ollama si el archivo es compatible), además de endpoints compatibles según las etiquetas del Hub. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Comentario |
|---|---|---|---|---|---|
| osmund-os/obuntu-actor-lite-GGUF | 540.147.712 | No disponible | Actor de escritorio por árbol de accesibilidad, GGUF CPU-only | Apache-2.0 | Especializado en acciones JSON sobre AT-SPI2/CDP |
| Qwen/Qwen3-0.6B | 0.6B | No disponible | Modelo de lenguaje general | Apache-2.0 | Modelo base; sin especialización en acciones de escritorio |
| Agentes de escritorio con visión (familia general, p. ej. basados en modelos VLM pequeños) | Variable | Variable | Selección de elementos a partir de capturas de pantalla | Variable | Requieren GPU/VRAM y codificador visual; no disponibles datos concretos en esta búsqueda |

No se dispone de comparativas cuantitativas con alternativas en la información proporcionada; la única métrica publicada corresponde al propio modelo.

## Limitaciones y advertencias

- Datos muy limitados: la única evaluación publicada se basa en 84 elementos del árbol de accesibilidad, una muestra pequeña; no hay benchmarks independientes ni resultados en tareas de varios pasos.
- El modelo es solo para inglés (vocabulario podado a 97k); no se declara soporte de otros idiomas.
- No dispone de visión: no puede operar sobre interfaces cuyo estado no sea accesible por AT-SPI2 ni por DOM/CDP (por ejemplo, juegos, aplicaciones propietarias o canvas).
- Riesgo de alucinación: al generar acciones JSON, podría referenciar identificadores inexistentes o ejecutar acciones no deseadas; se requiere validación en el bucle del agente antes de aplicar cada acción.
- Longitud de contexto no disponible: el número de pasos o el tamaño del árbol de accesibilidad admisible no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con obligaciones de atribución y aviso de licencia; las condiciones del modelo base Qwen/Qwen3-0.6B son compatibles (también Apache-2.0).
- Advertencia de nomenclatura: el proyecto se denominó antes "Obuntu" y los nombres de archivo conservan el nombre antiguo; los enlaces y nombres deben verificarse antes de su uso en automatizaciones.
- Modelo con 0 likes y 199 descargas en el momento de la consulta: la comunidad de usuarios es mínima, por lo que el soporte y la validación externa son escasos.
- Independencia de versión: la ficha se ha actualizado el 31 de diciembre de 2026, creada el 25 de diciembre de 2026; puede haber cambios posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/osmund-os/obuntu-actor-lite-GGUF
- Repositorio de código y recetas: https://github.com/osmund-os/obuntu-ai
- Dataset de entrenamiento sintético: https://huggingface.co/datasets/osmund-os/obuntu-intents-v1
- Sitio del proyecto: https://osmund.uk
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
