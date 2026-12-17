# netprojects/Ternary-Bonsai-2-9B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-9B-mlx-1.75bit es un repack cuantizado de 1,75 bits por peso del modelo prism-ml/Ternary-Bonsai-2-9B-mlx-2bit de PrismML, publicado por NetProjects (Paris Michalas). No es un modelo nuevo: es una reempaquetado sin pérdida de los pesos ternarios originales (valores -1, 0 o +1 multiplicados por una escala por grupo) orientado a Apple Silicon mediante la librería mlx-ternary-pack.

El modelo original es un transformer multimodal (pipeline image-text-to-text) de aproximadamente 9.000 millones de parámetros en formato ternario, con torre de visión conservada intacta en este repack. El cambio técnico clave es el empaquetado: mientras el build MLX original almacena los pesos ternarios como códigos de 2 bits, este repack guarda 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 por grupo), lo que reduce los ficheros de pesos de 3,46 GB a 2,97 GB (un 20% menos) sin recuantizar nada.

Su relevancia es práctica: permite ejecutar un modelo multimodal de ~9B en Macs con memoria unificada limitada, con dos modos de carga (small, con pesos empaquetados en memoria; fast, descomprimiendo al cargar) y un servidor compatible con OpenAI incluido en la herramienta de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con pesos ternarios; torre de visión incluida |
| Parametros totales | ~9B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (-1, 0, +1) con escala fp16 por grupo; empaquetado de 1,75 bits por peso (5 pesos por byte); base 2-bit MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado ternario MLX, 201 capas empaquetadas) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de ~9B parámetros cuyos pesos son ternarios: cada peso empaquetado toma el valor -1, 0 o +1 y se multiplica por una escala por grupo almacenada en fp16. La torre de visión se mantiene sin cambios respecto al modelo original, por lo que el repack conserva la capacidad image-text-to-text. El repack no altera los pesos: los códigos ternarios empaquetados son exactamente los del build MLX de 2 bits de PrismML (revisión f4e28a59), y el autor reporta que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de este repositorio es exclusivamente el empaquetado: 5 pesos por byte con escala fp16 por grupo (1,75 bits/peso), lo que reduce el tamaño en disco un 20% respecto al 2-bit original. La inferencia se realiza con mlx-ternary-pack, que añade el cargador necesario; ni mlx-lm ni mlx-vlm estándar pueden cargar esta carpeta por sí solos.

## Capacidades

- Generación de texto conversacional (pipeline conversational).
- Comprensión de imágenes y respuesta sobre ellas (image-text-to-text) mediante la torre de visión conservada.
- Razonamiento y generación de código: capacidades heredadas del modelo base, aunque no se detallan en la información disponible.
- Dos modos de ejecución: small (pesos empaquetados en memoria, menor uso de RAM, decodificación al 90-95% de la velocidad del 2-bit original) y fast (desempaquetado a 2-bit MLX al cargar, velocidad y memoria del original).
- Servidor con API compatible con OpenAI incluido en la herramienta de despliegue (mlx-ternary-pack server).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un modelo de ~9B que responde preguntas sobre imágenes directamente en Apple Silicon, usando el modo small para minimizar el consumo de memoria unificada en equipos de 16 GB.
- Descripción y análisis de imágenes en flujos de trabajo personales: con `mlx-ternary-pack vlm-generate` se puede pasar una imagen y un prompt para obtener descripciones, extracción de texto o clasificación visual sin salir del portátil.
- Servidor local compatible con OpenAI: levantar `mlx-ternary-pack server --port 8080` y conectar clientes existentes (SDKs de OpenAI, herramientas de agentes) para prototipar aplicaciones conversacionales contra un endpoint local.
- Evaluación de cuantización ternaria en investigación: comparar el comportamiento de un modelo ternario de 1,75 bits frente a alternativas de 2, 4 y 8 bits en tareas de razonamiento y visión, aprovechando que el repack es sin pérdida respecto al 2-bit original.
- Despliegue en entornos con memoria muy restringida: el ahorro del 20% en pesos (2,97 GB frente a 3,46 GB) permite cargar el modelo en Macs donde el build de 2 bits queda justo al límite de memoria.
- Integración en pipelines de CI o pruebas de regresión de modelos: el modo fast reproduce la velocidad del modelo original, útil para validar que las salidas greedy coinciden (como hizo el autor con los primeros 32 tokens) tras cambios en el entorno.
- Prototipado de aplicaciones de visión por computador en local: clasificación o preguntas abiertas sobre fotos en un flujo de escritorio sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica únicamente que los números de calidad del modelo original aplican sin cambios, y que los primeros 32 tokens greedy coinciden con el modelo base en ambos modos.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan 2,97 GB en disco; en modo small permanecen empaquetados en memoria (menos RAM que el 2-bit original de 3,46 GB); en modo fast se desempaquetan a 2-bit al cargar, con el consumo del modelo original.
- Hardware objetivo: Apple Silicon exclusivamente (librería MLX); no está pensado para GPUs NVIDIA.
- Cabe en Macs con memoria unificada de 16 GB o superior; el modo small facilita su ejecución en configuraciones ajustadas.
- Opciones de despliegue: mlx-ternary-pack (CLI `generate`, `chat`, `server`, `vlm-generate`), o llamando a `mlx_ternary_pack.patch_mlx_lm()` antes de `mlx_lm.load`. No es compatible con mlx-lm o mlx-vlm estándar sin el parche.
- Latencia y throughput: en modo small, la decodificación es aproximadamente el 90-95% de la velocidad del 2-bit original; en modo fast, la velocidad es la del modelo original. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-mlx-1.75bit (este) | ~9B | no disponible | Ternaria 1,75 bits (5 pesos/byte) | Apache 2.0 | Hugging Face, requiere mlx-ternary-pack |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | ~9B | no disponible | Ternaria 2 bits | Apache 2.0 | Hugging Face, MLX estándar |
| Alternativas de ~9B en 4 bits (p. ej. builds MLX de Llama/Qwen) | ~7-9B | variable | 4 bits | variable | Hugging Face, MLX estándar |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a estas alternativas; la única diferencia cuantificada es el tamaño de pesos (2,97 GB frente a 3,46 GB del 2-bit original) y la velocidad de decodificación en modo small (90-95% del original).

## Limitaciones y advertencias

- Requiere una herramienta externa (mlx-ternary-pack) para cargar el modelo; mlx-lm y mlx-vlm estándar fallan con esta carpeta.
- Exclusivo para Apple Silicon: no se puede desplegar en GPUs NVIDIA ni en servidores Linux x86 con CUDA.
- La cuantización ternaria de 1,75 bits implica una pérdida de precisión inherente al modelo base; no se han publicado evaluaciones de calidad en esta ficha.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; deben asumirse los típicos de un modelo de ~9B cuantizado.
- Longitud de contexto e idiomas soportados no documentados: no se debe asumir un contexto largo ni cobertura multilingüe sin verificación.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un repack de terceros, no un modelo oficial de PrismML, aunque conserva la licencia Apache 2.0 y los ficheros de aviso originales.
- El recuento de parámetros no está verificado en la información disponible; el tamaño de ~9B proviene del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-9B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Herramienta de carga y empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
