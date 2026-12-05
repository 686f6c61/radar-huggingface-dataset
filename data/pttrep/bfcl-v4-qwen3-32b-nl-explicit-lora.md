# PTTREP/bfcl-v4-qwen3-32b-nl-explicit-lora

## Resumen

El modelo `PTTREP/bfcl-v4-qwen3-32b-nl-explicit-lora` es un adaptador LoRA (concretamente QLoRA con rango 16) entrenado sobre el modelo base Qwen/Qwen3-32B, publicado por el usuario PTTREP en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (adapter) que debe cargarse junto al modelo base para funcionar. Su propósito declarado es formar parte de un estudio sobre la representación de documentación de herramientas en el benchmark BFCL v4 (Berkeley Function Calling Leaderboard), en la variante de documentación denominada `nl_explicit` (lenguaje natural explícito), con semilla 42.

El adaptador está orientado a la tarea de function calling o tool calling: la capacidad de un modelo de lenguaje de invocar funciones externas siguiendo especificaciones de herramientas. El interés de este artefacto es que aísla el efecto de una forma concreta de presentar la documentación de las herramientas al modelo, lo que resulta útil para investigadores que estudian cómo la representación de las herramientas afecta al rendimiento en invocación de funciones.

La información pública disponible es muy limitada: la model card es escueta, no se especifican licencia, idiomas, pipeline ni resultados de evaluación. El repositorio ocupa 1,6 GB e incluye el adaptador final, un archivo `run.json` con la configuración de entrenamiento y checkpoints intermedios (checkpoint-150).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, r=16) sobre transformer decoder-only Qwen3-32B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-32B tiene 32 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante entrenamiento; formatos de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), formato PEFT |
| Libreria | peft |
| Rango LoRA (r) | 16 |
| Modelo base | Qwen/Qwen3-32B (revision 9216db5781bf21249d130ec9da846c4624c16137) |
| Tamano del repo | 1,6 GB |
| Semilla de entrenamiento | 42 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-32B, un modelo transformer decoder-only de 32 000 millones de parámetros desarrollado por Alibaba Qwen. Sobre él se aplica un ajuste QLoRA con rango 16, lo que implica que el modelo base se cuantiza (habitualmente a 4 bits) durante el entrenamiento y se entrenan únicamente las matrices de bajo rango del adaptador. Esta técnica reduce drásticamente los requisitos de memoria frente a un ajuste completo, permitiendo afinar un modelo de 32B en hardware más modesto.

El entrenamiento forma parte de un estudio sobre la representación de la documentación de herramientas en BFCL v4. La variante `nl_explicit` corresponde a una forma de presentar las especificaciones de las funciones en lenguaje natural explícito. El repositorio incluye un archivo `run.json` con la configuración y los datos de entrenamiento tal como los registró el script, así como checkpoints intermedios (checkpoint-150). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Invocación de funciones (function calling / tool calling): es el objetivo central del ajuste, orientado al benchmark BFCL v4.
- Generación de texto y razonamiento: heredadas del modelo base Qwen3-32B.
- Interpretación de documentación de herramientas en lenguaje natural explícito: el adaptador está entrenado específicamente con esta representación.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre representación de herramientas: el adaptador permite comparar, frente a otras variantes del mismo estudio, cómo afecta presentar la documentación de funciones en lenguaje natural explícito al rendimiento en function calling. Es su uso principal y el declarado por el autor.
- Evaluación reproducible en BFCL v4: al fijar la semilla 42 y publicar `run.json`, sirve para reproducir y auditar experimentos del benchmark.
- Punto de partida para ajustes de tool calling: un equipo que quiera afinar Qwen3-32B para invocación de funciones puede usar este adaptador como inicialización o como referencia de hiperparámetros (r=16, QLoRA).
- Estudio de la sensibilidad a la documentación: permite analizar cómo varía la precisión de invocación según el formato de las especificaciones, útil para diseñar esquemas de herramientas en producción.
- Base para pipelines de agentes con Qwen3-32B: integrado con el modelo base, puede emplearse en sistemas que requieran llamadas a funciones estructuradas, siempre que se valide su rendimiento real.
- Comparación de estrategias de ajuste eficiente: al ser QLoRA r=16, sirve como caso de estudio de qué se logra con adaptadores de bajo rango frente a ajuste completo en tareas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,6 GB (incluye checkpoints), pero requiere cargar el modelo base Qwen3-32B para funcionar.
- VRAM estimada para inferencia: depende de la cuantización del base; en bf16 el modelo de 32B requiere aproximadamente 64 GB de VRAM, mientras que en cuantizaciones de 4 bits puede situarse en torno a 18-20 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB, L40S o RTX 4090 (24 GB) con cuantización de 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantización agresiva del modelo base.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` con la librería PEFT; para servir el modelo fusionado pueden emplearse vLLM, TGI o llama.cpp tras convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTTREP/bfcl-v4-qwen3-32b-nl-explicit-lora | Adaptador LoRA sobre 32B | no disponible | Function calling (BFCL v4) | no disponible | Hugging Face |
| Qwen/Qwen3-32B (base) | 32B | no disponible | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Otros adaptadores BFCL v4 del mismo autor | Adaptador LoRA sobre 32B | no disponible | Variantes de representación de herramientas | no disponible | Hugging Face (presumiblemente) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen3-32B en la revisión indicada; no funciona de forma aislada.
- Información muy escasa: no se publican licencia, idiomas, pipeline ni resultados de evaluación, lo que impide valorar su calidad real.
- Sesgos: no documentados; hereda los del modelo base Qwen3-32B, que no se detallan aquí.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de function calling, una invocación incorrecta puede tener consecuencias en producción.
- Restricciones de licencia para uso comercial: desconocidas; debe consultarse la licencia del modelo base y del adaptador antes de cualquier uso comercial.
- Especialización estrecha: entrenado para una representación concreta de documentación (`nl_explicit`) y un benchmark específico; su generalización a otros esquemas de herramientas no está demostrada.
- Sin descargas ni likes: el artefacto no cuenta con validación de la comunidad, por lo que conviene tratarlo como material de investigación y verificar su comportamiento antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-nl-explicit-lora
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Berkeley Function Calling Leaderboard (BFCL): https://gorilla.cs.berkeley.edu/leaderboard.html
