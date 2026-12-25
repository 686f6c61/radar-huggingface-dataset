# RikkaBotan/NexteraBERTv2-tiny-cola-gguf

## Resumen

NexteraBERTv2-tiny-cola-gguf es la distribucion cuantizada en formato GGUF de NexteraBERTv2-tiny-cola, un modelo encoder de tipo BERT orientado a clasificacion de secuencias y afinidad semantica entre pares de frases, publicado por el investigador independiente RikkaBotan. El paquete incluye seis variantes de cuantizacion (desde F32 hasta Q4_K_M) que ocupan entre 28,8 y 133,9 MiB, todas autocontenidas: pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico archivo.

El modelo cuenta con 34.191.124 parametros y esta especializado en texto en ingles. Su relevancia practica reside en el runtime propio, NexteraBERTv2.cpp, que ejecuta exclusivamente en CPU mediante un kernel int8 para los tipos cuantizados, sin necesidad de PyTorch. El rendimiento medido en Q4_K_M es de 2,3x a 5,0x frente a PyTorch fp32 en una sola secuencia (Core Ultra 7 265K, 18 hilos), lo que lo hace adecuado para inferencia ligera en entornos sin GPU.

Un detalle critico es que estos archivos, aunque usan el contenedor GGUF y las cuantizaciones de ggml, no son compatibles con llama.cpp: la arquitectura no esta soportada por `llama-server` ni por `llama-embedding`. La licencia MIT se mantiene heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tipo BERT con cabeza de clasificacion de secuencias (fine-tuned) |
| Parametros totales | 34.191.124 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos 2D cuantizados; normas, convoluciones, sesgos y tensores pequenos en float32) |

## Arquitectura y entrenamiento

El modelo base es NexteraBERTv2-tiny-cola, una arquitectura de encoder de la familia NexteraBERTv2 afinada para clasificacion de secuencias. Los archivos GGUF conservan los tensores en un contenedor que incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. La cuantizacion solo afecta a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en precision de 32 bits. Las cuantizaciones de tipo K requieren filas con multiples de 256 pesos y, en el resto de casos, se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si existieron fases de RLHF o DPO, ni sobre innovaciones tecnicas del entrenamiento original. El proceso de conversion y cuantizacion se realizo con la herramienta NexteraBERTv2.cpp. En la comparativa de precision frente al modelo fp32, cada archivo se desacopla y se ejecuta en el mismo modelo PyTorch, de modo que la unica diferencia es la cuantizacion de pesos; el runtime C++ cuantiza ademas las activaciones de los tipos cuantizados a 8 bits.

## Capacidades

- Clasificacion de secuencias (text-classification) y calculo de afinidad semantica entre pares de frases.
- Inferencia sobre texto en ingles.
- Ejecucion autonoma en CPU con el runtime C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` y binding de Python), sin dependencia de PyTorch.
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py` (el archivo del repositorio de NexteraBERTv2.cpp), con desacoplamiento de pesos: menor tamano en disco pero no mas rapido.
- No hay capacidades de generacion de texto, herramientas, agentes, vision ni audio: se trata de una cabeza de clasificacion.

## Casos de uso

- Moderacion de contenido: el encoder produce una puntuacion por secuencia que puede servir para filtrar comentarios o mensajes; al ocupar 28,8 MiB en Q4_K_M se puede integrar en servicios ligeros sin GPU.
- Deteccion de duplicados y similitud de titulos: la funcion `model.logits("first sentence", "second sentence")` permite puntuar pares de frases, util en deduplicacion de catalogos y en la normalizacion de conjuntos de datos.
- Enrutamiento de intenciones en chatbots: una cabeza de clasificacion pequena y rapida en CPU permite asignar una consulta entrante a una categoria o flujo antes de invocar un modelo generativo mayor.
- Analisis de sentimiento y etiquetado masivo de corpus en ingles: el coste de inferencia en CPU y un archivo de 38,6 MiB en Q8_0 lo hacen viable para procesar grandes lotes sin servidor GPU.
- Pipelines de CI/CD para validar datos: el binding de Python con `hf_hub_download` facilita comprobar en un job de integracion que los ejemplos mantienen la etiqueta esperada con el modelo pequeno.
- Clasificacion en el borde (edge) o en portatiles: al no requerir PyTorch ni GPU, puede empaquetarse con el binario `nexterabertv2-cli` dentro de herramientas de escritorio o entornos con recursos muy limitados.

