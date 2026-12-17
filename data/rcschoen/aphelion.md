# rcschoen/Aphelion

## Resumen

Aphelion es una aplicación de escritorio de código abierto (licencia Apache 2.0) desarrollada por el usuario rcschoen que actúa como asistente de IA local con capacidad de comprensión de pantalla. Su función es capturar la pantalla del usuario mediante un atajo de teclado (Ctrl+Shift+Space), permitir preguntas en lenguaje natural sobre el contenido visible y responder mediante un modelo de visión-lenguaje (VLM) que se ejecuta íntegramente en la máquina del usuario, sin enviar datos a servidores externos.

El proyecto no distribuye pesos propios, sino que actúa como orquestador de modelos VLM de terceros: el usuario selecciona un preset (`fast` con SmolVLM-500M, `balanced` con Qwen2-VL-2B o `smart` con Qwen3-VL-4B) y la aplicación descarga el modelo correspondiente. La relevancia radica en su enfoque de privacidad por diseño y en la integración de modelos pequeños (desde 256M hasta 4B parámetros) en un flujo de escritorio accesible mediante un HUD flotante.

La ficha describe el proyecto Aphelion como repositorio de Hugging Face; las especificaciones del modelo subyacente dependen del preset elegido, por lo que los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (depende del VLM seleccionado: SmolVLM, Qwen2-VL o Qwen3-VL) |
| Parametros totales | No disponible (presets: 256M, 500M, 2B, 4B segun el modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la hoja de ruta menciona cuantizacion como trabajo futuro) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (los pesos se descargan desde los repositorios de los modelos base) |

## Arquitectura y entrenamiento

Aphelion no es un modelo entrenado, sino una aplicación de escritorio que envuelve modelos de visión-lenguaje de terceros. La arquitectura efectiva corresponde al VLM seleccionado mediante la variable `MODEL_CHOICE` en `app.py`: SmolVLM-500M (preset `fast`), Qwen2-VL-2B (preset `balanced`) o Qwen3-VL-4B (preset `smart`, seleccionado por defecto si hay GPU compatible). No se ha publicado información sobre datos de entrenamiento, número de tokens, composición de datasets ni técnicas de alineación (RLHF/DPO) específicas de Aphelion, ya que estos detalles pertenecen a los modelos base.

El componente técnico distintivo es el flujo de captura e inferencia: la aplicación captura la pantalla del monitor donde está el cursor (`CAPTURE_MODE = "cursor"`), la presenta en un HUD y la envía al VLM junto con la pregunta del usuario. El autor realizó una evaluación comparativa de tres modelos pequeños sobre 90 preguntas extraídas de tres conjuntos públicos (ScreenQA, DocVQA y ChartQA), cuyos resultados se recogen en la sección de benchmarks. La hoja de ruta prevé añadir un búfer rodante de pantalla (aproximadamente 10 segundos de fotogramas) y preguntas por voz con Whisper.

## Capacidades

- Comprensión de pantalla: análisis de capturas de aplicaciones, documentos, gráficos, mensajes de error, tareas escolares y contenido de juegos.
- Preguntas y respuestas en lenguaje natural sobre la instantánea capturada.
- Conversaciones de seguimiento sobre la misma captura (sin memoria entre capturas distintas).
- Selección configurable de modelo según equilibrio entre velocidad y calidad (`fast`, `balanced`, `smart`).
- Ejecución 100% local sin envío de datos a la nube.
- Atajo global de teclado (Ctrl+Shift+Space) para captura instantánea desde cualquier aplicación.
- HUD flotante que puede fijarse en un monitor secundario.
- Soporte de GPU (con nota específica para ROCm en tarjetas AMD bajo Windows).
- Capacidades multilingües: no disponibles (dependen del VLM base).

## Casos de uso

