# Thuul/Jeveration-4B-mixed-2-3bit

## Resumen

Jeveration-4B-mixed-2-3bit es una version cuantizada del modelo Jeveration, un sistema de generacion de imagenes texto-a-imagen (text-to-image) desarrollado por el usuario Thuul sobre el backbone congelado Qwen3.5-4B. El modelo original genera imagenes de 512 x 512 pixeles en un unico forward pass del modelo de lenguaje Qwen3.5-4B con un adaptador LoRA, y esta version reduce el peso de descarga de 13,6 GB a 3,97 GB mediante cuantizacion mixta de 2, 3, 4, 6 y 8 bits.

La relevancia de esta ficha radica en que ilustra una tecnica de compresion agresiva (pesos de 2 y 3 bits en las proyecciones MLP) combinada con un reentrenamiento por destilacion del adaptador LoRA para compensar la perdida de calidad. El modelo esta etiquetado como text-to-image, con licencia Apache 2.0, y solo soporta ingles. La cuantizacion usa el formato affine de MLX con grupo 64, pero no existe un runtime publico que cargue los pesos cuantizados directamente: el loader incluido en PyTorch expande los tensores a precision completa, por lo que solo ahorra disco y descarga, no memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B congelado) con adaptador LoRA para generacion de imagenes; decoder de imagen de 512 px |
| Parametros totales | 4B (backbone Qwen3.5-4B); parametros exactos del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 2, 3, 4, 6 y 8 bits (linears MLP down/up a 2 bits, linears del LM a 3 bits, embedding a 4 bits, generador a 6/8 bits, LoRA a 8 bits); layout affine MLX, grupo 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone.safetensors, backbone_dense.safetensors, jeveration.safetensors, decoder512.safetensors); loader en PyTorch |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer de 4.000 millones de parametros que permanece congelado durante la generacion. Jeveration anade un adaptador LoRA de rango 256 que, en un unico forward pass del backbone, produce los codigos latentes que el decoder de 512 px (TA-TiTok) convierte en una imagen de 512 x 512. En esta version cuantizada, el backbone se almacena a 3 bits (con las proyecciones down y up de las capas MLP a 2 bits y el token embedding a 4 bits), el generador de Jeveration a 6 y 8 bits, y el adaptador LoRA a 8 bits.

La innovacion tecnica clave es el reentrenamiento del adaptador LoRA por destilacion contra el modelo original, de modo que compense la degradacion introducida por la cuantizacion del backbone. Segun la model card, la distancia de la distribucion de codigos del modelo cuantizado respecto al original (divergencia KL) es del 45 % al 80 % de la que presenta el mismo backbone cuantizado con el adaptador original, dependiendo del conjunto de prompts y de la implementacion. No se realizo ningun estudio perceptual de calidad de imagen. El decoder de imagen se incluye a precision completa (float32), sin cuantizar.

## Capacidades

- Generacion de imagenes texto-a-imagen de 512 x 512 pixeles en un unico forward pass.
- Generacion condicionada por prompt de texto en ingles.
- No soporta image-to-image ni prediccion densa (dense prediction), segun la model card.
- No hay soporte documentado de tool calling, function calling ni agentes.
- No hay modo de razonamiento (thinking mode) documentado.
- Capacidad multilingue limitada al ingles.
- No dispone de capacidades de vision, audio ni otras modalidades de entrada.

## Casos de uso

