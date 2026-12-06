# promc/MAGI-2-preview-quantized

## Resumen

MAGI-2-preview-quantized es un conjunto de artefactos cuantizados derivado de MAGI-2 Preview, un modelo de generacion de video desarrollado por Sand AI. Esta publicacion, mantenida por el usuario promc, no es un checkpoint autonomo: contiene unicamente dos componentes cuantizados (los expertos enrutados del modelo de video y el codificador de texto Qwen3.5) que deben combinarse con el resto de piezas del modelo original para poder ejecutarse.

El paquete pesa 71,21 GB en total, repartidos en 56,08 GB para los expertos enrutados en formato NF4 empaquetado propio (Mirai, schema v2, block size 64 y nested block size 256, en 36 shards de Safetensors) y 15,13 GB para el codificador de texto Qwen3.5 en NF4 de bitsandbytes con doble cuantizacion y computo en BF16, en 8 shards.

Su relevancia es practica: reduce el coste de memoria de un modelo de generacion de video de gran tamano para hacerlo viable en entornos con VRAM limitada, manteniendo la licencia Apache 2.0 del modelo base. No obstante, la propia model card advierte de que la receta de cuantizacion no se ha verificado con una re-exportacion completa a escala real, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de generacion de video con expertos enrutados (MoE) y codificador de texto Qwen3.5; detalles completos de la arquitectura del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base emplea expertos enrutados, pero no se publica el recuento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 empaquetado Mirai schema v2 (expertos enrutados); NF4 con doble cuantizacion de bitsandbytes y computo BF16 (codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (36 shards para expertos enrutados, 8 shards para el codificador de texto) |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente los artefactos cuantizados, no el entrenamiento del modelo base. Los expertos enrutados se serializan en un formato NF4 empaquetado propio denominado Mirai (schema v2), con block size de 64 y nested block size de 256. El codificador de texto emplea la arquitectura text-only de Qwen3.5, cuantizado con NF4 y doble cuantizacion de bitsandbytes, con computo en BF16 durante la inferencia.

Ambos componentes derivan de la misma revision del modelo original (sand-ai/MAGI-2-preview, revision 2dea51b64db47ee5b4402d36fd90829a0c58913b). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Los scripts de cuantizacion incluidos en el repositorio documentan la receta de origen y exportacion, pero la model card indica que solo se han probado a escala reducida y que una re-exportacion completa no ha sido verificada.

## Capacidades

- Generacion de video: el proposito declarado del modelo base es la generacion de video con eficiencia de memoria.
- Codificacion de texto multilingue: heredada de Qwen3.5, aunque no se detallan los idiomas concretos soportados.
- Inferencia con memoria reducida: la cuantizacion NF4 permite cargar los componentes en entornos con menos VRAM que el modelo original.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades especiales adicionales mas alla de la generacion de video.

## Casos de uso

- Generacion de video en estaciones de trabajo con VRAM limitada: al reducir los expertos enrutados a NF4 (56,08 GB), el modelo puede desplegarse en configuraciones que no admitirian los pesos originales en BF16, siempre que se anada el resto de componentes del modelo base.
- Prototipado e investigacion en generacion de video: util para equipos que quieran experimentar con MAGI-2 sin disponer de un clúster de gran capacidad, aceptando el caracter experimental de la cuantizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: el formato Mirai schema v2 y la receta de bitsandbytes permiten estudiar el impacto de NF4 en un modelo de video de gran escala.
- Pipelines de generacion de video por lotes: la reduccion de memoria facilita ejecutar varias instancias en un mismo nodo con GPUs de 80 GB, siempre que el runtime compatible lo permita.
- Integracion en flujos de postproduccion asistida: generacion de clips a partir de descripciones textuales usando el codificador Qwen3.5 cuantizado.
- Reproduccion de la receta de cuantizacion: los scripts incluidos permiten a investigadores replicar o adaptar el proceso de empaquetado NF4 a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 71,21 GB solo para estos dos componentes cuantizados, mas la memoria necesaria para el resto de piezas del modelo base y para las activaciones durante la generacion de video.
- GPU recomendadas: no disponibles de forma explicita; por el volumen de pesos, se requiere al menos una GPU con 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB, etc.) dado el tamano de los componentes.
- Opciones de despliegue: requiere un runtime de inferencia compatible con el formato Mirai NF4 y con los componentes restantes del modelo original; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-preview-quantized (este) | no disponible | no disponible | NF4 (Mirai y bitsandbytes) | Apache 2.0 | Hugging Face, requiere componentes del modelo base |
| sand-ai/MAGI-2-preview (original) | no disponible | no disponible | BF16 (presumiblemente) | Apache 2.0 | Hugging Face, checkpoint completo |
| Otros modelos de generacion de video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un checkpoint autonomo: necesita el resto de componentes del modelo original MAGI-2 Preview y un runtime compatible con el formato Mirai NF4.
- La receta de cuantizacion no ha sido verificada con una re-exportacion completa; solo se han realizado pruebas a escala reducida, lo que introduce riesgo de artefactos o degradacion de calidad no documentada.
- No se publican datos de benchmarks, idiomas, contexto ni parametros, lo que dificulta evaluar su calidad frente al modelo original.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de video, pueden aparecer artefactos visuales y sesgos heredados de los datos de entrenamiento del modelo base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero debe conservarse la atribucion a Sand AI y a Alibaba Cloud (Qwen3.5) segun LICENSE y NOTICE.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/promc/MAGI-2-preview-quantized
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Revision concreta del modelo base: https://huggingface.co/sand-ai/MAGI-2-preview/tree/2dea51b64db47ee5b4402d36fd90829a0c58913b
- Scripts de cuantizacion: https://huggingface.co/promc/MAGI-2-preview-quantized/blob/main/scripts/README.md
- Licencia: https://huggingface.co/promc/MAGI-2-preview-quantized/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/promc/MAGI-2-preview-quantized/blob/main/NOTICE
