# RikkaBotan/NexteraBERTv2-tiny-qqp-gguf

## Resumen

NexteraBERTv2-tiny-qqp-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-tiny-qqp, un encoder de clasificacion de secuencias ajustado para la tarea QQP (Quora Question Pairs, deteccion de preguntas duplicadas) y desarrollado por RikkaBotan, investigador independiente japones. El modelo cuenta con 34.191.124 parametros y esta orientado exclusivamente a ingles.

La relevancia de esta publicacion radica en el runtime asociado, NexteraBERTv2.cpp, un motor en C++ que ejecuta la arquitectura sobre CPU con kernels int8 sin necesidad de PyTorch. Los ficheros GGUF son autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) y no son compatibles con llama.cpp, por lo que requieren dicho runtime especifico. El repositorio ocupa 0,4 GB e incluye seis variantes de cuantizacion desde F32 hasta Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERTv2), clasificacion de secuencias |
| Parametros totales | 34.191.124 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT de la familia NexteraBERTv2, ajustado para clasificacion de pares de secuencias (QQP: determinar si dos preguntas son duplicadas). Al tratarse de una cuantizacion del modelo base RikkaBotan/NexteraBERTv2-tiny-qqp, no se ha realizado un entrenamiento nuevo: los pesos derivan del modelo original y solo se han transformado al formato GGUF.

La cuantizacion afecta unicamente a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Clasificacion de pares de frases (salida de logits para decidir si dos textos son equivalentes), orientada a la tarea QQP.
- Inferencia en CPU mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin dependencias de PyTorch.
- Ejecucion de todos los tipos cuantizados sobre el mismo kernel int8, por lo que la velocidad es equivalente entre variantes y solo cambian el tamano y la precision.
- Carga de los ficheros GGUF en el modelo PyTorch original mediante `python/nexterabert_v2_gguf.py` (descuantizacion para reducir espacio en disco).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido: es un clasificador de secuencias.

## Casos de uso

- Deteccion de preguntas duplicadas en foros o plataformas de preguntas y respuestas: el modelo evalua pares de preguntas y devuelve logits para decidir si son equivalentes, siendo adecuado por su tamano reducido y su licencia MIT.
- Deduplicacion de tickets de soporte: comparar el asunto o la descripcion de incidencias entrantes contra una base historica para agrupar casos repetidos en CPU sin GPU.
- Moderacion y agrupacion de comentarios: clasificar pares de textos para identificar duplicados o contenido repetido en pipelines de procesamiento por lotes.
- Ejecucion en entornos sin GPU: gracias al runtime C++ y al kernel int8, el modelo se puede desplegar en servidores de CPU o dispositivos embebidos con requisitos de memoria muy bajos.
- Integracion en pipelines de recuperacion semantica ligera: como filtro previo de candidatos duplicados antes de un reranker mas costoso.
- Prototipado rapido en investigacion: evaluar la tarea QQP en local descargando una sola variante GGUF de entre 28,8 y 133,9 MiB, sin instalar el stack de PyTorch.

## Benchmarks y rendimiento

La model card reporta la precision de cada cuantizacion frente al modelo fp32 original, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas).

| Tipo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 90,80 | - | - |
| F32 | 90,80 | 100,00 | 1,0000 |
| F16 | 90,80 | 100,00 | 1,0000 |
| Q8_0 | 90,80 | 100,00 | 1,0000 |
| Q6_K | 90,80 | 100,00 | 1,0000 |
| Q5_K_M | 90,80 | 100,00 | 0,9982 |
| Q4_K_M | 91,20 | 99,60 | 0,9957 |

En cuanto a velocidad, el runtime C++ con Q4_K_M es entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch para una secuencia (CPU Core Ultra 7 265K, 18 hilos), medido en encoders extratiny/small/base en ingles; en lotes de 8 la mejora es de 2,0 a 3,5 veces. No se han publicado resultados comparativos frente a otros modelos (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 (ejecucion en CPU). En memoria, los ficheros ocupan entre 28,8 MiB (Q4_K_M) y 133,9 MiB (F32) en disco.
- GPU recomendadas: no aplica; el runtime C++ de NexteraBERTv2.cpp ejecuta en CPU. No se indica soporte de aceleracion GPU.
- Cabe en cualquier equipo actual: incluso F32 (133,9 MiB) es trivial para memoria RAM de consumo.
- Opciones de despliegue: runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python) y, para descuantizacion, el loader PyTorch `python/nexterabert_v2_gguf.py`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que llama.cpp no reconoce esta arquitectura.
- Latencia y throughput: la model card muestra una grafica de latencia en CPU (Core Ultra 7 265K, 18 hilos) sin cifras absolutas publicadas en el texto; el Q4_K_M es entre 2,3 y 5,0 veces mas rapido que PyTorch fp32 en una secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/runtime |
|---|---:|---|---|---|
| NexteraBERTv2-tiny-qqp-gguf | 34,19 M | No disponible | MIT | GGUF + NexteraBERTv2.cpp |
| NexteraBERTv2-tiny-qqp (base) | 34,19 M | No disponible | MIT | PyTorch (modelo original) |
| Modelos BERT tiny/small encoder genericos | No disponible | No disponible | Variable | GGUF/llama.cpp o PyTorch |

No se dispone de datos de rendimiento comparativo frente a alternativas de la misma categoria en la informacion proporcionada. La comparativa principal es frente al modelo base en PyTorch, del que solo difiere por la cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; al derivar de un ajuste para QQP, el sesgo del dataset original puede heredarse.
- Riesgo de alucinacion: limitado a la tarea de clasificacion, pero los logits pueden no ser fiables fuera de la distribucion de preguntas de QQP.
- Limitaciones de idioma: solo ingles; no hay soporte multilingue.
- Longitud de contexto: no disponible; no se especifica la ventana maxima de tokens.
- Restricciones de licencia: MIT, permite uso comercial sin copyleft; cuantizar no cambia los terminos del modelo base.
- Caveat de produccion: los ficheros GGUF no se cargan en `llama-server` ni `llama-embedding`; es obligatorio usar el runtime NexteraBERTv2.cpp. La ejecucion cuantizada convierte activaciones a 8 bits, con hasta 0,4 puntos de perdida en Q8_0 y 1,3 en Q4_K_M.
- El modelo es una cuantizacion: no anade mejoras de calidad frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qqp
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
