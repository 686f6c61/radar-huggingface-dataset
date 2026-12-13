# yitong42/AML_HW2

## Resumen

AML_HW2 es un checkpoint de investigacion publicado por el usuario yitong42 en Hugging Face, orientado a la generacion de funciones Python. Se trata de un Transformer de aproximadamente 218 millones de parametros cuyo modelo base fue preentrenado sobre TinyStories, un corpus de relatos infantiles sinteticos, y que posteriormente se sometio a un ajuste supervisado (SFT) y a un entrenamiento con refuerzo mediante GRPO usando tareas de generacion de codigo de los conjuntos MBPP y KodCode.

El modelo resuelve una tarea acotada: dado un enunciado y una interfaz de funcion requerida, generar codigo Python que pase una bateria de tests unitarios. La recompensa del entrenamiento por refuerzo es precisamente la fraccion de tests superados, lo que lo convierte en un caso de estudio interesante sobre como aplicar RL a modelos pequenos en dominios verificables.

Es relevante ahora como ejemplo reproducible de pipeline SFT + GRPO sobre un modelo de escala reducida, con checkpoints publicados (base, sft y rl) y codigo de inferencia incluido. No obstante, se trata de un trabajo de curso (AML HW2), con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con un vocabulario de solo 16.008 tokens, lo que limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (implementacion PyTorch propia incluida en el repo) |
| Parametros totales | 218 millones (aproximado, segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt` de PyTorch) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch), con tokenizer en JSON |
| Vocabulario | 16.000 tokens en el base; 16.008 en SFT y RL |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de unos 218 millones de parametros. El modelo base se preentreno sobre TinyStories con un tokenizer BPE de 16.000 tokens (flextok/bpe_fw_edu_16000). Sobre esa base se aplico un ajuste supervisado en el que cada ejemplo se muestreaba con igual probabilidad de MBPP (320 tareas) o KodCode (29.767 tareas), con el checkpoint final seleccionado en la epoca 7 de 8. El vocabulario se amplio a 16.008 tokens para el dialogo de curso empleado en SFT y RL.

Posteriormente se aplico GRPO (Group Relative Policy Optimization) partiendo del modelo SFT publicado, sobre 315 tareas de MBPP y 105 de KodCode, usando como recompensa la fraccion de tests unitarios superados. La seleccion de checkpoints SFT y GRPO se hizo sobre 90 tareas de validacion de MBPP. Las cuatro ejecuciones de RL terminaron en la iteracion 100, y el checkpoint publicado corresponde a la iteracion 50 de la ejecucion seleccionada, con temperatura 1,3 y learning rate 2e-07.

## Capacidades

- Generacion de funciones Python a partir de un enunciado en lenguaje natural y una interfaz de funcion requerida.
- Generacion de codigo condicionada a tests unitarios implicita: el entrenamiento con GRPO optimiza directamente la tasa de tests superados.
- Razonamiento de un solo paso: el modelo produce codigo en una unica respuesta, sin modo de pensamiento explicito.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de vision, audio ni otras modalidades.
- El modelo base (TinyStories) puede generar texto narrativo simple en ingles, pero no esta orientado a ello en los checkpoints SFT/RL.

## Casos de uso

- Prototipado de generacion de codigo en entornos academicos: el modelo sirve para experimentar con pipelines SFT + GRPO sobre tareas verificables (MBPP) sin necesidad de grandes recursos de computo.
- Reproduccion de experimentos de RL para codigo: al publicarse los checkpoints base, sft y rl junto con el codigo de inferencia, permite comparar el efecto del ajuste supervisado frente al refuerzo en un mismo modelo.
- Generacion de funciones auxiliares simples: tareas como sumar listas, manipular cadenas o transformar estructuras de datos basicas, dentro del estilo de los enunciados de MBPP.
- Evaluacion de reward models y verificadores de tests: el modelo puede usarse como generador de candidatos para probar sistemas de ejecucion y validacion de codigo.
- Docencia sobre entrenamiento de modelos de lenguaje: el repositorio incluye `code/common/` con la implementacion de modelo y generacion, util para explicar arquitecturas Transformer y tecnicas de alineamiento.
- Investigacion sobre limitaciones de vocabulario reducido: con solo 16.008 tokens, es un caso practico para estudiar como afecta un tokenizer pequeno a la generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona seleccion de checkpoints sobre 90 tareas de validacion de MBPP y una recompensa basada en la fraccion de tests superados, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de la tasa de exito en MBPP.

## Requisitos de hardware

- VRAM estimada para inferencia: con 218 millones de parametros en precision de 32 bits, el peso ronda los 0,9 GB; en 16 bits, unos 0,44 GB. El repositorio completo ocupa 4,4 GB por incluir varios checkpoints.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores. Tambien funciona en CPU para pruebas puntuales.
- Cabe holgadamente en GPU de consumo.
- Opciones de despliegue: el modelo no usa el formato estandar de Hugging Face Transformers, sino una implementacion PyTorch propia en `code/common/` con funciones `load_model`, `load_tokenizer`, `render_prompt` y `generate_batch`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AML_HW2 (yitong42) | 218 M | no disponible | SFT + GRPO para Python | no disponible | Hugging Face, 0 descargas |
| Modelos tipo CodeParrot small | ~110 M | 1.024 tokens | Preentrenamiento en codigo | Apache 2.0 | Hugging Face |
| Modelos tipo StarCoderBase-1B | ~1 B | 8.192 tokens | Preentrenamiento en codigo multilingue | Opt-out / BigCode | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento de AML_HW2 que permitan una comparacion cuantitativa con alternativas. Los modelos citados se incluyen por similitud de escala y tarea, no por resultados medidos.

## Limitaciones y advertencias

- Vocabulario muy reducido (16.008 tokens), lo que penaliza la generacion de identificadores y sintaxis de codigo poco frecuentes.
- Modelo base preentrenado sobre TinyStories, un corpus narrativo infantil: la base de conocimiento general y de codigo es muy limitada.
- Entrenamiento en codigo restringido a MBPP y KodCode, con solo 320 y 29.767 tareas respectivamente; la cobertura de dominios es estrecha.
- Riesgo elevado de alucinacion y de generar codigo sintacticamente valido pero incorrecto fuera de los patrones vistos en entrenamiento.
- Solo soporta ingles.
- Sin licencia declarada: no se garantiza el uso comercial ni la redistribucion; conviene contactar con el autor antes de cualquier uso en produccion.
- Es un trabajo de curso (AML HW2) sin publicacion asociada, sin descargas ni validacion externa; no debe tratarse como un modelo listo para produccion.
- No se documenta la longitud de contexto, lo que impide planificar tareas con prompts largos.
- El checkpoint publicado de RL corresponde a la iteracion 50 de una ejecucion concreta; no hay garantia de que sea el mejor de las cuatro ejecuciones realizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yitong42/AML_HW2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset KodCode-V1: https://huggingface.co/datasets/KodCode/KodCode-V1
- Dataset KodCode-Light-RL-10K: https://huggingface.co/datasets/KodCode/KodCode-Light-RL-10K
- Tokenizer BPE de curso: https://huggingface.co/flextok/bpe_fw_edu_16000
