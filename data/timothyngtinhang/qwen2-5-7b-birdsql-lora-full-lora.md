# timothyngtinhang/qwen2.5-7b-birdsql-lora-full-lora

## Resumen

`timothyngtinhang/qwen2.5-7b-birdsql-lora-full-lora` es un adaptador LoRA (PEFT) entrenado mediante supervisión fina (SFT) sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`. El identificador del repositorio sugiere que el adaptador está especializado en la generación de SQL para un dominio concreto ("birdsql"), aunque la model card no documenta explícitamente el dataset de entrenamiento ni el objetivo exacto del ajuste. Lo publica el usuario `timothyngtinhang` y, en el momento de la consulta, no registra descargas ni interacciones, lo que indica que es un artefacto reciente y de alcance muy limitado.

El interés técnico del modelo reside en su naturaleza de adaptador: no es un modelo completo, sino un conjunto de pesos LoRA que se aplican sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.600 millones de parámetros con 32.000 tokens de contexto y licencia Apache 2.0 en su versión base. El adaptador ocupa 0,3 GB, lo que es coherente con un rango LoRA moderado sobre un modelo de 7B. El pipeline declarado es `text-generation` y la librería es `peft`, con formato de pesos safetensors.

La relevancia de esta ficha es doble: por un lado, permite evaluar rápidamente un adaptador especializado en SQL; por otro, sirve como ejemplo de las limitaciones de los artefactos LoRA publicados sin documentación, donde la mayor parte de las especificaciones deben inferirse del modelo base o marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.600 millones en el modelo base; tamano del adaptador no disponible (repo de 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite cuantizacion GGUF/AWQ/GPTQ en el ecosistema |
| Idiomas soportados | no disponible (el modelo base soporta 29 idiomas) |
| Licencia | no disponible (el modelo base Qwen2.5-Coder-7B-Instruct es Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención de múltiples cabezas, RoPE y ventana de contexto de 32.000 tokens. El entrenamiento declarado es SFT (supervised fine-tuning) mediante las librerías TRL y Unsloth, con PEFT 0.22.0 como framework de adaptación. El nombre del repositorio indica "full-lora", lo que sugiere que se entrenaron matrices LoRA sobre todas o la mayoría de las capas lineales del modelo, en lugar de limitarse a las proyecciones q/v habituales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO posterior ni hiperparámetros concretos (rango, alpha, dropout, learning rate). La model card es una plantilla sin cumplimentar, por lo que todos los campos de entrenamiento aparecen como "[More Information Needed]". Tampoco se documenta si el ajuste incluyó datos multilingües o exclusivamente SQL en inglés.

## Capacidades

- Generación de texto y código: hereda del modelo base la capacidad de generar código en múltiples lenguajes, con especial énfasis en SQL por el ajuste específico.
- Generación de consultas SQL: el identificador "birdsql" apunta a una especialización en la escritura de consultas SQL para un esquema o dominio concreto, presumiblemente un conjunto de datos de aves.
- Razonamiento multi-paso: el modelo base Qwen2.5-Coder-7B-Instruct soporta razonamiento encadenado y resolución de problemas de programación.
- Tool calling / function calling: heredado del modelo base, que soporta invocación de funciones y agentes.
- Capacidades multilingües: no documentadas para el adaptador; el modelo base soporta 29 idiomas.
- Modo thinking: no documentado en la model card; el modelo base no emplea etiquetas think de forma nativa en su variante Instruct estándar.

## Casos de uso

- Generación de consultas SQL sobre un esquema de base de datos de aves: el adaptador se usaría para traducir preguntas en lenguaje natural a SQL válido contra un esquema concreto (tablas de especies, observaciones, localizaciones), aprovechando el ajuste específico del dominio.
- Asistente de consulta para analistas de datos: integrado en una interfaz de chat, el modelo puede recibir el DDL del esquema y la pregunta del usuario y devolver la consulta SQL correspondiente, con la ventaja de que el adaptador ha visto ejemplos del dominio.
- Generación de SQL en pipelines de BI: el modelo puede insertarse como paso de traducción pregunta→consulta en herramientas de business intelligence, siempre que se valide la sintaxis antes de ejecutar.
- Depuración de consultas SQL: dado un error de sintaxis o un resultado inesperado, el modelo puede proponer correcciones, apoyándose en su base Qwen2.5-Coder.
- Documentación automática de esquemas: el modelo puede generar descripciones y ejemplos de consultas para tablas y vistas de un catálogo de datos.
- Prototipado rápido de agentes de datos: al heredar tool calling del modelo base, puede integrarse en un agente que consulte metadatos y ejecute SQL contra una base de datos de prueba.
- Fine-tuning adicional: al ser un adaptador LoRA, puede combinarse con otros adaptadores o seguir entrenándose para ampliar el dominio SQL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y el repositorio no registra descargas ni discusión que permita inferir rendimiento.

## Requisitos de hardware

- VRAM para el adaptador: el adaptador en sí ocupa 0,3 GB en safetensors; debe cargarse junto con el modelo base.
- VRAM para el modelo base en fp16: aproximadamente 15-16 GB, lo que requiere GPU de 24 GB o superior (RTX 3090/4090, A10G, L4 con cuantización).
- VRAM con cuantización 4-bit: aproximadamente 5-6 GB, lo que permite ejecución en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060) con margen ajustado.
- GPUs recomendadas: A100 40/80 GB o H100 para serving en fp16 con alta concurrencia; RTX 4090 para desarrollo e inferencia individual.
- Opciones de despliegue: vLLM y TGI no soportan adaptadores LoRA de forma nativa en todos los casos, pero vLLM permite cargar adaptadores LoRA dinámicamente; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; también es posible usar transformers + PEFT directamente.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Como referencia, Qwen2.5-Coder-7B en fp16 sobre A100 ofrece decenas de tokens por segundo por petición, pero no hay mediciones específicas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (qwen2.5-7b-birdsql-lora-full-lora) | 7,6B (base) + LoRA | 32.000 | no disponible | Hugging Face, 0 descargas | Especializado en SQL de dominio "birdsql" |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | 32.000 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo generalista de código, sin especialización SQL |
| CodeLlama-7B-Instruct | 7B | 16.000 | Llama 2 custom | Hugging Face | Alternativa de código con contexto menor |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.000 | DeepSeek license | Hugging Face | Buen rendimiento en código, contexto menor |

La comparativa se limita a parámetros y contexto porque no hay benchmarks publicados para el adaptador. El modelo base Qwen2.5-Coder-7B-Instruct es la referencia natural y la única alternativa con la que comparte arquitectura y tokenizador.

## Limitaciones y advertencias

- Documentación inexistente: la model card es una plantilla sin cumplimentar; no se documentan datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.
- Licencia no disponible: no se puede confirmar si el adaptador permite uso comercial, aunque el modelo base es Apache 2.0. Es imprescindible verificar con el autor antes de usarlo en producción.
- Especialización estrecha: el ajuste "birdsql" probablemente degrada el rendimiento en tareas generales de código o SQL fuera del dominio de aves; no debe usarse como sustituto del modelo base sin evaluar.
- Riesgo de alucinación: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto, especialmente si el esquema no se proporciona en el prompt.
- Sesgos: heredados del corpus de entrenamiento del modelo base, no evaluados para este adaptador.
- Idiomas: no documentados; si el ajuste se hizo solo en inglés, el rendimiento en castellano puede ser inferior al del modelo base.
- Sin adopción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación por la comunidad.
- Formato de adaptador: requiere cargar el modelo base y aplicar PEFT; no es un modelo autónomo y no puede desplegarse directamente en backends que solo aceptan modelos completos sin fusionar.

## Enlaces

- Hugging Face: https://huggingface.co/timothyngtinhang/qwen2.5-7b-birdsql-lora-full-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper de PEFT (Lacoste et al., 2019, citado en la model card): https://arxiv.org/abs/1910.09700
