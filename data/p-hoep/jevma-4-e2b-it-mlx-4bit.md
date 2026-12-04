# p-hoep/jevma-4-E2B-it-MLX-4bit

## Resumen

Jevma-4-E2B-it-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX de Jevma-4-E2B-it, un modelo de decision probabilistica de un solo paso (denominado "Jev" o System 1) construido por el autor p-hoep a partir de una poda de google/gemma-4-E2B-it. El modelo base original se reduce a un decodificador Gemma4TextModel de solo texto y se le acopla una cabeza de decision MLP de dos capas en float32 (1536 -> 512 -> 10) con enmascaramiento dinamico de logits para entre 2 y 10 opciones. Esta variante concreta es la version de 35 capas en MLX de 4 bits, pensada para ejecutarse en Apple Silicon.

El modelo no es un generador de texto conversacional: su tarea es, dado un contexto y un conjunto de opciones, devolver la opcion mas probable con una distribucion calibrada. Es relevante para escenarios de baja latencia donde se necesita una decision rapida y probabilisticamente calibrada sobre hardware de consumo, como un Mac. El repositorio ocupa 2,46 GB y declara 4.628.569.379 parametros totales en safetensors.

La licencia es Apache 2.0, heredada del modelo base de Google, y el unico idioma declarado es el ingles. La model card reporta resultados en el benchmark JevBench publico (231 tareas) con una precision del 100% en el conjunto easy y del 81,94% en el original, con un ECE de 0,1629 y 0,1507 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Gemma4TextModel podado (35 capas) con cabeza de decision MLP (1536 -> 512 -> 10) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existen variantes 8 bits y bf16 del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, del que se poda el decodificador a un Gemma4TextModel de solo texto con 35 capas. Sobre la representacion resultante se anade una cabeza de decision MLP de dos capas en float32 con dimensiones 1536 -> 512 -> 10, que produce logits sobre un maximo de 10 opciones con enmascaramiento dinamico segun el numero de opciones disponibles (entre 2 y 10). Esta variante MLX aplica cuantizacion de 4 bits a los pesos del decodificador, mientras que la cabeza de decision permanece sin cuantizar en float32.

El entrenamiento se realizo sobre el corpus SargeDev/jev-distill-corpus-v3, segun los metadatos del repositorio. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el enfoque de decision de un solo paso con calibracion explicita, evaluada mediante Expected Calibration Error (ECE) y Brier score, en lugar de generacion autorregresiva de texto.

## Capacidades

- Clasificacion y decision probabilistica: dado un contexto y un conjunto de 2 a 10 opciones, devuelve la opcion mas probable junto con una distribucion calibrada.
- Razonamiento probabilistico de un solo paso (System 1): no genera cadenas de razonamiento largas, sino una decision directa.
- Baja latencia: disenado para inferencia rapida en Apple Silicon.
- Calibracion de confianza: reporta ECE y Brier score, lo que permite usar las probabilidades de salida en sistemas de decision.
- Solo texto: no soporta vision, audio ni otras modalidades.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje de alertas en operaciones: dado un contexto de incidente (por ejemplo, saturacion de CPU en una replica primaria) y un conjunto de acciones posibles, el modelo selecciona la accion recomendada con una probabilidad asociada, adecuado por su baja latencia y su calibracion.
- Enrutamiento de tickets de soporte: clasificar una consulta entrante en una de varias categorias de equipo o prioridad, usando la distribucion de salida para derivar casos ambiguos a revision humana.
- Decisiones de respaldo en pipelines automatizados: elegir entre acciones como failover, reinicio o espera a partir de metricas y contexto textual, integrable en scripts de operaciones en un Mac.
- Clasificacion de contenido en local: ejecutar en un portatil Apple Silicon sin conexion para etiquetar texto en una de varias categorias, con la ventaja de no enviar datos a la nube.
- Juguetes de evaluacion y prototipado: validar rapidamente la calidad de decisiones de un modelo pequeno en un Mac antes de desplegar variantes mayores en CUDA.
- Filtrado previo en sistemas de recomendacion o moderacion: seleccionar entre un conjunto acotado de opciones (aprobar, rechazar, escalar) con confianza calibrada para decidir si se necesita un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| JevBench Public (easy, 48 tareas) | Accuracy | 1,0 |
| JevBench Public (easy, 48 tareas) | ECE | 0,1629 |
| JevBench Public (original, 72 tareas) | Accuracy | 0,8194 |
| JevBench Public (original, 72 tareas) | ECE | 0,1507 |
| JevBench Public (hard, 111 tareas) | Accuracy | 0,3964 |

La model card anade, para esta variante, un Brier score de 0,7175 en hard, una precision de parafrasis del 77,8% en original y una latencia p50 de 572,1 ms en Mac Metal. El autor reporta 0 fallos y 100% de validez estricta de esquema en las 231 tareas publicas.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 2,46 GB en disco; al ser MLX, la memoria unificada del Mac debe alojar los pesos cuantizados a 4 bits.
- Hardware objetivo: Apple Silicon con Metal; no esta pensado para GPU CUDA en este formato.
- Cabe en Mac de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (2,46 GB de pesos mas overhead).
- Despliegue: libreria MLX y mlx-lm; el autor proporciona el wrapper jevmma_mlx con el metodo from_pretrained y decide.
- Latencia: p50 de 572,1 ms en original segun la model card (Mac Metal); la variante L25-MLX-4bit se describe como 2x mas rapida.
- Alternativas de despliegue para otras plataformas: variantes bf16, 8 bits y 4 bits para CUDA, y una variante ONNX Q4 para WebGPU en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jevma-4-E2B-it-MLX-4bit (este) | 4.628.569.379 | no disponible | Apache 2.0 | MLX safetensors 4 bits | 2,46 GB, p50 572,1 ms en Mac Metal |
| jevma-4-E2B-it-L25-MLX-4bit | no disponible | no disponible | Apache 2.0 | MLX 4 bits | 1,76 GB, 44,14% en hard, descrito como 2x mas rapido |
| jevma-4-E2B-it-4bit | no disponible | no disponible | Apache 2.0 | safetensors 4 bits | 6,06 GB, 77,78% en original, p50 117,8 ms en Colab L4 |
| jevma-4-E2B-it (bf16) | no disponible | no disponible | Apache 2.0 | safetensors bf16 | 8,65 GB, 81,94% en original, p50 73,0 ms en Colab L4 |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decision entre opciones acotadas (2 a 10); no es un generador de texto general ni un asistente conversacional.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- La precision cae notablemente en el conjunto hard (39,64%), lo que limita su uso en decisiones complejas.
- El ECE de 0,1629 y 0,1507 indica calibracion imperfecta; las probabilidades no deben tratarse como certezas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Riesgo de alucinacion en el sentido de seleccionar una opcion incorrecta con alta confianza; conviene validar en el dominio de uso.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la atribucion al modelo base de Google y al autor.
- Formato MLX limita su despliegue a Apple Silicon; para otras plataformas hay que usar las variantes CUDA u ONNX.
- La model card no documenta la longitud de contexto ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Variante L25-MLX-4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante L25-ONNX-Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Variante 8 bits MLX: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-8bit
- Variante 4 bits CUDA: https://huggingface.co/p-hoep/jevma-4-E2B-it-4bit
- Todos los modelos del autor: https://huggingface.co/p-hoep
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
