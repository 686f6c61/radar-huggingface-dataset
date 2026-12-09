# TiGa-RCE/orpheus-3b-0.1-ft-oQ5e

## Resumen

Orpheus-3b-0.1-ft-oQ5e es una cuantizacion mixta del checkpoint orpheus-3b-0.1-ft, un modelo de lenguaje de 3.300.867.072 parametros (aproximadamente 3,3 mil millones) con arquitectura Llama, publicada por el usuario TiGa-RCE en Hugging Face. El modelo no es un entrenamiento original, sino una re-cuantizacion del checkpoint base realizada con la herramienta oQ de oMLX (version v0.8.6rc1), que aplica precision mixta por tensor para reducir el peso del modelo manteniendo la mayor parte de los pesos en 5 bits.

El resultado es un checkpoint de 2,19 GiB de almacenamiento efectivo con una media de 5,700 bits por peso, distribuido en cuatro formatos: 81,767% de los pesos en 5 bits afines con grupo 64, 17,370% en 6 bits, 0,858% en 8 bits y un 0,005% residual en BF16. Esta distribucion por capas es caracteristica de la cuantizacion mixta, que asigna mas bits a las capas mas sensibles (tipicamente embeddings y cabezas de atencion) y menos a las capas intermedias del transformer.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint cuantizado para MLX, el framework de Apple para ejecutar modelos en silicio Apple (M1/M2/M3/M4), lo que lo hace desplegable en Macs con memoria unificada; por otro, el nombre "orpheus" sugiere que el modelo base pertenece a la familia Orpheus, orientada a sintesis de voz y generacion de audio, aunque la model card no lo confirma explicitamente. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), segun tag `llama` |
| Parametros totales | 3.300.867.072 (3,301B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: 5 bits afines grupo 64 (81,767%), 6 bits grupo 64 (17,370%), 8 bits grupo 64 (0,858%), BF16 (0,005%); media 5,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `mlx`), cuantizacion `oq` |
| Tamano del repo | 2,4 GB (2,352 GB de pesos del modelo de lenguaje) |
| Herramienta de cuantizacion | oQ / oMLX v0.8.6rc1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama, segun el tag `llama` declarado en el repo. El checkpoint contiene 3.301B parametros logicos almacenados en 2.190 GiB, lo que implica una media de 5,700 bits por peso. La cuantizacion es mixta y por tensor: el 81,767% de los pesos se guarda en 5 bits afines con grupo 64 (5,50 bits efectivos), el 17,370% en 6 bits (6,50 bits efectivos), el 0,858% en 8 bits (8,50 bits efectivos) y un residual del 0,005% en BF16 (16 bits). Esta asignacion escalonada es tipica de oQ, que preserva en mayor precision las capas con mayor impacto en la perplejidad y comprime mas agresivamente las capas redundantes.

