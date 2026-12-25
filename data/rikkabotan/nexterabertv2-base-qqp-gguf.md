# RikkaBotan/NexteraBERTv2-base-qqp-gguf

## Resumen

NexteraBERTv2-base-qqp-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-base-qqp, un modelo encoder de tipo transformer afinado para clasificacion de secuencias (text-classification) en ingles, desarrollado por el investigador independiente japonés RikkaBotan. El modelo original esta especializado en la tarea QQP (Quora Question Pairs), orientada a determinar si dos preguntas son semanticamente equivalentes.

El paquete GGUF incluye seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con el runtime propio NexteraBERTv2.cpp, que empaqueta en un unico archivo los pesos, hiperparametros, tokenizer y cabeza de clasificacion. Con 128.751.832 parametros en su version completa, es un modelo compacto pensado para inferencia en CPU sin dependencia de PyTorch.

Su relevancia actual radica en que ofrece una alternativa ligera y autocontenida para tareas de clasificacion de pares de textos en entornos donde no hay GPU disponible: la variante Q4_K_M ocupa 90,6 MiB y, segun el autor, ejecuta entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 en CPU (Core Ultra 7 265K, 18 hilos). Los archivos no son compatibles con llama.cpp, por lo que requieren el runtime C++ especifico del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERTv2) para clasificacion de secuencias |
| Parametros totales | 128.751.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor propio; solo pesos 2D de capas lineales y matriz de embeddings cuantizados; normas, convoluciones, biases y tensores pequenos en float32) |

## Arquitectura y entrenamiento

NexteraBERTv2-base-qqp es un modelo encoder de arquitectura transformer orientado a clasificacion de secuencias, afinado sobre la tarea QQP para predecir la equivalencia entre dos frases. La version GGUF conserva exactamente los pesos del modelo base cuantizados; no hay reentrenamiento ni destilacion durante la conversion. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los biases y otros tensores pequenos permanecen en float32.

Los ficheros K-type requieren filas multiplos de 256 pesos, aplicandose la regla de llama.cpp para el resto de filas (tipo uniforme mas cercano). El runtime C++ de NexteraBERTv2.cpp cuantiza ademas las activaciones de los tipos cuantizados a 8 bits y ejecuta en un kernel int8 en CPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de secuencias, especificamente la prediccion de equivalencia semantica entre dos frases (tarea QQP).
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (binario `nexterabertv2-cli` o binding de Python).
- Ejecucion de todos los tipos cuantizados a la misma velocidad, ya que comparten el kernel int8; el tipo de cuantizacion solo afecta a tamano y precision.
- Carga de los ficheros GGUF en el modelo PyTorch original mediante des-cuantizacion (`python/nexterabert_v2_gguf.py`), reduciendo el espacio en disco aunque sin ganancia de velocidad.
- Soporte multilingue limitado al ingles.
- No dispone de tool calling, function calling, modo thinking, vision ni capacidades de agente.

## Casos de uso

- Deteccion de preguntas duplicadas en plataformas de Q&A: el modelo evalua pares de preguntas y produce la probabilidad de equivalencia semantica, permitiendo agrupar o deduplicar consultas repetidas en foros o sistemas de soporte.
- Clasificacion de pares de textos en pipelines de moderacion: al tratarse de un encoder rapido en CPU, se puede integrar en procesos batch sobre grandes volumenes de pares de frases sin requerir GPU.
- Servicios edge o embebidos: gracias al tamano de la variante Q4_K_M (90,6 MiB) y a la ejecucion en CPU con kernel int8, es viable desplegarlo en dispositivos con recursos limitados donde PyTorch no esta disponible.
- Preprocesado de datos para sistemas de recuperacion: la clasificacion de equivalencia de preguntas sirve para consolidar clusters de consultas en etapas previas a motores de busqueda o bases de conocimiento.
- Evaluacion comparativa dentro de investigacion en clasificacion: sirve como referencia de rendimiento de cuantizacion GGUF/ggml en tareas de clasificacion de pares, dado que el autor publica la tabla de precision frente a fp32.
- Inferencia CLI automatizada: el binario `nexterabertv2-cli` permite integrar la clasificacion en scripts y tareas cron sin dependencias de Python, ideal para entornos de servidores ligeros.

## Benchmarks y rendimiento

El autor publica metricas de precision sobre 500 ejemplos de validacion frente al modelo en PyTorch fp32 (la precision en fp32 es 92,60; los valores de acuerdo y coseno estan multiplicados por 100 salvo el coseno):

| Fichero | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 92,60 | - | - |
| F32 | 92,60 | 100,00 | 1,0000 |
| F16 | 92,60 | 100,00 | 1,0000 |
| Q8_0 | 92,60 | 100,00 | 0,9999 |
| Q6_K | 92,80 | 99,80 | 0,9997 |
| Q5_K_M | 93,00 | 99,60 | 0,9963 |
| Q4_K_M | 92,80 | 99,00 | 0,9871 |

El autor indica que, en los modelos comprobados, Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3. En cuanto a velocidad, Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 (entre 2,0x y 3,5x para un batch de 8) en medidas de latencia por secuencia sobre CPU Core Ultra 7 265K con 18 hilos, aunque esas mediciones se realizaron sobre los encoders extra tiny/small/base en ingles, no especificamente sobre este fichero. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU. Los tamanos de fichero van de 90,6 MiB (Q4_K_M) a 494,6 MiB (F32), lo que determina el consumo de memoria principal.
- GPU recomendadas: no aplica; el runtime disenado es de CPU.
- Encaje en GPU consumer: irrelevante para el runtime C++ objetivo, pero al ser un modelo de 128,7 M de parametros podria ejecutarse en cualquier GPU consumer si se des-cuantiza para PyTorch.
- Opciones de despliegue: NexteraBERTv2.cpp (CLI o binding de Python). No es compatible con llama.cpp (`llama-server`, `llama-embedding` no reconocen la arquitectura), ni con vLLM, Ollama o TGI segun la informacion disponible.
- Latencia y throughput: el autor reporta 2,3x-5,0x de ganancia frente a PyTorch fp32 en latencia por secuencia y 2,0x-3,5x con batch 8 sobre Core Ultra 7 265K con 18 hilos; todos los tipos cuantizados corren a la misma velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-base-qqp-gguf (este) | 128,8 M | no disponible | MIT | GGUF propio | Runtime C++ CPU; QQP en ingles |
| NexteraBERTv2-base-qqp (base) | 128,8 M | no disponible | MIT | PyTorch (safetensors) | Modelo base sin cuantizar; requiere PyTorch |
| BERT-base afinado en clasificacion | ~110 M (referencia) | no disponible | segun variante | safetensors/GGUF | Comparativa de arquitectura no confirmada en la informacion disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente en ingles; no se garantiza calidad en otros idiomas.
- La ventana de contexto no esta documentada, lo que dificulta dimensionar entradas largas.
- Al ser un modelo afinado para la tarea QQP, su uso fuera de la clasificacion de equivalencia de pares es limitado y puede ofrecer resultados pobres.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinacion en tareas fuera de dominio.
- Los ficheros GGUF no son compatibles con llama.cpp; es obligatorio usar el runtime C++ NexteraBERTv2.cpp, lo que restringe las opciones de despliegue.
- La cuantizacion introduce pequeñas perdidas de precision (hasta 1,3 puntos segun el autor en Q4_K_M); para entornos sensibles a la exactitud conviene usar Q8_0 o F16.
- La licencia MIT permite uso comercial, siempre que se respeten las clausulas de atribucion y aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qqp
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X/Twitter: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
