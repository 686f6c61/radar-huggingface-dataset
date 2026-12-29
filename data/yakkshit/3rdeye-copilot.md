# yakkshit/3rdeye-copilot

## Resumen

3rdeye-copilot es un modelo de lenguaje y visión (VLM) cuantizado en formato GGUF y afinado a partir de Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario yakkshit. Su propósito declarado es asistir en entrevistas técnicas del estilo FAANG (estructuras de datos y algoritmos, diseño de sistemas y entrevistas conductuales bajo el método STAR), ejecutándose localmente en un Mac con Apple Silicon y 8 GB de RAM.

El modelo conserva la arquitectura base de Qwen2.5-VL-3B-Instruct (transformer multimodal con codificador visual y proyector) y se distribuye en dos ficheros GGUF: el modelo principal cuantizado en Q4_K_M (aproximadamente 1,93 GB) y un proyector multimodal mmproj en F16 (aproximadamente 1,34 GB). El repositorio pesa 3,3 GB e incluye un Modelfile listo para usar con Ollama.

Su relevancia radica en el enfoque de despliegue: un asistente multimodal de 3.085 millones de parámetros con entrada de imagen que cabe en memoria unificada de 8 GB, combinado con un flujo modular que deriva el audio a mlx-whisper para mantener el consumo total por debajo de unos 3,5 GB. El modelo es muy reciente (creado el 29 de diciembre de 2026), no tiene descargas ni likes registrados y carece de licencia explicada en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): codificador visual, proyector multimodal (mmproj) y LLM base |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones, según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal); F16 para el proyector mmproj |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (compatible con Ollama y llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-3B-Instruct, un transformer multimodal de aproximadamente 3,09 mil millones de parámetros que combina un codificador de visión con un modelo de lenguaje de tipo decoder-only. La distribución en GGUF separa el proyector multimodal (`mmproj-Qwen2.5-VL-3B-Instruct.F16.gguf`) del modelo principal (`Qwen2.5-VL-3B-Instruct.Q4_K_M.gguf`), lo que permite a llama.cpp y Ollama procesar entradas de imagen y vídeo junto con texto.

El autor indica un afinado específico para tareas de entrevista técnica: análisis de casos límite en algoritmos (entradas negativas, arrays vacíos, desbordamientos), síntesis de complejidad algorítmica, razonamiento de trade-offs en diseño de sistemas (mencionando Redis, Kafka y concurrencia en Go) y respuestas conductuales STAR basadas en experiencia pública. Sin embargo, no se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación. El soporte de audio no es nativo: se resuelve de forma modular derivando el audio a mlx-whisper.

## Capacidades

- Generación de texto conversacional en el contexto de preparación y asistencia de entrevistas técnicas.
- Análisis de problemas de estructuras de datos y algoritmos: revisión de casos límite y cálculo de complejidad en notación asintótica.
- Diseño de sistemas: propuesta de trade-offs, detección de cuellos de botella y selección de stacks tecnológicos.
- Entrevistas conductuales con estructura STAR, a partir de contextos concretos proporcionados por el usuario.
- Capacidades de visión: interpretación de capturas de código, maquetas de interfaz y diagramas de arquitectura.
- Entrada de audio indirecta mediante la integración con mlx-whisper (transcripción local, aproximadamente 150 MB de RAM).
- Compatible con endpoints y con Ollama mediante el Modelfile incluido.
- Tool calling o function calling nativo: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Preparación de entrevistas de algoritmos: el modelo recibe el enunciado de un problema y analiza casos límite (arrays vacíos, valores negativos, posibles overflows) antes de esbozar una solución, devolviendo la complejidad en línea. Encaja en sesiones de práctica en portátil sin conexión.
- Revisión de código en entrevistas en vivo: con una captura de pantalla del editor como entrada visual, identifica errores comunes y sugiere mejoras con complejidad. Adecuado por la entrada de imagen y la cuantización Q4_K_M que cabe en 8 GB de memoria unificada.
- Simulación de entrevistas de diseño de sistemas: genera trade-offs entre Redis, Kafka y bases de datos relacionales, señala cuellos de botella y propone arquitecturas en diagramas que el propio modelo puede interpretar de vuelta.
- Entrevistas conductuales STAR: a partir de descripción de experiencia real del usuario, estructura respuestas en situación, tarea, acción y resultado, útil para ensayar relatos consistentes.
- Asistente multimodal en tiempo real en macOS: el flujo con mlx-whisper más llama-cpp-python con Metal atiende audio transcrito y capturas de pantalla con un uso total estimado por el autor por debajo de 3,5 GB de RAM.
- Despliegue local con Ollama: mediante `ollama run yakkshit/3rdeye-copilot`, sirve como copiloto de texto y visión para consultas técnicas rápidas en equipos con recursos limitados.
- Interpretación de diagramas de arquitectura: permite cargar una imagen de un diagrama de sistema y pedir un resumen de componentes, flujos y riesgos, útil para equipos que documentan sistemas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el fichero principal Q4_K_M ocupa aproximadamente 1,93 GB y el proyector mmproj F16 aproximadamente 1,34 GB; el autor señala un uso total inferior a unos 3,5 GB de RAM en el flujo combinado con mlx-whisper.
- Objetivo principal declarado: Apple Silicon (Mac M1 con 8 GB de RAM), con llama-cpp-python compilado con `GGML_METAL=on` o mediante Ollama.
- GPU dedicadas: no disponible información de compatibilidad específica; al ser GGUF, cualquier GPU con soporte de llama.cpp (por ejemplo, CUDA o ROCm) podría ejecutarlo, aunque no se documenta latencia ni rendimiento.
- Cabe en GPU de consumo: por tamaño (aproximadamente 3,3 GB en disco, menos de 4 GB en memoria), es compatible con tarjetas de 8 GB o superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp / llama-cpp-python (Metal), mlx-whisper para el audio y Python como script unificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 3rdeye-copilot (este) | 3,09 mil millones | No disponible | No disponible | GGUF en Hugging Face, Ollama | Afinado para entrevistas; cuantización Q4_K_M; visión con mmproj |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3,09 mil millones | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, oficial de Qwen | Modelo base generalista multimodal; no afinado para entrevistas |
| Alternativas de VLM de 2-4 mil millones (por ejemplo, familias PaliGemma o Llama 3.2 Vision) | No disponible | No disponible | No disponible | Hugging Face | No se dispone de datos verificados en la información proporcionada |

La comparación más directa es con el modelo base Qwen2.5-VL-3B-Instruct: comparten tamaño y arquitectura, y la diferencia radica en el ajuste fino orientado a entrevistas, el formato GGUF cuantizado y el flujo de despliegue para Apple Silicon. No se ofrecen comparativas de rendimiento cuantitativas en la información disponible.

## Limitaciones y advertencias

- Modelo de 3 mil millones de parámetros: su capacidad de razonamiento profundo en problemas complejos de algoritmos o diseño de sistemas es limitada frente a modelos de mayor tamaño; el afinado no elimina dichas limitaciones.
- Ausencia de licencia declarada: no se especifica licencia en la información disponible, lo que impide confirmar los términos de uso comercial. Antes de usarlo en producción conviene comprobar la licencia del modelo base Qwen2.5-VL-3B-Instruct y la del propio repositorio.
- Cuantización Q4_K_M: introduce pérdida de precisión frente al modelo en punto flotante; puede degradar la calidad en cálculos o razonamientos complejos.
- Riesgo de alucinación: como todo modelo de lenguaje pequeño, puede inventar detalles técnicos, API o cifras de complejidad; conviene validar las respuestas.
- Idioma y contexto: no se documentan idiomas soportados ni longitud de contexto máxima en la información disponible.
- Audio no nativo: requiere mlx-whisper externo, y en el flujo actual solo está orientado a macOS/Apple Silicon; no hay soporte documentado en otras plataformas.
- Metadatos muy escasos: 0 descargas, 0 likes, fecha de creación el 29 de diciembre de 2026 y ausencia de benchmarks; el modelo no cuenta con validación de la comunidad.
- Orientado a un dominio estrecho: su ajuste para entrevistas FAANG puede reducir su utilidad como asistente generalista fuera de ese ámbito.
- Dependencia de herramientas de terceros (llama-cpp-python, mlx-whisper, Ollama) cuyas versiones afectan al rendimiento y al consumo de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yakkshit/3rdeye-copilot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