No se dispone de informacion sobre el entrenamiento del modelo base orpheus-3b-0.1-ft: la model card solo documenta el proceso de cuantizacion y no incluye datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones de atencion. Tampoco se documenta si el modelo base incorpora decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica innovacion tecnica documentada es la propia cuantizacion mixta oQ, que permite reducir el checkpoint a 2,19 GiB sin recurrir a una cuantizacion uniforme de 4 bits, manteniendo en 6 y 8 bits las capas mas sensibles.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer decoder-only de 3,3B parametros; no se documentan capacidades especificas en la model card.
- Razonamiento y generacion de codigo: no confirmado por el autor; depende del modelo base orpheus-3b-0.1-ft, del que no se aportan detalles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el repo no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles. El nombre "orpheus" podria sugerir orientacion a audio o voz, pero la model card no lo confirma.
- Ejecucion en Apple Silicon mediante MLX: capacidad confirmada por la libreria `mlx` y el formato de pesos.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el checkpoint esta empaquetado para MLX y ocupa 2,19 GiB, por lo que se puede cargar en un Mac con 8 GB de memoria unificada o superior usando la libreria `mlx` y el runtime de oMLX. Es adecuado para prototipos y demos en local sin GPU dedicada.
- Prototipado de pipelines de generacion de texto en entornos de desarrollo con macOS: al ser un modelo de 3,3B cuantizado a 5,7 bits de media, permite iterar rapidamente en un portatil sin depender de servicios en la nube.
- Evaluacion comparativa de tecnicas de cuantizacion mixta: el checkpoint sirve como referencia para medir la perdida de calidad de oQ frente al modelo base en BF16, ya que la model card detalla la distribucion exacta de bits por tensor.
- Despliegue en dispositivos con memoria limitada: con 2,19 GiB de pesos, cabe en entornos edge con Apple Silicon o en contenedores con poca VRAM si se dispone de un runtime MLX compatible.
- Fines educativos y de investigacion sobre cuantizacion: util para estudiar como se distribuye la precision por capas en un transformer Llama de 3,3B y que capas reciben 6 u 8 bits.
- Base para ajuste fino ligero (LoRA) sobre MLX: el checkpoint cuantizado puede servir como punto de partida para experimentos de adaptacion en local, aunque la cuantizacion limita la precision numerica del ajuste.
- No se recomienda para produccion en servidores x86 con CUDA, ya que el formato MLX no es directamente compatible con vLLM, TGI o llama.cpp sin conversion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el tamano de almacenamiento, sin incluir MMLU, HumanEval, GSM8K ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,2-2,5 GB para los pesos en el formato cuantizado, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no documentada).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o superior. No es compatible de forma nativa con CUDA.
- Cabe en GPU consumer: si, en Macs con 8 GB de memoria unificada; en GPUs NVIDIA consumer (RTX 3060, 4060, etc.) requeriria conversion del formato MLX a otro runtime, no documentada por el autor.
- Opciones de despliegue: libreria `mlx` y runtime oMLX (oQ). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| orpheus-3b-0.1-ft-oQ5e | 3,301B | no disponible | Mixta oQ 5,7 bits/peso | no disponible | MLX |
| orpheus-3b-0.1-ft (base) | 3,301B | no disponible | BF16 (presumiblemente) | no disponible | no disponible |
| Llama 3.2 3B Instruct | 3,21B | 128K | hasta 4 bits (GGUF/AWQ) | Llama 3.2 Community License | llama.cpp, vLLM, MLX, Ollama |
| Qwen2.5 3B Instruct | 3,09B | 32K | hasta 4 bits (GGUF/AWQ) | Apache 2.0 | llama.cpp, vLLM, MLX, Ollama |

La comparativa con Llama 3.2 3B y Qwen2.5 3B es orientativa por tamano, no por tarea: no se dispone de datos que confirmen que orpheus-3b-0.1-ft sea un modelo de proposito general ni de sus resultados en benchmarks. La principal diferencia practica es el runtime: el checkpoint oQ5e esta atado a MLX, mientras que las alternativas tienen soporte amplio en llama.cpp, vLLM y Ollama.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial del checkpoint ni del modelo base; es un riesgo legal para produccion.
- Idiomas no declarados: se desconoce si el modelo soporta castellano u otros idiomas distintos del ingles.
- Contexto no documentado: no se puede planificar el uso en conversaciones multi-turno largas ni en tareas de retrieval con contexto extendido.
- Sesgos y alucinacion: no hay informacion sobre el dataset de entrenamiento del modelo base, por lo que no se pueden evaluar sesgos conocidos ni la tasa de alucinacion.
- Formato atado a MLX: no es directamente desplegable en infraestructura CUDA sin conversion, lo que limita su uso en produccion en servidores tradicionales.
- Repo sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que la cuantizacion haya sido validada por terceros.
- Cuantizacion de 5,7 bits: aunque preserva capas sensibles en 6 y 8 bits, introduce perdida de calidad frente al BF16; no se documenta la degradacion medida en perplejidad.
- Model card minima: no incluye informacion sobre el modelo base, su proposito ni sus capacidades, lo que impide evaluar su idoneidad para tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/orpheus-3b-0.1-ft-oQ5e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
