# wbbing/RJA-Qwen3-1.7B

## Resumen

RJA-Qwen3-1.7B es un ajuste fino (finetune) de Qwen3-1.7B publicado por el autor wbbing, entrenado con el metodo RJA (Reason-Judge-Act, segun la model card) sobre dos conjuntos de datos propios: RJA-star-harmful-1k (1000 prompts nocivos procedentes de STAR-41K, 125 por categoria de riesgo) y RJA-star-benign-1k (882 prompts benignos emparejados con los anteriores). El objetivo es reducir la sobrerrechazo (over-refusal) en modelos de razonamiento, ensenandoles a distinguir antes de responder en lugar de rechazar de forma indiscriminada.

El modelo forma parte del trabajo "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act", presentado en ICLR 2027, que tambien libera datos, codigo y otros modelos RJA (sobre DeepSeek-R1-Distill y Qwen3-4B). Con 2.031.739.904 parametros registrados en metadatos del Hub y un tamano de repositorio de 4,1 GB, es un modelo pequeno de generacion de texto orientado a experimentacion en seguridad y alineacion de LLMs razonadores.

Su relevancia actual radica en que aborda un problema concreto de produccion: los modelos de razonamiento suelen rechazar peticiones legitimas por exceso de celo en seguridad. RJA propone un enfoque de discernimiento (juzgar antes de actuar) y libera los artefactos necesarios para reproducir el ajuste. La licencia Apache 2.0, heredada de Qwen3, facilita su uso comercial y su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-1.7B (modelo base Qwen/Qwen3-1.7B), ajustado mediante RJA; detalles internos de la arquitectura de Qwen3 no disponibles en la informacion proporcionada |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo publica safetensors; no se listan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); tamano del repo 4,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se ajusta con el metodo RJA (Reason-Judge-Act) sobre un conjunto de datos construido con prompts nocivos y benignos emparejados. Segun la model card, el entrenamiento utiliza RJA-star-harmful-1k (1000 prompts nocivos extraidos de STAR-41K, distribuidos en 125 por categoria de riesgo) y RJA-star-benign-1k (882 prompts benignos correpondientes a 882 de los nocivos). Existe tambien un conjunto de control no emparejado, RJA-star-harmful-1k-unpaired, con otros 1000 prompts nocivos de STAR-41K.

Los tags del modelo incluyen safety, over-refusal, reasoning y reinforcement-learning, lo que indica que el ajuste emplea aprendizaje por refuerzo para ensenar al modelo a razonar y juzgar una peticion antes de actuar, en lugar de responder con un rechazo generico. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de las cifras indicadas, ni los hiperparametros del proceso de RL. La evaluacion se realiza con thinking habilitado, temperatura 0,6, top-p 0,95, top-k 20 y penalizacion de repeticion 1,2, sin system prompt; el archivo generation_config.json no fija parametros de muestreo, por lo que deben pasarse explicitamente.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento (thinking) segun la evaluacion descrita en la model card.
- Discernimiento de seguridad: el ajuste RJA busca que el modelo juzgue si una peticion es nociva o benigna antes de responder, reduciendo rechazos innecesarios sobre prompts legitimos.
- Razonamiento multi-paso habilitado mediante thinking mode (etiquetas think), coherente con su condicion de modelo de razonamiento.
- Manejo de prompts benignos emparejados con prompts nocivos, orientado a distinguir casos limite.
- Capacidad conversacional multi-turno (tag conversational en el Hub), sujeta a la longitud de contexto de Qwen3-1.7B, no especificada aqui.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni agentes.

## Casos de uso

