# SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt

## Resumen

Muse-Glimmer-1.5-30B-abliterated-Basalt es una variante "abliterated" (sin rechazo aprendido) del modelo multimodal Muse-Glimmer-1.5-Basalt, publicada por el usuario SC117 sobre el contenedor oficial Basalt v2 en formato NVFP4. El modelo parte de los pesos BF16 del modelo base de jesdga y aplica una modificacion in-place de 104 tensores: unicamente las capas `attn_output` y `ffn_down` de los bloques 0 a 51 se recodifican desde el BF16 abliterated, mientras que los 1.465 tensores fisicos restantes, los metadatos, el padding y el tamano de fichero se mantienen byte a byte identicos al contenedor original.

Es relevante porque combina tres lineas de trabajo poco habituales juntas: cuantizacion de 4 bits en punto flotante (NVFP4) sobre un modelo de 30.000 millones de parametros, modificacion quirurgica de pesos para eliminar el comportamiento de rechazo y preservacion estricta de la integridad binaria del resto del contenedor, lo que facilita auditoria y reproducibilidad. El pipeline declarado es `image-text-to-text`, con soporte de vision, razonamiento y contexto largo, orientado a tareas de red-teaming y evaluacion de seguridad.

El modelo esta etiquetado para ingles y chino, se distribuye bajo licencia Apache 2.0 y ocupa 24,0 GB en el repositorio de Hugging Face. Existe una release hermana en GGUF con nueve niveles de cuantizacion para llama.cpp que transporta el mismo BF16 ganador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo); desglose no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiquetado como "long-context", sin cifra publicada) |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante) en el contenedor Basalt v2; GGUF en nueve niveles en la release hermana |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Basalt v2 NVFP4; GGUF en la release UD-GGUF |

Datos adicionales de la release: 104 tensores objetivo (bloques 0-51 de `attn_output` y `ffn_down`), 1.465 tensores fisicos no objetivo preservados byte a byte, Track A de 17,981 GiB y Track B delta de 4,363 GiB, tamano del repositorio de 24,0 GB.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del backbone (tipo de atencion, capas, dimensiones, cabezas) ni el proceso de entrenamiento del modelo base: no se publican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si se documenta es la intervencion realizada sobre el modelo base: una abliteracion in-place de 104 tensores que actua solo sobre las proyecciones de salida de atencion (`attn_output`) y las proyecciones de bajada de la MLP (`ffn_down`) en los bloques 0 a 51. Esas proyecciones son las que tipicamente concentran la direccion de rechazo en los transformers, de modo que modificarlas altera el comportamiento de negativa del modelo con un impacto minimo en el resto de capacidades.

La innovacion tecnica del release es de tipo ingenieria de precision: los tensores objetivo se recodifican en NVFP4 directamente desde el BF16 abliterated bit-exacto, y todos los demas componentes fisicos del contenedor Basalt v2 (1.465 tensores no objetivo, metadatos, padding y tamano total) permanecen identicos byte a byte. Esto permite verificar la modificacion mediante hashes (el repositorio incluye `SHA256SUMS.txt`) y diferenciar exactamente que ha cambiado respecto al contenedor oficial. La release hermana en GGUF replica el mismo BF16 ganador en nueve niveles de cuantizacion para llama.cpp.

## Capacidades

