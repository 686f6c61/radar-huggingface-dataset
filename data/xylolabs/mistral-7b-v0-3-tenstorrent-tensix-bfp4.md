# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base mistralai/Mistral-7B-v0.3 realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura transformer decoder-only del original, con 7.248.023.552 parametros, y aplica cuantizacion de bloque en punto flotante (block floating point, BFP) sobre las capas de atencion y MLP, dejando el resto de tensores en bf16.

El problema que resuelve es la falta de pesos nativos compatibles con el formato de datos que consumen las NPU de Tenstorrent: el formato bfloat4_b (BFP4) y bfloat8_b (BFP8) de la libreria ttnn. Estos formatos no son compatibles con el ecosistema GGUF/AWQ/GPTQ habitual de GPU, de modo que este repositorio ofrece los tensores ya empaquetados y verificables para cargarse directamente en DRAM del dispositivo mediante tt-metal.

Es relevante por su caracter de nicho: permite desplegar un modelo de 7B en hardware Tenstorrent con una huella de 4,463 GB en la variante BFP4, frente a los aproximadamente 14,5 GB del modelo en bf16. La ficha del repositorio esta fechada a finales de 2026 y el modelo acumula 163 descargas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3) con cuantizacion block floating point (BFP) para Tensix |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32.768 tokens, dato del modelo original, no confirmado en esta ficha) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos JSON de cuantizacion (quant4.json) e indice de shards; empaquetado adicional para ttnn |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint Mistral-7B-v0.3, no un reentrenamiento. La arquitectura subyacente es la del Mistral 7B original: transformer decoder-only con atencion por ventanas deslizantes y atencion completa alternadas, capas de MLP con puerta SwiGLU y normalizacion RMSNorm. Sobre esa base, Xylolabs sustituye los tensores de atencion y MLP por representaciones de bloque en punto flotante: BFP4 usa un exponente compartido por bloque con mantisa de 4 bits (bfloat4_b), y BFP8 hace lo analogo con 8 bits de mantisa (bfloat8_b). El resto de tensores (embeddings, normalizaciones, cabezas) permanece en bf16.

No se documenta en la informacion disponible el proceso exacto de calibracion, el numero de muestras usado para determinar los exponentes de bloque ni si se aplico alguna tecnica de ajuste fino posterior a la cuantizacion. La model card si aporta una metrica de fidelidad: la divergencia KL media respecto a bf16, calculada sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), es de 0,01882 para BFP4 y 0,00040 para BFP8, con un limite de aceptacion fijado en 1,5 veces la KL de la referencia Q4_K_M. La innovacion tecnica principal es el empaquetado nativo para ttnn con scripts de verificacion (pack_tensix.py y verify_grid.py) que permiten comprobar el round-trip de los valores empaquetados contra el tensor en torch.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (modelo preentrenado, sin plantilla de chat).
- Razonamiento y respuesta a preguntas en ingles, heredado del modelo base.
- Generacion de codigo y matematicas basicas, limitada por el tamano de 7B y por la propia cuantizacion.
- Capacidades multilingues del modelo base, con evaluacion de fidelidad de cuantizacion en ingles y coreano.
- No incluye tool calling ni function calling nativo en este repositorio.
- No incluye modo de razonamiento explicito ni etiquetas think.
- No soporta vision ni audio.
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal, con carga directa en DRAM.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Cargar los tensores empaquetados en la DRAM de una NPU Wormhole o Blackhole y ejecutar inferencia de 7B sin depender de GPU NVIDIA, usando la variante BFP4 para maximizar el numero de modelos o el contexto que cabe en memoria.
- Prototipado de pipelines de cuantizacion BFP: los scripts pack_tensix.py y verify_grid.py permiten validar el empaquetado y el round-trip de valores, util para equipos que desarrollan flujos de cuantizacion sobre tt-metal.
- Generacion de texto por lotes en servidores con aceleradores Tenstorrent: continuacion de documentos, resumenes o reescritura, donde la variante BFP8 ofrece mayor fidelidad (KL 0,00040) a cambio de 7,953 GB.
- Evaluacion comparativa de calidad de cuantizacion: la metrica KL publicada sobre WikiText-2 y Wikipedia coreana sirve como referencia para medir el impacto de BFP4 frente a BFP8 y frente a Q4_K_M.
- Investigacion en formatos de bloque: el repositorio expone los metadatos de formato por capa (quant4.json), lo que facilita estudiar como afecta la precision por bloque a distintas partes de la red.
- Fine-tuning ligero o evaluacion academica sobre el checkpoint cuantizado: al estar en safetensors y cargarse con transformers, puede usarse como punto de partida para experimentos que no requieran maxima fidelidad numerica.

