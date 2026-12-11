# tttanyamoroz/gemma-3-4b-ukrainian-math-qlora

## Resumen

Gemma-3-4B Ukrainian Math QLoRA es un adaptador LoRA entrenado sobre el modelo base google/gemma-3-4b-it para resolver problemas de matematicas de quinto grado en ucraniano. Lo desarrolla el usuario tttanyamoroz en el contexto de la asignatura de Inteligencia Artificial 2026 de la Universidad Catolica Ucraniana (UCU), como parte de la tarea 4 de un concurso en Kaggle sobre modelos de lenguaje pequenos aplicados a matematicas escolares.

El modelo no es un modelo completo, sino un adaptador PEFT (QLoRA) de 29,8 millones de parametros entrenables que se acopla al Gemma-3-4B-it original. El objetivo es mejorar la precision en la resolucion de problemas aritmeticos y de razonamiento de nivel escolar mediante ajuste supervisado (SFT) con soluciones generadas por un modelo profesor (Qwen3-8B) y verificadas contra las respuestas de referencia.

Su relevancia es acotada pero concreta: demuestra que un ajuste fino ligero sobre un modelo de 4B puede superar ampliamente a estrategias de prompting (zero-shot, CoT, few-shot, tool use) en una tarea especializada y en un idioma de bajos recursos como el ucraniano, alcanzando un 95,42% de exactitud en validacion y un 94,382% en el leaderboard publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-3-4B-it) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador: 29.802.496 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de secuencia en entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion (entrenamiento); el adaptador es compatible con el base en safetensors |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer y processor |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only de 4B parametros. El entrenamiento usa QLoRA con cuantizacion 4-bit NF4, doble cuantizacion y compute dtype FP32, con rango LoRA 16, alpha 32 y dropout 0,05. Se entreno durante 1 epoca con learning rate 1e-4, batch size 1, acumulacion de gradiente 8, longitud maxima de secuencia 1024 y 150 pasos de optimizador, sobre una NVIDIA Tesla T4 en 42,52 minutos. El enmascaramiento de perdida es solo sobre el turno del asistente.

Los datos provienen de un conjunto de competicion con 1.526 problemas etiquetados que cubren 29 habilidades, dividido de forma estratificada 80/20 con semilla 42 (1.220 entrenamiento, 306 validacion). Las soluciones se generaron con Qwen3-8B como modelo profesor exclusivamente para el split de entrenamiento y se verificaron contra las respuestas de referencia: 1.165 soluciones verificadas, 28 soluciones adicionales de redondeo algoritmico y 27 descartadas, resultando en 1.193 ejemplos finales de SFT. No se usaron respuestas de validacion ni de test para el ajuste.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel de quinto grado en ucraniano.
- Razonamiento aritmetico y de varios pasos sobre enunciados escolares.
- Formato conversacional (hereda el formato chat de Gemma-3-4b-it).
- Soporte de tool calling heredado del modelo base (no validado especificamente en este adaptador).
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado; el base soporta mas idiomas pero el adaptador esta especializado.
- No incluye modo thinking explicito ni vision entrenada en este adaptador (aunque el base Gemma-3-4b-it es multimodal, el ajuste se centra en texto matematico).

## Casos de uso

