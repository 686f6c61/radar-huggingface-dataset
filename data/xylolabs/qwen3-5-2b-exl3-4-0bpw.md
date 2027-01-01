# Xylolabs/Qwen3.5-2B-EXL3-4.0bpw

## Resumen

Qwen3.5-2B-EXL3-4.0bpw es un checkpoint cuantizado del modelo base Qwen/Qwen3.5-2B, publicado por Xylolabs en formato EXL3 (ExLlamaV3) con una precision media de 4,0 bits por peso (bpw). El modelo original lo desarrolla el equipo de Qwen (Alibaba), y esta version lo empaqueta para su uso directo en motores de inferencia compatibles con ExLlamaV3, como TabbyAPI. El checkpoint ocupa 2,53 GB en disco, lo que permite desplegar un modelo conversacional de la familia Qwen 3.5 en GPUs de gama media o consumer.

La relevancia de esta ficha radica en la combinacion de un modelo base reciente de 1,26 mil millones de parametros reales con una cuantizacion de 4,0 bpw orientada a preservar la fidelidad numerica frente al BF16 original. El autor reporta metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, conversacion y ventanas held-out, lo que permite evaluar el coste de la cuantizacion antes de adoptarlo en produccion.

La arquitectura, longitud de contexto, datos de entrenamiento y capacidades del modelo base no se detallan en la informacion proporcionada; esta ficha se limita a los datos tecnicos disponibles en el repositorio y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-2B) |
| Parametros totales | 1.263.342.400 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,0 bpw (4 bits por peso); capas de vision elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 / exllamav3) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base ni el proceso de entrenamiento. Se sabe que el checkpoint deriva de Qwen/Qwen3.5-2B (revision 15852e8c16) y que los pesos se almacenan en formato EXL3, la representacion cuantizada de ExLlamaV3. La cuantizacion utiliza 4,0 bits por peso de forma global, con un ajuste del que las capas de vision elegibles se cuantizan a 6 bpw.

El autor reporta que la evaluacion de fidelidad se realizo con ExLlamaV3 1.7.5 sobre una NVIDIA H200, midiendo divergencia KL y acuerdo top-1 respecto al modelo en BF16 sobre 80 ventanas de WikiText-2, 40 ventanas de conversacion y 40 ventanas held-out. No se mencionan datos de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: no disponible de forma explicita en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Procesamiento de imagenes: la model card menciona "capas de vision elegibles" cuantizadas a 6 bpw, lo que indica que el modelo base incorpora componentes de vision; el alcance de sus capacidades visuales no se detalla.
- Etiquetas think: no se menciona su soporte en la informacion disponible.

## Casos de uso

- Despliegue local de un asistente conversacional en GPUs consumer: con 2,53 GB de pesos en EXL3, el modelo cabe en GPUs de 8-12 GB permitiendo ejecutar un asistente de chat en un portatil o estacion de trabajo sin depender de la nube.
- Prototipado rapido en TabbyAPI: el flujo de descarga y arranque (`hf download` + `./start.sh --model-name`) permite levantar un endpoint de generacion en minutos, adecuado para experimentos de investigacion y pruebas de integracion.
- Aplicaciones de bajo consumo en produccion con limlabor de latencia: un modelo de 1,26 mil millones de parametros cuantizado a 4 bits reduce el coste de VRAM y de memoria, adecuado para servicios de texto con peticiones cortas.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten comparar este checkpoint con otras cuantizaciones del mismo modelo base (EXL3 a distintos bpw, GGUF, etc.) para decidir el compromiso calidad/tamano.
- Generacion de contenido en entornos sin conexion: al ser un checkpoint ligero y autoejecutable, encaja en entornos aislados o con restricciones de privacidad donde el texto no puede salir del sistema.
- Integracion en pipelines de procesamiento de lenguaje natural por lotes: el modelo puede procesar lotes de textos para clasificacion, resumen o extraccion en un servidor de gama media con GPU dedicada.

## Benchmarks y rendimiento

