# tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit

## Resumen
Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit es una conversion a formato MLX en cuantizacion de 8 bits del modelo multimodal OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED, realizada por el usuario tuhoiisa con la libreria mlx-vlm. El modelo base es una variante "obliterated" (sin censura o con el alineamiento de seguridad retirado) de Muse-Glimmer 1.5, orientada a tareas de vision, video, agentes, programacion y conversacion.

La ficha corresponde a una cuantizacion para Apple Silicon: el language model se cuantiza a 8 bits de forma afin con group_size=64, mientras que el encoder de vision y el proyector se mantienen en BF16 dentro del mismo checkpoint. El repositorio ocupa 33.5 GB y los pesos suman aproximadamente 31.2 GiB repartidos en 7 shards safetensors. El pipeline declarado es image-text-to-text y los idiomas indicados son ingles y multilingue.

Su relevancia actual es acotada: se trata de una conversion derivada de un modelo base de terceros, publicada el 23 de diciembre de 2026, sin descargas ni likes en el momento de la consulta. Resulta util unicamente para usuarios de macOS y Apple Silicon que quieran ejecutar el modelo base en LM Studio, oMLX o mlx-vlm sin convertir los pesos ellos mismos. La arquitectura interna del modelo base no se describe en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; tipo de transformer no especificado) |
| Parametros totales | El nombre indica 30B; recuento de parametros no verificado y no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64) para el language model; vision encoder y projector en BF16 |
| Idiomas soportados | Ingles (en) y multilingue (sin listado de idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, 7 shards); no requiere fichero mmproj separado |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base Muse-Glimmer 1.5 30B. Lo unico que se puede confirmar es que se trata de un modelo multimodal con pipeline image-text-to-text que acepta imagenes y texto como entrada, y que las etiquetas del autor mencionan soporte de video, capacidades agenticas, programacion y roleplay. No se indican si es un transformer denso o MoE, ni detalles de layers, atencion o innovaciones tecnicas concretas.

Tampoco hay datos sobre el entrenamiento: no se especifica el numero de tokens, la composicion del dataset, si hubo RLHF o DPO, ni el proceso de "obliteration" que da nombre a la variante sin censura. La conversion a MLX 8-bit la realiza tuhoiisa con mlx-vlm, manteniendo el encoder de vision en BF16 y cuantizando el language model de forma affine con group_size=64. El modelo base declara licencia Apache 2.0.

## Capacidades
- Generacion de texto conversacional y multimodal image-text-to-text (entrada de imagen y texto).
- Procesamiento de vision y, segun las etiquetas del autor, tambien video.
- Capacidades orientadas a agentes y flujos multi-paso (etiqueta "agentic"), sin detalles de tool calling o function calling.
- Generacion de codigo (etiqueta "coding").
- Roleplay y conversacion sin censura (etiquetas "uncensored", "roleplay", "rp").
- Soporte multilingue declarado, sin listado de idiomas.
- Ejecucion nativa en Apple Silicon mediante MLX, mlx-vlm, LM Studio y oMLX.
- No se documentan modo de razonamiento, audio ni capacidades de tool calling en la informacion proporcionada.

## Casos de uso
- Inferencia local en Mac: usuarios con Apple Silicon y 48-64 GB de memoria unificada pueden ejecutar el modelo con mlx-vlm o LM Studio sin GPU dedicada, aprovechando el checkpoint 8-bit ya convertido.
- Asistentes conversacionales sin filtro de seguridad: la variante "obliterated" esta pensada para roleplay y conversacion sin censura, por lo que encaja en proyectos creativos o de investigacion sobre conducta de modelos sin las restricciones habituales.
- Analisis de imagenes y video con descripcion en lenguaje natural: el encoder de vision en BF16 permite tareas de image-text-to-text en local, siempre que se disponga de memoria suficiente.
- Generacion de codigo asistida: la etiqueta "coding" sugiere uso en tareas de autocompletado o explicacion de codigo, aunque no se documenta soporte de tool calling.
- Prototipado de agentes en entorno local: las etiquetas "agentic" y "conversational" permiten experimentar con flujos multi-paso en Mac antes de escalar a hardware mayor.
- Evaluacion comparativa de cuantizaciones: el autor ofrece versiones de 4, 6 y 8 bits del mismo modelo, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Memoria unificada recomendada: 48 GB o mas; el autor recomienda 64 GB o mas para contextos largos.
- Tamanos de los pesos por cuantizacion: 8-bit (~31.2 GiB), 6-bit (~24.7 GiB) y 4-bit (~18.2 GiB), todos en formato MLX.
- No se indica compatibilidad con GPU NVIDIA ni con consumer GPU de otras marcas; el serializado MLX esta orientado a Apple Silicon.
- Opciones de despliegue documentadas: mlx-vlm (CLI y API), LM Studio (MLX) y oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit (este) | 30B (segun nombre, sin verificar) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Conversion MLX 8-bit, vision en BF16 |
| Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit | 30B (segun nombre, sin verificar) | No disponible | Apache 2.0 | Hugging Face (autor) | ~24.7 GiB, misma base, menos memoria |
| Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit | 30B (segun nombre, sin verificar) | No disponible | Apache 2.0 | Hugging Face (autor) | ~18.2 GiB, misma base, menor huella |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED (base) | 30B (segun nombre, sin verificar) | No disponible | Apache 2.0 | Hugging Face (autor original) | Pesos base en BF16; no es formato MLX |

No se dispone de informacion sobre modelos de terceros comparables en la misma categoria o tamano.

## Limitaciones y advertencias
- Es una cuantizacion de 8 bits: la calidad puede degradarse ligeramente frente al modelo base en BF16, especialmente en tareas de razonamiento o vision finas.
- La variante "obliterated" retira el alineamiento de seguridad; el riesgo de generar contenido inapropiado, sesgado o danino es mayor y no se documenta ningun mecanismo de mitigacion.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- El recuento de parametros y la longitud de contexto no estan verificados ni documentados.
- La lista de idiomas no se detalla; el modelo declara ingles y multilingue, pero el rendimiento en castellano es desconocido.
- La licencia Apache 2.0 del modelo base y de la conversion permite uso comercial, pero conviene verificar obligaciones de atribucion y las condiciones del modelo base original.
- Solo es ejecutable en Apple Silicon con MLX; no sirve para entornos NVIDIA o servidores Linux con GPU.
- La miniatura del repo (33.5 GB) y la salida de lm Studio/oMLX no se han validado por terceros; el modelo tiene 0 descargas al momento de la consulta.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Cuantizacion 4-bit: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
- Libreria mlx-vlm: no se proporciona enlace en la informacion disponible.
