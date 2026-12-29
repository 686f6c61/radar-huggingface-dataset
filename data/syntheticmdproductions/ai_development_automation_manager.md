# SyntheticMDProductions/AI_Development_Automation_Manager

## Resumen

ADAM (AI Development and Automation Manager) es una aplicación de escritorio para Windows que centraliza flujos de trabajo de experimentación con IA: preparación y revisión de datasets, definición de planes de entrenamiento, generación de muestras y seguimiento histórico de experimentos. Está desarrollada por SyntheticMDProductions y se distribuye como código fuente abierto bajo licencia MIT dentro de un repositorio de Hugging Face. No es un modelo de lenguaje con pesos: es una herramienta de automatización que integra modelos y entrenadores externos locales.

La aplicación está construida con PySide6 y combina espacios de trabajo declarados (Command center, Training Studio, Video LoRA, Model Intelligence, entre otros) con integraciones opcionales como Ollama para chat local, Chrome para recolección de imágenes y FFmpeg para vídeo. Incluye adaptadores experimentales propios como PixelRow, INRFlow y Neural Cellular Automata, además de conectores para DDPM, Flow Matching, SDXL LoRA y vídeo LoRA (Wan 2.1 T2V 1.3B a través de LoRAVideoTrainer/Musubi). El repositorio ocupa aproximadamente 0,4 GB y no contiene pesos entrenados ni datasets.

Su relevancia actual radica en que ofrece un punto único de control local para experimentar con arquitecturas generativas sin depender de servicios en la nube, aunque el propio autor advierte que las arquitecturas experimentales no realizan afirmaciones de calidad de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de escritorio (PySide6) con plugins y adaptadores a modelos externos; incluye modelos experimentales propios (PixelRow, INRFlow, Neural Cellular Automata) |
| Parametros totales | no disponible (no es un modelo único de pesos; los entrenadores y modelos se conectan externamente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene código fuente; los pesos se aportan aparte) |

## Arquitectura y entrenamiento

No existe un modelo base entrenado por el autor que pueda describirse con tokens, dataset o técnicas de alineación. La arquitectura relevante es la de la aplicación: un gestor de herramientas con plugins declarados, trabajos en segundo plano, previsualizaciones en vivo y adaptadores hacia proyectos externos. Los adaptadores reales son los de Dataset Collector, DDPM Trainer y Local SDXL LoRA Trainer; la preparación de datasets y el captioning de demostración quedan marcados como herramientas de demo. Entre las arquitecturas experimentales incluidas están PixelRow (generación fila a fila de arriba abajo), INRFlow (modelo de flujo de coordenada a RGB sin compresor de imagen preentrenado), Neural Cellular Automata (crecimiento de imagen a partir de una semilla) y Oasis (modelo de mundo condicionado por acciones, con flujos temporales en latente y en píxeles).

El soporte de vídeo se centra en LoRA de vídeo: preparación de clips para Wan 2.1 T2V 1.3B, sugerencias de referencia de personaje, borradores de caption revisados, entrenamiento y generación a través de un entorno LoRAVideoTrainer/Musubi conectado. No se documentan datos de entrenamiento, composición de datasets, RLHF ni DPO, ni cifras de tokens.

## Capacidades

- Chat local opcional mediante Ollama y planificación de flujos de trabajo asistida por modelo.
- Gestión de datasets: navegación, captioning, decisiones de conservación o rechazo, propuestas EVE y exclusiones recuperables.
- Revisión de checkpoints y recetas de entrenamiento en Training Studio y Dataset Lab.
- Simulación de Training Studio y asesoramiento sobre SDXL LoRA según el propio registro de cambios.
- Registro de trabajos e historial: aprobación, planificación, progreso, pausas, cancelación, reintentos y registros persistentes.
- Generaciones reproducibles por lotes de imagen, con ajustes guardados e historial.
- Vídeo LoRA con Wan 2.1 T2V 1.3B: preparación de clips, borradores de caption y generación de vídeo.
- Herramientas de audio y Foley, además de herramientas de voz opcionales en la versión del 28 de diciembre de 2026.
- Soporte de workers de Colab.
- Reproductor Oasis para modelos de mundo condicionados por acciones compatibles.
- Telemetría de hardware y acceso remoto autenticado opcional desactivado por defecto.
- Complementos personalizados y conexión de carpetas de herramientas externas.
- Integraciones opcionales dependientes de terceros (Chrome para imágenes, FFmpeg para vídeo, Ollama para chat).

## Casos de uso

