# Truthseeker87/solarhive-26b-a4b-lora

## Resumen

SolarHive 26B A4B LoRA es un conjunto de adaptadores LoRA publicados por Truthseeker87 sobre el modelo base google/gemma-4-26B-A4B-it, un transformer de tipo mezcla de expertos (MoE) con 25,2 mil millones de parametros totales y 3,8 mil millones activos por token. El fine-tune especializa el modelo en gestion de energia solar comunitaria: produccion fotovoltaica distribuida, almacenamiento en baterias compartidas, precios de red, inspeccion visual de paneles y coordinacion energetica vecinal. El repositorio contiene unicamente los adaptadores (4,2 GB en safetensors), no los pesos completos, por lo que requiere descargar el modelo base para su uso.

El proyecto se enmarco en el hackathon Gemma 4 Good organizado por Google DeepMind y Kaggle, y su objetivo practico es actuar como asesor energetico conversacional para microrredes solares en barrios residenciales. El entrenamiento se realizo con Unsloth en BF16 sobre Google Colab Pro, con 1.727 ejemplos del dataset solarhive-community-solar-multimodal y una perdida final de 0,6956. La sintonizacion es exclusivamente de texto: el codificador visual del modelo base (unos 550 millones de parametros) no se modifico, de modo que las capacidades de VQA provienen integramente de Gemma 4 y no fueron evaluadas por el autor.

La relevancia actual del modelo es doble: por un lado demuestra el patron de especializacion barata mediante LoRA sobre un MoE grande con function calling nativo; por otro, ilustra los riesgos de presentar metricas de validacion internas y no ciegas como si fueran benchmarks, algo que la propia model card reconoce de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 8 de 128 expertos activos por token |
| Parametros totales | 25,2 mil millones (modelo base) |
| Parametros activos | 3,8 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repositorio (el autor remite a la variante E4B GGUF para despliegue en borde) |
| Idiomas soportados | ingles (unico idioma declarado) |
| Licencia | MIT para los archivos SolarHive; Apache 2.0 para el modelo base Gemma 4 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); requiere el modelo base en BF16 o cuantizado |
| Tamano del repositorio | 4,2 GB |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | Truthseeker87/solarhive-community-solar-multimodal (1.727 ejemplos: 1.713 de texto y 14 con imagen) |
| Perdida final de entrenamiento | 0,6956 |
| Tiempo de entrenamiento | 7.198 segundos (aproximadamente 120 minutos) |
| Hardware de entrenamiento | Google Colab Pro |
| Descargas / likes | 74 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 25,2 mil millones de parametros totales y 3,8 mil millones activos, activando 8 de 128 expertos por token. Incorpora un codificador visual de aproximadamente 550 millones de parametros que dota al conjunto de capacidades multimodales de entrada imagen-texto. Los adaptadores LoRA se entrenaron con Unsloth en precision BF16, siguiendo la receta de ajuste supervisado de Vertex AI citada por el autor, y se aplican sobre el modelo base sin tocar el codificador visual.

El corpus de entrenamiento consta de 1.727 ejemplos, de los cuales 1.713 son exclusivamente textuales y solo 14 incluyen imagen. Esta composicion explica que el autor declare el fine-tune como "text only" y que las capacidades de VQA no se hayan evaluado. No se documenta el numero total de tokens vistos, la composicion tematica del dataset ni si hubo fases de RLHF o DPO; la model card solo reporta la perdida de convergencia (0,6956) tras unas dos horas de entrenamiento en Colab Pro.

La innovacion tecnica destacable no esta en la arquitectura, sino en el enfoque: especializar un MoE grande mediante adaptadores de bajo rango y function calling nativo para un dominio vertical (energia solar comunitaria), manteniendo intactas las capacidades generales del modelo base. El autor remite a una variante separada, SolarHive E4B GGUF, para despliegue en borde con Ollama.

## Capacidades

