# TheDrummer/Behemoth-128B-v3

## Resumen

Behemoth-128B-v3 es un ajuste fino (fine-tune) del modelo base Mistral-Medium-3.5-128B, desarrollado por el usuario TheDrummer y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje de gran escala con aproximadamente 125.000 millones de parametros (125.025.988.608 segun los pesos en safetensors), lo que lo situa en la categoria de modelos densos de gran tamano, presumiblemente con arquitectura transformer derivada de la familia Mistral.

El modelo se distribuye en formato safetensors con un repositorio de 250,1 GB, lo que implica pesos en precision de 16 bits (bf16/fp16) sin cuantizar. La model card es extremadamente escasa: se limita a indicar que fue probado sin razonamiento sobre "Mistral v7 Tekken" y que la documentacion esta en progreso (WIP), con una referencia a `config-v3c`. No se detallan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion.

Su relevancia actual es limitada pero concreta: cubre un nicho de modelos densos de ~128B con licencia permisiva (Apache 2.0), lo que facilita su uso comercial sin las restricciones habituales de las licencias de pesos abiertos de otros proveedores. No obstante, la ausencia de benchmarks publicados y de documentacion tecnica obliga a evaluarlo empiricamente antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Medium-3.5-128B; detalles no disponibles) |
| Parametros totales | 125.025.988.608 (~125B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no permite detallar la arquitectura interna. El modelo deriva de mistralai/Mistral-Medium-3.5-128B, por lo que se asume una arquitectura transformer densa de aproximadamente 125B de parametros, pero no se confirman aspectos como el mecanismo de atencion (GQA, sliding window), la funcion de activacion o la estrategia de tokenizacion. La referencia de la model card a "Mistral v7 Tekken" sugiere el uso de la tokenizacion Tekken de Mistral en su version 7, aunque no se aporta confirmacion tecnica.

Tampoco se documentan los datos de entrenamiento del ajuste fino: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La model card menciona que el modelo fue "probado sin razonamiento", lo que apunta a que el fine-tune no incorpora un modo de razonamiento explicito (thinking mode) o que este no fue validado. La referencia a `config-v3c` parece indicar una version concreta de configuracion dentro de una serie iterativa (v3), pero no se aporta el contenido de dicha configuracion.

## Capacidades

- Generacion de texto y conversacion multi-turno, asumiendo las capacidades heredadas del modelo base Mistral-Medium-3.5-128B.
- Razonamiento y conocimiento general: presumiblemente heredado del base, sin validacion publicada en la informacion disponible.
- Generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Matematicas: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica que fue probado "sin razonamiento".
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo parece ser exclusivamente de texto.

## Casos de uso

- Evaluacion comparativa de fine-tunes sobre Mistral-Medium: el modelo sirve como punto de comparacion frente al base original en tareas de generacion abierta, dado que comparte arquitectura y tokenizador y permite medir el efecto del ajuste de TheDrummer.
- Generacion de texto largo en dominios creativos: con ~125B de parametros y licencia Apache 2.0, es adecuado para experimentacion en escritura asistida, narrativa o generacion de contenido donde se requiera un modelo grande sin restricciones de licencia comercial.
- Investigacion en alineacion y fine-tuning: al ser un fine-tune de un base conocido, resulta util para estudiar como cambios en el dataset de ajuste afectan al comportamiento del modelo, siempre que se documenten los datos (actualmente no disponibles).
- Despliegue on-premise con requisitos de licencia permisiva: organizaciones que necesiten un modelo de gran tamano con licencia Apache 2.0 pueden evaluarlo en infraestructura propia, aunque el coste de inferencia en bf16 es elevado (ver requisitos de hardware).
- Prototipado de asistentes conversacionales de dominio general: el modelo puede emplearse en entornos de desarrollo para validar flujos conversacionales antes de migrar a modelos con documentacion y benchmarks publicos.
- Base para cuantizacion y despliegue en entornos con recursos limitados: al publicarse en safetensors, puede cuantizarse a GGUF/AWQ/GPTQ para reducir requisitos de VRAM, aunque dichas cuantizaciones no estan disponibles oficialmente en la informacion proporcionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 250 GB solo para pesos, mas overhead de activaciones y cache KV; se requieren multiples GPU de 80 GB (por ejemplo, 4x A100/H100 80GB como minimo, con margen para contexto).
- Cuantizacion a 8 bits: ~125 GB de pesos, lo que exige al menos 2x H100 80GB o 2x A100 80GB.
- Cuantizacion a 4 bits: ~63-70 GB de pesos, viable en una unica GPU de 80 GB (A100, H100, o RTX 6000 Ada con 48 GB no seria suficiente).
- GPU consumer: no cabe en GPU consumer de 24 GB (RTX 4090) ni en 48 GB en cuantizacion 4 bits con contexto amplio; se requeriria descarga a CPU/offloading, con latencia muy alta.
- Opciones de despliegue: vLLM, TGI y llama.cpp (con cuantizacion GGUF) son las vias habituales para modelos de este tamano; no se confirma compatibilidad oficial con Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| Behemoth-128B-v3 | ~125B | no disponible | Apache 2.0 | no | safetensors en HF |
| Mistral-Medium-3.5-128B (base) | ~128B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | HF (referenciado como base) |
| Mistral Large (familia) | no disponible | no disponible | licencia comercial Mistral | no disponible en la informacion | API y pesos segun acuerdo |
| Llama 3.1 70B | 70B | 128K | Llama 3.1 Community License | si (publicados por Meta) | HF, amplia cuantizacion |

La comparativa es limitada porque no se dispone de datos tecnicos del modelo base ni de benchmarks del fine-tune. Frente a Llama 3.1 70B, Behemoth-128B-v3 ofrece mayor numero de parametros y licencia Apache 2.0 mas permisiva, pero carece de documentacion y evaluacion publica, lo que dificulta una comparacion rigurosa.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card esta marcada como WIP y no detalla datos de entrenamiento, dataset ni metodologia de ajuste.
- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni otras evaluaciones, lo que impide estimar su calidad real.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; sin evaluacion especifica no puede cuantificarse.
- Sesgos conocidos: no documentados; al desconocerse la composicion del dataset de ajuste, no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Idiomas soportados no confirmados: no se garantiza un rendimiento multilingue mas alla del que herede del base.
- Contexto no documentado: se desconoce la ventana maxima; no debe asumirse un contexto largo sin verificacion empirica.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el modelo base Mistral-Medium-3.5-128B no imponga restricciones adicionales que prevalezcan sobre la licencia del fine-tune.
- Modelo probado "sin razonamiento": no se recomienda para tareas que requieran cadenas de razonamiento complejas o modo thinking sin validacion previa.
- Coste de inferencia elevado: ~250 GB en bf16 exigen infraestructura multi-GPU; no es viable en hardware consumer.
- Numero de descargas bajo (193) y comunidad reducida: menor probabilidad de encontrar cuantizaciones, integraciones o soporte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/TheDrummer/Behemoth-128B-v3
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Perfil del autor: https://huggingface.co/TheDrummer
