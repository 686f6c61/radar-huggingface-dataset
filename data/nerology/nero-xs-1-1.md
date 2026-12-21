# nerology/Nero-XS-1.1

## Resumen

Nero-XS-1.1 es un modelo de lenguaje causal de muy pequeno tamano (2.993.152 parametros almacenados) desarrollado por nerology y entrenado desde cero en PyTorch/XLA sobre TPU v5e-8. Emplea una arquitectura poco habitual: un transformer recurrente con atencion grouped-query (GQA) y una modificacion denominada XSA (sustraccion del componente alineado con el vector de valor del token actual tras la atencion causal). El modelo esta orientado a investigacion en modelos de lenguaje pequenos y a experimentacion con arquitecturas recurrentes eficientes.

El checkpoint publicado corresponde a una fase de recuperacion ("Engram-anneal recovery") sobre el modelo Nero-XS-2 original: se preservaron 84 tensores compatibles, se ampliaron 30 tensores de la FFN de anchura 531 a 582 y se congelo y anulo gradualmente un modulo de memoria hasheada EngramLite a lo largo de 1.500 millones de tokens adicionales. El resultado es un modelo de 10 bloques fisicos organizados en 14 bloques efectivos mediante dos pasadas recurrentes sobre cuatro bloques intermedios.

Su relevancia reside en el caracter abierto del experimento: corpus de datos documentado con revisiones fijadas, presupuesto de entrenamiento trazado (27.500 millones de tokens de exposicion total) y resultados de evaluacion publicados de forma transparente, incluida la advertencia de que la perdida en el conjunto de desarrollo empeoro durante la recuperacion. No es un modelo de proposito general ni compite con modelos de escala similar en tareas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal recurrente con GQA y modificacion XSA (`NeroXSAForCausalLM`) |
| Parametros totales | 2.993.152 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con longitud de secuencia 256) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (implementacion PyTorch independiente, no integrada en Transformers) |

## Arquitectura y entrenamiento

La arquitectura consta de 10 bloques fisicos dispuestos como 1 preludio, 4 bloques intermedios recorridos en 2 pasadas (14 bloques efectivos) y 5 bloques de coda. La anchura residual es de 128, con atencion de 4 cabezas de consulta y 2 de clave/valor de dimension 32, normalizacion RMSNorm por cabeza en Q y K con RoPE (base 20.000), MLP densa con compuertas de anchura 582, vocabulario de 2.048 tokens con BPE a nivel de byte y tabla de embeddings compartida entre entrada y salida. El condicionamiento recurrente se realiza mediante embeddings de pasada aprendidos y compuertas de refresco por canal. XSA resta, tras la atencion causal, la componente de cada salida de cabeza alineada con el vector de valor del token actual.

El entrenamiento se realizo desde cero con un objetivo de 25.000.148.992 tokens, secuencia de 256 y lote global de 2.048 secuencias (524.288 tokens por paso de optimizador), preservando el estado de AdamW, el planificador, el muestreador y el RNG entre sesiones de TPU. El grafo original incluia el modulo EngramLite de memoria hasheada de bigramas/trigramas y una FFN de anchura 531. En la fase de recuperacion se anulo EngramLite durante 1.500.037.632 tokens y se continuo el grafo sin Engram durante 2.500.329.472 tokens adicionales, con un rendimiento de 493.879 tokens/s en TPU v5e-8. La exposicion total registrada fue de 27.500.478.464 tokens. El corpus preparado contenia 495.134.047 tokens unicos, muestreados repetidamente, con mezcla prevista de FinePhrase (45%), FineMath 4+ (30%) y CoRNStack Python positivo (15%); el resto de la mezcla no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles con prompts cortos (la implementacion de ejemplo usa `max_new_tokens=64`).
- Modelado de lenguaje causal y evaluacion zero-shot de opcion multiple mediante verosimilitud de continuacion.
- Razonamiento aritmetico basico, medido en ArithMark-3.
- Capacidad muy limitada de sentido comun y conocimiento del mundo, coherente con su escala.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo de pensamiento.
- Multilingue: no; unicamente ingles.
- No es un checkpoint compatible con `AutoModelForCausalLM` de Transformers; requiere la clase personalizada incluida en el repositorio.

## Casos de uso