- Orquestación local de experimentos generativos: el gestor unifica estado, historial y trabajos en segundo plano, de modo que un equipo puede lanzar y comparar ejecuciones de DDPM, Flow Matching y SDXL LoRA sin salir del escritorio.
- Preparación y revisión de datasets supervisados por el usuario: la combinación de captioning, decisiones de conservación o rechazo y exclusiones recuperables permite auditar el dataset antes de entrenar, algo crítico cuando se ilustra con datos propios sensibles.
- Entrenamiento de LoRA de imagen en local: los adaptadores reales de Local SDXL LoRA Trainer y DDPM Trainer lanzan el entrenamiento desde el mismo entorno, dejando los pesos en la propia máquina sin servicios en la nube.
- Producción de clips para LoRA de vídeo: la preparación específica de clips Wan 2.1 T2V 1.3B, con sugerencias de personaje y caption revisados, sirve para construir datasets de vídeo reiterables entre experimentos.
- Seguimiento de experimentos para toma de decisiones: Model Intelligence compara evidencias de entrenamiento y generación y propone experimentos de seguimiento, útil para investigar qué hiperparámetros o datos explican las diferencias entre ejecuciones.
- Exploración de arquitecturas de generación: PixelRow, INRFlow, Neural Cellular Automata y Oasis permiten pruebas locales de ideas de generación con resultados reproducibles y sin afirmaciones de calidad.
- Automatización de escritorio con plugins propios: en Settings se pueden declarar herramientas y conectar carpetas de proyectos externos, lo que convierte a ADAM en un gestor para pipelines internos del laboratorio.
- Acceso remoto autenticado optativo: con Remote habilitado explícitamente, un investigador puede consultar el estado de trabajos y telemetría desde otro dispositivo sin exponer el entorno por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que las arquitecturas experimentales son para exploración local y no realizan afirmaciones de calidad de benchmark. Las animaciones del field guide explican mecanismos y no son inferencia de modelo ni benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para ADAM en sí; depende de los modelos y entrenadores conectados externamente.
- GPU recomendadas: no disponible; el autor solo recomienda elegir una build de PyTorch compatible con CUDA para entrenamiento en GPU según el hardware.
- Compatibilidad con GPU de consumo: dependiente del entrenador conectado (DDPM, SDXL LoRA, Wan 2.1 T2V 1.3B mediante Musubi); no se graba una lista de GPUs soportadas.
- Sistema y entorno: Windows con Python 3.10+, PySide6 y `requirements.txt` instalado antes de ejecutar `Launch ADAM.bat`.
- Opciones de despliegue: aplicación local; Ollama opcional para chat; Chrome para el colector de imágenes; FFmpeg para recolección y división de vídeo; workers de Colab opcionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es un modelo con parámetros comparables directamente; si se toma como herramienta de orquestación local de experimentos, no se incluyen modelos comparables en la información disponible.

| Herramienta | Qué cubre | Licencia | Disponibilidad en la info |
|---|---|---|---|
| ADAM (SyntheticMDProductions) | Gestión de datasets, entrenamiento LoRA de imagen y vídeo, historial y comparación de experimentos, Ollama opcional | MIT | Repositorio en Hugging Face (0 descargas, 2 likes) |
| Alternativas de entorno (W&B, MLflow, ComfyUI o Diffusers) | Conocidas como referencia general, sin datos aportados en esta ficha | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye modelos entrenados, LoRAs, generaciones, decodificadores de previsualización ni entradas de replay Spatial Native; deben aportarse por el usuario.
- La preparación de datasets, el captioning y los marcadores de previsualización siguen marcados como herramientas de demo; no sustituyen a adaptadores reales.
- Spatial Native es experimental y no funciona de fábrica, ya que requiere archivos piloto externos.
- El release inicia con conexiones de herramientas vacías y acceso remoto desactivado; el acceso remoto requiere habilitación explícita.
- Las integraciones opcionales (Ollama, Chrome, FFmpeg, Colab, entrenadores) requieren software y descargas adicionales, con sus propias dependencias.
- Posibles alucinaciones y sesgos: no se documenta evaluación de calidad o sesgos de los modelos generativos subyacentes, y el autor no ofrece afirmaciones de calidad de las arquitecturas experimentales.
- Licencia MIT: permite uso comercial del código; las licencias de los modelos y entrenadores conectados externamente son responsabilidad del usuario y no vienen documentadas.
- Requiere Windows y Python 3.10+; el entorno de inferencia y entrenamiento depende por completo del proyecto externo conectado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SyntheticMDProductions/AI_Development_Automation_Manager
- Field guide interactivo: https://huggingface.co/spaces/SyntheticMDProductions/ADAM-Field-Guide
- Descarga del HTML standalone del field guide: https://huggingface.co/SyntheticMDProductions/AI_Development_Automation_Manager/resolve/main/docs/field-guide/adam-field-guide.html?download=true
- Mapa visual: docs/field-guide/adam-map.png (dentro del repositorio)
- Descarga completa del código fuente (2026-12-28): https://huggingface.co/SyntheticMDProductions/AI_Development_Automation_Manager/resolve/main/ADAM-source-2026-12-28.zip?download=true
- Notas de versión: docs/releases/2026-12-28.md
- Integración Oasis: docs/oasis_integration.md
- Integración INRFlow: docs/inrflow_integration.md
- Paper asociado en la etiqueta del repositorio: arxiv:2412.03791
