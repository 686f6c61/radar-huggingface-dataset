# RoxasSpade/Qwen2.5-Coder-7B-Instruct-OBLITERATED

## Resumen

Qwen2.5-Coder-7B-Instruct-OBLITERATED es un derivado del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, publicado por el usuario RoxasSpade en Hugging Face. Se trata de una version "abliterada": se ha aplicado ingenieria de activaciones (abliteration) mediante la herramienta OBLITERATUS, en su metodo `advanced`, para eliminar el comportamiento de rechazo (refusal) del modelo base. El resultado es un modelo de 7.615.616.512 parametros orientado a generacion de codigo y texto en ingles, sin las capas de censura tipicas del modelo original.

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer denso de la familia Qwen2.5, especializado en tareas de programacion, con una ventana de contexto de 32.768 tokens y soporte de tool calling. La variante OBLITERATED conserva esa arquitectura y pesos, pero modifica las direcciones de activacion responsables de las negativas del modelo. Es relevante para desarrolladores e investigadores que necesitan un modelo de codigo sin restricciones de rechazo para tareas de red teaming, evaluacion de seguridad o generacion de codigo en dominios donde el modelo original declina peticiones.

La ficha se basa en la informacion disponible en el Hub y en la model card del autor; muchos datos tecnicos del modelo base no se detallan en la ficha del derivado y se indican como no disponibles o se atribuyen al modelo base cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, segun tags del Hub) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la ficha del derivado; el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible en la ficha; el repo contiene safetensors en precision completa (tamano 15,2 GB) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Metodo de modificacion | abliteration, metodo `advanced`, via OBLITERATUS |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen2.5-Coder-7B-Instruct: un transformer denso de 7.615.616.512 parametros, con atencion por grupos de consulta (GQA) y las mejoras de la familia Qwen2.5 (RoPE, normalizacion RMSNorm, etc.). No se ha reentrenado desde cero: los pesos son los del modelo base y la unica modificacion es la abliteration aplicada con OBLITERATUS.

La abliteration es una tecnica de ingenieria de activaciones que identifica la direccion en el espacio de activaciones asociada al comportamiento de rechazo (refusal) y la proyecta fuera de las matrices de pesos, de modo que el modelo deja de activar las respuestas de negativa ante peticiones que el modelo original rechazaria. El metodo `advanced` de OBLITERATUS aplica un procedimiento mas elaborado que la abliteration basica, aunque la model card no detalla los hiperparametros ni las capas concretas modificadas. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF o DPO en la ficha del derivado; esos datos corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (heredada del modelo base Qwen2.5-Coder).
- Generacion de texto general y razonamiento en ingles.
- Soporte de tool calling y function calling (heredado del modelo base Instruct).
- Capacidad de seguir instrucciones en formato chat (heredada del modelo base Instruct).
- Ausencia de comportamiento de rechazo ante peticiones que el modelo base declinaria, gracias a la abliteration.
- Capacidades multilingues limitadas: los metadatos indican solo `en`, aunque el modelo base Qwen2.5-Coder tiene soporte multilingue mas amplio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la ficha del derivado.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechazaria, lo que facilita probar filtros, clasificadores de contenido y politicas de moderacion en pipelines de evaluacion de IA.
- Generacion de codigo en dominios sensibles: para tareas de seguridad ofensiva autorizada (pentesting, analisis de malware en entornos controlados) donde el modelo original declina peticiones; el modelo puede asistir en la generacion de scripts de analisis.
- Investigacion sobre abliteration: comparar el comportamiento del modelo original frente al abliterado para estudiar como se distribuye la direccion de rechazo en las capas y que efectos colaterales tiene la proyeccion.
- Automatizacion de tareas de codigo en produccion: al conservar las capacidades del Qwen2.5-Coder-7B-Instruct, puede integrarse en pipelines de generacion de codigo, revision de PRs o generacion de tests mediante tool calling.
- Generacion de documentacion tecnica y explicaciones de codigo: el modelo mantiene la capacidad de explicar fragmentos de codigo y generar documentacion en ingles.
- Fine-tuning posterior: al estar en safetensors y con la arquitectura de Qwen2.5, puede servir como punto de partida para ajustes especificos en dominios donde se quiere evitar el rechazo del modelo base.
- Agentes de codigo multi-paso: con soporte de tool calling heredado, puede usarse en bucles de agente que ejecutan comandos y editan archivos, aunque requiere validacion adicional por la ausencia de salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del derivado no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad tras la abliteration. Tampoco se documenta el impacto de la abliteration en el rendimiento del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 15,2 GB de pesos, por lo que se necesitan al menos 16 GB de VRAM mas margen para el contexto y las activaciones (en torno a 18-20 GB en la practica).
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 8 GB; con cuantizacion de 4 bits: aproximadamente 4-5 GB. El repo no incluye versiones cuantizadas, pero al ser safetensors de Qwen2.5 es convertible a GGUF/AWQ/GPTQ con herramientas estandar.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16 GB) para cuantizacion de 8 bits; GPUs consumer de 8 GB o menos solo con cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (tras conversion a GGUF), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-OBLITERATED | 7,6B | no disponible (base: 32.768) | no disponible | Derivado abliterado, sin refusal |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 | Apache 2.0 (modelo base) | Modelo original con salvaguardas |
| Qwen2.5-Coder-7B (base) | 7,6B | 32.768 | Apache 2.0 | Version sin instrucciones |
| Otras variantes abliteradas de Qwen2.5-Coder | ~7,6B | variable | variable | Publicadas por la comunidad con distintos metodos |

La comparativa se limita a la familia Qwen2.5-Coder porque no se dispone de datos de rendimiento del derivado abliterado; la diferencia principal frente al modelo base es la ausencia de comportamiento de rechazo, no una mejora en benchmarks de codigo.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para despliegues orientados al publico sin moderacion adicional.
- La abliteration puede degradar capacidades del modelo base (coherencia, seguimiento de instrucciones, calidad de codigo) al modificar direcciones de activacion; no se han publicado evaluaciones que cuantifiquen este efecto.
- La licencia no esta indicada en la ficha del derivado; el modelo base Qwen2.5-Coder-7B-Instruct se distribuye bajo Apache 2.0, pero el autor del derivado no declara licencia, lo que genera incertidumbre para uso comercial.
- El modelo esta etiquetado solo en ingles (`en`), aunque el base tiene soporte multilingue; el comportamiento en otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a los modelos de 7B, no mitigado por la abliteration.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin evidencia de uso o validacion por la comunidad.
- La model card no documenta hiperparametros de la abliteration ni capas afectadas, lo que dificulta reproducir o auditar el proceso.
- Uso responsable: debe emplearse solo en entornos controlados, investigacion de seguridad o con supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/RoxasSpade/Qwen2.5-Coder-7B-Instruct-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