- Investigacion academica sobre arquitecturas recurrentes: el modelo permite reproducir un experimento completo de transformer recurrente con GQA y XSA, con implementacion autocontenida y resultados de referencia publicados.
- Experimentos de destilacion y modelos de juguete en docencia: con 2,99 millones de parametros y una implementacion de ~un solo archivo, sirve para ensenar el ciclo completo de entrenamiento, evaluacion con `lm-eval` y publicacion de checkpoints.
- Evaluacion de tecnicas de recuperacion de checkpoints: el caso de la anulacion de EngramLite y la ampliacion de la FFN constituye un ejemplo documentado de cirugia de pesos y continuacion del entrenamiento.
- Pruebas de infraestructura de inferencia en CPU: el modelo se carga y ejecuta en CPU con la funcion `load_model(device="cpu")`, lo que permite validar pipelines de generacion sin GPU.
- Estudio de tokenizadores de vocabulario reducido: el BPE de 2.048 tokens a nivel de byte permite analizar el compromiso entre longitud de secuencia y calidad en modelos pequenos.
- Linea base para comparativas de modelos pequenos: sus puntuaciones zero-shot en HellaSwag, ARC, PIQA y ArithMark-3 sirven como referencia minima en articulos y pruebas internas.
- Generacion de texto de relleno o demostraciones tecnicas: util para probar integraciones de `huggingface_hub`, `safetensors` y scripts de generacion sin coste de computo relevante.

## Benchmarks y rendimiento

Resultados declarados por el autor (accuracy normalizada zero-shot, division completa; `verified: false`):

| Benchmark | Ejemplos | Nero XS 2 (1.1) | Nero XS |
|---|---:|---:|---:|
| HellaSwag | 10.042 | 28,17% | 27,38% |
| ARC-Easy | 2.376 | 30,64% | 30,98% |
| ARC-Challenge | 1.172 | 22,10% | 20,73% |
| PIQA | 1.838 | 52,99% | 53,86% |
| ArithMark-3 | 1.000 | 32,40% | 32,10% |
| Media no ponderada | — | 33,26% | 33,01% |

HellaSwag, ARC y PIQA se evaluaron con `lm-eval` 0.4.12, verosimilitud exacta de continuacion, cero ejemplos few-shot y `acc_norm`. ArithMark-3 uso el protocolo oficial de continuacion con tokenizacion independiente y `acc_norm`. Los resultados brutos estan en el directorio `evals/` del repositorio. El autor advierte explicitamente de que el modelo no se establece como estado del arte y de que la NLL en el conjunto de desarrollo congelado empeoro (de 2,4375 a 2,65625) durante la recuperacion, por lo que las mejoras en opcion multiple deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (2,99 millones de parametros, ~12 MB en fp32); el cuello de botella es el codigo y el tokenizador, no los pesos.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) o incluso CPU; tambien TPU si se usa el mismo entorno XLA del entrenamiento.
- Cabe holgadamente en GPU consumer y en CPU; se documenta `device="cpu"` en el ejemplo oficial.
- Opciones de despliegue: no hay soporte de vLLM, TGI, llama.cpp ni Ollama; el unico camino documentado es cargar `modeling_nero_xs_2.py` con PyTorch >= 2.5 y `transformers >= 5` mediante `snapshot_download`.
- Latencia y throughput: no disponibles para inferencia; el unico dato publicado es el throughput de entrenamiento de 493.879 tokens/s en TPU v5e-8.

## Comparativa con modelos similares

No se dispone de comparativas oficiales con modelos de la misma categoria en la informacion proporcionada. Como referencia de escala, el modelo tiene 2,99 millones de parametros, muy por debajo de modelos pequenos habituales como GPT-2 (124 M), SmolLM-135M o Qwen2.5-0.5B, y su contexto de entrenamiento (256 tokens) es mucho menor. La comparativa interna disponible es con el checkpoint Nero XS, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Nero-XS-1.1 | 2,99 M | No disponible (entrenado a 256) | CC-BY-4.0 | Hugging Face |
| Nero XS | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| Alternativas de escala similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escala minima: con 2,99 millones de parametros y un vocabulario de 2.048 tokens, la calidad de generacion libre es muy baja y no es apta para tareas de produccion.
- Riesgo elevado de alucinacion y de texto incoherente en generaciones largas; el ejemplo oficial limita a 64 tokens nuevos.
- Solo ingles; no hay soporte multilingue.
- Contexto de entrenamiento de 256 tokens; no hay informacion sobre extension de contexto en inferencia.
- La NLL en desarrollo empeoro tras la recuperacion (2,4375 -> 2,65625), lo que sugiere que las mejoras en benchmarks publicos pueden no reflejar una mejora general de la modelizacion.
- Los resultados de benchmarks no estan verificados (`verified: false`) y proceden del propio autor.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; debe conservarse la mencion de autoria y licencia.
- No es un checkpoint compatible con `AutoModelForCausalLM`; integrarlo en pipelines estandar de Transformers requiere trabajo adicional.
- El repositorio tiene un tamano de 0,0 GB en el Hub y 18 descargas, senal de que el modelo es experimental y carece de validacion por terceros.
- La model card menciona el nombre "Nero XS 2" y la ruta `nerology/Nero-XS-2` en el ejemplo, mientras que el identificador publicado es `nerology/Nero-XS-1.1`; conviene verificar la correspondencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nerology/Nero-XS-1.1
- Dataset FinePhrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Repositorio de referencia citado en la model card (checkpoint previo): https://huggingface.co/nerology/Nero-XS-2
