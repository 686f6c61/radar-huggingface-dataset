# netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit

## Resumen

gemma-4-31B-it-LayerFit-MLX-2.5bit es una cuantizacion en MLX de google/gemma-4-31B-it, el modelo denso de 31.000 millones de parametros de Google con entrada de imagen, publicada por NetProjects para Apple Silicon. Ocupa 14,1 GB en disco, lo que permite ejecutarlo en Mac con 24 GB de memoria unificada. La cuantizacion emplea LayerFit, una busqueda por capa que asigna bits de forma desigual dentro de un presupuesto de tamano fijo, y una fase posterior de destilacion (DWQ) para pulir las escalas.

Frente a una cuantizacion uniforme de 2,5 bits del mismo tamano (12,9 GB en pesos de lenguaje), LayerFit mejora la coincidencia top-1 con bf16 del 77,5 % al 87,1 % y reduce la divergencia KL de 0,9041 a 0,3219 en el harness del autor. En la prueba held-out, alcanza un 87,8 % de top-1 y 47/50 en GSM8K, igual que el modelo original en esa tarea.

Es relevante porque demuestra que se puede correr un modelo multimodal de 31B en hardware de consumo Apple con una perdida medible y documentada, sin recurrir a ILP o formatos alternativos, y publicando la receta exacta de la busqueda por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso, multimodal texto-imagen (no disponible el detalle interno) |
| Parametros totales | 31B (segun nombre y base google/gemma-4-31B-it) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | layerfit mixed-precision 2.5-bit; el autor publica variantes LayerFit 3-bit, 4-bit y TCQ 2.5/3/4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); 14,1 GB en disco, 12,9 GB de pesos de lenguaje |
| Tamano de pesos | no verificado (el recuento de parametros no esta verificado) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it es un transformer denso de 31B con entrada de imagen. La ficha del cuantizado no ofrece detalles adicionales de la arquitectura base (capas, cabezas, tipo de atencion, dimension de embeddings) ni del proceso de entrenamiento original (tokens, composicion del dataset, RLHF/DPO). Toda esa informacion remite a la ficha original de Google.

La aportacion especifica de esta build es LayerFit: una busqueda por capa que mide el dano de cada parte del modelo (atencion, MLP y expertos de cada capa, embeddings) al bajar a pocos bits y reparte el presupuesto de bits donde mas ayuda. Tras la busqueda, las escalas se pulen por destilacion desde bf16 (DWQ) manteniendo el mismo formato y numero de bits. La receta exacta esta en layerfit-recipe.json del repositorio. El vision tower y los embeddings se mantienen en bf16, por lo que el tamano de descarga (14,1 GB) es mayor que el de los pesos de lenguaje cuantizados (12,9 GB).

## Capacidades

- Generacion de texto conversacional con chat template.
- Entrada de imagen junto con texto (pipeline image-text-to-text).
- Capacidad de razonamiento en modo thinking heredada de gemma-4-31B-it (la ficha original menciona el modo).
- Generacion de codigo (se cita un ejemplo de funcion Python en la propia model card).
- Razonamiento matematico: 47/50 en GSM8K en la prueba held-out del autor (con thinking desactivado).
- Ejecucion con mlx-vlm 0.7.11 y servidor compatible con OpenAI (`python -m mlx_vlm.server`).
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Asistente multimodal local en macOS: consultas con imagen y texto usando `--image` en mlx_vlm.generate; el modelo cabe en 24 GB de memoria unificada de Apple Silicon y no requiere GPU dedicada.
- Generacion de codigo en prototipos locales: la model card incluye un ejemplo de escritura de funciones Python; util para autocompletado y revision en el propio Mac sin enviar codigo a la nube.
- Automatizacion de preguntas y respuestas sobre capturas o documentos escaneados: pipeline image-text-to-text con un modelo de 31B cuyos pesos de lenguaje ocupan solo 12,9 GB.
- Backend compatible con OpenAI para herramientas internas: el servidor mlx_vlm.server expone la API en el puerto 8080, de modo que aplicaciones existentes pueden apuntar a el sin cambiar cliente.
- Razonamiento matematico basico en entornos aislados: el modelo mantiene 47/50 en GSM8K en la prueba held-out con thinking desactivado, adecuado para calculos y problemas escolares sin conexion.
- Evaluacion de cuantizaciones y reproducibilidad experimental: el repositorio publica la receta de busqueda (layerfit-recipe.json) y metricas detalladas (top-1, KL, GSM8K), util para quien quiera reproducir o comparar metodos de cuantizacion en Apple Silicon.
- Prototipos de investigacion con modelos de 31B en un portatil: permite experimentar con un modelo de ese tamano sin infraestructura de servidores, a costa de una perdida medible de calidad frente a bf16.

## Benchmarks y rendimiento

Resultados publicados por el autor en su propio harness (MacBook Pro M5 Max, 29 de noviembre de 2026). Las cifras comparan frente a la conversion bf16 de MLX del mismo modelo, con texto de chat template, acuerdo top-1 y KL sobre los tokens de respuesta y GSM8K con thinking desactivado.

