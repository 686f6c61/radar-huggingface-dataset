# tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit es una conversion cuantizada a 6 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B-OBLITERATED (publicado por OBLITERATUS), realizada por el usuario tuhoiisa para su ejecucion en Apple Silicon. El modelo base es un modelo de vision-lenguaje de 30.000 millones de parametros, derivado a su vez de una variante "uncensored" (sin los filtros de rechazo habituales) de Muse-Glimmer 1.5, con capacidad image-text-to-text, vision, video y orientacion a agentes y programacion.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue local en macOS: la cuantizacion 6-bit afin con `group_size=64` reduce el checkpoint a unos 24,7 GiB repartidos en 5 shards de safetensors, manteniendo el codificador de vision y el proyector en BF16 completo y sin necesidad de fichero `mmproj` separado. Esta pensada para equipos con 32 GB o mas de memoria unificada, lo que permite ejecutar un modelo de 30B multimodal en portatiles y equipos Mac de gama alta.

Al tratarse de una conversion derivada (relacion `quantized` respecto al base), no anade entrenamiento ni ajuste: hereda las capacidades, sesgos y limitaciones del modelo original, y su utilidad practica depende de la calidad de ese modelo base y de la fidelidad de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje (image-text-to-text); arquitectura interna del transformer no disponible |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (`group_size=64`) para el modelo de lenguaje; codificador de vision y proyector en BF16. Existen variantes 4-bit (~18,2 GiB) y 8-bit (~31,2 GiB) |
| Idiomas soportados | Ingles y multilingue (segun etiquetas; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (5 shards, ~24,7 GiB; repositorio de 26,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas) ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la composicion de esta conversion: un modelo de lenguaje de 30B cuantizado de forma afin a 6 bits con `group_size=64`, junto con un codificador de vision y un proyector mantenidos en BF16 e incluidos dentro del propio checkpoint, lo que elimina la gestion de un fichero de proyeccion multimodal aparte. La conversion se realizo con la herramienta `mlx-vlm` y el resultado se empaqueta en 5 ficheros de safetensors.

El modelo base, OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED, es una variante "uncensored" y "obliterated" de Muse-Glimmer 1.5, es decir, con las capas de rechazo o alineacion de seguridad atenuadas o eliminadas. Las etiquetas indican capacidades multimodal (imagen y video), agentic, coding, roleplay y conversacional. No hay informacion sobre innovaciones tecnicas especificas, decodificacion especulativa ni tecnicas de atencion particular en los datos proporcionados.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas (etiqueta multilingual).
- Comprension de imagen y entrada imagen-texto (pipeline image-text-to-text).
- Capacidad de vision y video segun las etiquetas del repositorio.
- Orientacion a agentes y razonamiento multi-paso (etiqueta agentic).
- Generacion de codigo (etiqueta coding).
- Roleplay y conversacion sin restricciones de rechazo (etiquetas roleplay, rp, uncensored, obliterated).
- Integracion nativa con el ecosistema MLX (`mlx-vlm`, LM Studio, oMLX) en Apple Silicon.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: ejecutar el modelo con `mlx_vlm.generate` o dentro de LM Studio para mantener conversaciones multi-turno completamente en local, sin enviar datos a servicios en la nube, aprovechando que un checkpoint de 24,7 GiB cabe en un Mac con 32 GB de memoria unificada.
- Analisis de imagenes y documentos escaneados: al aceptar entradas imagen-texto con el codificador de vision en BF16, puede describir fotografias, extraer informacion de capturas o interpretar diagramas en un flujo local.
- Generacion y revision de codigo asistida: la etiqueta coding y la orientacion agentic permiten integrarlo en editores o scripts de automatizacion para tareas de autocompletado y refactorizacion en un entorno de desarrollo de Apple Silicon.
- Desarrollo de personajes y narrativa interactiva (roleplay): al ser una variante sin filtros de rechazo, es adecuada para proyectos de ficcion, juegos de texto o guiones donde el modelo debe mantener personajes y temas sin negativas automaticas.
- Investigacion sobre alineacion y seguridad: comparar el comportamiento de una variante "uncensored" frente a modelos alineados en tareas de evaluacion de sesgos y rechazo, usando la misma interfaz MLX.
- Prototipado de agentes multimodales: emplear las etiquetas agentic y vision para construir prototipos que combinen observacion de imagenes con pasos de razonamiento encadenados, por ejemplo en tareas de automatizacion de escritorio o analisis visual asistido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la model card recomienda 32 GB o mas de memoria unificada, y 48 GB o mas para contextos largos; el checkpoint ocupa unos 24,7 GiB.
- GPU recomendadas: equipos Apple Silicon de gama alta (Mac Studio, MacBook Pro con chip M-series Max/Ultra); no aplica a GPU discretas NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Apple Silicon con 32 GB o mas de memoria unificada; el codificador de vision en BF16 incrementa el uso de memoria respecto a una cuantizacion uniforme.
- Opciones de despliegue: `mlx-vlm` (CLI y libreria), LM Studio (MLX), oMLX. No aplica vLLM, llama.cpp ni TGI, al ser formato MLX y no GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Variantes alternativas de menor y mayor huella: 4-bit (~18,2 GiB) y 8-bit (~31,2 GiB) publicadas por el mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit | 30B | no disponible | MLX safetensors, 6-bit | Apache 2.0 | Hugging Face |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | 30B | no disponible | modelo base (formato no especificado) | Apache 2.0 | Hugging Face |
| tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit | 30B | no disponible | MLX safetensors, 4-bit (~18,2 GiB) | Apache 2.0 | Hugging Face |
| tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit | 30B | no disponible | MLX safetensors, 8-bit (~31,2 GiB) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de modelos alternativos de otras familias en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Variante "uncensored" y "obliterated": el modelo base elimina o atenua las barreras de rechazo, por lo que puede producir contenido sensible, ofensivo o inapropiado sin advertencias; no se recomienda su despliegue sin moderacion adicional en entornos de cara al publico.
- Riesgo de alucinacion: al ser un modelo de lenguaje de 30B sin datos de evaluacion publicados, no hay garantias de fiabilidad en tareas factuales; conviene verificar salidas en usos criticos.
- Sesgos conocidos: no hay informacion sobre los sesgos del modelo base; las variantes sin alineacion suelen acentuar sesgos presentes en los datos de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y la lista concreta de idiomas no esta disponible (solo las etiquetas en y multilingual).
- Dependencia de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; en otros sistemas requiere conversion adicional.
- La cuantizacion a 6 bits puede introducir degradacion en tareas sensibles respecto al modelo base en BF16; el recuento de parametros no esta verificado y no debe inferirse de los pesos.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la conversion pide apoyo economico voluntario; no hay restricciones legales adicionales documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Variante 4-bit: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit
- Variante 8-bit: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
