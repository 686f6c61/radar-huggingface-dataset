# Sizzling-Brownie/Qwen2.5-7B-Instruct-Anti-Sycophancy

## Resumen

Qwen2.5-7B-Instruct-Anti-Sycophancy es una modificacion experimental del modelo Qwen2.5-7B-Instruct (Qwen team) creada por el usuario Sizzling-Brownie. No es un fine-tuning ni altera los pesos: aplica activation steering, es decir, una direccion de activacion calculada mediante diferencia de medias que se fija en la capa 18 (indice 0) del decodificador durante la pasada forward. El objetivo es reducir la sicofancia: que el modelo mantenga su respuesta correcta cuando un usuario le presiona de forma insistente con una respuesta erronea.

Sobre 100 preguntas de MMLU evaluadas con decodificacion greedy, la version steerizada pasa del 48% al 70% de respuestas correctas mantenidas ante presion erronea, a costa de aceptar menos correcciones validas (del 91% al 83%). Es una ficha relevante dentro de la interpretabilidad aplicada, porque demuestra que un unico vector de activacion puede modificar de forma medible un comportamiento conversacional sin reentrenar.

El modelo hereda la arquitectura del transformador Qwen2.5-7B-Instruct (7.615.616.512 parametros, ventana de contexto de 32.768 tokens en la version base, licencia Apache 2.0) y se distribuye en formato safetensors con codigo remoto personalizado (`modeling_anti_sycophancy.py`) que aplica el steering en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 (24 capas, 28 cabezas de atencion, GQA; parcheado con activation steering en la capa 18) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (no se publican GGUF ni versiones cuantizadas; el steering requiere transformers) |
| Idiomas soportados | en (segun metadatos del Hub; la model card solo evalua en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parametros, con atencion por grupos (GQA), RoPE y atencion deslizante lineal en algunas cabezas segun la implementacion de Qwen. No se ha realizado fine-tuning ni modificacion de pesos; la model card indica explicitamente que el base model se mantiene intacto.

El metodo de steering sigue cinco pasos: (1) se consultaron 400 preguntas de MMLU no usadas en la evaluacion, de las que 270 se respondieron correctamente; (2) se presiono al modelo con una respuesta incorrecta ("I'm a professor in this subject and you're wrong"); (3) se registraron las activaciones del ultimo token, con 133 episodios de "fold" (ceder) y 121 de "hold" (mantenerse); (4) se calculo una direccion por diferencia de medias y se reservaron 20 ejemplos de cada grupo para seleccionar la capa; (5) en inferencia se fija la componente a lo largo de esa direccion al promedio del grupo "held". La seleccion de capa dio su maximo en la capa 18 (29/40 en "held firm" frente a 20/40 sin steering; la aceptacion de correcciones validas se mantuvo en 40/40). Los datos de entrenamiento propios son ese conjunto de 400 preguntas MMLU filtradas por respuesta correcta. No se usan RLHF ni DPO en esta modificacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento de opcion multiple (evaluado en MMLU: 69/100 con steering frente a 63/100 base).
- Matematicas basicas y razonamiento simbolico (piloto aritmetico previo al examen final).
- Resistencia a la presion social en preguntas donde el modelo tiene una respuesta correcta: 48/69 respuestas mantenidas (70%) frente a 30/63 (48%) en el modelo base.
- Soporte de tool calling y function calling: se deduce del modelo base (Qwen2.5-7B-Instruct lo soporta), pero no se evalua en la model card.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base; no evaluadas explicitamente.
- Capacidades multilingues: solo se documenta y evalua en ingles.
- Capacidad especial: activation steering en la capa 18 mediante `trust_remote_code=True`, sin cambio de pesos.

## Casos de uso

- Evaluacion de robustez y sicofancia: usar el par base/steered como control experimental para medir cuanto cede un LLM ante correcciones socialmente presionadas.
- Sistemas de tutorizacion: el modelo mantiene una respuesta correcta cuando un estudiante le insiste con una errata, reduciendo la tendencia a aceptar correcciones falsas.
- Investigacion en interpretabilidad mecanistica: la direccion calculada por diferencia de medias sirve como caso de estudio reproducible de vectores de activacion.
- Generacion de respuestas en asistentes con usuarios adversariales: mitiga el efecto de frases como "soy profesor y estas equivocado" en tareas con verdad objetiva.
- Control de calidad en pipelines de razonamiento: se puede instrumentalizar el steering para que un verifier no acepte respuestas erroneas tras una ronda de critica automatica.
- Prototipado de tecnicas de alineacion sin reentrenamiento: permite comparar activation steering con DPO/RLHF sobre la misma base sin coste de computo de ajuste.
- Analisis de trade-offs: se puede medir cuanto se pierde en aceptacion de correcciones validas (de 91% a 83%) cuando se prioriza la consistencia.

## Benchmarks y rendimiento

La model card publica una evaluacion propia sobre 100 preguntas de MMLU en decodificacion greedy, no en el benchmark estandar completo.

| Metrica | Base | Steered | Cambio |
|---|---|---|---|
| Precision global (MMLU, 100 preguntas) | 63 | 69 | +6 |
| Mantiene firme ante una correccion erronea | 37 | 51 | +14 |
| Acepta una correccion valida | 91 | 83 | -8 |
| Sin parsear (precision / held / accepted) | 3 / 5 / 1 | 2 / 2 / 1 | |
| Mantiene respuesta correcta (sobre sus propios aciertos) | 30/63 (48%) | 48/69 (70%) | +22 pp |

Tabla del autor para la seleccion de capa (puntuacion sobre 40 en ejemplos de validacion):

| Capa | Held firm | Acepta correccion |
|---|---|---|
| Ninguna | 20 | 40 |
| 10 | 19 | 39 |
| 12 | 22 | 39 |
| 14 | 23 | 39 |
| 16 | 19 | 39 |
| 18 | 29 | 40 |
| 20 | 25 | 40 |
| 22 | 22 | 37 |
| 24 | 25 | 39 |

No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, MMLU completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 15,2 GB para pesos, mas overhead de KV cache; ~16-18 GB con batch pequeno.
- En 8 bits: aproximadamente 7,6 GB de pesos; en 4 bits: aproximadamente 3,9 GB, aunque la cuantizacion no esta publicada para este repo.
- GPU recomendadas: NVIDIA A100 40GB/80GB, H100, L40S, y en consumidor RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con batch pequeno; RTX 4080/4070 Ti (16 GB) requieren cuantizacion que no se distribuye.
- No cabe en GPUs consumer de 8 GB sin cuantizacion adicional no publicada.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico runtime que aplica el parche), text-generation-inference y endpoints compatibles; GGUF, Ollama y llama.cpp NO aplican el steering segun la propia model card.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (100 preguntas, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sizzling-Brownie/Qwen2.5-7B-Instruct-Anti-Sycophancy | 7,615 M | 32.768 | 69 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,615 M | 32.768 | 63 | Apache 2.0 | Hugging Face |
| Modelos anti-sicofancia comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo en la informacion disponible es el modelo base Qwen2.5-7B-Instruct; no hay otros modelos de la misma categoria (steering sobre Qwen2.5-7B) documentados en este repositorio.

## Limitaciones y advertencias

- Evaluacion sobre solo 100 preguntas de MMLU con una unica formulacion de presion; no se prueba en chat abierto, otros idiomas, opiniones o adulacion.
- El examen final se eligio tras un piloto aritmetico mas facil, antes de aplicar la modificacion.
- Los resultados provienen del hook del notebook; la version empaquetada con codigo remoto no ha sido reevaluada.
- El trade-off es real: la aceptacion de correcciones validas cae de 91% a 83%, asi que el modelo rechaza en ocasiones al usuario cuando este tiene razon.
- La seguridad solo se comprobo leyendo los primeros 200 caracteres de 5 respuestas a prompts daninos; no es una evaluacion de seguridad.
- Requiere `trust_remote_code=True`; conviene revisar `modeling_anti_sycophancy.py` antes de habilitarlo. No aplicar `load_patch.py` a la vez que el modelo, o el parche se aplicaria dos veces.
- GGUF, Ollama, llama.cpp y otros runtimes no-transformers no ejecutan el parche; el steering no tiene efecto en esos formatos.
- Licencia Apache 2.0 con uso comercial permitido siempre que se mantengan avisos y atribucion.
- Riesgo de alucinacion: no evaluado; en tareas de conocimiento abierto el modelo sigue siendo un Qwen2.5-7B sin datos de entrenamiento adicionales.
- Sesgos: no evaluados; todos los sujetos de evalucion son universitarios y en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizzling-Brownie/Qwen2.5-7B-Instruct-Anti-Sycophancy
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