| Build (mismo test: chat replies, harness del autor) | Pesos de lenguaje | Top-1 vs bf16 | KL | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 12,9 GB | 87,1 % | 0,3219 | 20/20 |
| Cuantizacion estándar 2.5-bit (mismo tamano) | 12,9 GB | 77,5 % | 0,9041 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 90,6 % | 0,1851 | 20/20 |

| Prueba held-out (chats nuevos + 50 items GSM8K) | Pesos de lenguaje | Top-1 vs bf16 | KL | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 12,9 GB | 87,8 % | 0,1728 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 91,5 % | 0,0801 | 47/50 |
| bf16 original (referencia) | no disponible | 100 % | 0 | 47/50 |

No hay resultados publicados de MMLU, HumanEval u otros benchmarks en la informacion disponible; el autor remite a la model card de google/gemma-4-31B-it para los benchmarks originales del modelo base.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 24 GB para esta build (14,1 GB en disco, 12,9 GB de pesos de lenguaje). Las variantes 4-bit y 4-bit TCQ piden 24 GB (ajustado) o 32 GB.
- Apple Silicon obligatorio: el formato es MLX; no hay pesos GGUF, safetensors para CUDA ni version para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Cabe en Apple Silicon de consumo con 24 GB o mas de memoria unificada; el propio autor probó la 4-bit en 24 GB de forma ajustada.
- Despliegue con mlx-vlm 0.7.11: CLI `mlx_vlm.generate` y servidor OpenAI-compatible `mlx_vlm.server`.
- Latencia y throughput: no disponibles. No se han publicado cifras de tokens por segundo ni de latencia en la informacion disponible.
- Las builds TCQ (2.5/3/4-bit, 11,1 GB, 13,0 GB y 16,6 GB respectivamente) requieren `--trust-remote-code`; esta build LayerFit 2.5-bit no lo requiere.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Rendimiento (top-1 / KL) | Licencia |
|---|---|---|---|---|---|---|
| gemma-4-31B-it-LayerFit-MLX-2.5bit (esta build) | 31B | no disponible | MLX safetensors | 14,1 GB (12,9 GB pesos LM) | 87,8 % / 0,1728 (held-out) | Apache-2.0 |
| gemma-4-31B-it-LayerFit-MLX-3bit | 31B | no disponible | MLX safetensors | 14,6 GB | no disponible | Apache-2.0 |
| gemma-4-31B-it-LayerFit-MLX-4bit | 31B | no disponible | MLX safetensors | 18,4 GB | no disponible | Apache-2.0 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 31B | no disponible | MLX safetensors | 19,5 GB | 91,5 % / 0,0801 (held-out) | no disponible |
| google/gemma-4-31B-it (bf16) | 31B | no disponible | safetensors | no disponible | referencia 100 % / 0 | no disponible (la cuantizacion es Apache-2.0) |

Nota: la comparativa se limita a las builds publicadas por el propio autor y a la cuantizacion de Unsloth. No se ha encontrado una cuantizacion MLX de 2,5 bits de terceros comparable en la informacion disponible.

## Limitaciones y advertencias

- La model card del propio autor no documenta sesgos, riesgo de alucinacion ni idiomas soportados; remite a la ficha original de google/gemma-4-31B-it.
- El contexto maximo y el comportamiento multilingue no se detallan en la informacion disponible; no se deben asumir valores de la ficha del modelo base.
- La cuantizacion a 2,5 bits con LayerFit tiene una perdida medible de calidad aunque mejorada frente a la cuantizacion estandar: 87,8 % de top-1 frente al 100 % de bf16 en el harness del autor.
- La documentacion de los benchmarks es del propio autor (NetProjects, 29 de noviembre de 2026, MacBook Pro M5 Max); no hay evaluaciones independientes en la informacion disponible.
- La licencia publicada es Apache-2.0, pero no se especifica en la ficha proporcionada si google/gemma-4-31B-it impone condiciones adicionales de uso comercial; conviene verificar la licencia de la ficha original.
- Solo es ejecutable en Apple Silicon con MLX; no hay versiones para CUDA, vLLM, llama.cpp ni Ollama en la informacion disponible.
- El recuento de parametros en el listado de Hugging Face no esta verificado por el autor; el tamano de los pesos (12,9 GB de pesos de lenguaje) y la VRAM recomendada (24 GB) vienen de la model card.
- Capaz de procesar imagenes: los riesgos propios de entrada visual (sesgos de vision, interpretacion erronea de diagramas) no estan documentados.
- Etiquetas think: el autor remite a la ficha original para el modo thinking; esta build se ha evaluado con thinking desactivado en GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build LayerFit MLX-4bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Build LayerFit MLX-3bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build LayerFit TCQ MLX-4bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Build LayerFit TCQ MLX-3bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Build LayerFit TCQ MLX-2.5bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Cuantizacion comparable de Unsloth: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- NetProjects: https://netprojects.com
- Receta de la busqueda: layerfit-recipe.json en el repositorio del modelo (no se ha encontrado URL publica independiente)
- Papel, blog y demo: no disponibles en la informacion proporcionada