- Generacion de texto y razonamiento, segun las etiquetas `reasoning` y `long-context` del modelo.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored": la abliteracion elimina parcialmente las respuestas de rechazo del modelo base.
- Orientado explicitamente a red-teaming y evaluacion de seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion (solo la etiqueta generica `reasoning`).
- Modo "thinking" explicito: no disponible en la informacion.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo, al estar abliterated, responde a peticiones que el modelo base rechazaria, lo que lo hace util para generar prompts adversarios y probar las defensas de otros sistemas antes de desplegarlos.
- Evaluacion de sesgos y seguridad en pipelines academicos: investigadores pueden comparar las respuestas del modelo abliterated frente al base para medir cuanto del comportamiento de rechazo depende de esas 104 proyecciones concretas.
- Auditoria de cuantizacion NVFP4: al preservar byte a byte 1.465 tensores no objetivo, el contenedor sirve para estudiar el impacto aislado de recodificar solo `attn_output` y `ffn_down` en precision de 4 bits.
- Analisis de contenido sensible en moderacion: en entornos controlados, el modelo puede redactar y categorizar texto potencialmente danino que los modelos alineados se niegan a procesar, facilitando la construccion de clasificadores.
- Investigacion multimodal en ingles y chino: el pipeline `image-text-to-text` permite experimentos de descripcion de imagenes y VQA en esos dos idiomas con un modelo de 30B cuantizado a 4 bits.
- Despliegue en entornos con VRAM limitada: el formato NVFP4 (17,981 GiB en Track A segun la model card) y la release GGUF en nueve niveles permiten ejecutar un modelo de 30B en GPU de gama alta de consumo o en servidores con una sola GPU de 24 GB.
- Reproduccion y verificacion de releases: los ficheros `TECHNICAL.md` y `SHA256SUMS.txt` permiten a otros equipos validar que la unica diferencia respecto al contenedor oficial son los 104 tensores declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor NVFP4 ocupa 17,981 GiB en Track A segun la model card; el repositorio completo mide 24,0 GB. Para inferencia hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto efectiva, dato no publicado.
- GPU recomendadas: no disponibles en la informacion. Por tamano de pesos, encaja en GPU de 24 GB (por ejemplo RTX 4090) en NVFP4 siempre que la cache KV y los buffers de vision quepan en el margen restante; en GPUs de centro de datos (A100, H100) hay holgura.
- GPU de consumo: si cabe en GPUs de 24 GB con el contenedor NVFP4; la release GGUF en nueve niveles permite bajar aun mas la huella para GPUs de 16 GB o inferencia en CPU.
- Opciones de despliegue: llama.cpp mediante la release hermana UD-GGUF; el contenedor NVFP4 usa la libreria `basalt`, por lo que el soporte en vLLM, TGI u Ollama no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-Basalt | 30B | no disponible | NVFP4 (Basalt v2) | Apache 2.0 | 104 tensores abliterated, resto byte-exacto |
| jesdga/Muse-Glimmer-1.5-Basalt (base) | 30B | no disponible | NVFP4 (Basalt v2) | no disponible | Modelo base sin abliterar |
| SC117 UD-GGUF (release hermana) | 30B | no disponible | GGUF (9 niveles) | no disponible | Mismo BF16 ganador para llama.cpp |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los mecanismos de rechazo: el modelo puede producir contenido danino, ilegal o inseguro, y no debe exponerse a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; al tratarse de un modelo de 30B cuantizado a 4 bits, la cuantizacion puede degradar ligeramente la precision respecto al BF16.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: la etiqueta indica "long-context" pero no se publica la cifra exacta ni el comportamiento en contextos largos tras la cuantizacion NVFP4.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los pesos de origen pueden tener condiciones adicionales no detalladas en esta ficha; conviene revisar la model card del base `jesdga/Muse-Glimmer-1.5-Basalt`.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta: es una release reciente (creada el 2026-12-30) sin validacion comunitaria extensa.
- El soporte de tooling es limitado: la libreria `basalt` es especifica del formato y no hay confirmacion de integracion con vLLM, TGI u Ollama.
- La modificacion in-place asume que el contenedor NVFP4 oficial es la referencia; cualquier cambio en el modelo base invalidaria la verificacion por hashes.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt
- Modelo base: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
- Release GGUF hermana: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF
- Documentacion tecnica: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt/blob/main/TECHNICAL.md
- Sumas de verificacion: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt/blob/main/SHA256SUMS.txt
- README en chino: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt/blob/main/README.zh-CN.md
- Sitio del autor: https://sc117.org
