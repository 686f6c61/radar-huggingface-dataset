# y0mes/Noahs-Ark-Router-126M

## Resumen

Noah's Ark Router 126M es un modelo de lenguaje pequeno (SLM) de 125.856.512 parametros, entrenado desde cero por el desarrollador independiente y0mes. No es un modelo de proposito general, sino un clasificador de intenciones especializado que asigna la entrada del usuario a una de cuatro rutas (`chat`, `code`, `rag`, `agent`) y devuelve exclusivamente una linea de JSON con el resultado. Forma parte de la arquitectura de tres niveles de la aplicacion de escritorio Noah's Ark, actuando como Tier 2 (enrutador) por delante de un modelo principal mayor, como Noah's Ark 9B v4.

Tecnicamente emplea la arquitectura Qwen3 (GQA, QK-Norm, SwiGLU y RoPE) con `n_embd=768` y una ventana de contexto de 2.048 tokens. Se preentreno sobre un corpus curado de 177,5 millones de tokens en japones, ingles y codigo, con un tokenizador BPE propio de 32.768 entradas. Tras el preentrenamiento recibio un ajuste de instrucciones con dialogos multiturno, pares contrastivos de codigo y ejemplos de enrutamiento en cuatro clases.

Su relevancia practica esta en el coste: con cuantizacion F16 ocupa unos 253 MB y responde en torno a 20 ms en GPU o 73,5 ms en CPU pura, sin consumir VRAM en este ultimo caso. Esto permite anadir un clasificador de intenciones determinista y de baja latencia a un pipeline local sin desplazar al modelo principal de la memoria de la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (GQA + QK-Norm + SwiGLU + RoPE), `n_embd=768` |
| Parametros totales | 125.856.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 y Q8_0 (GGUF) |
| Idiomas soportados | japones, ingles (y codigo en Rust, Python, TypeScript, C++) |
| Licencia | MIT |
| Formato de pesos | GGUF (F16 y Q8_0); pesos safetensors en el repo |

## Arquitectura y entrenamiento

El modelo replica la arquitectura Qwen3 en version reducida: atencion con grouped-query attention, normalizacion QK, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). El tokenizador es un BPE propio de 32.768 entradas, con equivalencia verificada entre la implementacion de Hugging Face y la de GGUF (misma asignacion de IDs y detokenizacion, diferencia maxima de 5,25e-6). El preentrenamiento se realizo desde cero sobre aproximadamente 709 MiB (177,5 millones de tokens) compuestos por Wikipedia en japones (`20231101.ja`), codigo de Rust, Python, TypeScript y C++ de `bigcode/the-stack-smol-xl`, y texto educativo en ingles de `cosmopedia-100k` y `TinyStories`.

Sobre esa base se aplico un ajuste supervisado (SFT) con dialogos multiturno, documentos cortos para RAG delimitados con etiquetas de documento local, pares contrastivos de codigo en los cuatro lenguajes y ejemplos de clasificacion en las cuatro rutas. La evaluacion de validacion se hizo sobre un conjunto retenido de 60 preguntas sin fuga de datos. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de intenciones en cuatro clases (`chat`, `code`, `rag`, `agent`) con salida JSON de una sola linea.
- Generacion de JSON valido en el 100% de los casos segun la model card.
- Asistencia ligera en japones, ingles y codigo (Rust, Python, TypeScript, C++).
- Manejo de dialogos multiturno y de documentos cortos para RAG.
- Discriminacion de pares de codigo contrastivos entre lenguajes.
- Inferencia en CPU pura sin VRAM o en GPU con pocos milisegundos de latencia.
- No dispone de tool calling general, agentes multi-paso, vision ni audio; su funcion es precisamente enrutar hacia esos modos.

## Casos de uso

