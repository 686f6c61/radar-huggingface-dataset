# sakusaku3939/Ref-YOLO-World

## Resumen

Ref-YOLO-World es un modelo de comprensión de expresiones referenciales (referring expression comprehension, REC) y localización visual (visual grounding) desarrollado por el usuario sakusaku3939, orientado específicamente a la inferencia en dispositivos de borde (edge devices). El modelo parte de YOLO-World, un detector de objetos zero-shot, y le añade la capacidad de localizar objetos descritos mediante lenguaje natural en lugar de únicamente mediante categorías predefinidas. La innovación principal que presenta el autor es el desacoplamiento del cálculo del lado del texto: la expresión referencial se codifica una sola vez y el detector se ejecuta por fotograma, lo que reduce el coste computacional en flujos de vídeo.

El modelo se distribuye con pesos en PyTorch (`.pth`), versiones Core ML en FP16 para detector y codificador de texto, versiones ONNX para el detector y el codificador de texto fusionado con LoRA, y una caché de características de texto para el conjunto de validación de RefCOCOg. Esta combinación permite ejecutar el pipeline completo en local, sin dependencia de servidores, lo que resulta relevante para aplicaciones de visión en tiempo real en móviles, cámaras inteligentes o sistemas embebidos.

El repositorio ocupa 2,7 GB y acumula 17 descargas en el momento de la consulta. La licencia es GPL-3.0, heredada de YOLO-World, lo que condiciona su uso en productos propietarios. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO-World con codificador de texto CLIP fusionado mediante LoRA; pipeline desacoplado texto-detección |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (Core ML); ONNX con longitud de token variable; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | `.pth` (PyTorch), `.mlpackage` (Core ML FP16), ONNX |

## Arquitectura y entrenamiento

Ref-YOLO-World se construye sobre YOLO-World, un detector de objetos zero-shot que combina un backbone de detección con representaciones de texto para reconocer categorías no vistas durante el entrenamiento. La contribución del autor consiste en adaptar este esquema a la comprensión de expresiones referenciales: en lugar de alimentar el detector con etiquetas de clase, se codifica una frase descriptiva con un codificador de texto CLIP al que se ha fusionado un adaptador LoRA, y las características resultantes se utilizan como condición del detector. El desacoplamiento del cálculo del lado del texto permite cachear las características de la expresión una sola vez y reutilizarlas en cada fotograma, lo que hace viable la inferencia por vídeo en dispositivos con recursos limitados.

El modelo publicado se denomina `ref_yolo_world_x_multidataset`, lo que sugiere un entrenamiento sobre múltiples conjuntos de datos de REC, aunque la model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de visión). Tampoco se especifica el número de parámetros ni el backbone exacto de la variante "x". La información sobre el proceso de entrenamiento debe consultarse en el repositorio de GitHub y en el paper asociado (arXiv:2611.27756).

## Capacidades

- Detección de objetos zero-shot guiada por lenguaje natural: localiza objetos descritos mediante expresiones referenciales en lugar de categorías fijas.
- Comprensión de expresiones referenciales (REC): identifica el objeto al que se refiere una frase dentro de una imagen.
- Visual grounding: asocia regiones de la imagen con descripciones textuales.
- Inferencia en dispositivo: las versiones Core ML FP16 permiten ejecutar el pipeline completo en hardware Apple sin conexión.
- Ejecución por fotograma con caché de texto: codifica la expresión una vez y reutiliza las características en flujos de vídeo.
- Exportación ONNX con longitud de token variable, apta para demos en navegador.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, audio ni modo thinking.

## Casos de uso

- Búsqueda visual en galerías de imágenes: el usuario describe un objeto ("la mochila roja junto a la puerta") y el modelo localiza las regiones correspondientes, gracias a su capacidad de REC sin necesidad de etiquetas predefinidas.
- Asistencia a personas con discapacidad visual: un dispositivo móvil captura vídeo y el modelo, ejecutado en local mediante Core ML, localiza el objeto descrito por el usuario en cada fotograma con el pipeline desacoplado.
- Robótica de manipulación guiada por lenguaje: un brazo robótico recibe una instrucción en lenguaje natural y el modelo proporciona la caja delimitadora del objeto a manipular, con latencia reducida al cachear las características de texto.
- Vigilancia inteligente en cámaras de borde: la cámara busca objetos descritos dinámicamente ("persona con casco amarillo") sin reentrenar el detector, aprovechando la naturaleza zero-shot del modelo.
- Comercio electrónico: localización de productos en imágenes de catálogo a partir de descripciones de usuario, útil para sistemas de búsqueda visual.
- Análisis de vídeo en tiempo real en dispositivos Apple: la versión Core ML FP16 permite procesar fotogramas en un iPhone o Mac sin enviar datos a la nube, relevante por privacidad.
- Demos interactivas en navegador: la exportación ONNX con longitud de token variable habilita aplicaciones web de grounding sin backend GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 2,7 GB, lo que da una cota superior aproximada para los pesos en FP32.
- GPU recomendadas: no se especifican; el enfoque del modelo es la inferencia en dispositivos de borde, no en GPUs de centro de datos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y la orientación a edge, aunque no se confirma en la documentación.
- Opciones de despliegue: Core ML (Apple Neural Engine/GPU), ONNX Runtime, PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ref-YOLO-World | REC / visual grounding en edge | no disponible | no disponible | GPL-3.0 | Hugging Face, GitHub |
| YOLO-World | Detección zero-shot | no disponible en la informacion | no disponible | GPL-3.0 | GitHub, Hugging Face |
| Grounding DINO | Detección guiada por texto | no disponible en la informacion | no disponible | Apache-2.0 (según versión) | GitHub, Hugging Face |
| GLIP | Grounding y detección | no disponible en la informacion | no disponible | MIT (según versión) | GitHub |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a la categoría de tarea y licencia.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier producto que integre el modelo y se distribuya debe liberar su código bajo la misma licencia, lo que restringe el uso comercial propietario.
- No se documentan sesgos conocidos, pero al ser un modelo de visión entrenado sobre datasets de REC, puede heredar sesgos de esos conjuntos (por ejemplo, en la representación de personas u objetos).
- Riesgo de alucinación en el sentido de falsos positivos: el detector puede localizar regiones que no corresponden a la expresión descrita, especialmente con descripciones ambiguas.
- Limitaciones de idioma: no se especifican los idiomas soportados por el codificador CLIP; el rendimiento en castellano no está confirmado.
- No se dispone de información sobre el número de parámetros, el contexto máximo de la expresión ni la resolución de entrada, lo que dificulta planificar el despliegue.
- El modelo está orientado a edge y a fotogramas individuales; no se documenta su comportamiento en secuencias largas con múltiples objetos.
- La fecha de creación del repositorio (2026-11-01) y el identificador arXiv (2611.27756) deben verificarse antes de citarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakusaku3939/Ref-YOLO-World
- Repositorio GitHub: https://github.com/sakusaku3939/Ref-YOLO-World
- Paper: https://huggingface.co/papers/2611.27756
- Demo en navegador: https://huggingface.co/spaces/sakusaku3939/Ref-YOLO-World
- YOLO-World (modelo base): https://github.com/AILab-CVC/YOLO-World