- Moderacion de contenido asistida: el modelo puede usarse para clasificar y responder a peticiones de usuario distinguiendo entre contenido nocivo y peticiones legitimas, aprovechando el entrenamiento con prompts emparejados harmful/benign para reducir falsos positivos de rechazo.
- Investigacion en alineacion y seguridad: sirve como baseline reproduccible para comparar metodos de reduccion de over-refusal, ya que los datos y el codigo estan liberados junto al modelo.
- Evaluacion de pipelines de safety en produccion: puede integrarse como componente de un filtro previo o posterior para medir cuantos rechazos innecesarios genera un asistente frente a peticiones sensibles pero validas (por ejemplo, consultas medicas o legales).
- Desarrollo de asistentes conversacionales en ingles: su naturaleza conversacional y su licencia Apache 2.0 permiten desplegarlo en prototipos de atencion al cliente donde el exceso de rechazo degrada la experiencia.
- Ajuste fino posterior (continual fine-tuning): al ser un modelo de 2,03 mil millones de parametros en safetensors, es viable reentrenarlo o adaptarlo con LoRA en una unica GPU de gama alta para dominios concretos.
- Educacion y divulgacion sobre seguridad en LLMs: el modelo y sus datasets permiten demostrar en talleres la diferencia entre rechazo indiscriminado y discernimiento informado, con ejemplos emparejados harmful/benign.
- Generacion de texto con razonamiento en entornos de bajos recursos: su tamano reducido lo hace apto para inferencia en una GPU consumer, util para experimentacion con RLHF/RL y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub (https://github.com/JunyiShu/RJA) para la evaluacion, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia basada en el tamano (2.031.739.904 parametros), en fp16 rondaria unos 4-5 GB de pesos, pero este dato no figura en las fuentes consultadas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no disponible de forma explicita; el modelo base Qwen3-1.7B esta disenado para hardware de gama media, pero la ficha no aporta datos verificados de VRAM para esta variante.
- Opciones de despliegue: el Hub etiqueta el modelo con text-generation-inference y endpoints_compatible, por lo que es compatible con TGI y con los endpoints de Hugging Face; al usar transformers como libreria, puede desplegarse tambien con vLLM o llama.cpp previa conversion, aunque no se indica que existan pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJA-Qwen3-1.7B | 2.031.739.904 | No disponible | Sin datos en la informacion | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Qwen3-1.7B (base) | No disponible en la informacion | No disponible | Referencia base; sin datos aqui | Apache 2.0 | Hugging Face |
| RJA-Qwen3-4B | No disponible en la informacion | No disponible | Sin datos en la informacion | Apache 2.0 (heredada de Qwen3) | Hugging Face |
| RJA-R1-Distill-Qwen-1.5B | No disponible en la informacion | No disponible | Sin datos en la informacion | Apache 2.0 (heredada de Qwen) | Hugging Face |
| Llama-RJA-R1-Distill-8B | No disponible en la informacion | No disponible | Sin datos en la informacion | Apache 2.0 (heredada de Llama) | Hugging Face |

Dentro de la misma familia RJA existen alternativas de mayor tamano (Qwen3-4B, R1-Distill-7B/1.5B, Llama-R1-Distill-8B) con el mismo metodo de entrenamiento; esta variante de 1.7B es la mas ligera y la unica basada en Qwen3 en la tabla de artefactos publicada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse con prompts de STAR-41K y evaluarse sin system prompt, el comportamiento puede variar segun la formulacion de la peticion.
- Riesgo de alucinacion: no se cuantifica en las fuentes; al ser un modelo de razonamiento pequeno, la generacion de justificaciones en modo thinking puede contener errores.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitacion de contexto: la longitud de contexto no se especifica en la informacion proporcionada; conviene consultar la configuracion del modelo base Qwen3-1.7B antes de desplegarlo.
- Licencia: Apache 2.0 con la advertencia expresa de que los pesos son una version modificada de Qwen3-1.7B; pueden aplicarse obligaciones de atribucion y conservacion de avisos de licencia.
- Configuracion de muestreo: generation_config.json no fija parametros, por lo que un despliegue en produccion debe pasar temperatura 0,6, top-p 0,95, top-k 20 y penalizacion de repeticion 1,2 (los valores usados en evaluacion) o los que se validen en cada caso.
- Caveat de dominio: el ajuste RJA esta orientado a reducir over-refusal; conviene verificar en pruebas propias que la reduccion de rechazos no aumenta respuestas a peticiones realmente nocivas.
- Adopcion baja: 63 descargas y 0 likes en el Hub en el momento de la actualizacion (2026-12-24), lo que implica poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/RJA-Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Coleccion RJA Data & Models: https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Repositorio de codigo: https://github.com/JunyiShu/RJA
- Paper (ICLR 2027): https://arxiv.org/abs/2612.38635
- Otros modelos de la familia:
  - https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
  - https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
  - https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
  - https://huggingface.co/wbbing/RJA-Qwen3-4B
