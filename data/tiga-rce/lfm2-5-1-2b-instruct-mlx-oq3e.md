# TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ3e

## Resumen

LFM2.5-1.2B-Instruct-MLX-oQ3e es una cuantizacion mixta del modelo instructivo LFM2.5-1.2B de Liquid AI, publicada por el usuario TiGa-RCE en Hugging Face. El checkpoint original es un transformer de 1.170 millones de parametros orientado a instrucciones; esta version lo reempaqueta en formato MLX para su ejecucion nativa en hardware Apple Silicon, aplicando cuantizacion de precision mixta mediante la herramienta oQ de oMLX (version v0.8.6rc1).

El resultado es un checkpoint de 0,518 GiB con un promedio efectivo de 3,801 bits por peso, lo que permite ejecutar el modelo en Macs con memoria unificada modesta. La mayor parte de los pesos (77,77 %) se almacena en 3 bits afines con grupo de 64, mientras que una fraccion pequena de tensores sensibles se conserva en 4, 5, 6 y 8 bits para preservar calidad. Es una publicacion de nicho, sin descargas ni likes en el momento de la consulta, pensada para desarrolladores que quieran probar LFM2.5 en entornos MLX sin ocupar espacio.

La relevancia de esta ficha radica en documentar una receta de cuantizacion concreta (oQ mixed-precision) sobre un modelo pequeno de Liquid AI, y en advertir de que los metadatos del autor (licencia, idiomas, pipeline) no estan disponibles en el repositorio, por lo que cualquier uso en produccion requiere verificar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5-1.2B-Instruct de Liquid AI; arquitectura exacta no disponible en la informacion) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine con grupo de 64: 3 bits (77,769 %), 4 bits (16,306 %), 5 bits (4,301 %), 6 bits (1,523 %), 8 bits (0,090 %), BF16 (0,011 %); promedio efectivo 3,801 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo LFM2.5-1.2B-Instruct, desarrollado por Liquid AI. La model card de esta publicacion no describe la arquitectura interna del modelo base (tipo de atencion, capas, uso de SSM o hibrido), por lo que ese dato no esta disponible. Lo que si se documenta es el proceso de cuantizacion: se aplico oQ de oMLX v0.8.6rc1, una tecnica de precision mixta que asigna distintos anchos de bit a distintos tensores segun su sensibilidad.

La distribucion de bits es el dato tecnico central: 0,910B parametros en 3 bits (0,371 GiB), 0,191B en 4 bits (0,100 GiB), 0,050B en 5 bits (0,032 GiB), 0,018B en 6 bits (0,013 GiB) y 0,001B en 8 bits (0,001 GiB), con una fraccion residual en BF16. El checkpoint completo ocupa 0,556 GB (0,518 GiB). No se aportan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto e instrucciones: el modelo base es de tipo instruct, por lo que se espera seguimiento de instrucciones en lenguaje natural.
- Razonamiento y codigo: capacidades propias de LFM2.5-1.2B-Instruct; no se detallan en la model card de esta cuantizacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon: capacidad derivada del formato MLX, que permite inferencia nativa en chips M-series.

## Casos de uso

- Prototipado local en Mac: cargar el checkpoint con MLX en un MacBook con 8-16 GB de memoria unificada para probar el modelo sin depender de la nube, gracias a sus 0,518 GiB de pesos.
- Evaluacion rapida de LFM2.5 antes de comprometerse con el modelo completo: usar esta cuantizacion de 3,8 bits como aproximacion para medir calidad en tareas de instrucciones antes de descargar el checkpoint BF16.
- Aplicaciones de escritorio offline: integrar el modelo en una app macOS que necesite generacion de texto sin conexion, aprovechando el backend MLX.
- Generacion de texto en dispositivos con memoria limitada: escenarios donde el presupuesto de RAM es inferior a 2 GB y se requiere un modelo instruct pequeno.
- Experimentacion con cuantizacion mixta: servir como referencia para comparar la receta oQ (3/4/5/6/8 bits) frente a cuantizaciones uniformes de 4 bits en terminos de calidad y tamano.
- Fines educativos y de investigacion: analizar el impacto de la distribucion de bits en un modelo de 1,2B sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,52 GiB solo para pesos; con overhead de activaciones y cache KV, se recomienda un minimo de 2-4 GB de memoria unificada, aunque no se dispone de cifras oficiales.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. No aplica a GPUs NVIDIA o AMD sin conversion previa.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; el modelo ocupa 0,6 GB en disco.
- Opciones de despliegue: MLX (libreria mlx) y oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-MLX-oQ3e (este) | 1,17B | no disponible | MLX mixta 3,8 bits | no disponible | Hugging Face, 0 descargas |
| LFM2.5-1.2B-Instruct (base) | 1,17B | no disponible | BF16 | no disponible | Hugging Face (modelo original de Liquid AI) |
| Cuantizaciones MLX uniformes de 4 bits de modelos ~1B | ~1B | variable | 4 bits | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; es imprescindible verificar la licencia del modelo base LFM2.5-1.2B-Instruct de Liquid AI antes de cualquier uso comercial.
- La cuantizacion a 3,8 bits promedio puede degradar la calidad frente al checkpoint BF16, especialmente en tareas de razonamiento y codigo; no se aportan metricas de degradacion.
- El modelo tiene 1,17B parametros, por lo que su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos; no se documentan evaluaciones de fidelidad.
- No se declaran idiomas soportados; el rendimiento en castellano no esta verificado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-09), lo que indica que no ha sido validado por la comunidad.
- La model card advierte de que se re-cuantizo con oMLX v0.8.6rc1 y pide volver a descargar copias anteriores; versiones previas pueden diferir.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin conversion.
- No se dispone de informacion sobre sesgos, contexto maximo ni pipeline de la libreria.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ3e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base LFM2.5-1.2B-Instruct de Liquid AI: no disponible en la informacion proporcionada (se recomienda buscarlo en Hugging Face bajo la organizacion de Liquid AI)
- Paper, blog o demo del modelo base: no disponible en la informacion proporcionada