- Prototipado rapido de imagenes en local: el modelo permite generar imagenes de 512 x 512 en un equipo Apple Silicon con el loader incluido, util para iterar prompts sin depender de servicios en la nube.
- Investigacion sobre cuantizacion extrema: sirve como caso de estudio para evaluar el impacto de pesos de 2 y 3 bits en un modelo de difusion/transformer con adaptador LoRA reentrenado por destilacion.
- Desarrollo de runtimes de inferencia cuantizada: el repositorio incluye FORMAT.md y golden_set.json para que terceros implementen lectores que calculen directamente sobre los pesos cuantizados, con el objetivo de reducir el consumo de memoria de 28 GB a unos 3,4 GB.
- Evaluacion de tecnicas de destilacion de adaptadores: el par backbone cuantizado + LoRA destilado permite comparar la divergencia KL frente al modelo original en conjuntos de prompts controlados.
- Generacion de assets de baja resolucion para prototipos de interfaz: imagenes de 512 x 512 adecuadas para mockups y pruebas de concepto donde no se requiere alta fidelidad.
- Banco de pruebas de cuantizacion mixta: el modelo combina bits distintos por tipo de tensor (2, 3, 4, 6 y 8), lo que lo hace util para estudiar estrategias de asignacion de bits por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de divergencia KL respecto al modelo original (45 % a 80 % de la distancia del backbone cuantizado con adaptador original) y tiempos de inferencia en el motor propietario de Thuul (mediana de 0,40 s por imagen de 512 x 512 en un Apple M4 Max con 128 GB), sin comparaciones con modelos de referencia como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria con el loader PyTorch incluido: aproximadamente 28 GB en Apple M4 Max (medido: 28,2 GB de pico en float32 con MPS); el modelo original necesita 27,6 GB en el mismo pipeline. El loader expande los tensores cuantizados a precision completa, por lo que solo ahorra disco y descarga.
- Memoria con un runtime que calcule sobre pesos cuantizados: aproximadamente 3,4 GB residentes en el motor de inferencia de Thuul (no publico), con huella de proceso de hasta 4,9 GB en dos ejecuciones servidas y asignacion pico de MLX de 4,07 a 4,27 GB en un M4 Max con 128 GB.
- GPU recomendadas: no hay datos para GPU NVIDIA; las mediciones disponibles son en Apple Silicon (M4 Max). No se ha medido en Mac de 16 o 24 GB.
- Cabe en GPU consumer: no hay datos que lo confirmen; con el loader PyTorch actual (28 GB) no cabe en GPUs consumer de 16 o 24 GB. Con un runtime cuantizado hipotetico (3,4 GB) si cabria, pero dicho runtime no es publico.
- Opciones de despliegue: el repositorio incluye un loader PyTorch (jeveration_loader.py) que reconstruye el pipeline original; no hay soporte publico para vLLM, llama.cpp, Ollama ni TGI. El formato esta documentado en FORMAT.md para implementar lectores propios.
- Latencia y throughput: mediana de 0,40 s por imagen de 512 x 512 en el motor de Thuul sobre M4 Max con 128 GB (maquina no silenciosa); no hay datos de throughput para el loader PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration-4B-mixed-2-3bit | 4B (backbone) | no disponible | Text-to-image cuantizado | Apache 2.0 | Hugging Face (este repo) |
| Jeveration (original) | 4B (backbone) | no disponible | Text-to-image | no disponible en la informacion | Hugging Face (linlinlinlinsdada/Jeveration) |
| Qwen3.5-4B | 4B | no disponible | LLM base | no disponible en la informacion | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos de benchmarks ni de otros modelos texto-a-imagen comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta generacion texto-a-imagen; no admite image-to-image ni prediccion densa.
- El idioma soportado es unicamente el ingles.
- No existe un runtime publico que cargue los pesos cuantizados directamente; el loader PyTorch incluido expande los tensores a precision completa y consume aproximadamente 28 GB de memoria, por lo que la cuantizacion solo reduce el tamano de descarga y disco.
- No se realizo ningun estudio perceptual de calidad de imagen; la evaluacion se limita a divergencia KL sobre codigos, y los detalles de las imagenes generadas difieren del modelo original (por ejemplo, se pierden detalles finos como el centro oscuro de un girasol).
- La cuantizacion a 2 y 3 bits puede introducir artefactos y degradacion en composiciones complejas; la distancia KL es del 45 % al 80 % de la del backbone cuantizado con adaptador original, lo que implica una divergencia no nula respecto al modelo de referencia.
- El modelo depende de componentes externos que no se incluyen en el repositorio: el tokenizador TA-TiTok (1,56 GB) y la torre de texto CLIP (1,71 GB), que deben obtenerse por separado.
- Las mediciones de memoria reducida (3,4 GB) provienen del motor propietario de Thuul, no publico, y no han sido verificadas de forma independiente ni en equipos de 16 o 24 GB.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la model card sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los componentes derivados (Qwen3.5-4B y el modelo original Jeveration), cuyos terminos no se detallan completamente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Thuul/Jeveration-4B-mixed-2-3bit
- Modelo original Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper referenciado (arXiv:2611.24738): https://arxiv.org/abs/2611.24738