## Benchmarks y rendimiento

Precision frente al modelo fp32 en 500 ejemplos de validacion (MCC multiplicado por 100; acuerdo y coseno con fp32):

| Archivo | MCC | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 58,92 | - | - |
| F32 | 58,92 | 100,00 | 1,0000 |
| F16 | 58,92 | 100,00 | 1,0000 |
| Q8_0 | 58,37 | 99,40 | 0,9957 |
| Q6_K | 58,37 | 99,40 | 0,9957 |
| Q5_K_M | 60,46 | 99,40 | 0,9865 |
| Q4_K_M | 59,91 | 99,20 | 0,9856 |

Segun el autor, en los modelos comprobados Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3. No hay resultados de benchmarks estandar (MMLU, GLUE, etc.) publicados en la informacion disponible.

Latencia medida en el runtime C++ (Core Ultra 7 265K, 18 hilos) sobre los encoders extratiny, small y base en ingles: Q4_K_M es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 para una secuencia (entre 2,0x y 3,5x para un lote de 8). Todos los tipos cuantizados rinden a la misma velocidad porque comparten el kernel int8; el tipo solo cambia tamano y precision.

## Requisitos de hardware

- VRAM necesaria para inferencia: 0 GB, ya que el runtime C++ ejecuta en CPU.
- GPU recomendadas: no aplica; no hay soporte GPU documentado. Para PyTorch fp32/fp16 se usaria una GPU convencional, pero no hay datos de latencia GPU.
- Cabe en cualquier CPU moderna: el modelo completo pesa entre 28,8 MiB (Q4_K_M) y 133,9 MiB (F32), y se ejecuta con un kernel int8 en CPU.
- Opciones de despliegue: `nexterabertv2-cli` o su binding de Python del repositorio NexteraBERTv2.cpp; tambien `python/nexterabert_v2_gguf.py` para cargar en PyTorch. No es compatible con llama.cpp, llama-server ni llama-embedding, por lo que tampoco sirven Ollama ni vLLM con estos archivos.
- Latencia y throughput: no se publican cifras absolutas de tokens o secuencias por segundo; solo los factores de aceleracion relativos frente a PyTorch fp32 mencionados arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-cola-gguf | 34,19 M | No disponible | MCC 58,92 (fp32) / 59,91 (Q4_K_M) | MIT | GGUF en Hugging Face, runtime C++ propio |
| NexteraBERTv2-tiny-cola (base) | 34,19 M | No disponible | MCC 58,92 en fp32 | MIT | Modelo original en Hugging Face |
| Otros encoders BERT pequenos (familia distil/bert-tiny) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No hay datos comparativos con alternativas de terceros en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles: no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No es compatible con llama.cpp ni con las herramientas construidas sobre el (Ollama, servidores ggml), pese a usar el contenedor GGUF: hace falta el runtime especifico NexteraBERTv2.cpp.
- El modelo esta especializado en clasificacion; no genera texto ni resuelve tareas abiertas.
- Las puntuaciones de precision se han medido en 500 ejemplos de validacion; pueden no generalizar a otros dominios.
- Riesgo de sesgos heredados del dataset de afinado, que no se detalla en la informacion disponible.
- La licencia MIT heredada del modelo base permite uso comercial sin restricciones adicionales, pero no hay garantia de calidad en dominios distintos a los evaluados.
- El archivo Q5_K_M muestra un MCC superior al fp32 en la tabla (60,46 frente a 58,92), lo que sugiere variabilidad de la metrica con la muestra; conviene validar el tipo elegido con datos propios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-cola
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Imagen de latencias: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
