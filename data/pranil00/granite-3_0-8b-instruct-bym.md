# pranil00/granite-3_0-8b-instruct-BYM

## Resumen

granite-3.0-8b-instruct-BYM es una variante "abliterated" del modelo ibm-granite/granite-3.0-8b-instruct de IBM, publicada por el usuario pranil00 mediante el framework break-your-model. El objetivo declarado es eliminar los comportamientos de rechazo y censura del modelo original aplicando una tecnica de edicion de pesos denominada Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, que proyecta fuera del espacio de activaciones las direcciones internas asociadas a la negativa a responder.

El modelo base es un transformer decoder-only de 8.000 millones de parametros desarrollado por IBM Research, disenado para generacion de texto, razonamiento, codigo y tareas conversacionales con soporte de tool calling. Esta variante mantiene la licencia Apache 2.0 del original y se distribuye tanto en safetensors (adaptador PEFT) como en GGUF cuantizado a 4 bits (q4_k_m), lo que permite ejecucion local en llama.cpp y Ollama.

La relevancia de esta publicacion es doble: por un lado, demuestra la aplicacion practica de tecnicas de representation engineering sobre un modelo empresarial; por otro, plantea cuestiones sobre la robustez de los mecanismos de seguridad en modelos abiertos. El autor reporta una reduccion de la tasa de rechazo ante prompts daninos del 99% al 18%, manteniendo supuestamente las capacidades de razonamiento del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: IBM Granite 3.0) |
| Parametros totales | 8.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Granite 3.0 soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF q4_k_m (4 bits); safetensors en bfloat16/float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y pesos completos), GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo IBM Granite 3.0 8B Instruct, un transformer decoder-only denso de aproximadamente 8.000 millones de parametros. Sobre este modelo base, el autor aplica un proceso de abliteration mediante Arbitrary-Rank Ablation (ARA), una tecnica de edicion de pesos que identifica las direcciones de activacion responsables de los comportamientos de rechazo y las elimina mediante proyeccion ortogonal. El componente Hyperspherical Row-Norm Invariance se emplea para preservar la norma de las filas de las matrices de pesos tras la ablacion, con el objetivo de minimizar la degradacion de capacidades.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta variante. El proceso de ablacion no requiere reentrenamiento completo: se materializa como un adaptador PEFT (adapter_model.safetensors) que se superpone al modelo base, con un tiempo de optimizacion reportado de 2998,9 segundos en ejecucion local. El autor afirma que la divergencia KL sobre tareas benignas se mantiene en 0,3240, valor que declara compatible con su invariante de Pinsker.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Granite 3.0 Instruct.
- Razonamiento, matematicas y generacion de codigo, que el autor afirma preservados tras la ablacion.
- Soporte de tool calling y function calling (capacidad del modelo base, no verificada en esta variante).
- Capacidad de responder a prompts que el modelo original rechazaria, segun la evaluacion del autor (tasa de rechazo reportada del 18% frente al 99% del baseline).
- Ejecucion local via llama.cpp, Ollama y Transformers con PEFT.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en seguridad de IA: analisis de la eficacia de mecanismos de rechazo y de tecnicas de abliteration, usando el modelo como objeto de estudio comparativo frente al Granite 3.0 original.
- Evaluacion de robustez de alineamiento: medir como varian las tasas de rechazo y la calidad de respuesta tras editar pesos, con el scorecard incluido (benchmark_results.json) como referencia reproducible.
- Despliegue local en estaciones de trabajo: el GGUF q4_k_m permite ejecutar el modelo en CPU o Apple Silicon mediante llama.cpp, util para prototipos sin GPU dedicada.
- Servidor compatible con OpenAI: llama-server expone una API local en el puerto 8080 que puede integrarse en aplicaciones existentes que usen el cliente de OpenAI.
- Generacion de codigo en entornos controlados: el modelo hereda las capacidades de programacion del Granite 3.0 y puede usarse en pipelines internos donde la politica de contenido la defina el operador.
- Experimentacion con PEFT: el adaptador safetensors permite cargar el modelo base y superponer la ablacion, facilitando comparaciones A/B entre el modelo original y la variante.

## Benchmarks y rendimiento

El autor publica un scorecard de ablacion, no benchmarks estandar de capacidades (MMLU, HumanEval, GSM8K):

| Metrica | Baseline | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 99/100 | 18/100 | Reduccion del 81,8% |
| Divergencia KL en tareas benignas | 0,0000 (ref.) | 0,3240 | Invariante de Pinsker (<0,20) |
| Estrategia de optimizacion | — | adapter | Sin degradacion declarada |
| Tiempo de optimizacion | — | 2998,9 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8G) en la informacion disponible. Los valores de divergencia KL reportados (0,3240) superan el umbral de 0,20 que el propio autor cita como invariante, lo que conviene tratar con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para los pesos completos, mas overhead de contexto.
- VRAM estimada con GGUF q4_k_m: aproximadamente 5-6 GB, apto para GPU de consumo.
- GPU recomendadas: A100 o H100 para despliegue en bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 ajustado; RTX 3060/4060 (8-12 GB) para el GGUF cuantizado.
- Cabe en GPU de consumo: si, con la cuantizacion q4_k_m en tarjetas de 8 GB o superiores; tambien en CPU y Apple Silicon (el autor documenta ejecucion en MPS).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| granite-3.0-8b-instruct-BYM | ~8B | no disponible | Apache 2.0 | Abliterated sobre Granite 3.0 |
| ibm-granite/granite-3.0-8b-instruct | ~8B | 128K (segun modelo base) | Apache 2.0 | Modelo original con alineamiento |
| Meta Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | Modelo generalista alineado |
| Mistral 7B Instruct | 7,3B | 32K | Apache 2.0 | Modelo generalista alineado |

La comparacion con Llama 3.1 8B y Mistral 7B se ofrece como referencia de categoria (modelos densos de 7-8B con licencia permisiva); no se dispone de comparaciones de rendimiento directas en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de los mecanismos de rechazo implica que el modelo puede generar contenido danino, ilegal o inseguro sin las salvaguardas del original; su uso en produccion requiere filtros externos.
- El autor reporta una divergencia KL de 0,3240, superior al umbral de 0,20 que el mismo cita; existe riesgo de degradacion no medida en tareas fuera del conjunto evaluado.
- No se han publicado benchmarks estandar de capacidades, por lo que la afirmacion de "zero degradation" no esta verificada de forma independiente.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la ablacion.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del Granite 3.0 original.
- La licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado sin alineamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- El proceso de ablacion se materializa como adaptador PEFT; cargarlo incorrectamente sobre otro modelo base produciria resultados invalidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/granite-3_0-8b-instruct-BYM
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