- Generacion de texto conversacional en ingles sobre energia solar, baterias, tarifas de red y coordinacion de microrredes.
- Razonamiento de dominio: diagnosticos de bajo rendimiento de paneles, priorizacion de acciones ante nieve o humedad elevada, interpretacion de caidas de frecuencia de red.
- Function calling nativo sobre cinco herramientas de energia definidas por el proyecto (por ejemplo, get_battery_state, get_solar_production, get_weather), con esquemas pasados mediante apply_chat_template.
- Respuestas fundamentadas en datos en vivo de APIs cuando se invocan las herramientas correspondientes.
- Capacidades multimodales de entrada imagen-texto heredadas del codificador visual del modelo base; no fueron evaluadas ni modificadas por el fine-tune.
- Soporte de conversaciones multi-turno y de razonamiento en varios pasos orientado a la gestion energetica.
- Capacidades multilingues: unicamente ingles declarado; no se documenta soporte de otros idiomas.

## Casos de uso

- Asesoria energetica vecinal: el modelo mantiene conversaciones multi-turno con residentes de una comunidad solar, respondiendo dudas sobre produccion, excedentes y reparto de costes, apoyandose en su conocimiento de dominio y en las herramientas de consulta de estado de bateria.
- Diagnostico de paneles con bajo rendimiento: ante una vivienda que rinde un 22 % por debajo de lo esperado durante tres semanas, el modelo genera una lista de comprobacion de diagnostico (sombras, suciedad, fallo de inversor) y puede solicitar datos de produccion via get_solar_production.
- Gestion de almacenamiento compartido: decide cuando dejar de exportar a la red segun el estado de carga de la bateria y los precios, invocando get_battery_state para fundamentar la recomendacion.
- Operacion ante eventos de red: interpreta caidas de frecuencia (por ejemplo, 59,8 Hz) y propone acciones de respuesta para la microrred, un escenario cubierto en las pruebas internas del autor.
- Mantenimiento estacional: prioriza tareas ante nieve, humedad superior al 80 % o heladas, combinando conocimiento del dominio con consultas meteorologicas mediante get_weather.
- Integracion en asistentes de operadores: el soporte de function calling permite conectarlo a paneles de control o chatbots internos que expongan las cinco herramientas de energia como endpoints, con el modelo decidiendo que herramienta invocar en cada turno.
- Inspeccion visual asistida: aunque no evaluada, la via multimodal del modelo base permite adjuntar fotografias de paneles o capturas de curvas de produccion para obtener comentarios cualitativos, siempre con validacion humana.

## Benchmarks y rendimiento

El autor no publica resultados sobre benchmarks publicos (MMLU, HumanEval, GSM8K u otros). Las unicas cifras son comprobaciones internas con prompts del propio proyecto, no ciegas y de una sola ejecucion a temperatura 1,0:

| Prueba | Resultado | Naturaleza |
|---|---|---|
| Cuaderno de abril de 2026 (notebook 2) | 8/8: 5 respuestas de Q&A registradas (no calificadas) + 3/3 de enrutamiento de herramientas | Prompts del proyecto, no ciegos |
| Ejecucion final de mayo de 2026 (notebook 3) | 9/10: 5 respuestas de Q&A registradas (no calificadas) + 4/5 de enrutamiento de herramientas + 3/3 en When2Call | Prompts del proyecto, no ciegos |

Advertencias del propio autor: la mitad de Q&A no se califica (el script solo registra que se generaron cinco respuestas); las dos comprobaciones usan prompts de herramientas distintos; las parafrasis cercanas de las tres sondas When2Call aparecen en los datos de entrenamiento y el comparador es una comprobacion laxa por palabras clave. No se ha comparado el enrutamiento de herramientas contra el modelo base.

## Requisitos de hardware

