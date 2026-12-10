# seekerhuang/hintfork

## Resumen

HintFork es un conjunto de dos adaptadores LoRA publicados por el investigador seekerhuang (Tengjun Huang) sobre el modelo base Qwen2.5-VL-7B-Instruct. Su objetivo es mejorar el razonamiento multimodal, en concreto el razonamiento visual-matematico, mediante una metodologia de entrenamiento que convierte las pistas de un profesor en hipotesis verificables en lugar de imitar directamente sus respuestas. El trabajo se asocia al articulo "Every Hint Is a Hypothesis: Teaching Reasoning Without Imitation" (arXiv:2612.09090).

El modelo no es un modelo completo, sino un adaptador (relacion `adapter` respecto al base) de 40,7 millones de parametros por adaptador, con rango LoRA 16 y alpha 32, aplicado sobre las proyecciones de atencion y MLP del modelo de lenguaje y sobre el fusionador de vision. Se distribuyen dos variantes: `geo`, entrenada sobre Geometry3K, y `mmk`, entrenada sobre MMK12.

Es relevante ahora porque propone una alternativa al aprendizaje por imitacion (SFT clasico) en el ajuste de modelos de razonamiento, apoyandose en aprendizaje por refuerzo con recompensas derivadas de la diferencia entre continuaciones con y sin pista. En inferencia, el estudiante razona solo a partir de la imagen y la pregunta, sin necesidad de la pista del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen2.5-VL-7B-Instruct (vision-language model) |
| Parametros totales | 7B en el modelo base; 40,7M por adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en PyTorch, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`adapters.pt`) |
| Rango LoRA / alpha | 16 / 32 |
| Tamano del repositorio | 0,3 GB |
| Modelo base (revision fijada) | Qwen/Qwen2.5-VL-7B-Instruct (rev. cc594898137f460bfe9f0759e9844b3ce807cfb5) |

## Arquitectura y entrenamiento

HintFork se apoya en el modelo base Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7B parametros con capacidad de vision-lenguaje. Sobre el se aplican adaptadores LoRA de rango 16 y alpha 32 en las proyecciones de atencion y MLP del modelo de lenguaje y en el fusionador de vision (vision merger). Cada adaptador tiene 40,7M parametros entrenables y se aplica sobre una revision fijada del modelo base.

La innovacion metodologica es el esquema de entrenamiento descrito en la model card: en un prefijo escrito por el estudiante, un profesor con premisas visuales adicionales propone un siguiente paso breve; el estudiante muestrea respuestas que comienzan con ese paso y respuestas procedentes de otras continuaciones, y la diferencia de recompensa indica si el paso ayudo. Se trata por tanto de un esquema de aprendizaje por refuerzo que convierte la pista del profesor en una hipotesis comprobable, en lugar de imitar sus respuestas. Los dos adaptadores se entrenan por separado, uno sobre Geometry3K y otro sobre MMK12. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Razonamiento visual-matematico: resolucion de problemas de geometria y matematicas a partir de imagenes.
- Generacion de solucion y respuesta final a partir de imagen y pregunta (pipeline image-text-to-text).
- Razonamiento multimodal: interpretacion conjunta de imagen y texto.
- Razonamiento matematico con pasos intermedios.
- Inferencia sin pista del profesor: el estudiante razona solo con imagen y pregunta.
- Evaluacion en benchmarks de razonamiento visual y matematico (MathVerse, MathVista, MathVision, WeMath, HallusionBench).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Tutoria de geometria asistida por imagen: el adaptador `geo` recibe un enunciado y su figura y produce una solucion paso a paso con respuesta final, adecuado para plataformas educativas que necesitan resolver problemas de Geometry3K.
- Evaluacion automatica de razonamiento matematico visual: usando el pipeline `infer` y `score` del repositorio, se pueden generar respuestas y puntuarlas sobre conjuntos de validacion para medir calidad de soluciones.
- Investigacion en aprendizaje por refuerzo para MLLM: el esquema de hipotesis del profesor sirve como referencia reproducible para experimentar con recompensas basadas en diferencias de continuacion.
- Clasificacion y resolucion de problemas matematicos de nivel escolar (MMK12): el adaptador `mmk` aborda problemas de matematicas de secundaria con soporte de imagen.
- Benchmarking de robustez fuera de distribucion: el pipeline `--split ood` permite evaluar el modelo en MathVerse, MathVista, MathVision, WeMath y HallusionBench para medir generalizacion.
- Prototipado de asistentes multimodales sobre Qwen2.5-VL: al ser un adaptador ligero (40,7M parametros), se puede cargar sobre el base fijado para experimentar con bajo coste de almacenamiento.
- Analisis de figuras y diagramas con razonamiento textual: util en herramientas que requieren interpretar diagramas y justificar una respuesta numerica.

## Benchmarks y rendimiento

| Adaptador | Dataset de entrenamiento | Precision ID (%) | Media OOD (%) |
|---|---|---:|---:|
| `geo` | Geometry3K | 50,08 | 57,90 |
| `mmk` | MMK12 | 68,69 | 58,89 |

La precision ID se mide sobre la particion reservada del dataset correspondiente. La media OOD pondera por igual MathVerse, MathVista, MathVision, WeMath y HallusionBench. No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- El modelo base Qwen2.5-VL-7B-Instruct requiere una GPU con memoria suficiente para 7B parametros; el adaptador anade solo 40,7M parametros, por lo que el coste de memoria adicional es minimo.
- VRAM estimada: no disponible de forma explicita; depende de la precision y del backend de inferencia del modelo base.
- El ejemplo oficial se ejecuta en Linux con Python 3.11, CUDA y `torch==2.11.0` con `torchvision==0.26.0` (indice cu128), en una sola GPU (`--gpus 0`).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Despliegue: el repositorio oficial proporciona el cargador `hintfork` con comandos `download`, `infer` y `score`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HintFork (adaptador) | 7B base + 40,7M LoRA | no disponible | LoRA RL sobre Qwen2.5-VL-7B | apache-2.0 | Hugging Face + GitHub |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | VLM generalista | apache-2.0 | Hugging Face |
| Alternativas de razonamiento visual-matematico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks comparables con otros modelos de la misma categoria, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y aplicar los pesos sobre una revision concreta del modelo base Qwen2.5-VL-7B-Instruct.
- El entrenamiento se limita a dos datasets especificos (Geometry3K y MMK12); el rendimiento fuera de esos dominios puede degradarse, como refleja la diferencia entre precision ID y OOD.
- Precision ID moderada en el adaptador `geo` (50,08 %), lo que limita su uso en produccion sin verificacion humana.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados no especificados; no hay garantia de comportamiento multilingue.
- Restricciones de licencia: apache-2.0 en el adaptador, pero el uso queda sujeto tambien a la licencia del modelo base.
- El ejemplo oficial requiere Linux, Python 3.11 y CUDA, y acceso autenticado (`hf auth login`) a codigo, pesos y datos de evaluacion.
- No se documentan integraciones con backends de inferencia de alto rendimiento ni datos de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seekerhuang/hintfork
- Codigo en GitHub: https://github.com/seekerhuang/HintFork
- Dataset de evaluacion ID: https://huggingface.co/datasets/seekerhuang/hintfork-dataset
- Articulo: https://arxiv.org/abs/2612.09090
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Revision fijada del base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct/tree/cc594898137f460bfe9f0759e9844b3ce807cfb5
- Configuracion OOD: https://github.com/seekerhuang/HintFork#ood-inference-and-scoring
