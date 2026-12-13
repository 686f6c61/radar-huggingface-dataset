# SyntheticMDProductions/AI_Development_Automation_Manager

## Resumen

ADAM (AI Development and Automation Manager) es una aplicación de escritorio para Windows, construida con PySide6, que actúa como centro de mando local para experimentos de IA. No es un modelo de lenguaje con pesos publicados: el repositorio contiene el código fuente de la aplicación y sus adaptadores, mientras que los pesos de los modelos, los datasets personales y los proyectos de entrenamiento externos los aporta el usuario. Su función es orquestar el ciclo completo de un experimento: describir una idea, preparar y revisar un dataset, aprobar un plan de entrenamiento, generar muestras y consultar el historial para decidir el siguiente paso.

La aplicación integra espacios de trabajo para gestión de datasets y subtitulado, entrenamiento LoRA (incluido un espacio dedicado a vídeo con Wan 2.1 T2V 1.3B), seguimiento de trabajos con aprobación y reanudación, generación reproducible de imágenes, comparación de experimentos y un reproductor para modelos de mundo condicionados por acciones. Además incorpora arquitecturas experimentales propias —PixelRow, INRFlow y autómatas celulares neuronales— que el autor marca explícitamente como exploratorias y sin pretensiones de calidad de benchmark.

