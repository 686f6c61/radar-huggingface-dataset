# Soumyadip22/ShakeLLMpeare-Qwen3-4B

## Resumen

ShakeLLMpeare Qwen3-4B es un adaptador LoRA (PEFT) publicado por Soumyadip22 que se monta sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su objetivo no es crear un modelo generalista nuevo, sino explorar si el ajuste fino con LoRA puede ensenar a un modelo de 4.000 millones de parametros a responder preguntas modernas en un ingles inspirado en Shakespeare, manteniendo al mismo tiempo la correccion factual. El repositorio distribuye cuatro versiones del adaptador (v1 a v4), cada una con su configuracion PEFT, pesos en safetensors, tokenizer y plantilla de chat.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.000 millones de parametros con licencia Apache 2.0, y el adaptador hereda esa licencia. El entrenamiento se realizo con el modelo base cuantizado a 4 bits NF4 y LoRA de rango 8, lo que permite reproducir el ajuste en hardware modesto: el autor menciona Colab, Kaggle y dos GPU T4 para las distintas fases, y la inferencia de la comparacion final se ejecuto en una GTX 1650 Ti.

La relevancia del proyecto es acotada pero clara: es un ejemplo reproducible de transferencia de estilo (style transfer) sobre un LLM pequeno, con evaluacion preliminar y datos y scripts publicados. No es un modelo de proposito general ni compite en benchmarks estandar; su interes esta en la metodologia y en el corpus de preguntas y respuestas estilo Shakespeare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA es de rango 8, numero exacto de parametros del adaptador no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | base entrenado en 4 bits NF4; pesos del adaptador en safetensors (precision no especificada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); incluye tokenizer y plantilla de chat |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. La tecnica empleada es QLoRA: el modelo base se carga cuantizado a 4 bits NF4 y se anaden adaptadores LoRA de rango 8, con lo que el entrenamiento cabe en GPUs de consumo. Cada version del adaptador incluye su configuracion PEFT completa, los pesos en safetensors, el tokenizer y la plantilla de chat, de modo que se puede cargar con `PeftModel.from_pretrained` sobre el modelo base.

El entrenamiento siguio una progresion documentada. La v1 uso pares iniciales de instruccion y respuesta en estilo Shakespeare; la v2, un conjunto revisado de preguntas y respuestas; la v3 incorporo entrenamiento continuado sobre las obras originales de Shakespeare (corpus de Project Gutenberg); y la v4 (por defecto) combino primero las obras originales y despues el conjunto de preguntas y respuestas. La primera fase de Q&A se ejecuto en Colab, las siguientes en Kaggle y el experimento de dos etapas en dos GPU T4. El dataset de Q&A (Soumyadip22/Shakespearean-QA) tiene terminos y creditos de fuentes documentados por separado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con registro inspirado en el ingles moderno temprano de Shakespeare.
- Transferencia de estilo: reformula respuestas factuales en un registro arcaico y teatral.
- Respuesta a preguntas cotidianas ("everyday questions") manteniendo, en principio, la correccion factual del modelo base.
- Conversacion multi-turno mediante la plantilla de chat incluida en cada version del adaptador.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (razonamiento, codigo, matematicas) sujetas a posible degradacion por el ajuste de estilo; no se documentan en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste esta orientado a estilo, no a agentes.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipos de personajes historicos o literarios: el adaptador permite construir un chatbot que responda en registro isabelino para experiencias educativas o de entretenimiento, cargando la v4 sobre el modelo base.
- Investigacion en transferencia de estilo: sirve como caso reproducible para estudiar el equilibrio entre fidelidad factual y estilo, con cuatro variantes de entrenamiento comparables y resultados publicados.
- Generacion de dialogos para teatro, ficcion o juegos: util para redactar parlamentos con sabor shakespeariano a partir de una premisa moderna, revisando despues la exactitud de los datos.
- Educacion literaria: un tutor que explica conceptos actuales usando vocabulario y sintaxis de la epoca, con el modelo base aportando el conocimiento y el adaptador el registro.
- Demostraciones y talleres de PEFT/QLoRA: el repositorio incluye configuracion, tokenizer y scripts, lo que lo hace adecuado para ensenar ajuste fino de bajo coste en GPU de consumo.
- Pruebas de regresion de estilo en pipelines de generacion: permite comparar variantes (v1-v4) y medir deriva de estilo frente a correccion factual antes de integrar un adaptador en un producto.
- Creacion de contenido de marketing con tono arcaico: generar eslóganes o textos con registro clasico para campanas tematicas, siempre con revision humana por el riesgo de errores factuales.

