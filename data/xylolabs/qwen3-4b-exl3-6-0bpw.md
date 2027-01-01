# Xylolabs/Qwen3-4B-EXL3-6.0bpw

## Resumen

Qwen3-4B-EXL3-6.0bpw es una cuantizacion de 6 bits por peso (6.0 bpw) del modelo Qwen/Qwen3-4B, publicada por Xylolabs con el formato EXL3 de ExLlamaV3. El objetivo es ofrecer una version reducida en memoria del modelo base (3,90 GB de pesos frente a los aproximadamente 8 GB en BF16) manteniendo una divergencia KL muy baja respecto al original, de modo que pueda ejecutarse en GPU de consumo y en servidores con VRAM limitada sin degradar de forma apreciable la calidad de generacion.

El modelo conserva la arquitectura transformer decoder-only del Qwen3-4B original, con licencia Apache-2.0 heredada del modelo base. Esta pensado para inferencia de texto y conversacion mediante TabbyAPI o cualquier runtime compatible con ExLlamaV3; no incluye pesos en GGUF ni en safetensors estandar, por lo que su uso queda restringido al ecosistema ExLlamaV3.

Su relevancia actual es practica: permite desplegar un modelo de la familia Qwen3 en entornos donde cargar los pesos en BF16 no es viable, con una perdida media de precision top-1 de aproximadamente 1,77 puntos porcentuales segun los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B original); pesos cuantizados en formato EXL3 |
| Parametros totales | 1.948.342.656 parametros de pesos en los metadatos del Hub (modelo base Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card; depende del modelo base) |
| Tipos de cuantizacion | EXL3 a 6.0 bits por peso (6-bit) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento, no a un modelo entrenado desde cero. Los pesos derivan de la revision `1cfa9a72` de Qwen/Qwen3-4B y se han convertido al formato EXL3 de ExLlamaV3 con una precision nominal de 6.0 bits por peso. El artefacto resultante ocupa 3,896813 GB (`model.safetensors`), aproximadamente la mitad que una version BF16.

El autor publica una evaluacion de fidelidad frente a BF16 ejecutada con ExLlamaV3 1.7.5 sobre NVIDIA H200, con 8 ventanas de WikiText-2, 8 ventanas held-out y 2 ventanas de chat. No se documentan en la informacion disponible los detalles del dataset de calibracion ni del procedimiento de cuantizacion mas alla del nombre y la version de la herramienta.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-4B.
- Razonamiento y modo de pensamiento del Qwen3 original, segun las capacidades del modelo base (no se detalla en la model card de la cuantizacion).
- Generacion de codigo y matematicas, sujetas a la fidelidad de la cuantizacion.
- Soporte de tool calling y function calling segun lo que ofrezca el modelo base; no se documenta de forma especifica en esta ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Servicio de chat en GPU de consumo: al ocupar 3,90 GB en EXL3, el modelo puede cargarse en tarjetas de 8-12 GB junto con la cache KV y atender conversaciones mediante TabbyAPI.
- Asistente local para desarrolladores: integrado en un IDE o CLI que consuma una API compatible con OpenAI expuesta por TabbyAPI, aprovechando la generacion de codigo del Qwen3-4B.
- Prototipado rapido de aplicaciones conversacionales: el bajo coste de carga y la licencia Apache-2.0 facilitan experimentar sin infraestructura dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL frente a BF16, lo que permite usarlo como punto de referencia en estudios de compresion de modelos.
- Despliegue en entornos con restricciones de memoria: servidores compartidos o contenedores con VRAM limitada donde BF16 no cabe, manteniendo una fidelidad alta respecto al original.
- Generacion de texto por lotes con requisitos moderados de latencia: el formato EXL3 esta disenado para ejecucion eficiente en GPU, adecuado para tareas de resumen, clasificacion o extraccion a escala media.
- Investigacion sobre cuantizacion de 6 bits: el checkpoint y las metricas publicadas sirven para reproducir analisis de divergencia KL en la escalera de tamanos EXL3.

## Benchmarks y rendimiento

El autor proporciona unicamente metricas de fidelidad de la cuantizacion frente a BF16 (ExLlamaV3 1.7.5 sobre NVIDIA H200, 8 ventanas de WikiText-2, 8 held-out y 2 de chat):

| Metrica | Valor |
|---|---|
| Tamano del archivo | 3,896813 GB |
| WikiText-2 KL | 0,002119643 |
| Held-out KL | 0,003701147 |
| Chat KL | 0,009847686 |
| Mean KL | 0,005222825 |
| Mean top-1 | 98,2259 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,90 GB para los pesos; hay que anadir la cache KV y el overhead del runtime, por lo que en la practica se necesitan aproximadamente 5-6 GB para contextos moderados.
- GPU recomendadas: el autor valida con NVIDIA H200; por tamano, deberia funcionar en cualquier GPU NVIDIA con soporte de ExLlamaV3 y al menos 6-8 GB de VRAM.
- GPU de consumo: cabe en tarjetas de 8 GB (por ejemplo RTX 3060 Ti, RTX 4060) y con holgura en 12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: TabbyAPI con ExLlamaV3 es el metodo documentado por el autor; Ollama, llama.cpp y TGI no son compatibles con el formato EXL3 segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-EXL3-6.0bpw | 1.948.342.656 (según metadatos) | EXL3 6.0 bpw, 3,90 GB | no disponible | Apache-2.0 | Cuantizacion de Qwen3-4B validada con metricas KL |
| Qwen/Qwen3-4B (BF16) | no disponible en esta ficha | safetensors BF16 | no disponible en esta ficha | Apache-2.0 | Modelo base; mayor huella de memoria (~8 GB) |
| Otras cuantizaciones GGUF de Qwen3-4B (p. ej. Q6_K) | mismas arquitectura | GGUF | depende del modelo base | Apache-2.0 | Compatibles con llama.cpp/Ollama pero con otra metodologia de cuantizacion |

No se dispone de datos comparativos de rendimiento en tareas entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia respecto a BF16 (Mean KL de 0,0052 y Mean top-1 de 98,23 %); la calidad puede degradarse mas en tareas sensibles a precision como razonamiento largo o matematicas.
- El formato EXL3 solo es utilizable con ExLlamaV3 y runtimes compatibles como TabbyAPI; no hay soporte documentado en llama.cpp, Ollama o GGUF.
- El archivo requiere GPU NVIDIA; no se documenta soporte para CPU ni para aceleradores no NVIDIA.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible; deben consultarse en la ficha del modelo base Qwen/Qwen3-4B.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en casos limite.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/tree/263a74089a418e02405573278d215287511dbe5d
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio del modelo.
