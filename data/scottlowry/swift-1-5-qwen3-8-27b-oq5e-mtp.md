# scottlowry/Swift-1.5-Qwen3.8-27b-oQ5e-mtp

## Resumen

Swift-1.5-Qwen3.8-27b-oQ5e-mtp es una cuantizacion mixta del modelo ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario scottlowry. El modelo base parte de la familia Qwen3.5 y cuenta con 27.781 millones de parametros, de los cuales 0.461B corresponden a un componente de vision y 0.425B a una cabeza MTP (multi-token prediction), lo que indica que el modelo original combina capacidades multimodales con decodificacion especulativa.

La relevancia de esta publicacion es practica: reduce el checkpoint a 19.046 GiB en almacenamiento mediante cuantizacion mixta de precision (oQ, herramienta oMLX v0.7.4.dev1), con un promedio efectivo de 5.889 bits por peso. Esto permite ejecutar un modelo de casi 28.000 millones de parametros en entornos con memoria unificada limitada, tipicamente equipos Apple Silicon gracias al formato MLX.

No obstante, la ficha del autor es extremadamente escasa: no se documentan datos de entrenamiento, licencia, idiomas ni benchmarks. La informacion disponible se limita a la distribucion de bits de la cuantizacion y al desglose de almacenamiento por componente, por lo que muchos apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con modulo de vision y cabeza MTP; detalles no disponibles |
| Parametros totales | 27.781.427.952 (27.781B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64 (87.971% de los pesos), affine 6-bit grupo 64 (5.558%), affine 8-bit grupo 64 (4.614%), BF16 (1.857%); promedio efectivo 5.889 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 20.5 GB (19.046 GiB de pesos) |
| Desglose por componente | Lenguaje: 26.896B (19.164 GB); Vision: 0.461B (0.921 GB); Cabeza MTP: 0.425B (0.365 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 y, segun el desglose de pesos, incorpora tres componentes diferenciados: un modelo de lenguaje de 26.896B parametros, un modulo de vision de 0.461B y una cabeza MTP de 0.425B. La presencia de esta cabeza sugiere que el modelo original fue entrenado con objetivos de prediccion multi-token, una tecnica habitual para acelerar la decodificacion mediante mecanismos especulativos. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion lineal o hibrida.

En cuanto al entrenamiento, no hay datos publicados sobre el volumen de tokens, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de alineacion. La unica informacion tecnica verificable es la relativa a la cuantizacion: se aplico oQ (oMLX v0.7.4.dev1) con precision mixta, asignando 5 bits a la mayoria de los pesos y reservando 6, 8 y BF16 para capas presumiblemente mas sensibles. El checkpoint fue re-cuantizado el 2026-11-11, por lo que versiones anteriores descargadas antes de esa fecha deberian sustituirse.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 26.896B parametros soporta tareas generativas generales, aunque no se detallan capacidades especificas en la model card.
- Vision: la presencia de un modulo de vision de 0.461B indica soporte para entrada de imagenes, si bien no se especifican tareas concretas (VQA, OCR, descripcion de imagenes).
- Prediccion multi-token: la cabeza MTP de 0.425B sugiere decodificacion especulativa o generacion acelerada, aunque no se documenta su uso en produccion.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 19.046 GiB permiten ejecutar el modelo en equipos con memoria unificada de 32 GB o superior, lo que facilita prototipado sin GPU dedicada.
- Procesamiento de documentos con imagenes: el modulo de vision integrado permite abordar tareas de extraccion de informacion de capturas, formularios o graficos, siempre que se valide su calidad real con pruebas propias.
- Generacion asistida con decodificacion acelerada: la cabeza MTP puede aprovecharse en pipelines de inferencia que implementen decodificacion especulativa, reduciendo la latencia por token en comparacion con decodificacion autoregresiva estandar.
- Experimentacion academica con cuantizacion mixta: el checkpoint sirve como caso de estudio para medir el impacto de precisiones mixtas (5/6/8/BF16) en la calidad de un modelo de 27B, comparando contra el modelo base sin cuantizar.
- Chatbot de prototipo con contexto multimodal: util para construir demos de conversacion que acepten texto e imagen en un entorno local, sin depender de APIs externas.
- Evaluacion comparativa de herramientas de cuantizacion: permite contrastar oQ/oMLX frente a otras soluciones (GGUF, AWQ, GPTQ) en terminos de tamano, velocidad y fidelidad, dado el desglose detallado de bits publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 19.046 GiB, por lo que se recomienda un minimo de 24 GB de memoria unificada o VRAM; para margen de contexto y cache KV, 32 GB o mas.
- GPU recomendadas: no se especifican; el formato MLX esta orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada). El uso en GPU NVIDIA o AMD requeriria conversion a otro formato.
- Compatibilidad con GPU de consumo: probable en equipos Apple con 32 GB o mas de memoria unificada; en GPUs dedicadas de consumo (por ejemplo, RTX 4090 con 24 GB) no se garantiza sin conversion de formato y cuantizacion adicional.
- Opciones de despliegue: MLX (libreria nativa); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ5e-mtp | 27.781B | no disponible | MLX safetensors (5.889 bits/peso) | no disponible | Hugging Face (82 descargas) |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27.781B | no disponible | safetensors sin cuantizar | no disponible | Hugging Face |
| Qwen3.5 (familia original) | no disponible | no disponible | safetensors, GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparacion se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion a 5.889 bits/peso promedio puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento complejo, matematicas y codigo; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No se especifica la licencia, ni del modelo base ni de esta cuantizacion, por lo que el uso comercial queda sin garantias legales hasta consultar el repositorio original.
- No se documentan los idiomas soportados; no debe asumirse un rendimiento multilingue sin validacion previa.
- Riesgo de alucinacion inherente a los modelos generativos de esta escala; no hay informacion sobre procesos de alineacion o mitigacion.
- El formato MLX limita el despliegue a entornos Apple Silicon o a conversiones adicionales, lo que puede introducir perdida de fidelidad si se reconvierte.
- El checkpoint fue re-cuantizado el 2026-11-11; copias anteriores pueden presentar diferencias no documentadas.
- El repositorio tiene muy poca traccion (82 descargas, 0 likes) y un unico autor, sin senales de mantenimiento a largo plazo.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que impide evaluar riesgos de sesgo demografico o cultural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scottlowry/Swift-1.5-Qwen3.8-27b-oQ5e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
