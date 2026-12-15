# shankuriakose/llama31-8b_awq_w8a16_multi

## Resumen

`shankuriakose/llama31-8b_awq_w8a16_multi` es una cuantizacion weight-only AWQ W8A16 de `meta-llama/Llama-3.1-8B-Instruct`, generada con la herramienta `llm-compressor` (modificador `AWQModifier`, esquema W8A16). El autor la describe explicitamente como un artefacto de investigacion dentro de una rejilla experimental que estudia si la cuantizacion afecta de forma distinta a entradas con code-switching hindi-ingles frente a hindi monolingue, no como un modelo ajustado o evaluado para produccion.

La calibracion se realizo sobre texto general multilingue con partes iguales de ingles, hindi, bengali y swahili (512 muestras de hasta 2048 tokens cada una). El modelo hereda la arquitectura y el contexto del Llama 3.1 8B Instruct original, pero el autor no publica evaluaciones de rendimiento ni datos de idiomas soportados en la ficha. Su relevancia es acotada: sirve como referencia metodologica para estudiar el impacto de AWQ en escenarios multilingues y de mezcla de idiomas, no como un checkpoint listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizada con AWQ weight-only |
| Parametros totales | 8B (heredados de Llama-3.1-8B-Instruct; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 admite hasta 128K tokens) |
| Tipos de cuantizacion | W8A16: pesos en 8 bits, activaciones en 16 bits (weight-only AWQ) |
| Idiomas soportados | No disponibles de forma explicita; la calibracion cubre ingles, hindi, bengali y swahili |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers, compatible con compressed-tensors y vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint instructivo `meta-llama/Llama-3.1-8B-Instruct`, que emplea una arquitectura transformer decoder-only con atencion por grupos (GQA) y RoPE. La cuantizacion se aplico con `llm-compressor` 0.14.0.1 mediante el modificador `AWQModifier` en esquema W8A16: los pesos de las capas `Linear` se comprimen a 8 bits dejando `lm_head` sin cuantizar, mientras que las activaciones permanecen en 16 bits. La calibracion uso 512 muestras de hasta 2048 tokens con una condicion `multilingual` (partes iguales de ingles, hindi, bengali y swahili) y el modelo se cargo en `torch.bfloat16` durante el proceso.

No se realizo ningun ajuste adicional ni entrenamiento posterior a la cuantizacion: el autor lo declara como artefacto de investigacion para comparar el efecto de AWQ sobre entradas con code-switching hindi-ingles frente a hindi monolingue. Las versiones de librerias documentadas son Python 3.10.22, compressed-tensors 0.19.0, transformers 5.17.0, torch 2.13.0, datasets 5.2.0 y accelerate 1.15.0.

## Capacidades

- Generacion de texto en el estilo del Llama 3.1 8B Instruct original (asistente conversacional).
- Razonamiento, codigo y matematicas heredados del modelo base, sujetos a la degradacion que introduzca la cuantizacion W8A16.
- Soporte de tool calling y function calling heredado del checkpoint instructivo.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Manejo de texto multilingue, con interes particular en hindi y en mezclas hindi-ingles (code-switching), aunque no se han publicado evaluaciones que lo confirmen.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion sobre cuantizacion multilingue: usar este checkpoint como una celda de la rejilla experimental para medir la degradacion de AWQ W8A16 en hindi monolingue frente a hindi-ingles code-switched, comparando perplejidad o exactitud en tareas controladas.
- Evaluacion de tecnicas de compresion: servir de baseline para contrastar AWQ W8A16 con otras recetas (GPTQ, W4A16, calibracion monolingue frente a multilingue) sobre el mismo modelo base.
- Reproducibilidad de pipelines `llm-compressor`: el repositorio documenta versiones exactas de todas las dependencias, lo que permite reproducir la receta de cuantizacion en entornos de investigacion.
- Despliegue experimental con vLLM: el autor incluye un ejemplo minimo (`LLM(model="<this repo id>")`) para cargar el modelo en vLLM y medir latencia o throughput en GPU de consumo como RTX 4090.
- Estudio de code-switching en asistentes conversacionales: analizar si un modelo cuantizado mantiene coherencia cuando el usuario alterna hindi e ingles en la misma frase, un escenario frecuente en India.
- Prototipado de chatbots multilingues de bajo coste: aprovechar la reduccion de huella de memoria de W8A16 para desplegar en GPUs con menos VRAM, siempre que se acepte que no hay garantias de calidad en produccion.
- Analisis de sesgos y errores inducidos por cuantizacion: comparar respuestas del modelo cuantizado con las del Llama 3.1 8B Instruct original para identificar patrones de degradacion en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multilingues en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9.2 GB en safetensors; con pesos W8A16 y activaciones en 16 bits, se espera un consumo en torno a 10-12 GB de VRAM incluyendo cache KV, aunque el autor no publica cifras medidas.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 24GB para inferencia comoda; GPUs de 16 GB pueden ser suficientes con contextos cortos.
- Cabe en GPU de consumo: si, en RTX 4090 24GB y potencialmente en RTX 4080 16GB con contexto reducido; no se garantiza en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM (documentado por el autor), transformers con compressed-tensors; llama.cpp y Ollama no estan confirmados para este formato W8A16 de compressed-tensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shankuriakose/llama31-8b_awq_w8a16_multi | 8B | No disponible (base 128K) | AWQ W8A16 | Llama 3.1 Community | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | BF16 original | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Llama-3.1-8B-Instruct cuantizaciones W4A16 (GPTQ/AWQ) de terceros | 8B | 128K | W4A16 | Llama 3.1 Community | Multiples repos en Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones equivalentes de la comunidad; no hay datos de rendimiento publicados para este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para uso en produccion.
- Sin benchmarks: no hay metricas que cuantifiquen la perdida de calidad frente al modelo base.
- Sesgos conocidos: hereda los sesgos de Llama 3.1 8B Instruct; la calibracion multilingue podria introducir sesgos adicionales hacia los cuatro idiomas usados (ingles, hindi, bengali, swahili).
- Riesgo de alucinacion: presente como en cualquier LLM de 8B, potencialmente agravado por la cuantizacion W8A16.
- Limitaciones de idioma: la ficha no declara idiomas soportados; el soporte real de hindi y code-switching hindi-ingles no esta verificado.
- Restricciones de licencia: Llama 3.1 Community License impone condiciones de uso comercial, atribucion y politicas de uso aceptable; es necesario revisar el texto completo antes de cualquier despliegue.
- Caveat de produccion: el esquema W8A16 con compressed-tensors requiere versiones concretas de transformers (5.17.0) y compressed-tensors (0.19.0), lo que puede complicar la integracion en stacks existentes.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_awq_w8a16_multi
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Documentacion de llm-compressor: no disponible en la informacion proporcionada
- Paper de AWQ: no disponible en la informacion proporcionada
- Repositorio compressed-tensors: no disponible en la informacion proporcionada
