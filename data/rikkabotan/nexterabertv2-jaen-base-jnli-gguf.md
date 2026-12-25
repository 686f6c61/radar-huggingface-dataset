# RikkaBotan/NexteraBERTv2-JaEn-base-jnli-gguf

## Resumen
NexteraBERTv2-JaEn-base-jnli-gguf es el paquete cuantizado en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-base-jnli, un encoder de la familia NexteraBERTv2 afinado para clasificación de secuencias (NLI) en japones e ingles. Lo publica el investigador independiente RikkaBotan y se distribuye bajo licencia cc-by-sa-4.0. Su proposito es ofrecer una variante compacta (112-633 MiB por fichero) que ejecuta la clasificacion en CPU sin PyTorch, mediante el runtime en C++ NexteraBERTv2.cpp.

La relevancia ahora es de indole practico: los ficheros usan el contenedor GGUF y los tipos de cuantizacion de ggml (los mismos que llama.cpp), pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, de modo que `llama-server` o `llama-embedding` no pueden cargarlos. El modelo trabaja sobre tareas NLI (inferencia entre dos frases) en japones e ingles, con contexto no especificado en la informacion disponible.

El repo ocupa 1,6 GB e incluye seis ficheros autocontenidos (pesos, hiperparametros, tokenizer y cabeza), con precisiones F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia NexteraBERTv2, secuencia clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor propio compatible con ggml; no cargable en llama.cpp) |

## Arquitectura y entrenamiento
El modelo base RikkaBotan/NexteraBERTv2-JaEn-base-jnli es un encoder afinado para clasificacion de secuencias (pipeline text-classification), orientado a NLI entre pares de frases en japones e ingles. El paquete GGUF de este repo es una cuantizacion del modelo base generada con NexteraBERTv2.cpp; no añade entrenamiento nuevo, sino que reduce los pesos a distintas precisiones.

En la cuantizacion solo se cuantizan los tensores bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas multiplo de 256; el resto usa el tipo uniforme mas cercano segun la regla de llama.cpp. No se detallan en la informacion disponible los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) del modelo base.

## Capacidades
- Clasificacion de secuencias y tareas NLI en pares de frases (primera y segunda oracion).
- Soporte multilingue restringido a japones e ingles.
- Ejecucion en CPU mediante el runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin PyTorch.
- Carga del fichero cuantizado en el modelo PyTorch equivalente mediante `python/nexterabert_v2_gguf.py` (descuantizacion).
- Tipos cuantizados ejecutados sobre kernel int8; todos los tipos cuantizados comparten velocidad porque usan el mismo kernel.
- Capacidades de generacion de texto, tool calling, agentes o vision: no disponibles (es un encoder de clasificacion).

## Casos de uso
- Clasificacion de pares de frases para deteccion de implicacion/contradiccion/neutralidad en japones e ingles en pipelines de moderacion o analisis de contenido.
- Servicio de inferencia en CPU para entornos sin GPU: los ficheros Q4_K_M (112,4 MiB) y Q5_K_M (127 MiB) permiten desplegar clasificacion ligera con el runtime C++ y sin dependencias de PyTorch.
- Integracion en aplicaciones embebidas o de escritorio: al ser autocontenidos (pesos + tokenizer + cabeza en un solo fichero) y ejecutarse en CPU con kernel int8, encajan en herramientas locales sin GPU.
- Preprocesado de datasets en castellano (no aplica) o en japones/ingles: clasificacion por lotes de pares de frases para filtrar, etiquetar o priorizar conjuntos de datos, con latencia reducida respecto al modelo PyTorch fp32 (2,3x-5,0x en Q4_K_M en el benchmark del autor).
- Evaluacion comparativa de cuantizaciones: el repo publica metricas de acuerdo con fp32 (100,00 en F32/F16/Q8_0/Q6_K/Q5_K_M; 98,80 en Q4_K_M) para elegir trade-off tamano/precision.
- Investigacion en NLI japones-ingles con despliegues de bajo coste: el modelo puede integrarse en scripts de evaluacion via el binding de Python de NexteraBERTv2.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad frente al modelo fp32 sobre 500 ejemplos de validacion:

| Fichero | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 0,9999 |
| Q5_K_M | 100,00 | 0,9998 |
| Q4_K_M | 98,80 | 0,9995 |

El runtime C++ cuantiza tambien las activaciones a 8 bits; segun el autor, Q8_0 queda a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3. En latencia (Core Ultra 7 265K, 18 hilos, encoder en ingles extratiny/small/base), Q4_K_M en C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 (2,0x-3,5x en lote de 8).

## Requisitos de hardware
- VRAM: no aplica estrictamente; el runtime es de CPU. El tamano en disco de los ficheros oscila entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32).
- GPU recomendadas: no disponible; el modelo esta pensado para CPU (kernel int8).
- Consumer GPU: no especificado; el despliegue documentado es CPU.
- Opciones de despliegue: runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python); no es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI, ya que llama.cpp no reconoce esta arquitectura.
- Latencia y throughput: referencia del autor sobre Core Ultra 7 265K con 18 hilos: Q4_K_M entre 2,3x y 5,0x mas rapido que PyTorch fp32 por secuencia (2,0x-3,5x con lote de 8). No se proporcionan milisegundos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jnli-gguf | no disponible | no disponible | Sin benchmarks publicados; fidelidad Q4_K_M 98,80% vs fp32 | cc-by-sa-4.0 | Hugging Face (GGUF, runtime C++) |
| RikkaBotan/NexteraBERTv2-JaEn-base-jnli (base) | no disponible | no disponible | Modelo original fp32 | cc-by-sa-4.0 | Hugging Face |
| Otras alternativas de clasificacion NLI ja/en | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables concretos de la misma categoria y tamano.

## Limitaciones y advertencias
- No es compatible con llama.cpp ni con ecosistemas que dependen de el (Ollama, `llama-server`, `llama-embedding`); requiere el runtime NexteraBERTv2.cpp.
- Los ficheros solo se cargan con el runtime C++ o descuantizando con el script de PyTorch; no son pesos ejecutables por si mismos en frameworks genericos.
- La cuantizacion Q4_K_M pierde precision: 98,80% de acuerdo con fp32 y coseno 0,9995 (frente a 100% en Q8_0 o superior).
- El modelo esta restringido a japones e ingles; no se documenta soporte de castellano.
- La licencia cc-by-sa-4.0 impone atribucion y compartir igual; conviene revisar las condiciones para uso comercial en producto.
- No se detallan sesgos, riesgo de alucinacion, contexto maximo ni datos de entrenamiento del modelo base en la informacion disponible.
- Los benchmarks de velocidad se midieron en un hardware concreto (Core Ultra 7 265K, 18 hilos) y en encoders en ingles, no en este modelo ja/en.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jnli
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X (Twitter) del autor: https://twitter.com/peony__snow
