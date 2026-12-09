# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd3520-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd3520-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador se ha entrenado específicamente para tool calling estructurado y para la abstención correcta cuando las herramientas ofrecidas no son relevantes para la consulta. El entrenamiento combina una fase de supervised fine-tuning (SFT) de 2.800 actualizaciones con una fase posterior de on-policy distillation (OPD) de 3.520 actualizaciones, en la que un profesor congelado Qwen2.5-3B-Instruct guía al estudiante sobre sus propias respuestas generadas.

El modelo resuelve un problema concreto: que modelos muy pequeños (0,5B parámetros) puedan emitir llamadas a funciones con formato correcto y, sobre todo, sepan abstenerse cuando ninguna herramienta disponible es aplicable. Este segundo punto es crítico en producción, ya que un modelo que siempre invoca herramientas produce errores silenciosos difíciles de depurar. El adaptador forma parte de un estudio más amplio del autor sobre post-entrenamiento eficiente en una GPU de consumo, publicado en Research Square.

La relevancia actual radica en su tamaño: con 0,5B parámetros y un adaptador LoRA ligero, es desplegable en hardware muy modesto, lo que lo hace atractivo para agentes embebidos, automatizaciones de bajo coste y pipelines donde la latencia y el consumo importan más que la calidad general del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); requiere cargar sobre el base Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar, entrenado originalmente por Alibaba con datos multilingües y alineamiento por instrucciones. El adaptador LoRA modifica las proyecciones del modelo base con matrices de bajo rango, lo que mantiene el coste de almacenamiento y de inferencia muy bajo (el repositorio ocupa 0,0 GB según Hugging Face, indicativo de un adaptador de pocos MB).

El entrenamiento se realizó en dos fases sobre el dataset uygarkurt/xlam-tool-calling-mixed. Primero, 2.800 actualizaciones de SFT (0,4 horas) para enseñar el formato de tool calling. Después, 3.520 actualizaciones de on-policy distillation (1,3 horas) en las que el estudiante genera respuestas y aprende de las distribuciones de probabilidad token a token de un profesor congelado Qwen2.5-3B-Instruct. El objetivo declarado es doble: mejorar la precisión de las llamadas y, especialmente, aprender a abstenerse cuando las herramientas ofrecidas no son relevantes. El tiempo total de entrenamiento reportado es de 1,7 horas en una GPU de consumo.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emisión de llamadas a funciones con nombre y argumentos en el formato del dataset xLAM.
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no invocar funciones cuando ninguna es aplicable.
- Razonamiento multi-paso limitado, heredado del modelo base, suficiente para cadenas cortas de llamadas a herramientas.
- Capacidades multilingües limitadas al inglés según la model card (el base soporta más idiomas, pero el adaptador se ha entrenado solo en inglés).
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Agentes de automatización de bajo coste: el adaptador permite desplegar un agente que invoca APIs concretas (consultas a bases de datos, envío de correos, operaciones CRUD) en entornos con recursos muy limitados, gracias a sus 0,5B parámetros y a la posibilidad de ejecutarse en CPU o GPU de gama baja.
- Enrutamiento de intenciones con abstención: en un sistema con un conjunto fijo de herramientas, el modelo puede decidir si la consulta del usuario corresponde a alguna de ellas o debe escalarse a un humano o a un modelo mayor, aprovechando la mejora en la métrica de irrelevancia.
- Preprocesado de consultas en pipelines RAG: el modelo puede transformar la pregunta del usuario en una llamada estructurada a un buscador o a una API de recuperación antes de pasar el contexto a un modelo mayor.
- Clasificación y extracción estructurada: usar el tool calling como mecanismo para forzar salidas JSON con campos definidos (extracción de entidades, normalización de datos de formularios).
- Prototipado rápido de agentes: al ser un adaptador LoRA de pocos MB, permite iterar y comparar variantes de prompts y esquemas de herramientas sin coste de infraestructura.
- Filtrado previo en sistemas multiagente: actuar como primer nivel que descarta consultas no accionables antes de invocar modelos más caros, reduciendo coste y latencia global.

## Benchmarks y rendimiento

Resultados reportados por el autor (porcentajes, checkpoint final SFT + OPD frente al adaptador SFT inicial):

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial | SFT 2.800 | 39,80% | 18,40% | 29,57% | 75,88% | 95,76% | 51,76% | 83,33% | 58,83% | 0,4 |
| SFT + OPD (este adaptador) | OPD 3.520 | 39,78% | 18,80% | 29,94% | 67,09% | 86,92% | 57,38% | 100,00% | 10,07% | 1,7 |

Notas del autor: xLAM ETC es precisión exacta de llamada a herramienta; xLAM FNA es precisión del nombre de función; ambas sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el límite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa precisión estricta a nivel de prompt.

Observación: la fase OPD mejora BFCL Single-turn FC (51,76% a 57,38%) y Relevance (83,33% a 100%), pero empeora xLAM ETC (75,88% a 67,09%), xLAM FNA (95,76% a 86,92%) e Irrelevance (58,83% a 10,07%). Es decir, el modelo se vuelve más conservador y rechaza más, a costa de precisión en llamadas y de falsos rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 ocupa aproximadamente 1 GB; el adaptador LoRA añade unos pocos MB. En cuantización de 4 bits el base baja de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, T4). También ejecutable en CPU con llama.cpp u Ollama, aunque el adaptador PEFT requiere conversión a GGUF para esos runtimes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU y CPU.
- Opciones de despliegue: transformers + PEFT (ruta nativa del adaptador), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera throughput alto en GPU de consumo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | 32.768 | Entrenado explícitamente, con abstención | No disponible | Hugging Face (43 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Parcial, sin entrenamiento específico | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Parcial | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 | Parcial | Apache 2.0 (Qwen license para algunos tamanos) | Hugging Face |

No se dispone de benchmarks comparativos directos con estos modelos en la información proporcionada. La comparación relevante es interna: el adaptador mejora BFCL Single-turn FC frente a su versión SFT, pero sacrifica precisión en xLAM ETC y FNA.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial del adaptador; hay que verificar la licencia del modelo base Qwen2.5-0.5B-Instruct (Apache 2.0) y contactar con el autor para el adaptador.
- Solo inglés: la model card declara únicamente inglés, aunque el base soporta más idiomas; el adaptador puede degradar el rendimiento en otros idiomas.
- Modelo muy pequeño: MMLU de 39,78% y MATH-500 de 18,80% indican capacidad de razonamiento y matemáticas muy limitada; no es adecuado para tareas que requieran conocimiento general amplio.
- Regresión en precisión de llamadas tras OPD: xLAM ETC cae de 75,88% a 67,09% y FNA de 95,76% a 86,92%; el modelo tiende a rechazar llamadas válidas (Irrelevance baja al 10,07%).
- Riesgo de alucinación en argumentos: como todo modelo pequeño, puede inventar valores de parámetros plausibles pero incorrectos.
- Límite de prompt de 640 tokens en la evaluación xLAM: no se han evaluado consultas más largas en ese benchmark, lo que limita la confianza en contextos extensos.
- Dataset y evaluación propios: los benchmarks xLAM y BFCL son agregados específicos del estudio, no directamente comparables con cifras públicas de otros modelos.
- Repositorio con 0 descargas efectivas relevantes (43 descargas, 0 likes): poca validación comunitaria; conviene evaluar en el caso de uso concreto antes de producción.
- Requiere cargar el adaptador sobre el base Qwen2.5-0.5B-Instruct; no es un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd3520-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento (Post-Training Lab): https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
