# trackanything-hkust-loongforge/CatchAnything

## Resumen

CatchAnything es un sistema de seguimiento de objetos en vídeo guiado por lenguaje natural (vision-language tracking) desarrollado por el grupo trackanything-hkust-loongforge. A diferencia de los trackers clásicos, no requiere una bounding box inicial: el usuario describe el objeto con una frase (por ejemplo, "el ciclista con chaqueta amarilla que pasa el autobús") y el sistema lo localiza y lo sigue fotograma a fotograma. El sistema combina dos componentes: un Local Tracker basado en DINOv2 ViT-L/14 con runtime LoRAT, y un Semantic Grounder derivado de nvidia/LocateAnything-3B, un modelo multimodal de 3B parámetros que verifica la identidad del objetivo mediante una memoria jerárquica de observaciones pasadas.

La innovación principal es el mecanismo Catch-Up Replay, que traslada candidatos retrasados del grounder al fotograma actual para que el tracker pueda adoptar la corrección cuando la confianza es baja. El repositorio ocupa 11,6 GB e incluye pesos en safetensors, el checkpoint de inicialización de DINOv2 y configuración del processor. La licencia es compuesta (catchanything-component-licenses) e incluye la restricción no comercial de la licencia de NVIDIA para el grounder, lo que limita su uso en producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: tracker visual DINOv2 ViT-L/14 (LoRAT) + Semantic Grounder MLLM derivado de LocateAnything-3B |
| Parámetros totales | No disponible (el grounder base tiene 3B; el tracker añade DINOv2 ViT-L/14) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | catchanything-component-licenses (incluye restricción no comercial de NVIDIA para el grounder) |
| Formato de pesos | safetensors (grounder), .bin (local_tracker.bin), .pth (DINOv2 ViT-L/14) |

## Arquitectura y entrenamiento

El sistema tiene dos ramas que operan en paralelo. El Local Tracker sigue al objeto en cada fotograma usando DINOv2 ViT-L/14 como backbone y el runtime LoRAT, con cabeceras de predicción entrenadas específicamente para la tarea. El Semantic Grounder, construido sobre nvidia/LocateAnything-3B, recibe la descripción en lenguaje natural y una memoria jerárquica de observaciones pasadas para comprobar la identidad del objetivo. El mecanismo Catch-Up Replay lleva cada candidato retrasado del grounder al fotograma actual, permitiendo al tracker adoptar la corrección cuando detecta baja confianza. La programación del grounding depende de la longitud del vídeo.

El entrenamiento del tracker local utiliza los datasets VastTrack, LaSOT, TNL2K y TNLLT. El Semantic Grounder se deriva de LocateAnything-3B y añade datos de la familia RefCOCO. Según la model card, los modelos se mejoran usando Qwen. No se incluyen datasets, estado del optimizador ni credenciales de entrenamiento en el repositorio.

## Capacidades

- Seguimiento de objetos en vídeo guiado por descripciones en lenguaje natural, sin necesidad de bounding box inicial.
- Localización inicial del objetivo a partir de texto (visual grounding).
- Seguimiento fotograma a fotograma con verificación de identidad mediante memoria jerárquica.
- Corrección de deriva mediante Catch-Up Replay cuando la confianza del tracker cae.
- Procesamiento de vídeo con scheduling adaptativo según la longitud del clip.
- Soporte de dos perfiles de despliegue: un GPU (CatchAnything) y dos GPU con TensorRT (CatchAnything-Accelerate).
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni razonamiento multi-paso; el modelo está especializado en tracking visual.

## Casos de uso