- Enrutamiento de intenciones en asistentes locales: cada mensaje del usuario se clasifica en `chat`, `code`, `rag` o `agent` antes de invocar el modelo principal, lo que evita cargar el modelo grande para consultas triviales y reduce el consumo de VRAM en equipos de 8-12 GB.
- Puerta de entrada en pipelines RAG: si la ruta devuelta es `rag`, el orquestador activa la busqueda documental y el modelo principal recibe el contexto; si es `chat`, se omite la recuperacion, ahorrando latencia y llamadas al indice.
- Clasificacion de tickets o mensajes en produccion: con 100% de JSON valido y unos 20 ms por peticion en GPU, puede procesar lotes de mensajes para etiquetarlos por tipo de tarea antes de derivarlos al servicio correspondiente.
- Despliegue en entornos sin GPU: al ejecutarse con `-ngl 0` y 0 MiB de VRAM, sirve como router en servidores CPU-only, contenedores ligeros o dispositivos de borde donde no cabe un modelo mayor.
- Seleccion de herramienta en agentes: la clase `agent` indica al orquestador que debe activar el bucle de herramientas del modelo principal, mientras que `code` puede derivar a un modelo especializado en programacion.
- Filtrado previo en aplicaciones multilingues japones/ingles: el modelo cubre ambos idiomas y codigo, por lo que puede clasificar entradas mixtas sin un detector de idioma adicional.
- Componente de test y evaluacion: al ser determinista y pequeno, resulta util para validar orquestadores de modelos y comparar politicas de enrutamiento sin coste de inferencia apreciable.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de validacion retenido (n=60):

| Metrica | F16 | Q8_0 |
|---|---|---|
| Precision del router (val n=60) | 96,7% (58/60, IC 95% [88,6%, 99,1%]) | 95,0% (57/60, IC 95% [86,3%, 98,3%]) |
| JSON valido | 100,0% | 100,0% |
| Latencia mediana en GPU | 20,7 ms (TTFT 24,8 ms) | 21,8 ms (TTFT 21,2 ms) |
| Throughput en GPU | 437,5 tok/s | 515,2 tok/s |
| Latencia mediana en CPU | 73,5 ms | no disponible |
| Tamano del archivo | 253,1 MB / 241,4 MiB | 135,2 MB / 128,9 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la evaluacion se limita a la tarea de enrutamiento propia.

## Requisitos de hardware

- VRAM: 0 MiB en modo CPU puro; en GPU el modelo F16 ocupa unos 241 MiB y el Q8_0 unos 129 MiB, por lo que cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: cualquier GPU con al menos 1 GB libre; el caso de uso declarado es compartir GPU de 8-12 GB con un modelo principal de 9B.
- CPU: ejecutable integramente en CPU con latencia mediana de 73,5 ms.
- Despliegue: `llama.cpp` / `llama-server` (comandos de ejemplo en la model card con `-ngl 99` para GPU y `-ngl 0 --device none` para CPU), y por extension cualquier runtime compatible con GGUF como Ollama. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 20,7 ms y 437,5 tok/s en GPU (F16); 21,8 ms y 515,2 tok/s (Q8_0); 73,5 ms en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros enrutadores de la misma categoria en la informacion proporcionada. Como referencia de contexto, se compara con el modelo principal de la misma familia:

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| Noah's Ark Router 126M | 125,86 M | 2.048 | Enrutamiento en 4 clases y asistencia ligera | MIT |
| Noah's Ark 9B v4 | no disponible | no disponible | Modelo principal de proposito general | no disponible |
| Alternativas de enrutamiento de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conocimiento general del mundo intencionadamente minimo: 126 M de parametros y 177,5 M de tokens de preentrenamiento no bastan para responder preguntas abiertas; debe usarse como router o asistente ligero junto a un modelo mayor.
- La precision maxima del 96,7% exige que el prompt de sistema coincida exactamente con el especificado en la model card; variaciones en el prompt pueden degradar el resultado.
- La evaluacion se realizo sobre solo 60 preguntas, con intervalos de confianza amplios (IC 95% de 88,6% a 99,1% en F16); la robustez fuera de ese conjunto no esta demostrada.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura linguistica limitada a japones e ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion en las rutas de asistencia ligera (texto y codigo), aunque el formato JSON de enrutamiento es estable al 100%.
- No se han publicado analisis de sesgos; al entrenarse con Wikipedia, codigo de The Stack y corpus educativos en ingles, puede heredar sesgos de esas fuentes.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0mes/Noahs-Ark-Router-126M
- Modelo principal Noah's Ark 9B v4 (GGUF): https://huggingface.co/y0mes/Noahs-Ark-9B-GGUF
- Repositorio de la aplicacion Noah's Ark Desktop: https://github.com/YUMEMl/Noahs-Ark
- Checksums de los archivos: https://huggingface.co/y0mes/Noahs-Ark-Router-126M/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/y0mes/Noahs-Ark-Router-126M/blob/main/LICENSE