La relevancia del proyecto es de herramienta, no de modelo: cubre la capa de automatización y trazabilidad que suele quedar fuera de los repositorios de pesos, con 322 tests distribuidos en 33 módulos en la release del 1 de octubre de 2026. Está publicado bajo licencia MIT y su tamaño de repositorio es de 0,4 GB, correspondiente a código, documentación y recursos, no a pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de escritorio (Python 3.10+, PySide6) con adaptadores a entrenadores y generadores externos; arquitecturas experimentales integradas: PixelRow (generación fila a fila), INRFlow (flow de coordenadas a RGB sin compresor de imagen preentrenado), autómatas celulares neuronales y Oasis (modelo de mundo condicionado por acciones) |
| Parametros totales | no disponible (el repositorio no distribuye pesos de modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible; el repositorio contiene código fuente (ZIP `ADAM-source-2026-10-01.zip`), documentación y recursos gráficos |

## Arquitectura y entrenamiento

ADAM no entrena un modelo propio de forma nativa: es una capa de orquestación que conecta proyectos de entrenamiento locales mediante adaptadores. Los adaptadores declarados cubren DDPM, Flow Matching regular, LoRA sobre SDXL y LoRA de vídeo sobre Wan 2.1 T2V 1.3B, este último a través de un entorno LoRAVideoTrainer/Musubi. La aplicación no copia ni modifica los proyectos externos: solo almacena la ruta, escanea puntos de entrada probables y ejecuta los trabajos con aprobación previa del usuario. Los adaptadores conectados de Dataset Collector, entrenador DDPM y Local SDXL LoRA Trainer usan implementaciones reales y, según la model card, nunca recurren a entrenamiento simulado.

Las arquitecturas propias incluidas son experimentales. PixelRow genera imágenes de arriba abajo, una fila cada vez; INRFlow aprende un flow de coordenadas a RGB sin depender de un compresor de imagen preentrenado; los autómatas celulares neuronales aprenden el crecimiento de una imagen a partir de una semilla viva; y Oasis es un modelo de mundo condicionado por acciones con flujos latentes temporales y de píxeles temporales. La model card no publica número de tokens de entrenamiento, composición del dataset ni detalles de RLHF o DPO, y declara explícitamente que las animaciones de la guía explican mecanismos, no inferencia ni calidad de modelo.

## Capacidades

- Planificación de flujos de trabajo validados a partir de una descripción en lenguaje natural, con aprobación humana antes de ejecutar.
- Chat local opcional mediante Ollama, usado también para planificación asistida por modelo.
- Gestión de datasets: navegación, subtitulado, decisiones de conservar o rechazar, propuestas EVE, exclusiones recuperables y revisión de checkpoints.
- Entrenamiento LoRA para imagen (DDPM, Flow Matching, SDXL) y para vídeo (Wan 2.1 T2V 1.3B), con preparación de clips, sugerencias de referencia de personaje y borradores de subtítulos revisados.
- Programación y control de trabajos: aprobación, progreso, previsualizaciones en vivo, pausa, cancelación, reintento y registros persistentes.
- Generación reproducible de imágenes en lotes con ajustes guardados e historial, además de vídeos showcase DDPM/Flow en MP4.
- Seguimiento de experimentos y comparación de ejecuciones con sugerencias de experimentos de seguimiento.
- Reproductor Oasis para inferencia jugable de modelos de mundo compatibles.
- Sistema de plugins de modelo y herramientas declaradas, con carpetas de herramientas conectables.
- Acceso remoto opcional con token de autenticación para navegar datasets, editar subtítulos y enviar trabajo desde otros dispositivos.
- Telemetría de hardware y comprobación de dependencias en el lanzador.
- No se documentan capacidades de tool calling genérico, agentes multi-paso sobre APIs externas ni soporte multilingüe del propio software.

## Casos de uso

- Puesta a punto de LoRA de imagen en local: el usuario conecta su entrenador SDXL o DDPM, ADAM prepara el dataset, revisa subtítulos y lanza el entrenamiento con aprobación explícita, manteniendo el historial de recetas para reproducir configuraciones que funcionaron.
- Entrenamiento de LoRA de vídeo con Wan 2.1 T2V 1.3B: el espacio de trabajo dedicado prepara clips, sugiere referencias de personaje y genera borradores de subtítulos antes de entrenar, lo que reduce el trabajo manual en datasets de vídeo.
- Curaduría de datasets a escala media: las decisiones de conservar o rechazar, las exclusiones recuperables y la revisión de checkpoints permiten auditar qué ejemplos entraron en cada versión del dataset sin perder trazabilidad.
- Comparación de experimentos: tras varias ejecuciones, el módulo de Model Intelligence reúne evidencia de entrenamiento y generación, compara ejecuciones y propone el siguiente experimento, útil para equipos pequeños que no tienen un sistema de tracking dedicado.
- Automatización de generación de imágenes por lotes: lotes reproducibles con ajustes guardados e historial permiten repetir una misma configuración para evaluar cambios de checkpoint o de dataset de forma controlada.
- Exploración de arquitecturas generativas alternativas: PixelRow, INRFlow y los autómatas celulares neuronales sirven para experimentar con paradigmas de generación distintos del difusión estándar en un entorno con previsualización e historial.
- Revisión remota de datasets: con el acceso remoto habilitado y un token, un colaborador puede navegar el dataset, editar subtítulos y enviar trabajo desde otro dispositivo, lo que facilita la revisión distribuida.
- Investigación sobre modelos de mundo: el reproductor Oasis permite inferencia interactiva con modelos de mundo condicionados por acciones, útil para prototipar entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las arquitecturas experimentales son para exploración local y que esta release no hace afirmaciones de calidad de benchmark. El único dato de validación es de ingeniería: 322 tests superados en 33 módulos en la release del 1 de octubre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente de los modelos y entrenadores externos conectados (por ejemplo, SDXL LoRA o Wan 2.1 T2V 1.3B).
- GPU recomendadas: no disponible en la model card; se indica únicamente que debe elegirse una build de PyTorch compatible con CUDA según el hardware para entrenamiento en GPU.
- GPU de consumo: no se especifica compatibilidad; la viabilidad depende del entrenador externo y del modelo conectado.
- Sistema operativo: Windows, con Python 3.10 o superior.
- Opciones de despliegue: ejecución local con `python main.py` o `Launch ADAM.bat`; Ollama es opcional para chat local y planificación asistida; Chrome es necesario para el recolector de imágenes visible y FFmpeg para recolección y división de vídeo.
- Latencia y throughput: no disponibles.
- Almacenamiento: estado local en `data/`, `logs/` y `config/settings.json`; los proyectos de entrenamiento externos conservan sus propias dependencias y pesos.

## Comparativa con modelos similares

| Herramienta | Tipo | Pesos incluidos | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| ADAM | Aplicación de escritorio de orquestación | No | no aplica | MIT | Enfocada en flujos locales de dataset, LoRA y experimentos, con arquitecturas experimentales propias |
| Kohya_ss / sd-scripts | Suite de scripts de entrenamiento | No | no aplica | MIT | Referencia en entrenamiento LoRA de difusión; sin capa de gestión de experimentos ni reproductor de modelos de mundo |
| ComfyUI | Interfaz de grafos de generación | No | no aplica | GPL-3.0 | Muy orientada a pipelines de inferencia; no cubre aprobación de trabajos ni curaduría de datasets |
| Axolotl | Framework de fine-tuning | No | no aplica | Apache-2.0 | Centrado en fine-tuning de LLM; no aborda vídeo LoRA ni generación de imágenes |

No se dispone de datos de rendimiento comparables entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: no puede evaluarse como modelo de lenguaje ni compararse en MMLU, HumanEval o GSM8K.
- Las arquitecturas PixelRow, INRFlow, autómatas celulares neuronales y Oasis son experimentales y el autor no reclama calidad de benchmark.
- Las herramientas de preparación de datasets, subtitulado y previsualización marcadas como demo no deben tratarse como producción.
- El acceso remoto está deshabilitado por defecto y solo debe activarse en dispositivos de confianza; un token comprometido permite navegar datasets, editar subtítulos y enviar trabajo, y la opción de controles remotos de trabajos permite además confirmar, detener y reintentar ejecuciones.
- Dependencia de proyectos externos: la aplicación no instala automáticamente las dependencias de los entrenadores conectados; cada herramienta debe configurarse por separado.
- Requiere Windows y Python 3.10+; no se documenta soporte para Linux o macOS.
- Riesgo de alucinación en las propuestas de planificación asistida por modelo (Ollama) y en las sugerencias de experimentos: requieren validación humana, que es precisamente el paso de aprobación que impone el flujo.
- No se documentan sesgos, cobertura idiomática ni comportamiento multilingüe del software.
- La licencia MIT permite uso comercial del código, pero los modelos y datasets conectados por el usuario quedan sujetos a sus propias licencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SyntheticMDProductions/AI_Development_Automation_Manager
- Guía interactiva (Space): https://huggingface.co/spaces/SyntheticMDProductions/ADAM-Field-Guide
- Guía HTML descargable: https://huggingface.co/SyntheticMDProductions/AI_Development_Automation_Manager/resolve/main/docs/field-guide/adam-field-guide.html?download=true
- Código fuente en ZIP: https://huggingface.co/SyntheticMDProductions/AI_Development_Automation_Manager/resolve/main/ADAM-source-2026-10-01.zip?download=true
- Notas de release: docs/releases/2026-10-01.md
- Documentación de integración de Oasis: docs/oasis_integration.md
- Documentación de integración de INRFlow: docs/inrflow_integration.md
- Paper referenciado en los tags: arXiv:2412.03791
