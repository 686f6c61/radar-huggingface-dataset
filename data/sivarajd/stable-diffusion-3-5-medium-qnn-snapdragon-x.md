# sivarajd/stable-diffusion-3.5-medium-qnn-snapdragon-x

## Resumen

Stable Diffusion 3.5 Medium para NPU Snapdragon X es una conversión del modelo de generación de imágenes text-to-image de Stability AI, adaptada por el usuario sivarajd para ejecutarse íntegramente en la NPU Hexagon de portátiles con procesador Snapdragon X (Windows on ARM). A diferencia de las implementaciones convencionales que requieren GPU dedicada o servicios en la nube, esta versión utiliza el backend QNN de Qualcomm y no necesita PyTorch salvo para el codificador de texto T5 opcional. El resultado es un pipeline de difusión que funciona en local sobre hardware de bajo consumo.

El modelo hereda las capacidades del SD 3.5 Medium original (arquitectura MMDiT, generación de imágenes a partir de descripciones textuales), pero con los pesos cuantizados en formato w8a16 para su ejecución en la NPU. El repositorio ocupa 14,7 GB e incluye binarios precompilados por resolución, además de un script Python que gestiona la carga del modelo, la inferencia y la exportación de resultados. Se distribuye bajo la licencia comunitaria de Stability AI.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar difusión de alta calidad en NPUs integradas de portátiles, con tiempos de 2 a 2,5 minutos por imagen a 20 pasos y un pico de RAM de aproximadamente 5,5 GB. No es un modelo nuevo en cuanto a capacidades generativas, sino una optimización de despliegue orientada a hardware ARM con NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (Multimodal Diffusion Transformer) del SD 3.5 Medium original, convertida a binarios QNN para NPU Hexagon |
| Parametros totales | no disponible (el modelo base SD 3.5 Medium tiene 2,5 mil millones de parametros, pero esta ficha no lo confirma explicitamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto; la longitud de prompt depende de los codificadores CLIP-L, CLIP-G y T5-XXL opcional) |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits) en NPU; T5 opcional en fp8_e4m3fn sobre CPU |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles; no se detalla en la informacion) |
| Licencia | stabilityai-ai-community (licencia comunitaria de Stability AI) |
| Formato de pesos | Binarios QNN propietarios para NPU, mas safetensors para el T5 opcional |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Stable Diffusion 3.5 Medium de Stability AI, un transformer de difusion multimodal (MMDiT) que combina atención sobre tokens de texto e imagen. Esta conversión no reentrena el modelo: toma los pesos originales y los cuantiza a w8a16 para ejecutarse en la NPU Hexagon mediante el backend QNN de Qualcomm. El pipeline divide el transformer en dos partes (part 0 y part 1) que se ejecutan secuencialmente en la NPU, con el codificador CLIP-L y CLIP-G también convertidos a binarios QNN. El codificador T5-XXL es opcional y se ejecuta en CPU con pesos fp8, importados de un repositorio externo (comfyanonymous/flux_text_encoders, Apache-2.0).

No se dispone de información sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO en esta conversión, ya que se trata de una cuantización del modelo base. La innovación técnica principal es la ejecución completa del proceso de difusión en NPU sin GPU, con gestión de memoria que mantiene un pico de 5,5 GB de RAM y tiempos de carga de 10 a 12 segundos por resolución. El script permite exportar a 1920x1080 mediante recorte central y escalado Lanczos desde 1408x768.

## Capacidades

- Generación de imágenes text-to-image a partir de descripciones en lenguaje natural, con cinco resoluciones predefinidas: 1024x1024, 1152x896, 896x1152, 1408x768 y 768x1408.
- Ejecución local en NPU Hexagon de Snapdragon X, sin GPU ni conexión a la nube.
- Soporte opcional del codificador T5-XXL en CPU para mejorar el seguimiento de prompts complejos (escenas con múltiples objetos y relaciones).
- Exportación a 16:9 exacto (1920x1080) mediante recorte central y escalado, útil para frames de vídeo.
- Generación por lotes con múltiples semillas en una sola invocación.
- Interfaz de Python (`SD35NPU`) y línea de comandos con parámetros de prompt, tamaño, semillas, pasos y exportación.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente generación de imágenes.

## Casos de uso

- Generación de ilustraciones para documentación técnica en portátiles ARM: un desarrollador puede crear diagramas conceptuales o imágenes de portada sin salir del equipo, usando la NPU y manteniendo la batería, con tiempos de 2 a 2,5 minutos por imagen.
- Creación de frames para vídeo en 16:9: la opción `--export 1920x1080` permite generar imágenes de fondo o storyboards con proporción exacta para edición de vídeo, recortando y escalando desde 1408x768.
- Prototipado de prompts en local para proyectos de difusión: al no requerir GPU ni servicios externos, es adecuado para experimentar con semillas y pasos en un entorno Windows on ARM, comparando resultados con y sin T5.
- Generación de imágenes de estilo artístico (linograbado, boceto al óleo, fotografía de fauna) para blogs o materiales divulgativos, con la posibilidad de fijar semillas para reproducibilidad.
- Evaluación de rendimiento de NPUs en cargas de difusión: el repositorio incluye métricas de tiempo por llamada al transformer (2,25 s + 1,12 s a 1024x1024) que sirven para comparar hardware Snapdragon X.
- Docencia y demostraciones de IA generativa en hardware de consumo: al necesitar solo 15 GB de disco y 5,5 GB de RAM, se puede desplegar en aulas con portátiles ARM sin infraestructura adicional.
- Generación de imágenes con múltiples objetos y relaciones espaciales usando T5 opcional: aunque el coste es de 25 a 55 segundos adicionales por prompt nuevo, mejora la fidelidad en escenas complejas (por ejemplo, "un gato negro sobre libros y un perro blanco al lado").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de generación de imágenes. Sin embargo, la model card incluye métricas de rendimiento en hardware y una comparación cualitativa con y sin T5:

