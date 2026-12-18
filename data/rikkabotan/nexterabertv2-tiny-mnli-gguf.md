# RikkaBotan/NexteraBERTv2-tiny-mnli-gguf

## Resumen

NexteraBERTv2-tiny-mnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-tiny-mnli, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (NLI, inferencia de lenguaje natural) en ingles. Lo publica RikkaBotan, investigador independiente japones centrado en NLP, y la cuantizacion se ha generado con la herramienta propia NexteraBERTv2.cpp.

El modelo original cuenta con 34.191.509 parametros de pesos completos y se distribuye en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), con tamanos que van de 133,9 MiB a 28,8 MiB. La relevancia practica esta en que permite ejecutar un clasificador de secuencias en entornos con recursos muy limitados manteniendo una precision casi identica a la del modelo en fp32: la precision declarada es de 80,40 en fp32 y 80,80 en Q4_K_M sobre 500 ejemplos de validacion.

Un caveat importante es que estos GGUF no son compatibles con llama.cpp: usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero la arquitectura NexteraBERTv2 no esta soportada por llama-server ni llama-embedding. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a un modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2); detalles internos de capas y dimensiones no disponibles |
| Parametros totales | 34.191.509 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor propio con pesos, hiperparametros, tokenizer y cabeza del modelo) |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2, disenado para clasificacion de secuencias (pipeline `text-classification`). El modelo base es RikkaBotan/NexteraBERTv2-tiny-mnli, un modelo afinado para NLI; esta publicacion es exclusivamente su version cuantizada, por lo que los detalles de arquitectura interna (numero de capas, dimension de ocultos, cabezas de atencion) y del proceso de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada archivo es autocontenido (pesos, hiperparametros, tokenizer y cabeza del modelo) y se carga desquantizando a PyTorch mediante `nexterabert_v2_gguf.py`.

## Capacidades

- Clasificacion de secuencias en ingles (pipeline text-classification), incluida la tarea NLI para la que fue afinado el modelo base.
- Inferencia de relaciones entre pares de frases (el tokenizer admite dos secuencias, "first sentence" y "second sentence", o una sola).
- Salida de logits por ejemplo, apta para integrarse en pipelines de clasificacion personalizados.
- Ejecucion en entornos de bajos recursos gracias a las variantes cuantizadas de 28,8 a 38,6 MiB.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Clasificacion de pares de frases (NLI) en produccion: el modelo devuelve logits para determinar la relacion entre dos frases; con 80,40 de precision en fp32 y 80,80 en Q4_K_M sobre 500 ejemplos de validacion, es adecuado para tareas de moderacion de contenido o verificacion de afirmaciones en ingles.
- Filtrado de datos en pipelines de NLP: al ocupar 28,8 MiB en Q4_K_M, puede desplegarse en el mismo nodo que otros procesos para etiquetar grandes volumenes de texto sin competir por VRAM.
- Clasificacion en dispositivos de borde o CPU: las variantes Q4_K_M y Q5_K_M caben en memoria de sistemas embebidos y permiten inferencia local sin GPU.
- Prototipado rapido de clasificadores: el flujo de carga con `hf_hub_download` y `load_model` permite integrar el modelo en notebooks y scripts de evaluacion en pocas lineas.
- Evaluacion comparativa de cuantizaciones: la tabla de precision frente a fp32 (acuerdo del 98,60-100,00 y coseno de 0,9984-1,0000) sirve para elegir el compromiso tamano/precision en un pipeline concreto.
- Investigacion reproducible en NLP: al ser un encoder pequeno con licencia cc-by-sa-4.0 y pesos autocontenidos, facilita experimentos de fine-tuning o destilacion sobre tareas de clasificacion en ingles.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la comparativa de cuantizacion frente al modelo en fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 80,40 | - | - |
| F32 | 80,40 | 100,00 | 1,0000 |
| F16 | 80,40 | 100,00 | 1,0000 |
| Q8_0 | 80,40 | 99,60 | 1,0000 |
| Q6_K | 80,40 | 99,60 | 1,0000 |
| Q5_K_M | 80,60 | 98,60 | 0,9985 |
| Q4_K_M | 80,80 | 98,80 | 0,9984 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; el archivo mas grande (F32, 133,9 MiB) y el mas pequeno (Q4_K_M, 28,8 MiB) dejan margen amplio para el runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer o profesional es suficiente; el modelo no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: no es compatible con llama.cpp (llama-server ni llama-embedding) ni, por extension, con herramientas basadas en llama.cpp como Ollama; la carga se hace con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que desquantiza a PyTorch. No se indica soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni benchmarks de alternativas). La unica referencia directa es el modelo base sin cuantizar, RikkaBotan/NexteraBERTv2-tiny-mnli, con los mismos 34.191.509 parametros y licencia cc-by-sa-4.0, del que esta publicacion es la version cuantizada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La precision de clasificacion es moderada (80,40 en fp32 sobre 500 ejemplos de validacion), por lo que puede producir etiquetas erroneas en dominios alejados de los datos de entrenamiento.
- Los archivos GGUF no cargan en llama.cpp, llama-server ni llama-embedding; es imprescindible usar el script de NexteraBERTv2.cpp.
- La licencia cc-by-sa-4.0 impone atribucion y compartir igual: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que condiciona el uso comercial.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- La longitud de contexto no esta documentada, lo que limita la planificacion de entradas largas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin senales de validacion comunitaria.
- Los detalles de arquitectura interna y del entrenamiento del modelo base no estan disponibles, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-mnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
