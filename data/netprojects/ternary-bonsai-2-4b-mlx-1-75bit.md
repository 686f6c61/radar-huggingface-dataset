# netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-4B-mlx-1.75bit es un reempaquetado de precisión 1,75 bits del modelo prism-ml/Ternary-Bonsai-2-4B-mlx-2bit, publicado por netprojects (Paris Michalas) y orientado a Apple silicon mediante la librería mlx-ternary-pack. Se trata de un modelo ternario multimodal (image-text-to-text) en el que cada peso empaquetado toma un valor -1, 0 o +1 multiplicado por una escala por grupo en fp16. Frente a la versión original en 2 bits, el reempaquetado almacena 5 pesos por byte en lugar de 4, lo que reduce el tamaño de los ficheros de pesos aproximadamente un 20 % (de 1,87 GB a 1,65 GB) sin recuantizar: los pesos empaquetados son exactamente los mismos que los originales.

La relevancia de esta variante radica en que permite ejecutar un modelo ternario multimodal de 4B en memoria muy reducida sobre chips Apple, con dos modos de ejecución (small y fast) sobre los mismos ficheros. No es un modelo nuevo ni un reentrenamiento, sino una capa de formato y carga: el autor reporta que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos, por lo que las métricas de calidad del modelo base se mantienen sin cambios. El modelo base es de PrismML y conserva la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ternario multimodal image-text-to-text; arquitectura exacta no especificada en la información proporcionada) |
| Parametros totales | No disponible (el identificador incluye "4B", pero no se confirma en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria 1,75 bits (5 pesos por byte + escala fp16 por grupo); el modelo base está en 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado MLX; 200 capas empaquetadas; 1,65 GB de ficheros de pesos) |

## Arquitectura y entrenamiento

El modelo es un reempaquetado del checkpoint prism-ml/Ternary-Bonsai-2-4B-mlx-2bit (revisión `dff2caaa`) de PrismML. La arquitectura subyacente es la del modelo base, no descrita en detalle en la información disponible; lo relevante es su esquema de pesos ternarios: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo almacenada en fp16. La versión original de MLX guarda esos pesos como códigos de 2 bits; este repack los guarda con 5 pesos por byte (1,75 bits por peso incluyendo la escala de grupo fp16), lo que reduce el tamaño de los ficheros de pesos de 1,87 GB a 1,65 GB.

No se ha realizado recuantización: los pesos empaquetados son idénticos a los originales. El autor verificó que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos de ejecución, por lo que las métricas de calidad del modelo base aplican sin cambios. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la documentación proporcionada. La torre de visión se conserva sin cambios respecto al modelo base.

## Capacidades

- Generación de texto conversacional en formato chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripción de imágenes y preguntas sobre imágenes mediante la torre de visión heredada del modelo base.
- Ejecución en Apple silicon mediante MLX, con dos modos: `small` (pesos empaquetados en memoria, menor consumo, decodificación al 90-95 % de la velocidad del 2-bit original) y `fast` (desempaquetado a 2-bit estándar al cargar, velocidad y memoria del original).
- Servidor compatible con la API de OpenAI (`mlx-ternary-pack server`).
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria limitada: el modo `small` mantiene los pesos empaquetados en memoria (1,75 bits por peso), lo que permite cargar el modelo en equipos Apple silicon con menos RAM que la versión 2-bit, a costa de una decodificación del 90-95 % de la velocidad original.
- Servicio de chat local con API compatible con OpenAI: mediante `mlx-ternary-pack server --port 8080` se expone un endpoint que puede integrarse en aplicaciones existentes que ya consumen la API de OpenAI, sin cambiar el cliente.
- Descripción y análisis de imágenes en local: con la extracción `mlx-ternary-pack[vision]` y `vlm-generate`, el modelo procesa una imagen y un prompt para tareas de captioning o preguntas visuales, manteniendo la torre de visión intacta del modelo base.
- Prototipado y evaluación de modelos ternarios: al ser un repack sin pérdida del checkpoint de PrismML, sirve para comparar el impacto del formato de empaquetado (5 pesos por byte frente a 4) en memoria y velocidad sin alterar los resultados de calidad.
- Despliegue en pipelines de CI o entornos de desarrollo en Mac: el modo `fast` reproduce la velocidad del modelo 2-bit original, útil cuando se prioriza latencia sobre huella de memoria durante pruebas automatizadas.
- Distribución de modelos con menor huella de almacenamiento: los 1,65 GB de pesos frente a 1,87 GB reducen el tamaño de descarga y de disco en repositorios y artefactos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta que los primeros 32 tokens greedy coinciden con el modelo base en ambos modos, y que el modo `small` decodifica al 90-95 % de la velocidad del 2-bit original.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; los ficheros de pesos ocupan 1,65 GB (frente a 1,87 GB del 2-bit original). El modo `small` mantiene los pesos empaquetados en memoria; el modo `fast` requiere la memoria del 2-bit estándar.
- GPU recomendadas: Apple silicon exclusivamente (MLX); no se indica compatibilidad con GPU NVIDIA.
- Cabe en GPU consumer: sí, en equipos Apple silicon con memoria unificada suficiente para 1,65 GB de pesos más overhead de inferencia; no se especifican modelos concretos de chip.
- Opciones de despliegue: `mlx-ternary-pack` (CLI `generate`, `chat`, `server`, `vlm-generate`); `mlx-lm` y `mlx-vlm` estándar no pueden cargar esta carpeta por sí solos, aunque se puede llamar a `mlx_ternary_pack.patch_mlx_lm()` antes de `mlx_lm.load`.
- Latencia y throughput: no disponibles; solo se indica que el modo `small` alcanza el 90-95 % de la velocidad del 2-bit original y el modo `fast` iguala la velocidad original.

## Comparativa con modelos similares

| Modelo | Precisión | Tamano de pesos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit | 1,75 bits (ternaria, 5 pesos/byte) | 1,65 GB | No disponible | Apache 2.0 | Requiere mlx-ternary-pack; modo small al 90-95 % de velocidad |
| prism-ml/Ternary-Bonsai-2-4B-mlx-2bit | 2 bits (ternaria, 4 pesos/byte) | 1,87 GB | No disponible | Apache 2.0 | Modelo base; carga con MLX estándar |
| Otros modelos ternarios de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todas las limitaciones, sesgos y riesgos de alucinación del modelo base prism-ml/Ternary-Bonsai-2-4B-mlx-2bit, que no se detallan en la información disponible.
- Dependencia de una librería externa: `mlx-lm` y `mlx-vlm` estándar no cargan esta carpeta; es necesario instalar `mlx-ternary-pack` desde GitHub (no desde PyPI), lo que añade un riesgo de mantenimiento y de cadena de suministro.
- Exclusivo para Apple silicon: no hay soporte indicado para CUDA, ROCm ni CPU genérica.
- El modo `small` sacrifica entre un 5 y un 10 % de velocidad de decodificación frente al 2-bit original.
- El modo `fast` desempaqueta a 2-bit al cargar, por lo que pierde la ventaja de memoria del repack.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los ficheros de licencia y aviso originales del modelo base incluidos en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (17 de diciembre de 2026): no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-4B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Librería mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Autor: https://netprojects.com
