# starbaser/qwen3.5-0.8b-spectralint4

## Resumen

`qwen3.5-0.8b-spectralint4` es una cuantizacion espectral de 4 bits (esquema W4A16, INT4 simetrico con tamano de grupo 128) del modelo multimodal `Qwen/Qwen3.5-0.8B`, publicada por el usuario independiente `starbaser` bajo el metodo denominado SPECTRE. El resultado es un checkpoint de 1,29 GB en formato `compressed-tensors` que se carga directamente en Hugging Face Transformers, vLLM y SGLang sin codigo personalizado, y que conserva el pipeline `image-text-to-text` del modelo original.

Su relevancia radica en la fidelidad de la cuantizacion medida frente al modelo en BF16: la divergencia KL media sobre vocabulario completo en chat multi-turno de evaluacion held-out es de 0,0304 nats, frente a 0,0769 nats de GPTQ y 0,1214 nats del redondeo al vecino mas cercano. Ademas, la autora mantiene propietario el metodo de cuantizacion y libera unicamente los pesos y las evaluaciones bajo Apache-2.0.

El modelo base es un Qwen3.5 de 0,8 mil millones de parametros con soporte declarado de contexto de hasta 262.144 tokens (segun el ejemplo de despliegue con `--max-model-len 262144` del autor) y capacidades de entrada imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-0.8B; detalles internos no disponibles |
| Parametros totales | 0,8 BM (modelo base Qwen3.5-0.8B); recuento no verificado por el autor de la ficha |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (max-model-len indicado en el ejemplo de vLLM del autor) |
| Tipos de cuantizacion | W4A16, INT4 simetrico, grupo de tamano 128; formato `compressed-tensors` |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` (compatible con Transformers) |
| Tamano del repo | 1,3 GB |
| Metodo de cuantizacion | SPECTRE (cuantizacion espectral; el algoritmo no se publica) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen3.5-0.8B en precision BF16, aplicando cuantizacion espectral de 4 bits con activaciones en 16 bits (W4A16). El esquema concreto es INT4 simetrico con tamano de grupo 128 y se serializa en el formato `compressed-tensors` de la libreria `compressed-tensors`, lo que permite cargarlo directamente en Transformers, vLLM y SGLang. El autor enclava su solucion de cuantizacion como SPECTRE y menciona un componente adicional llamado Wishlathe, pero no revela el metodo ni los detalles internos del proceso.

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de su naturaleza transformer multimodal y del pipeline `image-text-to-text`. Tampoco se dispone de datos sobre el entrenamiento original de Qwen3.5-0.8B, los datos utilizados, el numero de tokens o si se aplico RLHF o DPO. Como innovacion tecnica destacable del checkpoint, el autor reporta que la cuantizacion espectral reduce la divergencia KL de la distribucion de siguiente token respecto al original a 0,0304 nats en chat multi-turno, frente a 0,0769 nats de GPTQ. El autor ha anunciado como siguiente objetivo una cuantizacion de `Qwen/Qwen4-35B-A3B`.

## Capacidades

- Generacion de texto y conversacion multi-turno, con la familia Qwen3.5 como base.
- Procesamiento de entrada de imagen y texto (`image-text-to-text`): el pipeline declarado implica capacidad de recibir imagenes ademas de texto.
- Razonamiento y comprension del lenguaje: evaluado en MMLU con 44,98 puntos en la version cuantizada, frente a 48,08 del original en BF16.
- Evaluacion de matematicas, codigo y agentes: la model card incluye una evaluacion de chat multi-agente multi-turno, lo que indica que el modelo se ha probado en escenarios con herramientas y turnos encadenados; no se publican puntuaciones especificas de HumanEval o GSM8K.
- Capacidades multilingues: no disponible (no se declara la lista de idiomas soportados).
- Etiquetas think: la informacion proporcionada no menciona si el modelo incluye modo de razonamiento explicito.
- Integracion directa con vLLM, SGLang y Transformers mediante `compressed-tensors`, sin codigo adicional.

## Casos de uso

- Asistentes conversacionales de bajo coste en produccion: al ser un modelo de 0,8 BM cuantizado a 4 bits (1,29 GB), puede servir como modelo de primera linea para atencion al cliente o FAQ con contexto largo, aprovechando la ventana de hasta 262.144 tokens declarada por el autor y su bajo consumo de VRAM.
- Despliegue edge o en portatiles con GPU consumer: el tamano de 1,29 GB permite ejecutar el modelo en GPUs de 4 GB a 8 GB mediante vLLM, SGLang o llama.cpp si se convierte a GGUF, lo que habilita chatbots locales y prototipado offline.
- Analisis de imagenes con descripcion textual asociada: el pipeline `image-text-to-text` permite generar descripciones, extraer texto o responder preguntas sobre imagenes en aplicaciones de accesibilidad o catalogacion de productos.
- Comparativa de metodos de cuantizacion en investigacion: por su publicacion de divergencias KL y acuerdos top-1 frente a GPTQ y redondeo simple, sirve como referencia reproducible en estudios sobre cuantizacion post-entrenamiento de LLM pequenos y multimodales.
- Clasificacion y extraccion de informacion a partir de documentos con contexto extenso: la ventana de 262.144 tokens permite cargar contratos, informes o conversaciones largas y pedir resumenes o extraccion estructurada, aunque con la precision propia de un modelo de 0,8 BM.
- Generacion asistida de codigo en entornos con restricciones de memoria: mediante el ejemplo de `vllm serve` del autor, se puede integrar como servicio interno para autocompletado y respuestas en repositorios con recursos limitados, asumiendo un rendimiento inferior a modelos mayores.
- Pruebas de agentes multi-turno en entornos simulados: la evaluacion publicada sobre `Multi-Turn Agent` indica que el modelo se ha usado en flujos de agente, por lo que es candidato para experimentos de tool calling en prototipos con restricciones de VRAM.

## Benchmarks y rendimiento

Evaluados con `lm-evaluation-harness` 0.4.13 sobre los mismos splits y configuracion de contexto que el modelo original en BF16 y GPTQ W4A16. Precisión (`acc`, o `acc / acc_norm`):

| Benchmark | Original (BF16) | GPTQ | SPECTRE |
| --- | ---: | ---: | ---: |
| MMLU (57 materias, 14.042) | 48,08 | 44,72 | 44,98 |
| MMLU - STEM (3.018) | 43,36 | 40,69 | 41,33 |
| MMLU - Other (3.097) | 52,24 | 46,93 | 48,70 |
| MMLU - Humanities (4.705) | 44,57 | 41,53 | 41,19 |
| MMLU - Social Sciences (3.077) | 54,11 | 51,51 | 50,76 |
| ARC-Easy (2.376, acc / acc_norm) | 65,49 / 61,62 | 61,78 / 57,91 | 64,10 / 59,18 |
| ARC-Challenge (1.172, acc / acc_norm) | 33,11 / 37,63 | 30,38 / 33,70 | 32,25 / 35,67 |

Perplejidad de palabra / bits por byte (menor es mejor):

| Dataset | Original (BF16) | GPTQ | SPECTRE |
| --- | ---: | ---: | ---: |
| WikiText-2 (62 docs) | 19,65 / 0,8034 | 22,00 / 0,8340 | 21,12 / 0,8230 |
| C4 (45.576 docs) | 61,55 / 0,9930 | 69,31 / 1,0217 | 65,69 / 1,0087 |

Divergencia KL de vocabulario completo (nats, menor es mejor) y acuerdo top-1 de siguiente token (mayor es mejor) respecto al original BF16:

| Evaluacion held-out | Nearest | GPTQ | SPECTRE |
| --- | ---: | ---: | ---: |
| Chat multi-turno (25.905 tokens generados) | 0,1214 / 86,01 % | 0,0769 / 88,20 % | 0,0304 / 92,67 % |
| Agente multi-turno (1.966 tokens generados) | 0,0978 / 91,00 % | 0,0843 / 91,71 % | 0,0323 / 94,46 % |
| Open-Platypus (74.427 tokens de respuesta) | 0,0987 / 89,16 % | 0,0343 / 93,42 % | 0,0324 / 93,76 % |
| WikiText-2 (296.960 posiciones) | 0,1313 / 81,51 % | 0,1010 / 83,84 % | 0,0623 / 87,32 % |
| C4 (524.288 posiciones) | 0,1178 / 81,74 % | 0,0945 / 83,70 % | 0,0565 / 87,60 % |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,29 GB en W4A16; con overhead de activaciones, KV cache y contexto, se puede desplegar en GPUs con 4 GB de VRAM como minimo para contextos cortos. La model card no publica cifras de VRAM verificadas ni mediciones de throughput.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible. El ejemplo del autor (`vllm serve ... --max-model-len 262144`) sugiere despliegue en GPUs de servidor para contextos maximos, pero no se indican modelos como A100, H100 o L4.
- GPU consumer: por el tamano de pesos (1,29 GB) y el formato W4A16, el modelo es ejecutable en GPUs de consumo con 8 GB o mas, aunque no se ofrecen mediciones concretas en RTX 4090 ni en otras tarjetas consumer.
- Opciones de despliegue: Transformers (formato `compressed-tensors`), vLLM y SGLang. No se menciona soporte explicito de llama.cpp, Ollama o TGI en la informacion disponible; la conversion a GGUF permitiria usar llama.cpp pero no esta documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MMLU | Licencia | Disponibilidad |
| --- | --- | --- | ---: | --- | --- |
| `starbaser/qwen3.5-0.8b-spectralint4` | 0,8 BM (W4A16) | 262.144 tokens (max-model-len declarado) | 44,98 | Apache-2.0 | Hugging Face, 59 descargas, 0 likes |
| `Qwen/Qwen3.5-0.8B` (original BF16) | 0,8 BM | No disponible en la informacion | 48,08 | Apache-2.0 | Hugging Face (modelo base referenciado) |
| `Qwen/Qwen3.5-0.8B` cuantizado con GPTQ W4A16 | 0,8 BM | No disponible en la informacion | 44,72 | Apache-2.0 (derivada del original) | Referencia de evaluacion del autor; checkpoint concreto no enlazado |
| Redondeo al vecino mas cercano (nearest) | 0,8 BM | No disponible en la informacion | No evaluado en MMLU en la model card | No aplica | Referencia experimental del autor |

La comparativa se limita a las tres variantes medidas por el autor, ya que la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida deprecision medible: MMLU baja de 48,08 a 44,98, la perplejidad en WikiText-2 sube de 19,65 a 21,12 y la perplejidad en C4 de 61,55 a 65,69. En tres subconjuntos de MMLU y en ARC el modelo cuantizado queda ligeramente por debajo del original e incluso de GPTQ en Humanities y Social Sciences.
- El modelo base tiene 0,8 mil millones de parametros, por lo que su techo de razonamiento y su fiabilidad en tareas complejas son limitados, con riesgo apreciable de alucinacion en tareas abiertas; no se aportan tasas de alucinacion medidas.
- El metodo de cuantizacion SPECTRE y la herramienta Wishlathe son propietarios: no se publica el codigo de cuantizacion ni el algoritmo, lo que impide reproducir el proceso a partir de los pesos o de la documentacion.
- Lenguas soportadas y sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio es muy reciente (creado el 26 de diciembre de 2026) y tiene solo 59 descargas y 0 likes, sin validacion independiente de las metricas del autor.
- En la model card el autor expresa opiniones sobre la industria y las politicas de apertura; son declaraciones editoriales y no afectan a la licencia de los pesos, que si es Apache-2.0 permisiva para uso comercial.
- No se incluye soporte documentado de llama.cpp, Ollama ni TGI; en entornos con restricciones de GPU seria necesario un paso adicional de conversion o de validacion de compatibilidad.
- Para contextos largos (hasta 262.144 tokens) el KV cache puede dominar el consumo de memoria y reducir drasticamente el rendimiento; el autor no publica mediciones a esa longitud.

## Enlaces

- Hugging Face: https://huggingface.co/starbaser/qwen3.5-0.8b-spectralint4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Repositorio de evaluaciones: archivo `benchmarks/lm-evaluation-harness.json` referenciado en la model card (relativo al repositorio de Hugging Face)
- Perfil del autor en X: https://x.com/starbaser
- Correo de contacto del autor: mailto:mail@eigenmage.com
- Trailer de presentacion: https://streamable.com/jng56j
- Video sobre Qwen18-Color: https://streamable.com/lx2pv0
- Objetivo siguiente declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo citado por el autor: https://nihilunbounded.substack.com/p/who-watches-the-watchmen
