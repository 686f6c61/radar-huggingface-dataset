# VsevolodMisyurin/Fantasy_Vikhr04_lora_only

## Resumen

Fantasy_Vikhr04_lora_only es un adaptador LoRA (PEFT) publicado por el usuario VsevolodMisyurin sobre el modelo base Vikhrmodels/Vikhr-7B-instruct_0.4, un modelo de lenguaje de 7.000 millones de parametros orientado a instrucciones y desarrollado por el equipo ruso Vikhrmodels. El adaptador se distribuye en formato safetensors y esta pensado para cargarse junto al modelo base mediante la libreria PEFT, sin que se publique un modelo fusionado independiente.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el propio autor indica en la model card, en ruso, que no se descargue ni se ejecute el modelo, y califica el resultado como poco satisfactorio ("Это - мой первый опыт по дообучению моделей. Результат - не очень", es decir, su primera experiencia de fine-tuning y con un resultado no muy bueno). El repositorio tiene un tamano de 0,0 GB, 4 descargas y 0 likes, lo que sugiere que los pesos del adaptador podrian no estar efectivamente alojados o son de tamano despreciable.

No se dispone de informacion sobre el dataset de entrenamiento, hiperparametros, licencia, idiomas soportados ni evaluaciones. Esta ficha documenta, por tanto, lo que se puede verificar a partir de los metadatos de Hugging Face y del modelo base referenciado, marcando explicitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Vikhr-7B-instruct_0.4) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (el modelo base esta orientado a ruso e ingles, sin confirmar para el adaptador) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con PEFT 0.15.2 sobre el modelo Vikhr-7B-instruct_0.4. No se especifica el rango, el alpha, las capas objetivo ni la estrategia de congelacion de pesos. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card es una plantilla sin rellenar, salvo la nota inicial del autor.

El modelo base Vikhr-7B-instruct_0.4 es un transformer decoder-only de 7.000 millones de parametros afinado para seguir instrucciones por el equipo Vikhrmodels. Al tratarse de un adaptador, las innovaciones tecnicas del sistema final dependen enteramente del modelo base; el adaptador no introduce cambios arquitectonicos, sino una modificacion de pesos de bajo rango que se suma a las matrices originales durante la inferencia.

## Capacidades

- Generacion de texto condicionada por instrucciones, heredada del modelo base Vikhr-7B-instruct_0.4.
- Razonamiento y respuesta conversacional multi-turno, en la medida en que lo permita el modelo base.
- Soporte de tool calling y function calling: no disponible (no documentado para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible; el modelo base esta centrado en ruso e ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El autor advierte explicitamente de que el resultado del fine-tuning no es bueno, por lo que las capacidades reales del adaptador pueden ser inferiores a las del modelo base.

## Casos de uso

- Experimentacion con PEFT: el adaptador puede servir como ejemplo de referencia para estudiar como se publica un LoRA sobre Vikhr-7B, cargandolo con `PeftModel.from_pretrained` junto al modelo base.
- Reproduccion de experimentos de fine-tuning: util para comparar el comportamiento del adaptador frente al modelo base en tareas de instruccion, siempre que se acepte la advertencia del autor sobre la baja calidad.
- Pruebas de integracion de LoRA en pipelines de inferencia: permite validar el flujo de carga de adaptadores en frameworks como PEFT, vLLM o TGI antes de entrenar adaptadores propios.
-Investigacion sobre degradacion por fine-tuning: el caso documenta un fine-tuning que el propio autor considera fallido, lo que puede resultar util como ejemplo negativo en estudios sobre sobreajuste o datos de baja calidad.
- Docencia y formacion: como ejemplo de model card incompleta y de buenas practicas de documentacion que no se han seguido.
- No se recomienda su uso en produccion ni en aplicaciones orientadas a usuarios finales, dada la advertencia explicita del autor y la ausencia de evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Vikhr-7B. En precision fp16, aproximadamente 14-16 GB; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB. El adaptador LoRA anade una sobrecarga minima (tipicamente decenas o cientos de MB).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16; RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) con cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion, en tarjetas de 12 GB o mas; en 8 GB es ajustado y requeriria cuantizacion agresiva.
- Opciones de despliegue: PEFT junto a transformers para cargar el adaptador; llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI con soporte de adaptadores LoRA (multi-LoRA en vLLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fantasy_Vikhr04_lora_only | Adaptador LoRA sobre 7B | no disponible | no disponible | Hugging Face, 4 descargas | Fine-tuning no validado por el autor |
| Vikhr-7B-instruct_0.4 (base) | 7B | no disponible | no disponible | Hugging Face | Modelo base oficial de Vikhrmodels |
| Mistral-7B-Instruct | 7B | 32k (v0.2/v0.3) | Apache 2.0 | Hugging Face | Alternativa generica con licencia permisiva |
| Qwen2.5-7B-Instruct | 7B | 32k-128k | Apache 2.0 | Hugging Face | Alternativa multilingue con benchmarks publicos |

La comparativa con Mistral-7B-Instruct y Qwen2.5-7B-Instruct se ofrece como referencia de categoria (modelos de 7B orientados a instrucciones), no como equivalencia funcional: no se dispone de datos que permitan comparar el rendimiento del adaptador con estas alternativas.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no se descargue ni se ejecute el modelo y califica el resultado como no satisfactorio.
- Ausencia total de documentacion: dataset, hiperparametros, licencia, idiomas y evaluaciones no estan publicados.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; en la practica, esto bloquea su adopcion en produccion.
- Riesgo elevado de alucinacion y de comportamiento degradado, dado que el fine-tuning no fue validado y el autor lo considera fallido.
- El repositorio ocupa 0,0 GB, lo que sugiere que los pesos del adaptador podrian no estar disponibles o ser incompletos; conviene verificar los archivos antes de cualquier uso.
- El modelo base esta orientado a ruso e ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- No hay garantias de soporte de tool calling ni de razonamiento multi-paso.
- Sesgos conocidos: no documentados; se heredan los del modelo base, que tampoco los detalla.

## Enlaces

- Hugging Face: https://huggingface.co/VsevolodMisyurin/Fantasy_Vikhr04_lora_only
- Modelo base: https://huggingface.co/Vikhrmodels/Vikhr-7B-instruct_0.4
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