- VRAM estimada: el modelo base en BF16 ronda los 50 GB solo en pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits se situa en torno a 25-30 GB; en 4 bits, cerca de 15-18 GB. Estas cifras son estimaciones a partir del tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) o RTX 3090 solo con cuantizacion de 4 bits y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion de 4 bits; ajustado en GPUs de 16 GB y no viable en 8-12 GB.
- Despliegue: el repositorio es PEFT, por lo que se carga con transformers + peft sobre el modelo base; para servicio en produccion se puede fusionar el adaptador y servir con vLLM o TGI; llama.cpp y Ollama no soportan directamente adaptadores PEFT de este modelo, y el autor remite a la variante SolarHive E4B GGUF para esa via.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (7.198 segundos en Colab Pro), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolarHive 26B A4B LoRA | 25,2 B totales / 3,8 B activos | no disponible | Energia solar comunitaria, function calling, texto | MIT (adaptadores) / Apache 2.0 (base) | Hugging Face, 74 descargas |
| google/gemma-4-26B-A4B-it | 25,2 B totales / 3,8 B activos | no disponible | Proposito general, multimodal | Apache 2.0 | Hugging Face y Kaggle Models |
| SolarHive E4B GGUF | no disponible | no disponible | Energia solar, despliegue en borde | no disponible | Hugging Face (mismo autor) |

La comparacion con alternativas de la misma categoria (adaptadores LoRA de dominio energetico sobre MoE abiertos) no esta disponible: no se han identificado en la informacion proporcionada otros modelos directamente comparables.

## Limitaciones y advertencias

- El fine-tune es exclusivamente de texto: las 14 muestras con imagen del dataset no aportan entrenamiento visual efectivo, y las capacidades de VQA provienen del modelo base sin evaluar.
- Las metricas 8/8, 9/10 y 10/10 no son benchmarks: los prompts no son ciegos, la parte de Q&A no se califica, las sondas When2Call tienen parafrasis en el entrenamiento y el comparador es laxo. No deben citarse como evidencia de rendimiento.
- No se ha comparado el enrutamiento de herramientas contra el modelo base, por lo que no se puede atribuir la mejora al LoRA.
- Riesgo de alucinacion en cifras: el propio autor advierte que las respuestas fundamentadas en herramientas pueden contener numeros incorrectos; requiere validacion contra las APIs de origen.
- Idioma: solo ingles declarado; el uso en castellano no esta soportado ni evaluado.
- Longitud de contexto no documentada; no se puede planificar el despliegue en escenarios de contexto largo sin verificacion previa.
- Licencia: los adaptadores son MIT, pero el modelo base Gemma 4 se rige por la licencia de Google (Apache 2.0 segun la model card), con posibles terminos de uso aceptable que deben revisarse antes de un despliegue comercial.
- El repositorio contiene solo adaptadores: sin el modelo base no es utilizable, y la fusion y cuantizacion para produccion corren a cargo del integrador.
- La demo en Hugging Face Space esta pausada; no hay endpoint publico de prueba.
- Proyecto de hackathon con 74 descargas y 0 likes: madurez y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Truthseeker87/solarhive-26b-a4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Truthseeker87/solarhive-community-solar-multimodal
- Variante E4B GGUF: https://huggingface.co/Truthseeker87/solarhive-e4b-gguf
- Variante E4B Ollama (safetensors fusionados): https://huggingface.co/Truthseeker87/solarhive-e4b-ollama
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub del proyecto: https://github.com/youshen-lim/the-gemma4-good-hackathon-solarhive
- Cuadernos de la ejecucion final: https://github.com/youshen-lim/the-gemma4-good-hackathon-solarhive/tree/main/archive/final_run
- Hackathon Gemma 4 Good: https://kaggle.com/competitions/gemma-4-good-hackathon
- Unsloth: https://unsloth.ai
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core/model_card_4
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Blog de referencia sobre Gemma 4: https://huggingface.co/blog/gemma4
- Articulo arXiv 2504.18851: https://arxiv.org/abs/2504.18851
- Articulo arXiv 2512.14982: https://arxiv.org/abs/2512.14982
- Articulo arXiv 2211.17192: https://arxiv.org/abs/2211.17192
