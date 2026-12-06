# netprojects/WeMM-Ecom-0.8B-MLX-8bit

## Resumen

WeMM-Ecom-0.8B es un modelo de vision-lenguaje (VLM) especializado en comercio electronico, desarrollado por Tencent (WeChat Vision) y afinado a partir de Qwen3.5 del equipo Qwen de Alibaba Cloud. Lee imagenes de producto, varias imagenes simultaneamente y video junto con texto, en chino e ingles, y soporta razonamiento hibrido con un modo instructivo por defecto y un modo de razonamiento activable por peticion. Esta ficha describe la conversion a MLX de 8 bits publicada por NetProjects, pensada para ejecucion local en Apple Silicon.

La version aqui documentada es una cuantizacion afina de 8 bits (grupo de 64) del checkpoint original `tencent/WeMM-Ecom-0.8B` (revision `b402979`), convertida con mlx-vlm e incluyendo el codificador visual. El repositorio ocupa 1.0 GB y el modelo cuenta con 852.985.920 parametros reales segun los safetensors. La build de 8 bits es la recomendada por el autor de la conversion, y conserva el mismo siguiente token que los pesos bf16 originales en el 99,4% de las posiciones evaluadas.

Su relevancia actual reside en que permite ejecutar un VLM de comercio electronico multilingue (chino e ingles) en un portatil Mac con memoria unificada, con un pico de memoria de 1,8 GB en la prueba con imagen, lo que lo hace viable para prototipado y despliegue local de tareas de catalogacion, comparacion de listados y generacion de contenido de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformer multimodal con codificador visual) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afina (group size 64); existe tambien build bf16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion 8-bit |
| Tamano del repositorio | 1.0 GB (build 8-bit); 1.7 GB (build bf16) |
| Libreria | mlx (mlx-vlm >= 0.7.11) |
| Pipeline | image-text-to-text |
| Modelo base | tencent/WeMM-Ecom-0.8B (revision b402979) |
| Hardware objetivo | Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5, con un codificador visual incluido en la conversion y capacidad de procesar una o varias imagenes y video junto a texto. Incorpora un modo de razonamiento hibrido: por defecto opera en modo instructivo (thinking off), y puede activarse el razonamiento por peticion mediante el parametro `enable_thinking`. El autor de la conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card original de Tencent, que no se incluye en la informacion disponible.

La conversion a MLX se realizo con mlx-vlm y cuantizacion afina de 8 bits con grupo de 64. Se verifico que todos los archivos del checkpoint original coinciden en tamano y SHA-256 con el Hub, que el tokenizer, la plantilla de chat y los archivos del procesador son los de Tencent sin modificar, y que el codificador visual esta presente en todas las builds. La fidelidad se midio con 10 prompts cortos en ingles y chino (4 con razonamiento activado, 6 desactivado) y 355 posiciones forzadas por profesor: la build de 8 bits coincide con el siguiente token original en el 99,4% de los casos y presenta una KL media de 0,0018 frente a los pesos bf16.

## Capacidades

- Generacion de texto y descripcion de imagenes de producto en chino e ingles.
- Procesamiento de multiples imagenes simultaneamente (por ejemplo, comparar dos listados del mismo producto en distintos colores).
- Comprension de video junto con texto.
- Razonamiento hibrido: modo instructivo por defecto y modo de razonamiento activable por peticion con `enable_thinking`.
- Generacion de titulos de producto y puntos de venta a partir de una imagen.
- Comparacion de productos y explicacion de diferencias entre listados.
- Respuesta a preguntas sobre atributos de producto (color, precio, categoria).
- Servido mediante API compatible con OpenAI a traves de `mlx_vlm.server`.
- Integracion con LM Studio y mlx-lm segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de razonamiento permite cadenas de pensamiento, pero no se documenta orquestacion de agentes.
- Capacidades de audio: no disponibles.

## Casos de uso