| Metrica | Valor |
|---|---|
| Tiempo por imagen a 1024x1024 (20 pasos, CFG 4.5) | ~122 s |
| Tiempo por imagen a 1152x896 / 896x1152 | ~127–130 s |
| Tiempo por imagen a 1408x768 / 768x1408 | ~144–148 s |
| Llamada al transformer (parte 0 + parte 1) a 1024x1024 | 2,25 s + 1,12 s |
| Carga del modelo por resolución | ~10–12 s |
| Pico de RAM | ~5,5 GB |
| Espacio en disco | ~15 GB (2,6 GB por resolución + 1,6 GB compartido) |

Prueba cualitativa con T5 (10 prompts × 2 semillas, 1024x1024, puntuación por modelo de IA):

| Categoria | T5 off | T5 on |
|---|---|---|
| Quién hace qué y dónde | 18/32 | 28/32 |
| Colores en persona/objeto correcto | 9/12 | 11/12 |
| Texto en imagen (mayúsculas incluidas) | 10/12 | 11/12 |
| Recuento de objetos | 5/6 | 4/6 |
| Escenas simples | 27/28 | 27/28 |
| Total | 69/90 | 81/90 |

## Requisitos de hardware

- Portátil con Windows 11 ARM64 y chip Snapdragon X series (probado en Snapdragon X X1-26-100; no se confirma compatibilidad con otras variantes).
- RAM: aproximadamente 5,5 GB de pico durante la inferencia; 16 GB de RAM en el equipo de prueba.
- Disco: unos 15 GB para el repositorio completo; se pueden descargar solo las resoluciones necesarias (2,6 GB por resolución más 1,6 GB compartido).
- Python 3.12 ARM64 y el paquete `qai_appbuilder` (con nota específica en requirements.txt).
- No requiere GPU dedicada; la NPU Hexagon es la unidad de cómputo principal.
- El T5 opcional requiere 4,9 GB adicionales de pesos y unos 5,6 GB de RAM durante la codificación, ejecutándose en CPU.
- Opciones de despliegue: script Python propio (`sd35_npu.py`), interfaz `SD35NPU` desde Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: ver tabla de benchmarks; el tiempo escala linealmente con el número de pasos (16–20 pasos recomendado; 8 pasos produce resultados visiblemente subdesarrollados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| sivarajd/stable-diffusion-3.5-medium-qnn-snapdragon-x | no disponible (base 2,5 mil millones) | no aplica | stabilityai-ai-community | NPU Snapdragon X, Windows on ARM | Cuantizado w8a16, 2–2,5 min/imagen, 5,5 GB RAM |
| stabilityai/stable-diffusion-3.5-medium (original) | 2,5 mil millones | no aplica | stabilityai-ai-community | GPU (PyTorch, Diffusers) | Requiere GPU; calidad completa sin cuantizar |
| stable-diffusion-3.5-large (original) | no disponible en esta información | no aplica | stabilityai-ai-community | GPU | Mayor tamaño y calidad, no ejecutable en NPU de portátil |
| Modelos de difusión para NPU Snapdragon (otros repositorios) | no disponible | no aplica | variable | NPU Snapdragon | No se dispone de comparativa directa en la información |

No se dispone de datos de rendimiento comparativo con alternativas en el mismo hardware; la comparación se limita a características de despliegue y licencia.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para Windows 11 ARM64 con Snapdragon X; no funciona en x86, Linux ni GPUs convencionales.
- La cuantización w8a16 puede degradar la calidad de imagen respecto al modelo original en fp16, aunque no se proporcionan métricas de fidelidad.
- El recuento de objetos y la ortografía en texto dentro de la imagen siguen siendo débiles incluso con T5 (4/6 y 11/12 en las pruebas del autor); pueden aparecer extremidades o troncos adicionales.
- La licencia stabilityai-ai-community impone restricciones de uso comercial; es necesario revisar el archivo LICENSE.md del repositorio.
- El T5 opcional añade 25–55 segundos por prompt nuevo y 5,6 GB de RAM, y no corrige recuento ni ortografía.
- Los benchmarks cualitativos fueron puntuados por un modelo de IA que conocía qué imagen correspondía a cada configuración, por lo que deben tomarse como orientativos.
- No se detallan sesgos específicos del modelo base en la información disponible; se heredan los del SD 3.5 Medium original.
- El rendimiento puede variar en chips Snapdragon X distintos al X1-26-100 probado; no se confirma compatibilidad con Snapdragon X Elite o Plus.
- El repositorio tiene muy pocas descargas (19) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sivarajd/stable-diffusion-3.5-medium-qnn-snapdragon-x
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Codificador T5 opcional (comfyanonymous/flux_text_encoders): https://huggingface.co/comfyanonymous/flux_text_encoders
- Licencia del modelo base: LICENSE.md dentro del repositorio (stabilityai-ai-community)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
