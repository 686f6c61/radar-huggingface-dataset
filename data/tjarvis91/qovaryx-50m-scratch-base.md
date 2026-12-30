# tjarvis91/qovaryx-50m-scratch-base

## Resumen

Qovaryx 50M scratch base es un punto de partida experimental de un modelo de lenguaje decoder-only de 50 millones de parametros, publicado por el usuario tjarvis91 (JE Horizon) en Hugging Face. Se trata de una arquitectura propia, `QovaryxForCausalLM`, entregada en fase de sustrato de investigacion: los pesos estan inicializados de forma aleatoria y no han sido entrenados, por lo que no es capaz de generar texto coherente ni de resolver tareas sin un proceso de entrenamiento previo.

El anuncio es relevante precisamente por lo que no es: representa una base reproducible para experimentos de preentrenamiento desde cero, con arquitectura, configuracion y tokenizador BPE integrados en el mismo repositorio. La configuracion publicada indica anchura de 512, 12 capas, 8 cabezas de atencion, anchura de feed-forward de 1408, vocabulario de 20.242 tokens y una longitud maxima de secuencia configurada de 1.024 tokens. No se han publicado evaluaciones de tarea (`model-index` vacio), y el autor advierte de que el tamano del nombre es una etiqueta de familia, no un resultado de benchmark.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en `pytorch_model.bin` y codigo personalizado que requiere `trust_remote_code=True`. Existe una familia mas amplia (350M, 1B y 3B) y una version v2 con clases estandar de Llama y pesos en safetensors que el propio autor recomienda para nuevos entrenamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `QovaryxForCausalLM` (decoder-only, wrapper propio de Transformers) |
| Parametros totales | 50M (etiqueta de familia; no desglosado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens configurados |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye `pytorch_model.bin`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`) |

Configuracion publicada: anchura 512, 12 capas de decoder, 8 cabezas de atencion, anchura de feed-forward 1408, vocabulario de 20.242 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denominado `QovaryxForCausalLM`, implementado mediante un wrapper personalizado de Transformers compuesto por `_qovaryx_decoder.py`, `configuration_qovaryx.py` y `modeling_qovaryx.py`. La configuracion utiliza cabezas de atencion estandar sobre una anchura de 512, con una dimension de feed-forward de 1408 y 12 capas. El peso de la configuracion (50M) y el tamano del repositorio (0,1 GB) son coherentes con un checkpoint pequeno orientado a experimentacion en una sola GPU.

No hay entrenamiento alguno detras de este checkpoint: los pesos provienen de una inicializacion aleatoria (`n = 0` evaluaciones de tarea). El repositorio incluye un tokenizador BPE y un script `train_quickstart.py` como referencia para lanzar un preentrenamiento desde cero. La model card menciona mecanismos arquitectonicos opcionales que requieren codigo y configuracion compatibles, pero aclara explicitamente que su presencia no establece rendimiento aprendido. No se dispone de datos sobre volumen de tokens, composicion del dataset ni etapas de RLHF/DPO, porque no ha habido fase de entrenamiento.

## Capacidades

- Generacion de texto: no operativa. Con pesos aleatorios, la salida es ruido estadistico y no texto coherente.
- Razonamiento y matematicas: no disponible sin entrenamiento.
- Generacion de codigo: no disponible sin entrenamiento.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo `language` declara solo `en`.
- Capacidad especial: sirve como sustrato reproducible para entrenar modelos propios desde cero, con tokenizador y wrapper incluidos.
- Interfaz de carga: `AutoConfig` y `AutoModelForCausalLM` con `trust_remote_code=True`.

## Casos de uso

- Reproduccion de experimentos de preentrenamiento: permite lanzar entrenamientos desde cero con una arquitectura fija y comparar resultados entre ejecuciones, ya que el punto de partida esta versionado.
- Investigacion sobre inicializacion y escalado: adecuado para estudiar el efecto de distintas inicializaciones, tasas de aprendizaje y curvas de perdida en un decoder-only de 12 capas y 1.024 tokens de contexto.
- Desarrollo de tokenizadores BPE propios: el repositorio incluye el tokenizador y el modelo, de modo que se puede auditar el vocabulario de 20.242 tokens frente a alternativas y comparar fertibilidad.
- Validacion de codigo personalizado de Transformers: util para comprobar la integracion de un wrapper propio (`trust_remote_code=True`) con `AutoConfig` y `AutoModelForCausalLM` en pipelines de entrenamiento propios.
- Pruebas de infraestructura y presupuesto de entrenamiento: un checkpoint de 50M con contexto de 1.024 permite medir throughput, memoria por GPU y estabilidad del pipeline antes de escalar a 350M, 1B o 3B de la misma familia.
- Material docente y de documentacion: sirve como ejemplo didactico de configuracion de un transformer, incluyendo la distincion explicita entre checkpoint inicializado y checkpoint entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor declara una lista de resultados vacia, y la model card indica que no se reclama ningun resultado de rendimiento de tarea para estos pesos aleatorios. Cualquier medicion realizada sobre este checkpoint reflejaria unicamente el azar de la inicializacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 0,1 GB y el autor declara explicitamente que no certifica un ajuste concreto de memoria en GPU ni soporte universal en CPU.
- GPU recomendadas: no disponibles. Ningun modelo ha sido validado por el autor sobre A100, H100 ni RTX 4090.
- Ajuste en GPU de consumo: no certificado por el autor; su tamano de 50M y el repo de 0,1 GB apuntan a que cabria en GPU de consumo y en CPU, pero esta inferencia no esta respaldada por una medicion publicada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la unica interfaz documentada. No hay exportacion a GGUF, no hay integracion declarada con vLLM, TGI ni Ollama, y el campo `inference: false` de la model card desaconseja el uso en el widget de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx 50M scratch base (v1) | 50M | 1.024 | Sin entrenar (pesos aleatorios) | Apache-2.0 | `pytorch_model.bin`, `trust_remote_code` |
| Qovaryx 50M scratch base v2 | 50M | No disponible en la informacion disponible | Sin entrenar (pesos aleatorios) | No disponible en la informacion disponible | Safetensors, `LlamaForCausalLM` estandar; recomendado por el autor |
| Qovaryx 350M / 1B / 3B v1 | 350M / 1B / 3B | No disponible en la informacion disponible | Sin entrenar (misma familia) | Apache-2.0 en este repo | Misma interfaz de wrapper propio |
| Alternativas de modelos pequenos entrenados y etiquetados para uso generico | 50M-100M | No disponible | Entrenadas y con benchmarks publicados | Variable | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de otras familias en la informacion proporcionada para establecer una comparativa cuantitativa creible. La comparativa anterior se limita a la familia Qovaryx documentada en la propia model card.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no produce texto coherente. Entrenar o ajustar es un requisito, no una mejora opcional.
- Cero evaluaciones de tarea (`n = 0`): no existe ninguna medida de calidad ni intervalo de confianza aplicable.
- Riesgo de alucinacion: no procede evaluarlo en un checkpoint sin entrenar; cualquier salida es ruido y no debe presentarse como informacion.
- Sobreinterpretacion del nombre: el autor advierte de que "50M" es una etiqueta de familia y no un resultado de benchmark, y que no certifica ajuste de memoria ni soporte de hardware.
- Codigo personalizado: la carga requiere `trust_remote_code=True`. Debe revisarse `_qovaryx_decoder.py`, `configuration_qovaryx.py` y `modeling_qovaryx.py` antes de ejecutarlos en un entorno de produccion.
- Mecanismos opcionales: la arquitectura puede incluir mecanismos opcionales cuya presencia no implica rendimiento aprendido; su uso exige codigo y configuracion compatibles.
- Licencia: Apache-2.0, pero el autor recomienda revisar por separado el codigo suministrado y cualquier dependencia o dataset de terceros.
- Confusion de identificidad: la model card separa explicitamente este repositorio de Qovaryx 3.1.22.0 (aplicacion de Microsoft Store), y senala que los clasificadores entrenados sobre esta arquitectura no constituyen una senal de inversion sin cumplir criterios previos de validacion.
- Versionado: el propio autor recomienda la version v2 (safetensors y clases Llama estandar) para nuevos entrenamientos, por lo que este v1 es principalmente un sustrato historico.
- Idiomas: solo se declara ingles; no hay evidencia de soporte multilingue.
- Contexto: 1.024 tokens, muy por debajo de los contextos de modelos contemporaneos de tamano comparable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Version v2 recomendada: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- Familia Qovaryx 350M: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Familia Qovaryx 1B: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- Familia Qovaryx 3B: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Revision archivada citada por el autor: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base/tree/ba5e223b949079dca6a30e99f19b61185c7fac23
- Publicaciones de investigacion de JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Coleccion de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Aplicacion Qovaryx 3.1.22.0 (separada de este modelo): https://jehorizon.com/qovaryx/
- Metodologia de la aplicacion Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Criterios previos de validacion de trading: https://jehorizon.com/research/trading-readiness-bar/