- Resolución de errores en desarrollo: el usuario captura un mensaje de error o traza de pila visible en pantalla y pregunta al modelo por su causa o posible solución, sin salir del entorno de trabajo.
- Comprensión de documentos técnicos: captura de una tabla, diagrama o fragmento de documentación para obtener una explicación o resumen inmediato con DocVQA como referencia de rendimiento (90% de acierto con Qwen2-VL-2B).
- Interpretación de gráficos y métricas: análisis de gráficas de dashboards o informes mediante captura, apoyado en el 60% de acierto en ChartQA con Qwen2-VL-2B.
- Apoyo al estudio: captura de ejercicios o enunciados para obtener explicaciones paso a paso sin compartir contenido académico con servicios externos.
- Asistencia en compras o comparación visual: captura de fichas de producto o tablas comparativas para extraer características y diferencias.
- Soporte en aplicaciones de escritorio: interpretación de interfaces, menús o cuadros de diálogo de software mediante el modelo `smart` (Qwen3-VL-4B) cuando hay GPU disponible.
- Flujos con privacidad estricta: entornos donde el contenido en pantalla no puede salir del equipo (datos médicos, legales o corporativos), gracias a la inferencia local.

## Benchmarks y rendimiento

El autor publicó una evaluación sobre 90 preguntas procedentes de ScreenQA (pantallas de aplicaciones), DocVQA (documentos) y ChartQA (gráficos):

| Modelo | Global | Gráficos | Documentos | Pantallas de app |
|---|---|---|---|---|
| Qwen2-VL-2B | 77% | 60% | 90% | 80% |
| SmolVLM-500M | 49% | 33% | 67% | 47% |
| SmolVLM-256M | 31% | 33% | 53% | 7% |

Qwen2-VL-2B obtuvo el mejor resultado en todas las categorías. Qwen3-VL-4B, seleccionado por defecto con GPU compatible, no formó parte de esta evaluación y su rendimiento está pendiente de medir. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que la descarga inicial del modelo ocupa desde unos cientos de MB hasta unos pocos GB según el preset elegido.
- GPU recomendadas: no se especifican modelos concretos; la aplicación selecciona Qwen3-VL-4B por defecto cuando detecta una GPU compatible.
- Compatibilidad con GPU de consumo: previsiblemente sí para los presets pequeños (256M–2B), aunque no se detallan modelos concretos como RTX 4090 o similares.
- En CPU: funcional pero más lento, según las limitaciones declaradas por el autor.
- Opciones de despliegue: aplicación propia (`python app.py` o `Launch_Aphelion.bat` en Windows); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Nota para AMD: en Windows, la instalación estándar de PyTorch es solo CPU; las tarjetas Radeon requieren PyTorch con ROCm (Python 3.12) desde repo.radeon.com.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Aphelion | Qwen2-VL-2B (base) | SmolVLM-500M (base) |
|---|---|---|---|
| Tipo | Aplicación de escritorio | Modelo VLM | Modelo VLM |
| Parámetros | No aplica (orquesta modelos) | 2B | 500M |
| Contexto | No disponible | No disponible en la información | No disponible en la información |
| Rendimiento (90 preguntas) | No evaluado como tal | 77% global | 49% global |
| Licencia | Apache 2.0 | No disponible en la información | No disponible en la información |
| Disponibilidad | Repositorio Hugging Face (0 descargas) | Repositorio público | Repositorio público |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Los modelos pequeños pueden leer incorrectamente texto de tamaño reducido.
- No existe memoria entre capturas distintas: cada instantánea se procesa de forma aislada.
- El rendimiento en CPU es más lento que en GPU.
- La evaluación comparativa se limita a 90 preguntas y tres conjuntos de datos; Qwen3-VL-4B no está evaluado.
- El proyecto se describe como un MVP; las funcionalidades de voz y búfer rodante están en la hoja de ruta y no implementadas.
- No se especifican sesgos conocidos ni riesgos de alucinación más allá de la advertencia general sobre modelos pequeños.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base descargados deben verificarse por separado.
- En Windows con GPU AMD es necesaria una instalación manual de PyTorch con ROCm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/rcschoen/Aphelion
- Notebook de evaluación (Colab): mencionado en la model card como enlace en la submission, URL no disponible en la información proporcionada.
- Documentación de AMD para PyTorch en Radeon: https://repo.radeon.com (referenciado en la model card; documentación oficial de AMD "Install PyTorch for Radeon GPUs").