- Tutoria automatica de matematicas escolares en ucraniano: el modelo resuelve problemas de quinto grado y puede integrarse en una app educativa que explique el procedimiento paso a paso, gracias a su entrenamiento SFT sobre soluciones verificadas.
- Correccion automatica de ejercicios: dado un enunciado y una respuesta, el modelo puede generar la solucion de referencia para comparar con la del alumno, con una exactitud de validacion del 95,42%.
- Generacion de bancos de problemas resueltos: util para crear material docente en ucraniano a partir de plantillas, ya que el modelo produce soluciones coherentes con el formato del dataset de entrenamiento.
- Asistente de refuerzo en plataformas de aprendizaje adaptativo: combinado con enrutado selectivo (few-shot por habilidad) alcanza 96,73% en validacion, adecuado para decidir cuando derivar a un modo mas potente.
- Investigacion en modelos pequenos para idiomas de bajos recursos: sirve como referencia reproducible de QLoRA sobre Gemma-3-4B para ucraniano, con configuracion y datos documentados.
- Despliegue en hardware modesto: al ser un adaptador sobre un base de 4B cuantizable, puede ejecutarse en una unica GPU consumer para prototipos de bajo coste.
- Evaluacion comparativa de estrategias de prompting: el model card documenta baselines (zero-shot, CoT, few-shot, tool use) utiles para replicar experimentos.

## Benchmarks y rendimiento

Resultados sobre el split de validacion de 306 problemas (exact-match tras normalizacion):

| Estrategia | Precision en validacion |
|---|---:|
| Gemma zero-shot | 65,03% |
| MamayLM zero-shot | 67,65% |
| Gemma concise CoT | 88,56% |
| MamayLM concise CoT | 85,29% |
| Gemma few-shot | 93,46% |
| MamayLM few-shot | 87,25% |
| Gemma tool use V3 | 80,72% |
| Gemma QLoRA (este adaptador) | 95,42% |

Resultados finales de competicion:

| Estrategia | Validacion | Leaderboard publico |
|---|---:|---:|
| QLoRA | 95,42% | 94,382% |
| QLoRA + selective few-shot | 96,73% | 94,662% |

La equivalencia numerica alcanzo 96,73%. El QLoRA mejora en 1,96 puntos porcentuales el mejor baseline de prompting.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Gemma-3-4b-it en 4-bit ocupa aproximadamente 3-4 GB; en FP16 en torno a 8-9 GB. El adaptador anade unos 0,2 GB en safetensors.
- GPU recomendadas: NVIDIA Tesla T4 (usada en entrenamiento), RTX 3060/4060 con 8 GB o superiores para cuantizacion 4-bit; A100/H100 no necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando cuantizacion 4-bit; en FP16 requiere 10-12 GB.
- Opciones de despliegue: transformers + PEFT (carga del adaptador con PeftModel.from_pretrained), vLLM y TGI para servir el base fusionado, llama.cpp/Ollama si se convierte a GGUF (no documentado en el repo).
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 42,52 minutos en una T4 con 150 pasos de optimizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B Ukrainian Math QLoRA | Base 4B + adaptador 29,8M | No disponible (entrenamiento 1024) | QLoRA SFT matematicas ucraniano | Gemma | Hugging Face (adaptador) |
| google/gemma-3-4b-it | 4B | No disponible en la informacion | Modelo base multimodal instruct | Gemma | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion | Modelo profesor, instruct | No disponible en la informacion | Hugging Face |
| MamayLM | No disponible | No disponible | Baseline ucraniano evaluado | No disponible | No disponible |

## Limitaciones y advertencias

- Especializado exclusivamente en matematicas de quinto grado en ucraniano; su rendimiento fuera de ese dominio no esta validado.
- Persisten errores de razonamiento matematico y de formato de respuesta.
- Las decisiones de enrutado selectivo se eligieron con el split de validacion, lo que puede producir estimaciones optimistas.
- El rendimiento en el leaderboard privado es desconocido en el momento de publicacion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google Gemma, que imponen restricciones y obligaciones de atribucion.
- El adaptador requiere el modelo base google/gemma-3-4b-it y la libreria PEFT; no es un modelo autonomo.
- Dataset pequeno (1.193 ejemplos de SFT) y una sola epoca: riesgo de sobreajuste al formato del profesor Qwen3-8B.
- No se documentan sesgos especificos ni evaluaciones de robustez o seguridad.
- Posible riesgo de alucinacion en pasos intermedios aunque la respuesta final sea correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B
- Competicion en Kaggle: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
