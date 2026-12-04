# wkim97/Llama-3.2-3B-AdKnob

## Resumen

Llama-3.2-3B-AdKnob es un adaptador LoRA (checkpoint PEFT) entrenado sobre meta-llama/Llama-3.2-3B-Instruct para el control y etiquetado de la intensidad publicitaria en texto generado por LLM. Lo desarrolla un equipo academico (Woo Jae Kim, Seongho Keum, Joonsung Jeon, Suhyeon Ha, Sooel Son y Sung-eui Yoon) en el marco del trabajo "AdKnob: Ad Intensity Control and Labeling for LLM-Native Advertising", presentado en NeurIPS 2026.

El modelo resuelve un problema concreto: dado un anunciante (marca), un texto publicitario y una pregunta del usuario, genera una respuesta en la que la mencion de la marca aparece con un nivel de intensidad controlable (el parametro `level`), y ademas permite etiquetar que frases de la respuesta son publicitarias mediante puntuaciones por span. Es relevante porque aborda la publicidad nativa en asistentes conversacionales, un area donde los LLM genericos no ofrecen control explicito sobre cuanto se "vende" en cada respuesta.

Se distribuye exclusivamente como adaptador LoRA (pesos safetensors, ~0,1 GB de repositorio) sobre el modelo base de 3B parametros de Meta, por lo que requiere cargar el modelo base y aplicar el adaptador mediante PEFT. El entrenamiento emplea DPO y el dataset propio wkim97/MI-KnobSet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.2 3B, 128k tokens segun especificacion de Meta) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Llama-3.2-3B-Instruct, un transformer decoder-only de 3B parametros con atencion causal estandar. El adaptador se entrena con DPO (Direct Preference Optimization) segun las etiquetas del repositorio, sobre el dataset wkim97/MI-KnobSet, orientado a aprender el mapeo entre un nivel de intensidad publicitaria (`level`) y la forma en que la marca se integra en la respuesta.

La innovacion tecnica del trabajo AdKnob no reside en la arquitectura del modelo sino en el esquema de control: la codificacion del prompt incluye marca, copy publicitario, pregunta y nivel de intensidad, y el modelo aprende tanto a generar respuestas con esa intensidad como a puntuar por spans que oraciones son publicitarias (funcion `label_response` con umbral `TAU`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles del proceso de RLHF/DPO mas alla de lo indicado.

## Capacidades

- Generacion de texto condicionada por un nivel de intensidad publicitaria ajustable (parametro `level`).
- Insercion controlada de menciones de marca y copy publicitario en respuestas a preguntas del usuario.
- Etiquetado de respuestas: puntuacion por span de que oraciones son publicitarias, con umbral configurable (`TAU`).
- Razonamiento y generacion heredados de Llama-3.2-3B-Instruct (texto, codigo basico, matematicas elementales).
- Soporte multilingue heredado del modelo base; idiomas concretos del adaptador no disponibles.
- No se documenta soporte de tool calling, function calling ni modo thinking especifico en la informacion proporcionada.

## Casos de uso

- Investigacion sobre publicidad nativa en LLM: permite experimentar con la insercion controlada de marcas en respuestas generadas y medir el efecto del nivel de intensidad, usando el codigo del repositorio AdKnob.
- Etiquetado de datasets publicitarios: la funcion `label_response` permite anotar automaticamente que oraciones de una respuesta son promocionales, util para construir corpus de deteccion de publicidad.
- Evaluacion de sesgo comercial en asistentes: sirve como modelo de referencia para estudiar como varian las respuestas cuando se inyecta intencion publicitaria a distintos niveles.
- Prototipos de asistentes con monetizacion controlada: en entornos de investigacion, permite generar respuestas donde la mencion de marca sea explicita y medible, con trazabilidad por span.
- Auditoria de contenido generado: combinado con el etiquetador, permite verificar a posteriori si una respuesta contiene fragmentos publicitarios y en que grado.
- Experimentos de alineacion con DPO: el adaptador y el dataset MI-KnobSet sirven como caso de estudio de entrenamiento por preferencias para una tarea de control fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa ~0,1 GB; el modelo base de 3B requiere aproximadamente 6-7 GB en FP16 y 2-3 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas de 4-6 GB con cuantizacion del modelo base.
- Opciones de despliegue: carga mediante PEFT y Transformers (como muestra la model card); el base puede servirse con vLLM o TGI, aunque la aplicacion del adaptador requiere verificar compatibilidad con dichos servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-AdKnob | 3B + LoRA | no disponible | Control de intensidad publicitaria (DPO/LoRA) | llama3.2 | Hugging Face (adaptador) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | Instrucciones generales | llama3.2 | Hugging Face |
| Adaptadores LoRA de control de estilo | variable | heredado | Control de tono/estilo generico | segun base | Hugging Face |

No se dispone de comparativas de rendimiento publicadas frente a alternativas especificas de publicidad nativa en LLM.

## Limitaciones y advertencias

- El modelo esta disenado para insertar publicidad: su uso en produccion sin transparencia hacia el usuario puede constituir publicidad encubierta y vulnerar normativas de consumo y publicidad.
- Riesgo de alucinacion heredado del base de 3B, especialmente en afirmaciones sobre productos o servicios de la marca inyectada.
- El adaptador depende del modelo base Llama-3.2-3B-Instruct; no es un modelo autonomo y requiere cargar ambos.
- Idiomas soportados y calidad multilingue del adaptador no documentados; el ajuste esta orientado presumiblemente al ingles.
- Licencia Llama 3.2 Community License: restricciones de uso comercial, obligacion de atribucion ("Built with Llama") y clausulas de uso aceptable que deben revisarse antes de cualquier despliegue.
- Repositorio con muy pocas descargas (22) y sin likes: ecosistema minimo, poca validacion externa y riesgo de mantenimiento.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad; no recomendable en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/wkim97/Llama-3.2-3B-AdKnob
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper (arXiv): https://arxiv.org/abs/2611.00822
- Codigo: https://github.com/wkim97/AdKnob
- Dataset: https://huggingface.co/datasets/wkim97/MI-KnobSet
