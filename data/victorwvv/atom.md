# VictorWvv/ATOM

## Resumen

ATOM es un checkpoint de pesos publicado por VictorWvv (Haodi Weng) asociado al artículo académico *Decomposing Language Priors and Visual Contributions in 3DQA: Where Do Answers Come From?*, aceptado en AAAI 2027. Se trata de un modelo entrenado para la tarea de *3D question answering* (3DQA), concretamente sobre el conjunto de datos SQA3D (Situated Question Answering in 3D Scenes), un benchmark que requiere razonar sobre escenas 3D y el estado de un agente situado en ellas.

El modelo no es un LLM generativo de propósito general, sino un componente especializado dentro de un pipeline de razonamiento multimodal sobre escenas 3D. El repositorio de Hugging Face contiene únicamente los pesos (`atom_sqa3d.pth`, formato PyTorch) y una instrucción mínima para ejecutarlos mediante el framework MMDetection3D del repositorio oficial de GitHub. No se proporciona información sobre arquitectura, número de parámetros, contexto ni idiomas en la model card.

La relevancia del checkpoint radica en su enfoque metodológico: el artículo analiza en qué medida las respuestas en 3DQA provienen de sesgos lingüísticos (priors del lenguaje) frente a la contribución visual real de la escena 3D, un problema conocido en benchmarks de VQA. El modelo está entrenado con una configuración "debiased" (según el nombre del fichero de configuración `atom_real3dqa_debiased_test.py`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (integrado en MMDetection3D; presumiblemente transformer multimodal 3D-lenguaje) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `float32`/`float16` sin cuantizar publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch, formato MMDetection3D) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el contexto del repositorio (MMDetection3D, configuraciones `atom_real3dqa_*`) y la tarea (3DQA sobre SQA3D), se trata de un modelo multimodal que combina representaciones de escenas 3D (nubes de puntos o características de escena) con embeddings de lenguaje para responder preguntas situadas. El nombre "ATOM" y el framework sugieren una arquitectura de tipo transformer con fusión multimodal, pero no hay confirmación explícita en la información disponible.

El entrenamiento se realizó sobre SQA3D, un dataset de preguntas situadas en escenas 3D de interiores (derivado de ScanNet). La configuración indicada en la instrucción de uso (`atom_real3dqa_debiased_test.py`) sugiere que el modelo se entrenó o evaluó con una metodología "debiased", es decir, controlando el sesgo lingüístico para forzar al modelo a depender de la información visual 3D. No se especifican número de tokens, composición del dataset, ni si hubo RLHF/DPO (no procede en esta tarea).

## Capacidades

- Respuesta a preguntas situadas en escenas 3D (3D question answering) sobre el benchmark SQA3D.
- Razonamiento conjunto sobre geometría de escena y enunciado lingüístico.
- Capacidad de análisis de contribución visual frente a prior lingüístico (objeto del artículo).
- No se documentan capacidades de generación de texto libre, código, matemáticas, tool calling, agentes, visión 2D general, audio ni multilingüismo.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación en 3DQA: reproducción de los experimentos del artículo AAAI 2027 sobre descomposición de priors lingüísticos y contribución visual, usando los pesos publicados con la configuración `atom_real3dqa_debiased_test.py`.
- Evaluación de sesgo lingüístico en benchmarks 3D: el checkpoint permite medir cuánto de la precisión en SQA3D proviene del lenguaje y cuánto de la escena, sirviendo como baseline "debiased" para comparaciones.
- Robótica de asistencia en interiores: responder preguntas de un usuario sobre el estado de una escena (por ejemplo, "¿qué hay encima de la mesa?") a partir de una reconstrucción 3D, aunque requiere integrar el modelo en un pipeline propio de captura y preprocesado.
- Navegación asistida: consultas situadas sobre la posición del agente en una escena 3D para sistemas de guiado en entornos conocidos.
- Benchmarking de nuevos modelos 3DQA: usar ATOM como referencia entrenada en SQA3D para comparar arquitecturas alternativas bajo la misma configuración de evaluación.
- Análisis de atribución visual: estudiar qué regiones de la escena 3D contribuyen a cada respuesta, aprovechando la metodología del artículo.
- Docencia e investigación académica: material reproducible para cursos o trabajos sobre VQA 3D y sesgos en benchmarks multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (accuracy, EM, etc.) sobre SQA3D ni sobre otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,0 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo (8-12 GB) junto con el resto del pipeline de MMDetection3D.
- GPU recomendadas: no especificadas. Por el tamaño del checkpoint, una RTX 3090/4090 o A100 sería suficiente; una GPU consumer de gama media podría bastar para inferencia.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo (1,0 GB), aunque el pipeline completo de MMDetection3D puede requerir más memoria.
- Opciones de despliegue: MMDetection3D (framework oficial), con el comando `python tools/test.py configs/real3dqa/atom_real3dqa_debiased_test.py atom_sqa3d.pth`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de 3DQA ni datos de rendimiento que permitan una comparación rigurosa con alternativas como LEO, 3D-VisTA u otros modelos de 3DQA sobre SQA3D.

## Limitaciones y advertencias

- Modelo altamente especializado: solo responde preguntas 3DQA en el dominio de SQA3D (escenas de interiores tipo ScanNet); no es un LLM de propósito general.
- La model card no documenta arquitectura, parámetros, contexto ni idiomas, lo que dificulta su evaluación previa a producción.
- Riesgo de sobreajuste al benchmark SQA3D y a la distribución de escenas de ScanNet.
- El artículo aborda explícitamente el sesgo lingüístico; el checkpoint "debiased" puede tener menor precisión bruta que variantes no debiased, a cambio de mayor fidelidad visual.
- Requiere el código y las dependencias de MMDetection3D del repositorio GitHub del autor; no es un modelo plug-and-play.
- Licencia Apache 2.0 permite uso comercial, pero el dataset SQA3D y ScanNet tienen sus propias licencias que deben respetarse.
- Sin datos de benchmarks publicados en la información disponible; no se puede validar su rendimiento sin ejecutar la evaluación.
- Fecha de creación del repo (2026-12-07) y publicación del paper (AAAI 2027): verificar disponibilidad y estabilidad del código asociado.

## Enlaces

- Hugging Face: https://huggingface.co/VictorWvv/ATOM
- Repositorio GitHub (código y uso): https://github.com/Victorvv-1024/ATOM
- Paper: *Decomposing Language Priors and Visual Contributions in 3DQA: Where Do Answers Come From?* (AAAI 2027), autores Haodi Weng, Jingyao Zheng, Lik-Hang Lee. No se proporciona URL directa en la información disponible.
