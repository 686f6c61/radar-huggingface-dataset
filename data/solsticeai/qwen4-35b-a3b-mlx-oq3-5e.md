# SolsticeAI/Qwen4-35B-A3B-MLX-oQ3.5e

## Resumen

Qwen4-35B-A3B-MLX-oQ3.5e es una cuantizacion de precision mixta del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen, publicada por SolsticeAI. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidad de vision, convertido al formato MLX para su ejecucion en hardware Apple Silicon. La cuantizacion emplea el esquema oQ de oMLX, que asigna bits por capa segun la sensibilidad medida de cada una, con un nivel efectivo de aproximadamente 3,5 bits y manteniendo la cabeza MTP (multi-token prediction) intacta.

El modelo base resuelve tareas de generacion de texto e imagen-a-texto con un total de 56.823.261.843 parametros reales registrados en los safetensors, de los cuales solo una fraccion se activa por token al ser MoE (el sufijo A3B indica aproximadamente 3 mil millones de parametros activos). El resultado pesa 31,83 GB repartidos en 7 shards, lo que lo hace viable en equipos con memoria unificada amplia, algo imposible con los pesos BF16 originales.

Es relevante ahora porque permite ejecutar un modelo multimodal de gran tamano en Macs de gama alta mediante MLX, con licencia Apache-2.0 heredada del modelo base y soporte de tooling local (LM Studio, mlx_vlm). No obstante, se trata de una cuantizacion reciente, sin benchmarks de calidad generativa publicados y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5e (precision mixta, ~3,5 bits, imatrix-weighted, MTP preservado); existe tambien oQ4e-mtp y variantes GGUF en repos hermanos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 3260 tensores, 31,83 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text), desarrollado por el equipo Qwen. Incorpora una cabeza MTP (multi-token prediction), un mecanismo que predice varios tokens futuros por paso y que suele emplearse para decodificacion especulativa o entrenamiento mas eficiente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

Esta version concreta no reentrena el modelo: aplica una cuantizacion de precision mixta oQ de oMLX con oQe, que combina redondeo ponderado por imatrix, reajuste de escalas por minimos cuadrados ponderados y refinamiento de codigo mediante Hessiano. La asignacion de bits se realiza por sensibilidad medida de cada capa, y la tabla de n-gramas se cuantiza con su propia politica (minimo 4 bits). La cabeza MTP se preserva explicitamente. La construccion se realizo en Linux con GPU NVIDIA usando el backend CUDA de MLX, portando el kernel de refinamiento de Metal a `mx.fast.cuda_kernel`, con calibracion sobre los pesos BF16 reales (128 muestras x 512 tokens, adaptativo hasta 1024).

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Comprension de imagenes y respuesta texto a partir de imagen (image-text-to-text).
- Prediccion multi-token mediante la cabeza MTP preservada, util para decodificacion especulativa.
- Capacidad de codigo y matematicas heredada del modelo base (verificada en el smoke test con un fragmento de Fibonacci correcto).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: cargar el modelo con `mlx_vlm.load` o un loader estilo LM Studio para responder preguntas sobre imagenes en un equipo Apple Silicon con memoria unificada suficiente, sin enviar datos a la nube.
- Analisis de documentos escaneados: extraer texto y describir el contenido de capturas o PDFs renderizados como imagen, aprovechando el pipeline image-text-to-text en ingles o chino.
- Prototipado de agentes con prediccion multi-token: la cabeza MTP preservada permite experimentar con decodificacion especulativa para reducir latencia en generacion larga.
- Desarrollo y revision de codigo en local: el modelo base cubre generacion de codigo; esta cuantizacion permite integrarlo en un flujo de trabajo offline en macOS, con la salvedad de que la calidad tras cuantizar a ~3,5 bits no esta medida.
- Investigacion sobre cuantizacion: el repositorio incluye scripts de reproduccion, logs y el informe de imatrix (`oq_imatrix_report.json`), lo que lo convierte en material de estudio para comparar esquemas oQ frente a GGUF u otras tecnicas.
- Traduccion y generacion bilingue en/zh: util para equipos que trabajan con contenido en ingles y chino y necesitan un modelo local con licencia permisiva.
- Evaluacion comparativa de despliegue: servir el modelo con herramientas MLX en un Mac Studio y comparar throughput frente a la variante GGUF en llama.cpp para decidir la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion; solo consta una verificacion de completitud (CHECK_OK) y un smoke test cualitativo (pregunta sobre la capital de Francia respondida correctamente y fragmento de Fibonacci correcto).

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 32 GB para cargar los 31,83 GB de pesos, mas overhead de contexto y KV cache; en la practica se recomienda 48 GB o mas.
- Hardware objetivo: Apple Silicon con MLX (Mac Studio, MacBook Pro con memoria unificada alta). La construccion se realizo en GPU NVIDIA, pero el consumo previsto es via backend MLX.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090) ni en la mayoria de equipos consumer; requiere memoria unificada de gama alta en Mac.
- Opciones de despliegue: mlx_vlm, oMLX (runtime con soporte Qwen4), loaders estilo LM Studio que lean desde la raiz del repo. Requiere `trust_remote_code` por el codigo del tokenizer incluido.
- Existe una variante GGUF para llama.cpp en el repositorio hermano SolsticeAI/Qwen4-35B-A3B-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | BF16 safetensors | apache-2.0 | Referencia de calidad completa; requiere mucha mas memoria |
| SolsticeAI/Qwen4-35B-A3B-MLX-oQ3.5e | 56,8B totales, ~3B activos | no disponible | MLX safetensors ~3,5 bits | apache-2.0 | Esta ficha; 31,83 GB |
| SolsticeAI/Qwen4-35B-A3B-MLX (oQ4e-mtp) | 56,8B totales, ~3B activos | no disponible | MLX safetensors ~4 bits | apache-2.0 | Mayor precision, mas tamano; usado como referencia de layout |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 56,8B totales, ~3B activos | no disponible | GGUF | apache-2.0 | Alternativa para llama.cpp en lugar de MLX |

## Limitaciones y advertencias

- No hay benchmarks de calidad generativa para esta cuantizacion; la degradacion frente al modelo base a ~3,5 bits es desconocida y debe validarse en la tarea concreta.
- Idiomas soportados limitados a ingles y chino; el castellano no figura en los metadatos y su rendimiento es incierto.
- Riesgo de alucinacion inherente al modelo base, no medido en esta version cuantizada.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base, pero conviene revisar los terminos del modelo Qwen original.
- Requiere `trust_remote_code` y un runtime con soporte especifico de Qwen4 en oMLX; no funciona en cualquier stack MLX generico.
- Cero descargas y cero likes en el momento de la ficha: ecosistema de validacion practicamente nulo.
- El proceso de construccion se realizo fuera de macOS (Linux + CUDA con port del kernel), lo que anade un riesgo adicional de fidelidad numerica frente a una construccion nativa en Metal.
- El repositorio es una copia servidor-side del directorio `oQ3.5e/` del repo multi-quant; conviene verificar sha256 si se combinan ficheros de ambos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-oQ3.5e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- oMLX (GitHub): https://github.com/jundot/omlx
- GitHub de Solstice-Labs: https://github.com/Solstice-Labs
- Sitio del autor: https://solsticeai.ml
- X del autor: https://x.com/TheSolsticeAI
- Discord del autor: https://discord.gg/rhE9zdKyE4
