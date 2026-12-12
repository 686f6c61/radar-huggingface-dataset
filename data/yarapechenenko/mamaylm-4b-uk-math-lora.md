# YaraPechenenko/mamaylm-4b-uk-math-lora

## Resumen

YaraPechenenko/mamaylm-4b-uk-math-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3 y adaptado al ucraniano por el INSAIT Institute. El adaptador resuelve problemas de matematicas verbales de quinto de primaria en ucraniano, un caso de uso muy concreto dentro del proyecto academico UCU AI 2026 (HW4: Ukrainian School Math with Small LLMs).

El adaptador es un ajuste fino ligero (LoRA con r=16, alpha=16) sobre el modelo base en cuantizacion de 4 bits, entrenado con destilacion propia (rejection sampling) a partir de las soluciones generadas por el propio modelo base. La innovacion practica es doble: por un lado, el entrenamiento usa dos estilos de prompt (razonamiento paso a paso, CoT, y generacion de un programa Python ejecutable, PoT); por otro, la evaluacion se hace sobre un split fijo de 306 problemas.

Es relevante como ejemplo reproducible de ajuste fino de bajo coste (una sola GPU T4 de Kaggle) para una tarea de razonamiento matematico en un idioma de recursos medios como el ucraniano. No obstante, sus ganancias son desiguales: mejora claramente en PoT (0,8922 frente a 0,8268 del base) pero empeora ligeramente en CoT (0,8333 frente a 0,8431), lo que conviene tener en cuenta antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado (r=16 sobre proyecciones de atencion y MLP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_length 2048) |
| Tipos de cuantizacion | base entrenado en 4 bits; el adaptador se distribuye en safetensors (precision nativa del adaptador) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Gemma 3 (MamayLM-Gemma-3-4B-IT-v1.0), con LoRA de rango 16 y alpha 16, dropout 0, sobre las proyecciones de atencion y MLP. El entrenamiento se hizo con Unsloth y TRL SFT, con el modelo base en 4 bits, learning rate 0,0002, una epoca, tamano de batch efectivo 8, longitud maxima 2048 y calculo de perdida solo sobre las respuestas. Todo el entrenamiento se ejecuto en una GPU T4 de Kaggle.

Los datos de entrenamiento se generaron por destilacion propia (rejection sampling): el modelo base produjo soluciones para los 1161 problemas de entrenamiento fuera del split de validacion fijo, con dos estilos de prompt (CoT paso a paso y PoT con programa Python ejecutado). Solo se conservaron las soluciones cuya respuesta final coincidia con la referencia, resultando en 1970 ejemplos (966 CoT y 1004 PoT). No se usaron problemas de validacion ni de test.

## Capacidades

- Resolucion de problemas matematicos verbales de quinto de primaria en ucraniano.
- Razonamiento paso a paso (chain of thought) con respuesta final tras la marca «Відповідь:».
- Razonamiento programatico (program of thought): genera un programa Python cuya variable `answer` contiene el resultado.
- Especializacion en un unico dominio e idioma; no esta pensado como modelo generalista.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingues: limitadas al ucraniano en la tarea entrenada.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion academica de ajuste fino: sirve como referencia reproducible para comparar tecnicas de destilacion y LoRA en tareas de matematicas escolares en ucraniano, con un split fijo de 306 problemas.
- Tutor de matematicas para primaria en ucraniano: el adaptador puede resolver problemas verbales de quinto curso y mostrar el razonamiento paso a paso, util en aplicaciones educativas de refuerzo.
- Generacion de soluciones verificables por ejecucion: en modo PoT, el modelo produce un programa Python cuyo resultado se puede ejecutar y comprobar automaticamente, lo que facilita la validacion en pipelines educativos.
- Investigacion sobre destilacion propia: el metodo de rejection sampling con filtrado por respuesta correcta es replicable y el adaptador sirve de caso de estudio para medir cuanto mejora (o no) el ajuste fino frente al modelo base.
- Benchmark de modelos pequenos en idiomas de recursos medios: permite comparar el rendimiento de un modelo de 4B en ucraniano frente a alternativas mayores en tareas de razonamiento aritmetico.
- Prototipado de bajo coste: al entrenarse en una T4 y distribuirse como adaptador de 0,2 GB, es adecuado para experimentos rapidos en entornos con recursos limitados.
- Generacion de datasets sinteticos de matematicas en ucraniano: las soluciones CoT y PoT generadas pueden usarse como material de entrenamiento adicional tras filtrado por respuesta.

## Benchmarks y rendimiento

Precision de validacion sobre un split fijo de 306 problemas de train.csv:

| Modelo | CoT | PoT |
|---|---|---|
| Fine-tuned (LoRA) | 0,8333 | 0,8922 |
| Base MamayLM | 0,8431 | 0,8268 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos; en 8 bits, unos 4-5 GB; en fp16, unos 8-9 GB. El adaptador anade un overhead minimo.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3060 12 GB, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4090).
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YaraPechenenko/mamaylm-4b-uk-math-lora | 4B (base) + LoRA | no disponible | CoT 0,8333; PoT 0,8922 | no disponible | Hugging Face (adaptador PEFT) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | CoT 0,8431; PoT 0,8268 | no disponible | Hugging Face |
| Gemma 3 4B IT (base original) | 4B | no disponible | no disponible en esta tarea | Gemma Terms of Use | Hugging Face, Google AI |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo mejora en PoT; en CoT el rendimiento es ligeramente inferior al del modelo base (0,8333 frente a 0,8431), por lo que su uso en modo CoT no esta justificado por los datos.
- Entrenado exclusivamente con 1970 ejemplos de una unica tarea (problemas de quinto de primaria en ucraniano); no generaliza a otros dominios ni niveles educativos.
- Riesgo de alucinacion en la respuesta final y en el razonamiento intermedio; conviene validar ejecutando el programa en modo PoT.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3, puede heredar sesgos del modelo base.
- Limitaciones de idioma: solo ucraniano; el rendimiento en otros idiomas no esta evaluado.
- Licencia no disponible: antes de un uso comercial es necesario verificar los terminos del modelo base (Gemma Terms of Use) y del adaptador.
- El split de validacion procede de train.csv y es fijo; los resultados pueden no ser representativos de un conjunto de test independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/YaraPechenenko/mamaylm-4b-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del proyecto (prompts en `hw4math/prompts.py`): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
