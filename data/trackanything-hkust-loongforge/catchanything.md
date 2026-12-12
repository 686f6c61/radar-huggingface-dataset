# trackanything-hkust-loongforge/CatchAnything

## Resumen

CatchAnything es un sistema de seguimiento de objetos en vídeo guiado por lenguaje natural (vision-language tracking) desarrollado por el grupo trackanything-hkust-loongforge, vinculado a la Universidad de Ciencia y Tecnología de Hong Kong (HKUST) y a LoongForge. El modelo resuelve un problema concreto: localizar y seguir un objeto descrito mediante texto libre (por ejemplo, "el ciclista con chaqueta amarilla que adelanta al autobús") sin necesidad de proporcionar una caja delimitadora inicial, manteniendo la identidad del objetivo fotograma a fotograma.

La arquitectura combina dos componentes que operan en paralelo: un Local Tracker basado en DINOv2 ViT-L/14 que sigue al objeto en cada fotograma, y un Semantic Grounder derivado del modelo multimodal nvidia/LocateAnything-3B que verifica la identidad del objetivo usando la descripción textual y una memoria jerárquica de observaciones pasadas. Un mecanismo denominado Catch-Up Replay traslada cada candidato retrasado al fotograma actual para que el tracker pueda adoptar la corrección cuando la confianza es baja.

