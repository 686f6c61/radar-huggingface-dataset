# nkntty/meddroid-v9-json-v2-lora

## Resumen

meddroid-v9-json-v2-lora es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario nkntty bajo el identificador `nkntty/meddroid-v9-json-v2-lora`. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base `unsloth/medgemma-4b-it-unsloth-bnb-4bit`, que a su vez es una version cuantizada a 4 bits en formato bitsandbytes del modelo MedGemma 4B instruct de Google, orientado al dominio medico. El adaptador se distribuye como pesos PEFT en safetensors y no incluye los pesos completos del modelo base.

El nombre del repositorio sugiere un entrenamiento orientado a la generacion de salidas estructuradas en JSON (el sufijo `json-v2`), lo que apunta a un uso como componente de extraccion de informacion o formateo de respuestas clinicas dentro de pipelines medicos. Sin embargo, la model card publicada por el autor es la plantilla por defecto de Hugging Face practicamente sin rellenar: no documenta datos de entrenamiento, hiperparametros, evaluacion ni limitaciones.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el modelo acumula 0 descargas y 0 likes en el momento de la consulta, la licencia no esta declarada y no hay informacion sobre el conjunto de datos de ajuste. Es, por tanto, un artefacto experimental o de uso privado cuyo valor practico depende enteramente de la calidad no documentada del ajuste y de las condiciones de licencia del modelo base subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only; el modelo base es MedGemma 4B instruct (familia Gemma) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB en el repo; el modelo base ronda los 4.000 millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base MedGemma 4B, no declarada en esta ficha) |
| Tipos de cuantizacion | El modelo base referenciado esta cuantizado a 4 bits (bnb-4bit); el adaptador se distribuye en safetensors. Otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no se distribuyen pesos completos ni GGUF |
| Libreria | peft 0.22.0, compatible con transformers y trl |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/medgemma-4b-it-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del modelo base MedGemma 4B instruct, un transformer decoder-only de la familia Gemma adaptado al dominio medico por Google, que en este caso se ha cargado en su variante cuantizada a 4 bits publicada por Unsloth (`medgemma-4b-it-unsloth-bnb-4bit`). Sobre esa base se ha aplicado un ajuste fino supervisado (SFT) con las librerias Unsloth, TRL y PEFT, segun las etiquetas del repositorio. El resultado es un conjunto de matrices de bajo rango que deben combinarse con el modelo base para su uso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el regimen de precision (fp16, bf16, fp8), la existencia de RLHF o DPO, ni sobre innovaciones tecnicas especificas. La model card no incluye hiperparametros, curvas de perdida ni detalles del preprocesado. El sufijo `json-v2` del nombre sugiere que el objetivo del ajuste es la generacion de respuestas en formato JSON, probablemente para extraccion estructurada de entidades clinicas, pero esta hipotesis no esta confirmada por el autor.

## Capacidades

- Generacion de texto conversacional en el dominio medico, heredada del modelo base MedGemma 4B instruct.
- Produccion de salidas en formato JSON segun el nombre del repositorio (`json-v2`), presumiblemente orientada a extraccion estructurada, aunque no documentada.
- Razonamiento y respuesta a preguntas de caracter clinico, en la medida en que lo permite el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (depende del modelo base, no declarado).
- Capacidades de vision: el modelo base MedGemma incluye variantes multimodales, pero no se confirma que este adaptador las preserve.
- Modo thinking explicito: no disponible.

## Casos de uso

- Extraccion estructurada de informacion clinica: dado un informe medico en texto libre, el adaptador podria generar un JSON con entidades como diagnosticos, medicacion y dosis. Es el uso que sugiere el nombre del repositorio, aunque no hay validacion publicada.
- Prototipado de asistentes medicos conversacionales: sobre el modelo base MedGemma 4B, el adaptador puede emplearse para experimentar con respuestas en formato controlado en entornos de investigacion, sin uso clinico real.
- Normalizacion de terminologia medica: transformar descripciones heterogeneas en campos estructurados para su ingestion en bases de datos o sistemas de historia clinica electronica.
- Generacion de resumenes con esquema fijo: producir resúmenes de notas clinicas con una estructura JSON predefinida para su consumo por aplicaciones downstream.
- Pipeline de anotacion asistida: como generador de borradores de anotaciones que un revisor humano valida, en tareas de etiquetado de corpus medicos.
- Experimentacion academica con LoRA en dominio sanitario: util como referencia para comparar estrategias de ajuste fino sobre MedGemma con salidas estructuradas.
- Integracion en demos y pruebas de concepto: al ocupar 0,1 GB, es facil de versionar y desplegar junto al modelo base cuantizado en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa unos 0,1 GB, pero requiere cargar el modelo base. La variante cuantizada a 4 bits de MedGemma 4B permite inferencia en torno a 3-4 GB de VRAM, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A100 o H100 para despliegues con mayor concurrencia o contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM al usar el modelo base en 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base fusionado; llama.cpp u Ollama solo si se fusiona y convierte el adaptador a GGUF, lo cual no se distribuye.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-json-v2-lora | Adaptador sobre 4B | No disponible | No disponible | Hugging Face, 0 descargas |
| MedGemma 4B instruct (base) | ~4B | No disponible en esta ficha | Terminos de Google (Gemma) | Hugging Face, ampliamente usado |
| Adaptadores LoRA medicos genericos | Variable | Depende del base | Variable | Hugging Face, calidad heterogenea |

La comparacion con alternativas concretas no es posible con rigor porque no hay datos de rendimiento ni de licencia del adaptador. Frente al modelo base, la unica diferencia documentada es la existencia de un ajuste SFT orientado a JSON, sin evidencia publica de mejora medible.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, evaluacion ni limitaciones; no hay evidencia publica de que el ajuste mejore al modelo base.
- Licencia no declarada: no se puede asumir uso comercial. Ademas, el modelo base MedGemma esta sujeto a los terminos de Google para Gemma, que deben respetarse.
- Riesgo de alucinacion clinica: cualquier salida en dominio medico debe ser validada por profesionales; no apto para decision clinica directa.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no es posible evaluar sesgos demograficos, linguisticos o de especialidad medica.
- Idiomas soportados no declarados; el comportamiento fuera del ingles o del idioma de entrenamiento es incierto.
- Longitud de contexto no especificada en esta ficha; depende del modelo base y del backend de inferencia.
- Repositorio sin descargas ni likes y con fecha de creacion futura en los metadatos (2026-12-09), lo que sugiere un artefacto experimental o de prueba; no recomendado para produccion sin validacion propia.
- El adaptador requiere el modelo base cuantizado a 4 bits de Unsloth; mezclarlo con otras variantes puede degradar resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-v2-lora
- Modelo base en Hugging Face: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Referencia citada en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Unsloth: https://github.com/unslothai/unsloth
