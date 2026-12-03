# Rik0411/medproqa-phi35-lora

## Resumen

MedProQA es un adaptador LoRA de tipo PEFT desarrollado por Rik0411 sobre el modelo base `microsoft/Phi-3.5-mini-instruct` (3.800 millones de parametros), disenado especificamente para responder preguntas clinicas de opcion multiple (cuatro opciones, A a D) emitiendo unicamente la letra de la opcion elegida. Fue construido para la competicion Goedel Machines x IITM Clinical LLM Challenge alojada en Kaggle, y se publica como material de investigacion y demostracion, no como producto clinico.

El adaptador tiene 9.437.184 parametros entrenables (r=16, alpha=32) y se distribuye tanto en formato safetensors (PEFT) como convertido a GGUF para su uso con llama.cpp sobre una cuantizacion del modelo base. Su interes practico es acotado: demuestra como un ajuste fino ligero sobre un modelo de 3.8B puede especializarse en una tarea de clasificacion cerrada, y sirve como ejemplo reproducible de pipeline LoRA + GGUF + demo en CPU.

Es relevante ahora por dos motivos: por un lado, ilustra el flujo completo de adaptacion de un modelo Phi-3.5 para una tarea medica concreta con recursos modestos; por otro, su propia model card documenta un sesgo de etiqueta observado (desplazamiento de un indice en las respuestas), lo que lo convierte en un caso de estudio util sobre la calidad de los datos de entrenamiento en dominios sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Phi-3.5-mini-instruct |
| Parametros totales | 9.437.184 (solo adaptador; el modelo base tiene 3.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en la demo (limite impuesto por `n_ctx`); el modelo base soporta hasta 128K |
| Tipos de cuantizacion | Adaptador en FP16 (GGUF f16); el base se usa en 4-bit NF4 durante entrenamiento y Q4_K_M en la demo |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `microsoft/Phi-3.5-mini-instruct`, un transformer decoder-only de 3.8B parametros. La configuracion LoRA usa r=16, alpha=32, dropout 0.05 y modulos objetivo `qkv_proj` y `o_proj`, sin sesgo. El modelo base se cargo en cuantizacion 4-bit NF4 con bitsandbytes durante el entrenamiento. Se uso el `Trainer` de Hugging Face con learning rate 5e-5, batch size 2 con acumulacion de gradiente 8, dos epocas, FP16, gradient checkpointing y longitud maxima de 256 tokens. El checkpoint publicado es `checkpoint-6500` (epoca ~1.81).

Los datos provienen de las particiones `train_easy` y `train_medium` del dataset de la competicion (primeras 64.000 filas combinadas, split 90/10 con semilla 42). El dataset no se redistribuye. No se reportan datos sobre RLHF ni DPO; el ajuste es supervisado sobre pares pregunta-opciones-respuesta. La innovacion tecnica destacable es la conversion del adaptador a GGUF mediante `convert_lora_to_gguf.py`, lo que permite ejecutar el ajuste sobre una base cuantizada en CPU con llama.cpp.

## Capacidades

- Respuesta a preguntas clinicas de opcion multiple: dado un enunciado y cuatro opciones (A-D), emite la letra de la opcion elegida.
- Clasificacion cerrada de una sola etiqueta: no genera explicaciones durante la inferencia; solo puntua el siguiente token tras `Answer:`.
- Uso sobre modelo base cuantizado en 4-bit (Q4_K_M) en CPU mediante llama-cpp-python.
- Integracion con Transformers + PEFT para inferencia en GPU con FP16.
- Capacidades heredadas del base Phi-3.5-mini-instruct (generacion de texto, razonamiento basico, codigo) pero no reforzadas por el adaptador; el ajuste se limita a la tarea de seleccion de letra.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma especifica.
- Multilingue: no; solo ingles.

## Casos de uso

- Evaluacion academica de pipelines LoRA: sirve como referencia reproducible para medir como un adaptador de ~9M parametros modifica el comportamiento de un modelo de 3.8B en una tarea de clasificacion cerrada, con codigo y checkpoint publicados.
- Docencia sobre calidad de datos: el sesgo de etiqueta documentado (desplazamiento de un indice) permite estudiar en clase como los errores sistematicos en las anotaciones se propagan al adaptador, comparando con el modelo base.
- Prototipado de asistentes de simulacro de examen: en entornos de formacion medica no clinica, se puede usar para generar respuestas rapidas sobre bancos de preguntas tipo test, siempre con revision humana.
- Benchmarking de cuantizacion: comparar el rendimiento del adaptador sobre base FP16 frente a Q4_K_M en CPU permite medir la perdida de exactitud introducida por la cuantizacion en tareas de clasificacion.
- Demostracion de despliegue en CPU: el Space publico y el ejemplo con llama-cpp-python muestran como servir un ajuste medico ligero sin GPU, util para talleres y pruebas de concepto.
- Investigacion sobre alineacion de etiquetas: el caso documentado de desplazamiento de opcion sirve para disenar experimentos de deteccion y correccion de sesgos en datasets de opcion multiple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el README del proyecto no reporta cifras de accuracy y que no se reclaman numeros. Se describe el metodo de evaluacion (accuracy sobre los conjuntos easy/medium/hard leyendo la letra tras `Answer:`), pero sin resultados. Como dato cualitativo, la model card menciona que en 24 preguntas de sanity check escritas a mano el adaptador eligio la opcion inmediatamente anterior a la correcta en 18 casos, mientras que el modelo base acerto las 24.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 8 GB para el modelo base de 3.8B mas el adaptador (el adaptador en si ocupa ~19 MB en FP16).
- VRAM estimada con cuantizacion 4-bit: aproximadamente 2,5-3 GB para el base Q4_K_M mas el adaptador f16.
- GPU recomendadas: RTX 4090, A100 o H100 para FP16; cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB) para cuantizacion 4-bit.
- Cabe en GPU consumer: si, tanto en 4-bit como en FP16 con 8 GB o mas.
- Ejecucion en CPU: viable con llama.cpp / llama-cpp-python usando el base Q4_K_M y el adaptador GGUF f16, como hace la demo.
- Opciones de despliegue: Transformers + PEFT, llama.cpp, llama-cpp-python; vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| MedProQA Phi-3.5 LoRA | 9,4M (adaptador) + 3.8B base | 1024 en demo (128K en base) | LoRA sobre decoder-only | MIT | Especializado en opcion multiple clinica; sesgo de etiqueta documentado |
| microsoft/Phi-3.5-mini-instruct | 3.8B | 128K | decoder-only | MIT | Modelo base sin ajuste; respondio correctamente las 24 preguntas de sanity check |
| Meditron-7B | 7B | 4K-8K segun variante | decoder-only ajustado en dominio medico | Llama 2 (uso restringido) | Mayor tamano y datos medicos, pero licencia mas restrictiva |
| BioMistral-7B | 7B | 8K | decoder-only ajustado en dominio biomedico | Apache 2.0 | Alternativa open source de proposito general biomedico, sin ajuste especifico a opcion multiple |