El modelo es relevante porque aborda el seguimiento visual abierto (open-vocabulary) sin inicialización por caja, un escenario habitual en vigilancia, análisis deportivo y robótica donde no se dispone de una anotación previa del objetivo. El repositorio ocupa 11,6 GB y se distribuye con una licencia de componentes que restringe el uso comercial del grounder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Local Tracker (DINOv2 ViT-L/14 + runtime LoRAT) y Semantic Grounder (MLLM derivado de nvidia/LocateAnything-3B) |
| Parametros totales | no disponible (el grounder se basa en un modelo de 3B; el tracker ViT-L/14 ronda los 300M, pero el total combinado no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y un checkpoint .bin del tracker; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | en (inglés) |
| Licencia | catchanything-component-licenses (licencia "other"); el grounder hereda la licencia NVIDIA con restricción de investigación y evaluación no comercial |
| Formato de pesos | safetensors (semantic_grounder/model.safetensors), .bin (local_tracker.bin), .pth (DINOv2 ViT-L/14), más tokenizer, processor y configuración |

## Arquitectura y entrenamiento

CatchAnything es un sistema de dos vías. El Local Tracker emplea DINOv2 ViT-L/14 como extractor de características visuales y el runtime LoRAT para el seguimiento fotograma a fotograma, con cabezas de predicción entrenadas específicamente. En paralelo, el Semantic Grounder, construido sobre nvidia/LocateAnything-3B, procesa la descripción en lenguaje natural junto con una memoria jerárquica de observaciones pasadas para verificar si el candidato seguido corresponde realmente al objeto descrito. El mecanismo Catch-Up Replay sincroniza las correcciones del grounder (que opera con cierto retraso) con el fotograma actual del tracker, de modo que este adopta la corrección cuando su confianza es baja.

El entrenamiento del tracker utiliza los conjuntos VastTrack, LaSOT, TNL2K y TNLLT. El Semantic Grounder se deriva de LocateAnything-3B y se entrena adicionalmente con datos de la familia RefCOCO. La model card menciona que los modelos se mejoran usando Qwen, sin detallar el número de tokens de entrenamiento ni la composición exacta del dataset. No se especifican técnicas de RLHF o DPO. Una innovación destacable es el uso de la longitud del vídeo para planificar la frecuencia de activación del grounding (scheduling), lo que reduce el coste computacional en secuencias largas. No se incluyen datasets, estado del optimizador ni credenciales de entrenamiento en el repositorio.

## Capacidades

- Seguimiento de objetos en vídeo guiado por descripción en lenguaje natural, sin caja delimitadora inicial.
- Localización visual (visual grounding) de objetos descritos textualmente en cada fotograma.
- Verificación de identidad del objetivo mediante memoria jerárquica de observaciones pasadas.
- Recuperación de la identidad tras oclusiones o confusiones mediante el mecanismo Catch-Up Replay.
- Procesamiento de vídeo con planificación adaptativa del grounding según la duración de la secuencia.
- Ejecución en dos perfiles: un GPU (CatchAnything) o dos GPU con TensorRT (CatchAnything-Accelerate).
- Capacidades multimodales heredadas del grounder LocateAnything-3B (visión-lenguaje), limitadas a la tarea de grounding.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto general, código, matemáticas ni audio.

## Casos de uso

- Vigilancia y seguridad: seguir a una persona descrita por vestimenta o comportamiento ("el individuo con mochila roja que cruza la calle") sin necesidad de anotar previamente la caja, útil en revisiones forenses de grabaciones.
- Análisis deportivo: rastrear a un jugador concreto descrito por su equipación o posición a lo largo de un partido para generar estadísticas de trayectoria y posesión.
- Robótica y vehículos autónomos: seguir a un peatón o ciclista identificado por descripción textual para planificación de trayectorias, aprovechando que no requiere inicialización manual.
- Producción audiovisual: seguimiento automático de un actor o elemento descrito por el director para aplicar efectos, desenfoques o recortes en postproducción.
- Análisis de fauna: localizar y seguir a un animal descrito ("el lince que cruza el sendero") en grabaciones de cámaras trampa, donde no hay cajas anotadas.
- Investigación en visión por computador: servir como línea base reproducible para experimentos de vision-language tracking sobre los benchmarks TNL2K, LaSOT, OTB99-Lang, TNLLT, LaSOT-ext, WebUOT y WebUAV.
- Monitorización de tráfico: seguir un vehículo descrito por color y tipo a través de múltiples cámaras para análisis de flujo o detección de incidentes.

## Benchmarks y rendimiento

Resultados publicados en el paper con inicialización solo por lenguaje y un único GPU (porcentajes):

| Metrica | TNL2K | LaSOT | OTB99-Lang | TNLLT | LaSOT-ext | WebUOT | WebUAV |
|---|---:|---:|---:|---:|---:|---:|---:|
| AUC | 58,80 | 63,71 | 65,87 | 56,74 | 43,73 | 46,09 | 37,32 |
| Precision | 63,19 | 68,46 | 87,17 | 67,50 | 47,38 | 44,83 | 46,90 |

La model card advierte que estas cifras son resultados del paper y que las comprobaciones de la release cubren únicamente funcionalidad. La planificación en tiempo de ejecución puede afectar a las predicciones. No se proporcionan comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- Se requiere una máquina Linux con GPU NVIDIA y driver compatible; el perfil de un GPU (CatchAnything) y el de dos GPU con TensorRT (CatchAnything-Accelerate) usan los mismos pesos.
- VRAM estimada: no disponible de forma explícita; el repositorio de 11,6 GB incluye pesos en precisión completa, por lo que la inferencia requiere al menos una GPU de gama alta con suficiente memoria para el tracker ViT-L/14 y el grounder de 3B.
- GPU recomendadas: no se especifican modelos concretos; dado el perfil de dos GPU con TensorRT, se asume el uso de GPUs de datacenter (A100, H100) o profesionales.
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras); el requisito de TensorRT y el tamaño sugieren que no está optimizado para ellas.
- Despliegue: exclusivamente mediante el runtime del proyecto (https://github.com/Jeffry-wen/CatchAnything); no es compatible con un pipeline estándar de Transformers, vLLM, llama.cpp ni Ollama. Los motores TensorRT deben compilarse localmente en el hardware objetivo.
- Latencia y throughput: no disponibles; la planificación del grounding depende de la longitud del vídeo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatchAnything | no disponible (grounder 3B + ViT-L/14) | no disponible | Vision-language tracking sin caja inicial | Restrictiva (NVIDIA no comercial para el grounder) | Hugging Face + GitHub |
| nvidia/LocateAnything-3B | 3B | no disponible | Visual grounding | Licencia NVIDIA | Hugging Face |
| Modelos de tracking guiado por lenguaje (p. ej., variantes sobre LaSOT/TNL2K) | no disponible | no disponible | Seguimiento con inicialización por caja | Variable | no disponible |

La información proporcionada no incluye comparaciones cuantitativas con alternativas; la comparativa se limita a la relación de dependencia con LocateAnything-3B y a la categoría de tarea.

## Limitaciones y advertencias

- Descripciones ambiguas, oclusiones y objetos similares pueden provocar cambios de identidad (identity switches).
- El modelo puede fallar en la inicialización del objetivo.
- La planificación del grounding depende de la duración del vídeo, por lo que la programación en tiempo de ejecución puede alterar las predicciones.
- Solo soporta inglés como idioma de las descripciones.
- El Semantic Grounder hereda la licencia NVIDIA, que restringe el uso a investigación y evaluación no comercial; es imprescindible revisar la licencia de cada componente antes de cualquier despliegue comercial.
- No es ejecutable mediante pipelines estándar de Transformers; requiere el runtime del proyecto y, para el perfil acelerado, compilar motores TensorRT en el hardware objetivo.
- Solo debe usarse con vídeos para los que se tenga autorización de procesamiento.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de grounding, el riesgo principal es la identificación errónea del objetivo, no la generación de texto.
- Las comprobaciones de la release cubren solo funcionalidad, no rendimiento; las cifras del paper no están replicadas en la release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trackanything-hkust-loongforge/CatchAnything
- Archivos del modelo: https://huggingface.co/trackanything-hkust-loongforge/CatchAnything/tree/main
- Página del proyecto y demos en vídeo: https://jeffry-wen.github.io/CatchAnything/
- Código de inferencia: https://github.com/Jeffry-wen/CatchAnything
- Paper: https://arxiv.org/abs/2612.09833
- Instalación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INSTALL.md
- Configuración de inferencia: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INFERENCE.md
- Protocolos de evaluación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/DATASETS.md
- Licencia del grounder (NVIDIA): https://huggingface.co/trackanything-hkust-loongforge/CatchAnything/blob/main/semantic_grounder/LICENSE
- Avisos de componentes: https://huggingface.co/trackanything-hkust-loongforge/CatchAnything/blob/main/LICENSE
- Modelo base del grounder: https://huggingface.co/nvidia/LocateAnything-3B