## Benchmarks y rendimiento

La model card presenta una evaluacion preliminar: un revisor (ChatGPT) puntuo 30 respuestas guardadas por condicion en escalas separadas de 1 a 5 para correccion factual y estilo shakespeariano. Las puntuaciones factuales usan como clave la respuesta suficiente mas corta; las de estilo reflejan el registro del conjunto de la respuesta. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la informacion disponible.

| Condicion | Correccion factual | Estilo shakespeariano |
|---|---:|---:|
| Baseline | 4,03 | 1,00 |
| Prompted | 3,87 | 2,17 |
| v1 | 2,93 | 2,03 |
| v2 | 3,67 | 1,97 |
| v3 | 4,07 | 1,00 |
| v4 | 3,43 | 2,43 |

La v4 obtiene la mejor puntuacion de estilo (2,43) con una correccion factual de 3,43, por debajo del baseline (4,03). La v3 mantiene la correccion factual mas alta (4,07) pero no mejora el estilo (1,00). Los ficheros de respuestas, la tarjeta de puntuacion y las graficas estan publicados en el repositorio de GitHub del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros ocupa aproximadamente 8 GB en FP16 y unos 2,5-3 GB en cuantizacion de 4 bits; el adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100); con cuantizacion de 4 bits cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si; el autor ejecuto la inferencia de la comparacion en una GTX 1650 Ti (4 GB), lo que confirma viabilidad en hardware modesto con cuantizacion.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI tras fusionar los pesos (no documentado explicitamente por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShakeLLMpeare Qwen3-4B (este) | 4.000 M (base) + LoRA rango 8 | no disponible | Transferencia de estilo shakespeariano sobre Qwen3-4B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | LLM generalista de instrucciones | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores de estilo LoRA genericos sobre Llama/Mistral | variable | variable | Ajuste de tono o personaje | variable | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la comparacion con alternativas de la misma categoria (adaptadores de estilo sobre LLMs pequenos) queda limitada a la licencia y el enfoque.

## Limitaciones y advertencias

- Correccion factual degradada: la v4 baja de 4,03 a 3,43 en la escala factual frente al baseline, y el autor advierte que puede cometer errores factuales.
- Estilo inconsistente: el registro varia entre preguntas, segun la propia model card.
- Evaluacion preliminar: un unico revisor (ChatGPT) puntuo 30 respuestas por condicion; no hay benchmarks estandar ni evaluacion humana independiente.
- Solo ingles: no soporta otros idiomas.
- Uso previsto restringido: el autor recomienda estos adaptadores para experimentos de transferencia de estilo y revision humana cuando importa la fiabilidad factual.
- Licencia: Apache 2.0 permite uso comercial, pero el material de Q&A tiene terminos y creditos de fuentes documentados por separado que deben revisarse.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado por el ajuste de estilo; no se documentan mitigaciones.
- Sesgos conocidos: no documentados en la informacion disponible.
- Contexto: la longitud de contexto no se especifica en la model card; debe consultarse la del modelo base Qwen3-4B-Instruct-2507.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soumyadip22/ShakeLLMpeare-Qwen3-4B
- Proyecto en GitHub: https://github.com/Soumyadip-gole/ShakeLLMpeare
- Dataset Shakespearean Q&A: https://huggingface.co/datasets/Soumyadip22/Shakespearean-QA
- Fuentes y licencias del dataset: https://huggingface.co/datasets/Soumyadip22/Shakespearean-QA#sources-and-licenses
- Resultados, tarjeta de puntuacion y graficas: https://github.com/Soumyadip-gole/ShakeLLMpeare/tree/main/results
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Corpus de Shakespeare en Project Gutenberg: https://www.gutenberg.org/ebooks/100
- Adaptadores por version: https://huggingface.co/Soumyadip22/ShakeLLMpeare-Qwen3-4B/tree/main/adapters/v1
