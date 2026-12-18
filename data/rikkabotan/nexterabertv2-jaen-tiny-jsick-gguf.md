# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jsick-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick, un encoder de clasificacion de secuencias fine-tuneado para japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y esta pensado para tareas de text-classification (por ejemplo, similitud de frases, dado el sufijo "jsick").

El modelo se distribuye en seis variantes GGUF (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de 204,6 MiB a 43,1 MiB, cada una autocontenida con pesos, hiperparametros, tokenizer y cabeza de clasificacion. La particularidad principal es que usa el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura: los ficheros se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch original.

Su relevancia es practica: permite ejecutar un encoder bilingue ja/en de tamano "tiny" en entornos con poca memoria (menos de 50 MiB en Q4_K_M) con una perdida de fidelidad respecto a fp32 muy reducida (98,40 % de acuerdo y coseno 0,9973 en Q4_K_M sobre 500 ejemplos de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el fichero F32 ocupa 204,6 MiB, lo que sugiere del orden de decenas de millones de parametros; el valor exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml) |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2, fine-tuneado para clasificacion de secuencias (pipeline `text-classification`). La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto, ni tampoco los datos de entrenamiento, el numero de tokens, la composicion del dataset o si se aplicaron tecnicas de RLHF/DPO. Tampoco se describe ninguna innovacion tecnica especifica de la arquitectura en la informacion disponible.

Lo que si se documenta es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, biases y demas tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiplos de 256 pesos, y el resto de filas usan el tipo uniforme mas cercano (la regla de llama.cpp). Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), con soporte de pares de frases segun el ejemplo de uso de la model card (`tokenizer("first sentence", "second sentence (or omit)")`), lo que encaja con tareas de similitud semantica tipo JSiCk.
- Soporte bilingue japones-ingles.
- Salida de logits por ejemplo de entrada, apta para integrarse en pipelines propios en PyTorch.
- No es un modelo generativo: no hace generacion de texto, razonamiento libre, codigo ni matematicas.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de pares de frases en japones e ingles: el modelo acepta dos frases en el tokenizer y devuelve logits, por lo que puede usarse para tareas de similitud semantica o entailment en productos con usuarios japoneses.
- Moderacion de contenido bilingue: con ficheros de 43-59 MiB en Q4_K_M o Q8_0, se puede desplegar en servidores modestos para clasificar comentarios o mensajes cortos en ja/en.
- Enrutado de consultas en atencion al cliente: un clasificador ligero que etiqueta la intencion de un mensaje japones o ingles antes de pasarlo a un modelo generativo mayor.
- Clasificacion de tickets y correos: etiquetado automatico de categorias o prioridad en un corpus mixto ja/en, con inferencia en CPU y huella de memoria minima.
- Investigacion en NLP japones: el autor es un investigador independiente y el modelo esta pensado para experimentos de clasificacion; las variantes cuantizadas facilitan reproducir resultados en maquinas sin GPU.
- Evaluacion de pipelines de cuantizacion: el repo incluye metricas de acuerdo y coseno frente a fp32, por lo que sirve como caso de estudio para validar el impacto de Q4_K_M/Q5_K_M en un encoder pequeno.
- Deteccion de duplicados o busqueda semantica ligera: usando los logits de pares de frases para reordenar candidatos en un buscador interno bilingue.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica una tabla de fidelidad de cada cuantizacion frente al modelo fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder); las puntuaciones distintas del coseno estan multiplicadas por 100:

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,60 | 0,9999 |
| Q5_K_M | 99,40 | 0,9991 |
| Q4_K_M | 98,40 | 0,9973 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,25 GB en F32 (204,6 MiB de pesos) y alrededor de 43-60 MiB en Q4_K_M, Q5_K_M, Q6_K y Q8_0, mas el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 2 GB o menos de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090). Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con memoria compartida.
- Opciones de despliegue: no se puede usar con llama.cpp (`llama-server`, `llama-embedding`) porque no conoce esta arquitectura; la carga se hace con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch. No se documenta soporte de vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repo apunta al modelo base RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick (misma arquitectura, pesos sin cuantizar, licencia cc-by-sa-4.0), del que esta version GGUF es una cuantizacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jsick-gguf | no disponible | no disponible | fidelidad frente a fp32: 98,40-100 % segun cuantizacion | cc-by-sa-4.0 | GGUF en Hugging Face |
| NexteraBERTv2-JaEn-tiny-jsick (base) | no disponible | no disponible | referencia fp32 | cc-by-sa-4.0 | pesos originales en Hugging Face |
| Otros encoders ja/en comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp ni con herramientas basadas en el (Ollama, llama-server, llama-embedding): requiere el script de carga propio de NexteraBERTv2.cpp.
- Solo cubre japones e ingles; no se documenta soporte de otros idiomas.
- Es un modelo de clasificacion, no generativo: no sirve para chat, generacion de codigo ni razonamiento abierto.
- La model card no detalla sesgos, datos de entrenamiento ni evaluaciones de robustez; el riesgo de alucinacion no aplica como tal, pero si el de clasificaciones erroneas en dominios fuera de la distribucion de entrenamiento.
- Licencia cc-by-sa-4.0: permite uso comercial, pero impone atribucion y compartir-al-igual (las obras derivadas deben distribuirse bajo la misma licencia). La cuantizacion no cambia los terminos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un artefacto muy reciente y poco validado por la comunidad.
- No se especifica la longitud maxima de secuencia; conviene verificar el comportamiento con entradas largas antes de usarlo en produccion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsick
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