- Generacion de titulos y descripciones de producto: a partir de una foto de producto, el modelo produce un titulo corto y tres puntos de venta, como se muestra en el ejemplo de la model card; es adecuado por su entrenamiento especifico en comercio electronico y su bajo consumo de memoria.
- Comparacion de listados duplicados: con dos imagenes de entrada, el modelo identifica si dos listados corresponden al mismo producto y explica las diferencias (por ejemplo, variantes de color), util para moderacion de marketplaces.
- Catalogacion automatica en local: ejecutable en un MacBook con 1,8 GB de pico de memoria en pruebas con imagen, permite clasificar y etiquetar productos sin enviar imagenes a la nube.
- Extraccion de atributos de producto: responder preguntas sobre color, precio o categoria a partir de la imagen, integrable en pipelines de enriquecimiento de fichas de catalogo.
- Analisis de video de producto: al soportar video junto con texto, puede describir o resumir contenido audiovisual de demostracion de producto en chino o ingles.
- Prototipado de asistentes de compra: con el servidor compatible con OpenAI de mlx_vlm, se puede levantar una API local para probar flujos conversacionales de atencion al cliente o recomendacion de producto.
- Generacion de contenido bilingue: al soportar chino e ingles, sirve para mercados transfronterizos que necesitan fichas de producto en ambos idiomas.

## Benchmarks y rendimiento

La model card de la conversion remite a las tablas de benchmarks de Tencent en la model card original (resultados de comercio electronico y generales, en modo instructivo y de razonamiento), presentadas como imagenes y no incluidas como cifras en la informacion disponible. No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Metricas de fidelidad de la conversion (frente a los pesos bf16 originales de Tencent):

| Build | Tamano | Mismo siguiente token que el original bf16 | KL media vs original | Pico de memoria (prueba con imagen) |
|---|---|---|---|---|
| 8-bit (recomendada) | 1.0 GB | 99,4% | 0,0018 | 1,8 GB |
| bf16 | 1.7 GB | 100,0% | 0,0000 | 2,4 GB |

Las mediciones se realizaron en un MacBook Pro M5 Max (128 GB), el 25 de noviembre de 2026, con mlx 0.32.4 y mlx-vlm 0.7.11, sobre 10 prompts cortos en ingles y chino y 355 posiciones forzadas por profesor.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1,8 GB de pico en la prueba con imagen para la build de 8 bits; 2,4 GB para la build bf16.
- GPU recomendadas: Apple Silicon (el autor verifico en un MacBook Pro M5 Max con 128 GB de memoria unificada). No se documentan requisitos para GPU NVIDIA (A100, H100, RTX 4090) porque la build es especifica de MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; el consumo de 1,8 GB es asequible para la mayoria de configuraciones Mac actuales.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python), `mlx_vlm.server` con API compatible con OpenAI, LM Studio y mlx-lm segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|---|
| netprojects/WeMM-Ecom-0.8B-MLX-8bit | 852.985.920 | no disponible | zh, en | Apache-2.0 | safetensors MLX 8-bit, Apple Silicon | Build cuantizada del VLM de Tencent |
| tencent/WeMM-Ecom-0.8B (original) | no disponible | no disponible | zh, en | Apache-2.0 | bf16 | Modelo base sin cuantizar; requiere mas memoria |
| netprojects/WeMM-Ecom-0.8B-MLX-bf16 | no disponible | no disponible | zh, en | Apache-2.0 | safetensors MLX bf16, Apple Silicon | Misma conversion sin cuantizar; 1,7 GB, fidelidad 100% |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se documenta soporte para castellano ni otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible, lo que impide planificar cargas de documentos largos o conversaciones extensas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de comercio electronico puede inventar atributos, precios o diferencias entre productos no visibles en la imagen.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado en datos de comercio electronico de Tencent, puede reflejar sesgos de ese dominio y de los mercados chino e ingles.
- La build esta pensada exclusivamente para Apple Silicon con MLX; no es directamente utilizable en GPU NVIDIA ni en entornos CUDA sin reconversion.
- El autor de la conversion declara no estar afiliado a Tencent ni a Alibaba; la calidad y el soporte dependen del modelo base original.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el archivo LICENSE de Tencent y el NOTICE con la atribucion a Tencent y al equipo Qwen.
- El modo de razonamiento consume mas tokens (hasta 4096 en el ejemplo de la model card) y requiere parametros de muestreo distintos (temperatura 1.0, top_p 0.95) frente al modo instructivo (temperatura 0.7, top_p 0.8).
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face (build 8-bit): https://huggingface.co/netprojects/WeMM-Ecom-0.8B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/WeMM-Ecom-0.8B-MLX-bf16
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Perfil del autor de la conversion: https://huggingface.co/netprojects
- Sitio del autor de la conversion: https://netprojects.com
