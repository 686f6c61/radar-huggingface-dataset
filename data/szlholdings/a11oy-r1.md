# SZLHOLDINGS/a11oy-r1

## Resumen

Llamk'aq r1 (identificador de repositorio `SZLHOLDINGS/a11oy-r1`) es un adaptador PEFT LoRA entrenado sobre el modelo base `unsloth/Qwen3.5-0.8B`. Lo desarrolla SZLHOLDINGS y se publica bajo licencia Apache 2.0. El adaptador forma parte de la denominada "linea E" de la familia Llamk'aq y se presenta como "base de la linea de producto a11oy r1" con un recibo de evaluacion de tipo smoke test. El nombre de presentacion, Llamk'aq, proviene del quechua y significa "trabajador", en referencia al uso previsto como modelo orientado a tareas de agente.

El modelo hereda del base Qwen3.5-0.8B una arquitectura transformer de aproximadamente 0,8 mil millones de parametros, aunque la model card no detalla la longitud de contexto, los idiomas soportados ni la composicion exacta del dataset de entrenamiento. El adaptador se entrena sobre un conjunto de datos propietario de SZLHOLDINGS denominado `szl-1-doctrine-sft`, con 73 filas y 120 pasos de entrenamiento, lo que da como resultado una perdida de entrenamiento final de 0,9317. Se trata, por tanto, de un ajuste muy ligero y acotado, no de un modelo entrenado desde cero.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el patron de publicacion de adaptadores LoRA pequenos sobre bases recientes de la familia Qwen, con trazabilidad mediante recibos de entrenamiento firmados y verificables. No obstante, la ausencia de benchmarks publicados, de especificaciones de contexto y de una evaluacion cuantitativa real limita seriamente su uso en produccion sin una validacion adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base Qwen3.5-0.8B); adaptador PEFT LoRA |
| Parametros totales | Aproximadamente 0,8 mil millones (modelo base); el adaptador anade un numero no especificado de parametros LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors del adaptador; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/Qwen3.5-0.8B`, un transformer de aproximadamente 0,8 mil millones de parametros de la familia Qwen3.5. El entrenamiento se realizo con la libreria Unsloth, segun se desprende del recibo `training_receipt.unsloth.json`, sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revision `091bf9a5...`). El recibo registra 73 filas de entrenamiento, 120 pasos y una perdida final de 0,9317, con el modelo base fijado en la revision `2fc06364715b967f1860aea9cf38778875588b17`.

No se documenta la composicion del dataset, el numero de tokens vistos, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card incluye un recibo de evaluacion de tipo smoke test (`smoke-eval-r1.json`) que, segun el propio autor, contiene "salidas medidas, sin puntuaciones declaradas", es decir, no aporta metricas de calidad. La trazabilidad se refuerza con manifiestos holograficos firmados (`holo-manifest-v1-1.json` y su firma), pero estos son artefactos de publicacion, no de evaluacion del modelo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento basico y respuesta a instrucciones, condicionado por el ajuste SFT sobre el dataset de doctrina de SZLHOLDINGS.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: el nombre Llamk'aq ("trabajador") sugiere orientacion a tareas de agente, pero no se documenta ninguna capacidad concreta.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: al ser un adaptador de 0,8 mil millones de parametros sobre Qwen3.5, puede desplegarse en una unica GPU de consumo para experimentar con respuestas ajustadas al estilo del dataset de doctrina de SZLHOLDINGS, antes de invertir en un modelo mayor.
- Investigacion sobre ajuste fino eficiente: el adaptador sirve como ejemplo reproducible de entrenamiento LoRA con Unsloth sobre un base reciente, con recibos de entrenamiento verificables (73 filas, 120 pasos), util para estudiar el efecto de ajustes minimos.
- Pruebas de integracion de pipelines PEFT: permite validar el flujo de carga de adaptadores con la libreria `peft` y transformers en entornos de CI antes de pasar a adaptadores mas grandes.
- Evaluacion comparativa de bases pequenos: util para contrastar el comportamiento de Qwen3.5-0.8B con y sin ajuste en tareas de instruccion acotadas, siempre que el integrador aporte su propio conjunto de evaluacion.
- Demostraciones educativas de trazabilidad de modelos: los recibos firmados y los manifiestos holograficos permiten ilustrar practicas de publicacion reproducible en cursos y talleres.
- Despliegue en entornos con recursos muy limitados: al tratarse de un adaptador sobre un base de 0,8B, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto no criticas, como borradores o resumenes breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un recibo de smoke test (`smoke-eval-r1.json`) que, segun el autor, contiene salidas medidas pero "sin puntuaciones declaradas", por lo que no aporta metricas comparables de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en precision FP16 requiere aproximadamente 1,6 GB de VRAM; en cuantizacion de 8 bits, alrededor de 0,8 GB; en 4 bits, en torno a 0,4-0,5 GB. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el base en FP16; una RTX 3060, RTX 4060 o superior permite ejecutarlo con comodidad. Para lotes grandes o contexto largo, se recomienda una RTX 4090 o una A100, aunque el tamano del modelo no lo exige.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers con `peft` para cargar el adaptador; llama.cpp u Ollama requeririan convertir el modelo fusionado a GGUF, algo que no se distribuye en el repositorio; vLLM y TGI son viables tras fusionar el adaptador con el base.
- Latencia y throughput estimados: no disponibles. Para un modelo de 0,8B en una GPU moderna se puede esperar un throughput alto (decenas o cientos de tokens por segundo), pero no se han publicado mediciones concretas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llamk'aq r1 (SZLHOLDINGS/a11oy-r1) | ~0,8B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face, adaptador PEFT | Sin benchmarks publicados; ajuste SFT de 73 filas |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible en la informacion | Apache 2.0 (segun el ecosistema Qwen) | Hugging Face | Modelo base sin ajuste; capacidades nativas del base |
| Qwen2.5-0.5B | ~0,5B | 32 768 tokens (segun especificaciones habituales de la familia) | Apache 2.0 | Hugging Face | Alternativa mas pequena y ampliamente evaluada |
| Llama 3.2 1B | ~1,2B | 131 072 tokens (segun especificaciones habituales) | Llama 3.2 Community License | Hugging Face | Mayor contexto y ecosistema de evaluacion mas maduro |

La comparacion con Qwen3.5-0.8B es la mas directa, ya que el adaptador se aplica sobre ese base. Frente a alternativas como Qwen2.5-0.5B o Llama 3.2 1B, el adaptador de SZLHOLDINGS carece de benchmarks publicados y de especificaciones de contexto, lo que dificulta una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay metricas de calidad, razonamiento, codigo ni matematicas, por lo que no se puede evaluar su rendimiento frente al base sin pruebas propias.
- Dataset de entrenamiento muy reducido (73 filas, 120 pasos): el ajuste es minimo y puede provocar sobreajuste al estilo del dataset de doctrina de SZLHOLDINGS, con riesgo de degradar capacidades generales del base.
- Sesgos conocidos: no documentados; al heredar del base Qwen3.5-0.8B, arrastra los sesgos de ese modelo, pero no se han realizado evaluaciones de sesgo especificas.
- Riesgo de alucinacion: inherente a los modelos de 0,8B y no mitigado de forma documentada; la falta de evaluacion agrava el riesgo en produccion.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; no se debe asumir soporte multilingue sin validacion.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que el integrador debe verificar por separado.
- Caveat de produccion: el autor declara el estado como "MEASURED" con recibos de entrenamiento firmados, pero el smoke test no aporta puntuaciones; no hay evidencia de calidad mas alla de la trazabilidad del proceso.
- Nomenclatura confusa: el nombre de presentacion (Llamk'aq) difiere del identificador del repositorio (a11oy-r1), y la model card incluye referencias a una "linea E" y a un registro de nombres propuesto, lo que puede complicar la trazabilidad en inventarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-r1
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento (Unsloth): https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/training_receipt.unsloth.json
- Recibo de entrenamiento (adaptador): https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/adapter-unsloth/training_receipt.json
- Evaluacion smoke test: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/evaluations/smoke-eval-r1.json
- Manifiesto holografico: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/holo/holo-manifest-v1-1.json