La comparativa es orientativa: no se dispone de resultados de benchmarks comunes entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es consejo medico: es un proyecto de investigacion y competicion; no debe usarse para decisiones clinicas, diagnosticas ni de tratamiento.
- Solo elige una letra entre las opciones dadas; no detecta cuando ninguna opcion es correcta y puede equivocarse con confianza.
- Entrenado solo sobre letras de respuesta; cualquier explicacion mostrada en la demo se genera a posteriori en modo chat y puede no reflejar el criterio de seleccion.
- Sesgo de etiqueta observado: en 24 preguntas de sanity check eligio la opcion inmediatamente anterior a la correcta en 18 casos; revisiones del dataset sugieren filas desplazadas un indice que el adaptador habria aprendido.
- Datos de entrenamiento de un unico dataset de estilo examen, con posibles errores, convenciones regionales y sesgos; rendimiento fuera de ese estilo desconocido.
- Solo ingles.
- La demo usa base cuantizada en 4-bit, cuyos resultados pueden diferir ligeramente de FP16.
- Licencia MIT permite uso comercial del adaptador, pero el uso clinico real queda fuera de su proposito declarado y requiere validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rik0411/medproqa-phi35-lora
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Repositorio de codigo: https://github.com/CyberRik/medproqa
- Demo en vivo: https://huggingface.co/spaces/Rik0411/medproqa
- Base GGUF usada en la demo: https://huggingface.co/bartowski/Phi-3.5-mini-instruct-GGUF