La informacion disponible incluye unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16, no benchmarks de tareas como MMLU o HumanEval.

| Metrica | Valor |
|---|---:|
| Tamano del archivo | 2,526891 GB |
| WikiText-2 KL | 0,016262955 |
| Chat KL | 0,027365148 |
| Held-out KL | 0,022157190 |
| Media KL | 0,021928431 |
| Acuerdo top-1 medio | 92,4756% |

Evaluado con ExLlamaV3 1.7.5 sobre NVIDIA H200, con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,53 GB solo para los pesos; con la cache KV y el contexto, cabe practicamente en cualquier GPU con 4-6 GB o mas, dependiendo de la longitud de contexto elegida (no especificada).
- GPUs recomendadas: cualquier GPU NVIDIA con soporte para ExLlamaV3; la medicion publicada se hizo sobre NVIDIA H200, pero por tamano no es necesario hardware de datacenter. Para produccion, una RTX 3060/4060 de 8 GB o superior es suficiente.
- Caber en GPU consumer: si, en GPUs NVIDIA de 8 GB en adelante (RTX 3060, 4060, 4070, 4090, etc.), sujeto a la longitud de contexto que se configure.
- Opciones de despliegue: TabbyAPI (recomendado por el autor) y cualquier motor compatible con EXL3 / ExLlamaV3. No se mencionan otras como vLLM, llama.cpp u Ollama (EXL3 no es compatible con llama.cpp).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar directamente contra otros modelos. La comparacion se limita a caracteristicas tecnicas.

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Motor de inferencia |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-2B-EXL3-4.0bpw | 1,26 mil millones | no disponible | Apache-2.0 | safetensors EXL3 (4,0 bpw) | ExLlamaV3 / TabbyAPI |
| Qwen/Qwen3.5-2B (modelo base) | 1,26 mil millones | no disponible | Apache-2.0 (segun el checkpoint derivado) | safetensors (BF16) | transformers, vLLM, TGI |
| Otras cuantizaciones del modelo base (p. ej. GGUF, EXL2) | 1,26 mil millones | no disponible | Apache-2.0 | no disponible | llama.cpp, Ollama, ExLlamaV2 |

## Limitaciones y advertencias

- Es una cuantizacion a 4,0 bpw: aunque la fidelidad medida es alta (92,48% de acuerdo top-1 con BF16), existe perdida de calidad numerica respecto al modelo original, con mayor divergencia KL en dominios de chat (0,0274) que en WikiText-2 (0,0163).
- La cuantizacion de capas de vision a 6 bpw sugiere que las capacidades multimodales pueden estar afectadas si se usan; el autor no detalla evaluaciones comparativas en vision.
- Riesgo de alucinacion: inherente a modelos de 1,26 mil millones de parametros; no se han publicado evaluaciones de veracidad ni de seguridad en la informacion disponible.
- Sesgos: no disponibles; no se documenta la composicion de datos de entrenamiento.
- Idiomas soportados no declarados: el uso multilingual no puede asumirse sin evaluacion previa.
- El modelo parece estar orientado a uso conversacional y generacion de texto; no hay evidencia de soporte de tool calling o agentes, que deberian validarse antes de integrarlo en pipelines automaticos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y redistribucion de la licencia y del aviso NOTICE.
- El checkpoint depende de ExLlamaV3, un ecosistema mas restringido que llama.cpp o transformers; la portabilidad a otros motores no esta garantizada.
- El autor no publica datos de rendimiento ni de latencia bajo carga; conviene medir en el hardware objetivo antes de dimensionar un despliegue.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.5-2B-EXL3-4.0bpw](https://huggingface.co/Xylolabs/Qwen3.5-2B-EXL3-4.0bpw)
- [Modelo base: Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc)
- [TabbyAPI (repositorio)](https://github.com/theroyallab/tabbyAPI)
- Enlaces relativos mencionados en la model card (no resueltos a URL absoluta en la informacion disponible): `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-kl-dark.png`, `LICENSE`, `NOTICE`.
