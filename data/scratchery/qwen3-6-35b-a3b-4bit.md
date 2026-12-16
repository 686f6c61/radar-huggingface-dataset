# scratchery/Qwen3.6-35B-A3B-4bit

## Resumen

`scratchery/Qwen3.6-35B-A3B-4bit` es una cuantizacion en 4 bits del modelo multimodal `Qwen/Qwen3.6-35B-A3B` de Qwen (Alibaba), empaquetada en formato MLX para su ejecucion en hardware de Apple Silicon. El repositorio no es un modelo original: es una redistribucion de `mlx-community/Qwen3.6-35B-A3B-4bit` en una revision concreta, con los shards de safetensors realineados a 16 bytes (cabecera rellenada con espacios finales) sin alterar nombres, dtypes, formas ni bytes de ningun tensor.

El modelo base pertenece a la familia Qwen3.6 con arquitectura MoE (mixture of experts), con 35B parametros totales y, segun el nombre del checkpoint, 3B parametros activos por token. El pipeline declarado es `image-text-to-text`, de modo que cubre generacion de texto y comprension de imagenes. Su relevancia practica es acotada: al tratarse de una cuantizacion derivada de un checkpoint de la comunidad, el interes esta en la reproducibilidad del empaquetado y en la ejecucion local en Mac con memoria unificada, no en capacidades nuevas.

La licencia es Apache-2.0, heredada del modelo original de Qwen. El repo ocupa 20,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun el identificador `qwen3_5_moe`; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del checkpoint; recuento no verificado) |
| Parametros activos | 3B (segun nombre del checkpoint; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), shards alineados a 16 bytes |
| Tamano del repositorio | 20,4 GB |
| Libreria de inferencia | mlx-vlm (conversion con version 0.4.4) |
| Modalidades | texto e imagen (pipeline `image-text-to-text`) |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen3.6-35B-A3B`, un modelo de lenguaje multimodal con arquitectura MoE: un total de 35B parametros de los que se activan aproximadamente 3B por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamano. El tag `qwen3_5_moe` confirma la familia de arquitectura, pero la model card redistribuida no documenta numero de capas, dimension de atencion, numero de expertos, funcion de enrutamiento ni mecanismo de vision.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de datos, ni sobre si se aplicaron fases de RLHF, DPO o entrenamiento con refuerzo. Tampoco se documenta ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La unica modificacion tecnica atribuible a este repositorio es el realineado de los shards de safetensors a 16 bytes, que no cambia el contenido numerico de los tensores y es transparente para cualquier lector de safetensors.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el tag `conversational`.
- Comprension de imagen y texto combinados (`image-text-to-text`): descripcion de imagenes, respuesta a preguntas sobre una imagen y dialogos con entrada visual.
- Razonamiento y generacion de codigo: capacidad esperable en la familia Qwen3, aunque no documentada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo acepta una ruta de imagen y un prompt de texto mediante `mlx_vlm.generate`, por lo que sirve para generar descripciones o metadatos de un catalogo de imagenes sin enviar datos a la nube.
- Asistente visual en Mac para desarrolladores: integrado en una aplicacion de escritorio con MLX, permite consultar capturas de pantalla, diagramas o documentacion escaneada dentro del flujo de trabajo local.
- Prototipado de pipelines multimodal en Apple Silicon: al estar cuantizado a 4 bits y en formato MLX, es adecuado para validar arquitectura y prompts antes de mover la carga a un servidor con GPU.
- Evaluacion de cuantizacion: util para comparar la calidad de la version 4-bit frente al checkpoint original en tareas de vision y texto, dentro de un entorno de investigacion controlado.
- Generacion de texto conversacional offline: el tag `conversational` y la licencia Apache-2.0 permiten usarlo como base para chats locales con requisitos de privacidad.
- Verificacion de empaquetado de safetensors: el realineado a 16 bytes lo convierte en un caso de prueba para validar lectores de safetensors y pipelines de carga en MLX.
- Base para fine-tuning o destilacion experimental: al ser Apache-2.0 y estar en safetensors, se puede inspeccionar y adaptar, siempre que se respete la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card redistribuida no incluye MMLU, HumanEval, GSM8K, MMMU ni ninguna otra metrica, y el autor no aporta evaluaciones propias de la version 4-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 20,4 GB, por lo que se necesita al menos esa cantidad de memoria libre para cargar los pesos, mas margen para el contexto y la cache KV; como referencia practica, 24 GB o mas de memoria unificada.
- GPU recomendadas: hardware de Apple Silicon con memoria unificada amplia (familias M2/M3/M4 Pro, Max y Ultra). El formato MLX no esta pensado para GPU NVIDIA.
- GPU de consumo: no cabe en tarjetas consumer con 8-16 GB de VRAM en este formato; en Apple Silicon, los equipos con 16 GB quedan muy justos y los de 24 GB o mas son el minimo razonable.
- Opciones de despliegue: `mlx-vlm` (libreria declarada), con el comando `python -m mlx_vlm.generate`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles. Dependen del chip, de la longitud de contexto y de si la entrada incluye imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `scratchery/Qwen3.6-35B-A3B-4bit` | 35B totales / 3B activos (no verificado) | no disponible | safetensors MLX 4-bit | Apache-2.0 | Hugging Face, 0 descargas |
| `mlx-community/Qwen3.6-35B-A3B-4bit` | 35B totales / 3B activos | no disponible | safetensors MLX 4-bit | Apache-2.0 | Hugging Face, checkpoint de origen |
| `Qwen/Qwen3.6-35B-A3B` | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Hugging Face, modelo base |

Las tres entradas comparten arquitectura y licencia; la diferencia entre ellas es el empaquetado (cuantizacion 4-bit y realineado de shards) y el grado de mantenimiento. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: se espera una perdida de calidad frente al modelo base en tareas sensibles a precision, aunque no hay mediciones publicadas que la cuantifiquen.
- El recuento de parametros del nombre del checkpoint no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado con 16 segundos de diferencia, lo que sugiere un empaquetado automatico sin validacion comunitaria.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles.
- Riesgo de alucinacion no evaluado; en tareas de descripcion de imagenes conviene verificar las salidas.
- La licencia Apache-2.0 permite uso comercial, pero obliga a conservar avisos de copyright y atribucion; el `LICENSE` del repo proviene de `Qwen/Qwen3.6-35B-A3B`.
- Dependencia de `mlx-vlm` y de Apple Silicon: no es desplegable en infraestructura NVIDIA sin reconvertir los pesos.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/Qwen3.6-35B-A3B-4bit
- Checkpoint de origen en mlx-community: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Revision citada del checkpoint de origen: `38740b847e4cb78f352aba30aa41c76e08e6eb46`
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
