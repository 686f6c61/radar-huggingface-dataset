# Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen
Muse-Glimmer-1.5-30B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Xylolabs a partir de los pesos de meta-models/Muse-Glimmer-1.5-30B. El modelo base, desarrollado por Meta Superintelligence Labs y con fecha de publicacion en diciembre de 2026, es un transformer causal denso de aproximadamente 29,6B parametros que incorpora un codificador de percepcion ViT-G/14 de unos 1,8B parametros, lo que le permite recibir texto, imagen y video y generar texto. Su contexto declarado supera el millon de tokens y esta orientado a flujos de trabajo agenticos y generacion de codigo con despliegue local.

La cuantizacion emplea 8 bits con group size 64 y escalas en FP16, manteniendo los 809 pesos del codificador de vision, adaptadores y proyeccion en BF16. Segun la model card, el checkpoint pesa 33,441 GB y conserva un 98,26 % de coincidencia top-1 con el modelo BF16 de referencia, con una divergencia KL media de 0,001223. Este repositorio es relevante porque permite ejecutar un modelo de ~30B con capacidades multimodales en Apple Silicon con 48 GB o mas de memoria unificada, usando mlx-vlm y mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14, 50 capas, anchura 1536, patch 14) |
| Parametros totales | ~29,6B (incluye el codificador de vision de ~1,8B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 8 bits MLX, group size 64, escalas FP16; vision, adaptadores y proyeccion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 33,5 GB |

Datos adicionales de arquitectura del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 aplicado solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso de 52 capas con atencion hibrida local/global: tres capas locales con ventana deslizante de 2048 seguidas de una capa global, lo que reduce el coste de atencion en secuencias largas y sostiene el contexto declarado de mas de un millon de tokens. La atencion usa GQA con ratio 16:1 y compuerta, y RoPE con theta 500.000 se aplica unicamente en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas y ~1,8B parametros que convierte imagenes y video en hasta 4.096 tokens visuales por imagen.

La model card indica que los datos de entrenamiento son contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta, con fecha de corte de conocimiento el 28 de febrero de 2026. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Entre las innovaciones tecnicas destacadas por el autor figuran la destilacion con conciencia de cuantizacion y la decodificacion especulativa para acelerar la inferencia local. La cuantizacion de este repositorio se midio en NVIDIA GB10 frente a BF16 sobre WikiText-2, chat y texto reservado en fragmentos de 512 tokens.

## Capacidades
- Generacion de texto y razonamiento en tareas complejas, con trazas de razonamiento mas cortas y secuencias de llamadas a herramientas mas concisas que en la version 1.0.
- Generacion y finalizacion de codigo, orientada a tareas de programacion de varios pasos.
- Uso de herramientas y llamadas a funciones dentro de flujos agenticos.
- Razonamiento multi-paso y ejecucion de tareas agenticas de larga duracion gracias al contexto de 1M+ tokens.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Procesamiento de imagenes con hasta 4.096 tokens visuales por imagen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento o vision adicional: no disponible.

## Casos de uso
- Asistente de programacion local: el modelo puede completar y revisar codigo en un portatil o estacion Apple Silicon con 48 GB de memoria unificada, sin enviar codigo propietario a servicios externos, gracias a sus capacidades de codigo y tool calling.
- Agente autonomo de larga duracion: con 1M+ tokens de contexto puede mantener el estado de tareas de varios pasos, como refactorizaciones extensas o investigacion iterativa, sin perder el historial de llamadas a herramientas.
- Analisis de documentacion tecnica con imagenes: al aceptar imagenes y video, puede extraer informacion de capturas, diagramas de arquitectura o grabaciones de pantalla y responder preguntas sobre ellos.
- Revision de interfaces y capturas en pipelines de calidad: el modelo puede describir y evaluar imagenes de UI generadas en un proceso de integracion continua y devolver texto estructurado para el informe.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo e incorporar imagenes enviadas por el usuario, como capturas de errores, para diagnosticar incidencias.
- Generacion aumentada por recuperacion sobre corpus extensos: el contexto de mas de un millon de tokens permite insertar manuales o bases de conocimiento completas y hacer preguntas sin troceado agresivo.
- Prototipado de agentes en investigacion: su licencia Apache-2.0 y su despliegue local facilitan experimentos reproducibles con pesos abiertos y cuantizados.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado en fragmentos de 512 tokens (el 8-bit se evaluo en FP16 para igualar sus escalas FP16):

| Build | Pesos (GB) | KL media | Top-1 medio | Comprobacion de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11 % | 7/7 | por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13 % | 7/7 | |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79 % | 7/7 | |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26 % | 7/7 | este repositorio |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md y accuracy-by-size.csv para resultados por corpus y comparaciones con otras builds publicas de MLX.

## Requisitos de hardware
- Memoria recomendada por el autor: Apple Silicon con 48 GB o mas de memoria unificada.
- Tamano de pesos del checkpoint 8-bit: 33,441 GB, segun la model card; el repo ocupa 33,5 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint requiere al menos el tamano de los pesos mas la memoria de la cache KV, que no se cuantifica en la informacion proporcionada.
- GPU recomendadas: no disponible; el formato MLX esta pensado para Apple Silicon. La medicion de fidelidad se realizo en NVIDIA GB10, pero no se documenta soporte de despliegue en GPU NVIDIA para este checkpoint.
- Cabe en GPU de consumo: no hay datos para GPU NVIDIA de consumo; en Apple Silicon encaja en equipos con 48 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm y mlx-lm (comando `python -m mlx_vlm.generate`), con guia en el Model Zoo de Xylolabs y el repositorio Neywa-Labs/mlx-vlm. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; la model card menciona decodificacion especulativa y destilacion con conciencia de cuantizacion como mecanismos de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit (este) | ~29,6B | 1M+ | texto, imagen, video a texto | Apache-2.0 | MLX 8-bit, mlx-vlm |
| Muse-Glimmer-1.5-30B-MLX-6bit | ~29,6B | 1M+ | texto, imagen, video a texto | Apache-2.0 | MLX 6-bit, 26,478 GB, top-1 97,79 % |
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | texto, imagen, video a texto | Apache-2.0 | MLX 4-bit, 19,514 GB, top-1 93,13 % |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | texto, imagen, video a texto | Apache-2.0 | safetensors BF16, referencia de fidelidad |

No se dispone de datos de benchmarks de tareas ni de comparaciones con modelos de otros autores en la informacion proporcionada, por lo que no es posible comparar rendimiento frente a alternativas externas.

## Limitaciones y advertencias
- El checkpoint es una cuantizacion de 8 bits: la model card reporta una coincidencia top-1 del 98,26 % frente a BF16, por lo que existe una degradacion pequena pero medible respecto al modelo completo.
- El modelo esta empaquetado en formato MLX y depende de mlx-vlm y mlx-lm; la propia model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aun no estaba disponible en el momento de publicacion.
- Los idiomas soportados no estan documentados; no hay garantia de calidad multilingue.
- Riesgo de alucinacion: no se documenta en la informacion disponible, aunque es un riesgo habitual en modelos generativos de este tipo.
- Sesgos conocidos: no se documentan; el entrenamiento usa datos publicos, de terceros y de productos de Meta, lo que puede introducir sesgos no evaluados en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; la model card menciona USAGE_POLICY.md, cuyo contenido no se incluye en la informacion disponible.
- La salida es solo texto: no genera imagenes ni audio.
- El contexto declarado de 1M+ tokens no viene acompanado de resultados de evaluacion en tareas de contexto largo en la informacion disponible.
- El recuento de parametros de la plataforma Hugging Face figura como no verificado; las cifras de tamano proceden de la model card.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-8bit/
- Repositorio Neywa-Labs/mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Build 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Build 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Segundo paper referenciado en las etiquetas del repositorio: https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
