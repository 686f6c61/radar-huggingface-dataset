# nimobi-labs/Soku2.5-32B-LoRA

## Resumen

Soku2.5-32B-LoRA es un adaptador LoRA publicado por nimobi-labs sobre el modelo base `mistralai/Mistral-Small-Instruct-2409`, un transformer denso de Mistral AI. El adaptador se entrena con QLoRA a 4 bits y se distribuye como pesos PEFT en safetensors (0,1 GB), no como un modelo completo. Su proposito declarado es ajustar el estilo de respuesta hacia una voz "directa y amigable" y eliminar el uso de guiones largos (em dashes), mediante un conjunto de datos propio (`nimobi-labs/allbark`) mas pares de pulido estilistico.

El interes practico es limitado y muy especifico: se trata de un ajuste de estilo, no de un modelo nuevo con capacidades ampliadas. No anade contexto, no cambia la arquitectura ni el tokenizador, y hereda integramente las capacidades y limitaciones del modelo base. Con 15 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho, probablemente ligado a un producto o asistente concreto de Nimobi Labs.

Existe una discrepancia documental relevante: el identificador del repositorio indica 32B, mientras que la model card titula el modelo como "Soku2.5-22B-LoRA" y describe el base como de 22B. El modelo base real (`Mistral-Small-Instruct-2409`) tiene 22B parametros, por lo que la cifra de 32B del ID no se corresponde con ningun dato verificable de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador LoRA sobre Mistral-Small-Instruct-2409) |
| Parametros totales | 22B en el modelo base; el adaptador LoRA es de 0,1 GB (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base, no confirmada) |
| Tipos de cuantizacion | Entrenado con QLoRA a 4 bits; el adaptador se distribuye en safetensors. Cuantizaciones del conjunto base+adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Mistral-Small-Instruct-2409`, un transformer denso de 22B parametros de Mistral AI. No se modifica la arquitectura del base: el LoRA inserta matrices de bajo rango en las capas existentes y se carga con `PeftModel.from_pretrained` sobre el modelo completo en bfloat16. El repositorio solo contiene los pesos del adaptador (0,1 GB), por lo que el coste de almacenamiento y de inferencia recae casi por completo en el modelo base.

El entrenamiento se realizo en 4-bit QLoRA sobre dos GPU Kaggle T4, un entorno de recursos muy limitados para un base de 22B, lo que condiciona el alcance del ajuste. El dataset es `nimobi-labs/allbark` mas pares de pulido estilistico orientados a la voz de Soku. No se especifican numero de tokens de entrenamiento, composicion del dataset, hiperparametros (rango, alpha, dropout), ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales: no hay decodificacion especulativa, atencion lineal ni modos de razonamiento propios.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Mistral-Small-Instruct-2409.
- Ajuste de estilo: respuestas con tono directo y amigable, y supresion de guiones largos segun la model card.
- Codigo y matematicas: no documentadas de forma especifica para el adaptador; dependen del base.
- Tool calling / function calling: no documentado para el adaptador; el base soporta plantillas de instruccion, pero no se confirma en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode): no documentadas.

## Casos de uso

- Asistente conversacional con voz de marca: el adaptador impone un tono directo y amigable y evita guiones largos, util para productos donde la consistencia estilistica es un requisito editorial. Se carga sobre el base en bfloat16 y se sirve con el stack de PEFT.
- Generacion de contenido editorial: redaccion de respuestas y textos donde se exige un registro concreto y se quiere eliminar el uso de em dashes de forma sistematica, sin postprocesado manual.
- Prototipado rapido de variantes de estilo: al ser un adaptador de 0,1 GB, permite mantener varias versiones de estilo sobre el mismo base y alternarlas sin duplicar los 22B de pesos.
- Chatbot de soporte de nicho: para dominios donde el base ya rinde bien y solo se necesita alinear el tono con la guia de estilo de la empresa.
- Experimentacion academica con QLoRA: ejemplo reproducible de ajuste de estilo sobre un base de 22B con hardware de gama baja (2x T4), util para estudiar el impacto de LoRA en el estilo sin reentrenar el modelo completo.
- Despliegue en pipelines existentes de Mistral-Small: cualquier flujo que ya use el base puede sustituir el modelo por base+adaptador manteniendo la API de transformers y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K ni otras) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM para inferencia: el adaptador anade un coste marginal (0,1 GB en disco); el grueso corresponde al base de 22B. En bfloat16 se estiman del orden de 44 GB de pesos mas overhead de activaciones y KV cache, por lo que no cabe en GPU de consumo de 24 GB sin cuantizar.
- Cuantizacion: con el base en 4 bits (por ejemplo, via bitsandbytes o GGUF) el conjunto puede reducirse a unos 12-14 GB, lo que lo hace viable en una RTX 4090 de 24 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 o A6000 solo con cuantizacion.
- GPU de consumo: posible en RTX 4090 (24 GB) con base cuantizado a 4 bits; no viable en GPUs de 8-12 GB.
- Opciones de despliegue: transformers + PEFT (ruta documentada en la model card). vLLM, TGI, llama.cpp u Ollama requeririan fusionar el adaptador en el base o convertir a GGUF, pasos no documentados por el autor.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en 2x T4, lo que no aporta datos de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| Soku2.5-32B-LoRA | 22B (base) + LoRA | no disponible | Adaptador PEFT | apache-2.0 | Ajuste de estilo sobre Mistral-Small |
| mistralai/Mistral-Small-Instruct-2409 | 22B | no disponible en esta ficha | Modelo completo | apache-2.0 | Base sin ajuste de estilo; referencia directa |
| Mistral-Small-Instruct + otros LoRA comunitarios | 22B (base) | variable | Adaptador PEFT | variable | Alternativas de ajuste sobre el mismo base; datos concretos no disponibles |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El identificador del repositorio (32B) no coincide con la model card (22B) ni con el tamano real del base (22B); conviene verificar antes de integrarlo.
- Es un adaptador, no un modelo autonomo: sin el base `mistralai/Mistral-Small-Instruct-2409` no es funcional.
- Ajuste exclusivamente estilistico: no mejora razonamiento, codigo, matematicas ni conocimiento factual respecto al base.
- Riesgo de alucinacion heredado del base; no se documentan mitigaciones adicionales.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Entrenamiento en 2x T4 con QLoRA: presupuesto computacional limitado, sin datos de tokens ni de calidad del dataset.
- Licencia apache-2.0 declarada para el adaptador; el uso comercial debe ademas respetar la licencia del modelo base.
- Sin benchmarks publicados ni validacion independiente; 15 descargas y 0 likes indican adopcion practicamente nula.
- Uso en produccion no recomendado sin una evaluacion propia previa de calidad y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/nimobi-labs/Soku2.5-32B-LoRA
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Dataset citado: `nimobi-labs/allbark` (no se proporciona URL verificada en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