- Análisis de vídeo de vigilancia: localizar y seguir a una persona descrita por atributos ("hombre con mochila roja") sin marcar previamente la caja, útil en revisiones forenses donde no se conoce el fotograma inicial.
- Producción audiovisual y postproducción: seguir a un actor o vehículo descrito por el guion para aplicar máscaras, etiquetas o efectos sin rotoscopia manual.
- Deportes y análisis de movimiento: rastrear a un jugador concreto descrito por equipación o posición a lo largo de un partido para generar estadísticas de trayectoria.
- Robótica y vehículos autónomos en entornos controlados: seguimiento de un objeto o persona descrita por lenguaje para tareas de interacción o evitación.
- Análisis de fauna y vida salvaje: seguir a un animal descrito por características ("el ciervo con astas grandes") en grabaciones de campo.
- Evaluación de datasets de tracking: servir como baseline de investigación en benchmarks como TNL2K, LaSOT o OTB99-Lang para comparar métodos de vision-language tracking.
- Automatización de etiquetado de vídeo: generar trayectorias iniciales que luego se refinan manualmente en pipelines de anotación.

## Benchmarks y rendimiento

Resultados publicados en el paper con inicialización solo por lenguaje y un GPU (porcentajes):

| Métrica | TNL2K | LaSOT | OTB99-Lang | TNLLT | LaSOT-ext | WebUOT | WebUAV |
|---|---:|---:|---:|---:|---:|---:|---:|
| AUC | 58,80 | 63,71 | 65,87 | 56,74 | 43,73 | 46,09 | 37,32 |
| Precision | 63,19 | 68,46 | 87,17 | 67,50 | 47,38 | 44,83 | 46,90 |

La model card advierte de que estas cifras son resultados del paper y que las comprobaciones de la release cubren solo funcionalidad. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- Repositorio de 11,6 GB; el grounder base tiene 3B parámetros y el tracker usa DINOv2 ViT-L/14, por lo que la VRAM de inferencia no está cuantificada en la información disponible.
- Entorno Linux con GPU NVIDIA y driver compatible; Python 3.10.
- Perfil single_gpu (CatchAnything) y perfil de dos GPU con TensorRT (CatchAnything-Accelerate); los motores TensorRT se compilan localmente en el hardware objetivo.
- No se documenta compatibilidad con GPU de consumo ni con CUDA consumer concretas.
- Opciones de despliegue: runtime propio del proyecto (no es ejecutable como pipeline estándar de Transformers); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatchAnything | Tracking guiado por lenguaje (tracker + MLLM) | 3B (grounder) + DINOv2 ViT-L/14 | No disponible | Compuesta, con restricción no comercial | Hugging Face + repo GitHub |
| nvidia/LocateAnything-3B | Visual grounding MLLM (base del grounder) | 3B | No disponible | NVIDIA (no comercial) | Hugging Face |
| Trackers clásicos (SiamFC, etc.) | Tracking visual con bbox inicial | No disponible | No disponible | Variable | Repositorios académicos |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Descripciones ambiguas, oclusiones y objetos similares pueden provocar cambios de identidad del objetivo.
- El modelo puede fallar en la inicialización del tracking.
- La programación del grounding depende de la longitud del vídeo y puede afectar a las predicciones.
- Restricción no comercial de la licencia NVIDIA para el grounder; revisar los avisos de componentes antes de cualquier redistribución.
- Solo soporta inglés en las descripciones.
- No es ejecutable como pipeline estándar de Transformers; requiere el runtime del proyecto y los directorios de pesos juntos.
- Uso autorizado de vídeos: la model card recuerda procesar solo material para el que se tenga permiso.
- Riesgo de alucinación en la identificación semántica del objetivo cuando la descripción es imprecisa.

## Enlaces

- Hugging Face: https://huggingface.co/trackanything-hkust-loongforge/CatchAnything
- Model files (autor): https://huggingface.co/jeffry77/CatchAnything/tree/main
- Paper: https://arxiv.org/abs/2612.09833
- Código de inferencia: https://github.com/Jeffry-wen/CatchAnything
- Página del proyecto y demos: https://jeffry-wen.github.io/CatchAnything/
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Licencia del grounder: https://huggingface.co/jeffry77/CatchAnything/blob/main/semantic_grounder/LICENSE
- Avisos de componentes: https://huggingface.co/jeffry77/CatchAnything/blob/main/LICENSE
- Guía de instalación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INSTALL.md
- Guía de inferencia: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INFERENCE.md
- Protocolos de evaluación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/DATASETS.md
