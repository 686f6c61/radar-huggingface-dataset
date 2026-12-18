# RikkaBotan/NexteraBERTv2-extratiny-mrpc-gguf

## Resumen

NexteraBERTv2-extratiny-mrpc-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-mrpc, un encoder de tipo BERT orientado a clasificacion de secuencias (text-classification) y afinado sobre la tarea MRPC. Lo publica RikkaBotan, investigador independiente japones, y esta pensado para ejecutarse con el runtime propio NexteraBERTv2.cpp, que descomprime los pesos y los carga en el modelo PyTorch original.

El modelo cuenta con 19.558.420 parametros (aproximadamente 19,6 millones), lo que lo situa en la categoria "extratiny", y solo soporta ingles. Su interes practico esta en el empaquetado: cada archivo GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza de clasificacion) y se ofrece en seis niveles de cuantizacion, desde F32 (78,0 MiB) hasta Q4_K_M (15,5 MiB), con una fidelidad documentada frente al modelo fp32.

Es relevante para desarrolladores que necesitan un clasificador ligero, desplegable en entornos con recursos minimos y con licencia MIT, aunque con una advertencia importante: los archivos no son compatibles con llama.cpp ni con sus servidores, sino con el cargador especifico del proyecto NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), orientado a clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |
| Libreria | gguf |
| Pipeline | text-classification |
| Modelo base | RikkaBotan/NexteraBERTv2-extratiny-mrpc |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo BERT bajo la denominacion NexteraBERTv2, afinado para clasificacion de secuencias (la tarea MRPC, que evalua si dos frases son parafrasis). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que es un modelo fine-tuned de clasificacion de secuencias.

La innovacion tecnica destacable no esta en la arquitectura sino en el empaquetado: los archivos GGUF usan los formatos de cuantizacion de ggml (los mismos que emplea llama.cpp) pero se cargan mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas de un multiplo de 256 pesos y, en caso contrario, se aplica el tipo uniforme mas cercano (la regla de llama.cpp).

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification).
- Evaluacion de pares de frases para la tarea MRPC (parafrasis), con soporte para una o dos frases en la entrada del tokenizador.
- Inferencia en PyTorch tras descomprimir los pesos GGUF mediante NexteraBERTv2.cpp.
- Ejecucion con seis niveles de cuantizacion que permiten ajustar precision, tamano y fidelidad.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.
- No se documenta soporte multilingue: solo ingles.

## Casos de uso

- Deteccion de parafrasis en pipelines de deduplicacion: el modelo puede clasificar pares de frases para eliminar duplicados semanticos en corpus en ingles, gracias a su cabeza de clasificacion afinada en MRPC y a su tamano reducido (15,5 MiB en Q4_K_M).
- Clasificacion ligera en el borde o en contenedores: al caber en pocos megabytes y cargarse en CPU o GPU modesta, es adecuado para servicios de clasificacion de bajo coste en entornos con memoria limitada.
- Filtrado de preguntas duplicadas en foros o sistemas de soporte: el modelo evalua si dos consultas son equivalentes antes de enrutarlas, reduciendo carga en sistemas de recuperacion.
- Preprocesado en pipelines de datos de entrenamiento: sirve para etiquetar pares de frases como parafrasis o no parafrasis en conjuntos en ingles antes de entrenar modelos mayores.
- Validacion de calidad de traducciones o reformulaciones: comparando una frase original con su reformulacion para detectar si se preserva el significado.
- Prototipado rapido de clasificadores: la licencia MIT y el formato autocontenido permiten integrar el modelo en pruebas de concepto sin dependencias pesadas, usando el cargador de NexteraBERTv2.cpp.
- Evaluacion comparativa de cuantizaciones: los seis archivos permiten medir el impacto de F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre la tarea MRPC en un mismo entorno PyTorch.

## Benchmarks y rendimiento

La model card publica resultados de fidelidad frente al modelo fp32 sobre 408 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Archivo | Tipo | F1 | Concordancia con fp32 | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | fp32 | 91,23 | - | - |
| F32 | F32 | 91,23 | 100,00 | 1,0000 |
| F16 | F16 | 91,23 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 91,23 | 100,00 | 0,9995 |
| Q6_K | Q6_K | 91,58 | 99,51 | 0,9926 |
| Q5_K_M | Q5_K_M | 91,42 | 98,77 | 0,9809 |
| Q4_K_M | Q4_K_M | 91,80 | 97,79 | 0,9572 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el archivo mas grande (F32) ocupa 78,0 MiB y el mas pequeno (Q4_K_M) 15,5 MiB, por lo que la memoria necesaria es minima.
- GPU recomendadas: cualquier GPU consumer moderna o incluso CPU es suficiente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: no es compatible con llama.cpp, llama-server ni llama-embedding; se carga mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base sin cuantizar es RikkaBotan/NexteraBERTv2-extratiny-mrpc, del que esta ficha es la version GGUF; no se han encontrado otros modelos comparables documentados.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---:|---|---|---|
| NexteraBERTv2-extratiny-mrpc-gguf | 19.558.420 | No disponible | MIT | GGUF |
| NexteraBERTv2-extratiny-mrpc (base) | No disponible | No disponible | MIT | PyTorch |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No es compatible con llama.cpp, llama-server ni llama-embedding pese a usar el contenedor GGUF; requiere el cargador especifico de NexteraBERTv2.cpp.
- La longitud de contexto no esta documentada, lo que limita su uso en entradas largas sin validacion previa.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificacion erronea en pares de frases fuera de la distribucion de MRPC.
- El modelo esta afinado especificamente para MRPC; su uso en otras tareas de clasificacion requerira validacion.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del proyecto NexteraBERTv2.cpp para el cargador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Los resultados de fidelidad se basan en 408 ejemplos de validacion; muestras mayores podrian revelar diferencias adicionales entre cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mrpc-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-mrpc
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