## Benchmarks y rendimiento

La informacion disponible solo incluye la divergencia KL media respecto a bf16, no resultados de tareas estandar como MMLU o HumanEval.

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 | Posiciones evaluadas |
|---|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 4,463 | 0,01882 | 8.184 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 7,953 | 0,00040 | 8.184 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: 4,463 GB para BFP4 y 7,953 GB para BFP8, segun los tamanos empaquetados declarados; a esto hay que sumar el espacio de activaciones y cache KV, no cuantificado.
- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole, mediante la libreria ttnn y tt-metal.
- No esta pensado para GPU consumer: los formatos bfloat4_b y bfloat8_b son especificos de ttnn y no se cargan en CUDA de forma nativa.
- Despliegue: carga con ttnn.as_tensor en layout TILE_LAYOUT y memoria DRAM; empaquetado con pack_tensix.py y verificacion con verify_grid.py (opcion --device para round-trip en dispositivo).
- Carga alternativa en CPU o GPU: el repositorio incluye pesos en safetensors que pueden cargarse con transformers en dtype bfloat16, pero en ese caso no se aplica la ventaja de compresion del formato BFP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 (este) | 7.248.023.552 | no disponible | BFP4 y BFP8 para Tensix | Apache 2.0 | Hugging Face, 163 descargas |
| mistralai/Mistral-7B-v0.3 (base) | 7.248.023.552 | 32.768 tokens (segun modelo base) | bf16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7.248.023.552 | 32.768 tokens | bf16, con variantes GGUF/AWQ de la comunidad | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 en Q4_K_M (referencia de la model card) | 7.248.023.552 | 32.768 tokens | GGUF de 4 bits para llama.cpp | Apache 2.0 | Comunidad |

La diferencia clave frente a las alternativas es el backend: este repositorio es el unico de la comparativa orientado a NPU Tenstorrent, mientras que el resto apunta a GPU o CPU. En calidad, la KL de BFP4 (0,01882) se situa por debajo del limite de 1,5 veces la KL de Q4_K_M que fija la propia model card, aunque no se publica el valor exacto de esa referencia.

## Limitaciones y advertencias

- Es un modelo preentrenado: no tiene plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin un paso de alineacion.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,01882) que puede degradar tareas sensibles a la precision numerica, como matematicas o generacion de codigo complejo.
- Los formatos bfloat4_b y bfloat8_b son propietarios del stack ttnn; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- No se documentan sesgos especificos de esta cuantizacion; los sesgos del modelo base Mistral-7B-v0.3 se heredan sin mitigacion adicional.
- Riesgo de alucinacion propio de un modelo de 7B sin RLHF: alto en preguntas factuales y en contextos largos.
- Idiomas soportados no declarados en la ficha; la evaluacion de fidelidad solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta medido.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue real exige hardware Tenstorrent y el stack tt-metal, lo que limita la portabilidad.
- El repositorio tiene 0 likes y 163 descargas: no hay validacion independiente de la calidad del empaquetado mas alla de los scripts del propio autor.
- Los scripts pack_tensix.py y verify_grid.py se distribuyen bajo la misma licencia Apache 2.0, pero su madurez y soporte no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
