# tuahashaikh/qwen2.5-0.5b-urdu-en-sft-direct

## Resumen

Qwen2.5-0.5B Urdu–English Chat (direct SFT baseline) es un modelo de generacion de texto bilingue urdu–ingles de 0,5B parametros, desarrollado por Muhammad Tuaha, Muhammad Hamza Faisal, Muhammad Shahzaib y Hassam Ali como proyecto de curso de LLM en la Universidad Nacional de Ciencias y Tecnologia (NUST), Islamabad. Se construye sobre Qwen/Qwen2.5-0.5B mediante ajuste fino supervisado directo (SFT) sobre aproximadamente 29.500 instrucciones en urdu e ingles, sin un paso previo de preentrenamiento continuado en urdu.

El modelo es la linea base de comparacion de un proyecto mas amplio: sirve para medir cuanto aporta el preentrenamiento continuado en urdu antes del SFT. El autor publica en paralelo el modelo principal (`qwen2.5-0.5b-urdu-en-chat`), que si incluye esa fase y obtiene una perplejidad en urdu notablemente menor (6,45 frente a 9,65 en este baseline).

Es relevante como caso de estudio de adaptacion a un idioma de bajos recursos con un presupuesto minimo: el entrenamiento se hizo en fp16 sobre una unica GPU T4 de Kaggle con LoRA (r=64, alpha=128) fusionado en los pesos finales. El resultado es un repositorio de transformers plano, sin adaptadores, listo para cargar con `AutoModelForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (modelo base Qwen2.5-0.5B); ajuste fino con LoRA fusionado |
| Parametros totales | 0,5B segun el modelo base Qwen2.5-0.5B; parametros entrenables en el ajuste: 35,2M (7,1%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16 con `torch_dtype=torch.float32` en el ejemplo de uso) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5B parametros, y se obtiene un ajuste fino por loRA (r=64, alpha=128, dropout 0,05) aplicado a las siete proyecciones de atencion y MLP del bloque, con 35,2M parametros entrenables (7,1% del total). El adaptador se fusiona en los pesos, por lo que el repositorio contiene un modelo de transformers plano. El entrenamiento se realizo en fp16 sobre una unica GPU T4 de Kaggle.

Los datos de ajuste son 29.500 ejemplos de instrucciones, aproximadamente la mitad en urdu, con 2 epocas (1.844 pasos), tasa de aprendizaje 1e-4 con decaimiento coseno y batch efectivo de 32. Las fuentes son `large-traversaal/urdu-instruct`, la parte en urdu de `CohereLabs/aya_dataset` y `yahma/alpaca-cleaned` para el ingles. No hay datos de entrenamiento por RLHF ni DPO; es SFT directo. La innovacion metodologica relevante no esta en la arquitectura, sino en el diseno experimental: este modelo es el control sin preentrenamiento continuado, lo que permite cuantificar la contribucion de esa fase en un idioma de bajos recursos.

## Capacidades

- Generacion de texto conversacional en urdu e ingles, con formato de chat via `apply_chat_template`.
- Instrucciones generales de preguntas y respuestas, resumen y traduccion bidireccional urdu–ingles.
- Mantenimiento del idioma de respuesta: el autor reporta un 97% de respuestas en el idioma correcto (frente al 70% del base y el 82% del instruct).
- Uso como asistente bilingue con mensaje de sistema que indica responder en el idioma del usuario.
- Razonamiento, matematicas y generacion de codigo: no evaluados ni documentados de forma especifica en la informacion disponible.
- Tool calling y function calling: no disponible.
- Vision y audio: no disponibles (modelo exclusivamente de texto).
- Capacidades de agente y razonamiento multi-paso: no disponibles.

## Casos de uso

- Estudio de adaptacion a idiomas de bajos recursos: el modelo sirve como linea base reproducible para medir el efecto del preentrenamiento continuado frente al SFT directo en urdu, usando el mismo dataset y los mismos hiperparametros.
- Traduccion urdu–ingles y ingles–urdu en entornos controlados: responde de forma fluida y correcta gramaticalmente, adecuado para experimentos academicos de traduccion frases cortas, aunque no como servicio de produccion.
- Generacion de respuestas conversacionales en urdu para evaluacion cualitativa: util en el modulo de dialogo de la demo (Space Urdu–English Chat) para revisar fluidez y gramatica.
- Comparacion en pipelines de evaluacion LLM-as-a-judge: el autor publica salidas de evaluacion comparadas con base e instruct, util como referencia en estudios de evaluacion bilingue con 60 prompts de QA, resumen y traduccion.
- Docencia e investigacion en ajuste fino eficiente: el repositorio y el codigo asociado documentan LoRA, fusion de adaptadores y criterios de parada personalizados, aprovechables para replicar el experimento con otro par de idiomas.
- Prototipado de asistentes bilingues en hardware de gama baja: al ser un modelo de 0,5B en texto plano, permite ejecutar demos en GPU consumer o CPU para pruebas internas sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta perplejidad y evaluacion LLM-as-a-judge (Gemini, 60 prompts, escala 1–10).

Perplejidad en texto apartado (menor es mejor):

| Modelo | Urdu | Ingles |
|---|---|---|
| Qwen2.5-0.5B (base) | 13,39 | 13,04 |
| Qwen2.5-0.5B-Instruct | 14,37 | 13,60 |
| Este modelo (solo SFT) | 9,65 | 13,92 |
| Modelo principal (preentrenamiento + SFT) | 6,45 | 12,71 |

Evaluacion LLM-as-a-judge con Gemini (60 prompts: QA, resumen y traduccion en ambos idiomas, puntuacion 1–10):

| Modelo | Global | Prompts en urdu | Prompts en ingles | Respuestas en el idioma correcto |
|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 3,48 | 1,93 | 5,03 | 70% |
| Qwen2.5-0.5B-Instruct | 3,35 | 1,13 | 5,57 | 82% |
| Este modelo (solo SFT) | 4,23 | 4,33 | 4,13 | 97% |
| Modelo principal (preentrenamiento + SFT) | 4,30 | 3,83 | 4,77 | 98% |

Comparacion cara a cara entre este modelo y el principal: el principal gana 17, empata 28 y pierde 15 de 60 prompts.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el autor no da cifras de VRAM ni de cuantizacion. El repositorio ocupa 1,0 GB (pesos en formato transformers).
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una unica T4 de Kaggle en fp16.
- GPU consumer: no hay datos publicados sobre compatibilidad con GPU consumer concretas. El modelo se ha entrenado y probado sobre una GPU T4, de consumo moderado.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `apply_chat_template`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repositorio), y cualquier runtime compatible con transformers. No se documentan soporte de GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad Urdu | Juez Global | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (SFT directo) | 0,5B | no disponible | 9,65 | 4,23 | Apache 2.0 | Hugging Face |
| qwen2.5-0.5b-urdu-en-chat (modelo principal) | 0,5B | no disponible | 6,45 | 4,30 | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | 14,37 | 3,35 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 0,5B | no disponible | 13,39 | 3,48 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte que el modelo se equivoca con frecuencia en los hechos, especialmente en urdu: su urdu es fluido y gramaticalmente correcto, pero el contenido suele ser inventado. Un modelo de 0,5B transfiere poco de lo que sabe en ingles al urdu.
- Riesgo de alucinacion alto: no debe usarse como fuente de respuestas en produccion.
- Problema conocido de generacion: la incrustacion de `<|im_end|>` del modelo base esta poco entrenada y LoRA mantiene las incrustaciones congeladas, por lo que al terminar una respuesta la distribucion del siguiente token es casi plana y el modelo emite tokens basura (caracteres coreanos o chinos, `U+FFFD`, o cadenas como `FilterWhere`, `PostalCodes`, `_Parms`, `RowAtIndexPath`). Hay que recortar la salida en el primer token de este tipo; el autor proporciona una expresion regular y un `StoppingCriteria` (`src/utils/clean_output.py`).
- Rendimiento inferior en ingles respecto al modelo principal (juez 4,13 frente a 4,77) y peor perplejidad en urdu que ese mismo modelo (9,65 frente a 6,45).
- Limitaciones de idioma: solo urdu e ingles; no hay evaluacion documentada de otros idiomas ni de capacidad de codigo, matematicas o tool calling.
- Restricciones de licencia: Apache 2.0 como el modelo base; los datasets de entrenamiento conservan sus propias licencias, que deben revisarse por separado si se reutilizan.
- Artefacto de investigacion: es un modelo de curso con 13 descargas y 0 likes en el momento de la consulta, sin garantias de mantenimiento ni evaluacion exhaustiva; no hay datos publicados de contexto maximo ni de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-en-sft-direct
- Modelo principal (preentrenamiento + SFT): https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-en-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Demo (Space): https://huggingface.co/spaces/tuahashaikh/urdu-english-chat
- Codigo, informe y evaluaciones: https://github.com/TUAHASHAIKH/LLM-project
- Dataset urdu-instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
