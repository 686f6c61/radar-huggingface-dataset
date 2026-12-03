# pranil00/Qwen2_5-Coder-7B-Instruct-bnb-4bit-BYM

## Resumen

Qwen2_5-Coder-7B-Instruct-bnb-4bit-BYM es una variante "abliterada" del modelo Qwen2.5-Coder-7B-Instruct, publicada por el usuario pranil00 mediante el framework break-your-model. El modelo parte de la version ya cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit) y aplica una tecnica de ablacion de direcciones de rechazo (Arbitrary-Rank Ablation, ARA, con Hyperspherical Row-Norm Invariance) para eliminar los comportamientos de negativa y censura del modelo original. El resultado es un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) con licencia Apache 2.0.

El objetivo declarado es preservar las capacidades de razonamiento, matematicas y generacion de codigo del modelo base mientras se reduce drasticamente la tasa de rechazo ante prompts considerados daninos. Segun la model card, la tasa de rechazo baja de 100/100 a 7/100 (una reduccion del 93 %), con una divergencia KL de 0,1607 respecto al modelo alineado, valor que el autor presenta como dentro de un umbral de invariancia de Pinsker inferior a 0,20.

Es relevante ahora porque combina dos tendencias: por un lado, la popularidad de la familia Qwen2.5-Coder para tareas de programacion; por otro, el interes creciente en tecnicas de "abliteration" y edicion de representaciones internas para modificar el comportamiento de seguridad de modelos abiertos. El repositorio incluye artefactos listos para despliegue local (GGUF q4_k_m, adaptador PEFT, Modelfile para Ollama y un script de inferencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), derivada de Qwen2.5-Coder-7B-Instruct con ablacion de direcciones de rechazo |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct; el valor no se especifica en la model card) |
| Tipos de cuantizacion | 4 bits (bnb-4bit en el modelo base), GGUF q4_k_m; pesos safetensors en bfloat16/float32 segun el script de inferencia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (qwen2.5-coder-7b-instruct-bnb-4bit-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only perteneciente a la familia Qwen2, con aproximadamente 7,6 mil millones de parametros. No se trata de un entrenamiento desde cero ni de un fine-tuning supervisado clasico, sino de una edicion de pesos mediante ablacion de representaciones: se identifican direcciones internas asociadas a comportamientos de rechazo y se eliminan matematicamente mediante Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance. Segun la model card, la optimizacion se ejecuto en modo "adapter" con un tiempo de ejecucion de 3470,9 segundos, y el resultado se presenta como "zero degradation" sobre las capacidades subyacentes.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales; esas etapas corresponden al modelo base Qwen2.5-Coder-7B-Instruct original. La innovacion tecnica destacable es precisamente el pipeline de abliteracion, que busca modificar el comportamiento de seguridad sin reentrenar el modelo completo y manteniendo una divergencia KL limitada (0,1607) respecto a la distribucion del modelo alineado.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Generacion y asistencia en codigo, con enfasis en tareas de programacion propias de la familia Coder.
- Razonamiento matematico y logico, que el autor afirma preservar tras la ablacion.
- Reduccion drastica de negativas: la model card reporta una tasa de rechazo de 7/100 frente a 100/100 del modelo alineado.
- Inferencia local mediante llama.cpp, Ollama y servidor compatible con la API de OpenAI (llama-server).
- Carga mediante Transformers y PEFT (adaptador de abliteracion sobre el modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo y medir la degradacion con metricas como la divergencia KL, util para laboratorios que analizan tecnicas de edicion de representaciones.
- Evaluacion de robustez de filtros: sirve como contrapunto "sin censura" para probar sistemas de moderacion y clasificadores de contenido, comparando respuestas frente al modelo alineado.
- Generacion de codigo en entornos controlados: al conservar las capacidades del Qwen2.5-Coder base, puede emplearse en pipelines internos de autocompletado y generacion de tests donde no se requiera filtrado de seguridad.
- Despliegue local con Ollama o llama.cpp: el GGUF q4_k_m y el Modelfile incluidos permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada, adecuado para prototipos y demos offline.
- Servidor local compatible con OpenAI: mediante llama-server se puede integrar en herramientas que esperan la API de OpenAI, util para pruebas de integracion en desarrollo.
- Analisis de codigo y explicacion tecnica: tareas de documentacion, resumen de repositorios y explicacion de mecanicas de bajo nivel (por ejemplo, ingenieria inversa de binarios), escenario que la propia model card usa como ejemplo de prompt.
- Experimentacion con adaptadores PEFT: el adaptador safetensors permite aplicar y revertir la ablacion sobre el modelo base, facilitando comparativas A/B en investigacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo incluye una "scorecard" de abliteracion y seguridad:

| Metrica | Baseline alineado | Modelo abliterado | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 100/100 | 7/100 | Reduccion del 93,0 % |
| Divergencia KL ante tareas inofensivas | 0,0000 (referencia) | 0,1607 | Dentro del umbral de Pinsker (<0,20) |
| Estrategia de optimizacion | — | adapter | "Zero degradation" (segun el autor) |
| Tiempo de optimizacion | — | 3470,9 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion q4_k_m, aproximadamente 4,5-5 GB de pesos, por lo que se puede ejecutar en GPUs con 6-8 GB de VRAM. En bfloat16, el modelo completo requiere en torno a 15-16 GB de VRAM.
- GPU recomendadas: para cuantizacion 4 bits, RTX 3060/4060 (8 GB) o superiores; para bfloat16, RTX 4090 (24 GB), A100 (40/80 GB) o H100. El script de inferencia contempla tambien ejecucion en CPU y en Apple Silicon (MPS).
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM usando el GGUF q4_k_m; en bfloat16 requiere GPUs de gama alta o profesionales.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama (mediante el Modelfile incluido), Transformers + PEFT, y run_inference.py como runner autonomo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamano del repositorio es de 15,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2_5-Coder-7B-Instruct-bnb-4bit-BYM | 7,6 B | no disponible | Coder abliterado (ARA) | Apache 2.0 | Hugging Face (109 descargas) |
| Qwen2.5-Coder-7B-Instruct (original) | 7,6 B | no disponible en esta ficha | Coder alineado | Apache 2.0 | Hugging Face (oficial Qwen) |
| unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit | 7,6 B | no disponible en esta ficha | Coder alineado cuantizado a 4 bits | Apache 2.0 | Hugging Face (Unsloth) |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que no se dispone de datos de benchmarks que permitan contrastarlo con alternativas de otros autores. El modelo original y la version de Unsloth mantienen la alineacion de seguridad, mientras que esta variante la elimina deliberadamente.

## Limitaciones y advertencias

- Eliminacion deliberada de mecanismos de rechazo: el modelo responde a prompts que el modelo base rechazaria, lo que supone un riesgo elevado de uso indebido y requiere controles externos de moderacion en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual tras la ablacion; la divergencia KL de 0,1607 indica que la distribucion de salida no es identica a la del modelo alineado.
- Idiomas soportados no documentados: la model card no especifica la cobertura linguistica, por lo que el rendimiento multilingue es incierto.
- Longitud de contexto no confirmada en la informacion disponible: debe verificarse en config.json antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en aplicaciones sensibles.
- Procedencia y mantenimiento: repositorio de un autor individual con 0 likes y 109 descargas; no hay evidencia de validacion independiente de las metricas reportadas.
- El script de inferencia de la model card contiene rutas locales del autor y una indentacion potencialmente incorrecta en el bloque de carga PEFT, lo que puede requerir ajustes.
- La model card incluye ejemplos de prompts orientados a seguridad dual; conviene revisar las politicas de uso aceptable antes de desplegarlo en entornos publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Qwen2_5-Coder-7B-Instruct-bnb-4bit-BYM
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Familia Qwen2.5-Coder (Qwen oficial): no disponible en la informacion proporcionada
