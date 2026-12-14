# NTRanch/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-GGUF

## Resumen

Qwen3.8-27B-Heretic-JP-Roleplay-NSFW es un ajuste fino (fine-tune) del modelo Qwen3.8-27B, desarrollado por el usuario sss22213 y orientado a roleplay conversacional en japones con contenido para adultos (NSFW). El calificativo "Heretic" hace referencia a un proceso de desalineacion (abliteration o eliminacion de rechazos) que reduce las negativas del modelo ante peticiones consideradas sensibles. El modelo original se distribuye en formato GGUF gracias al trabajo de cuantizacion de mradermacher.

El repositorio que nos ocupa, publicado por NTRanch, no es un modelo nuevo sino un espejo (mirror) byte a byte del archivo Q4_K_M generado por mradermacher. Segun la model card, el archivo es identico al original (verificado por sha256 contra el hash LFS publicado) y no incorpora ninguna modificacion. La funcion de este repositorio es exclusivamente de archivo y redistribucion.

Con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y un tamano de repositorio de 16,5 GB, se trata de un modelo denso de gran tamano que requiere hardware considerable para su inferencia. La licencia declarada es Apache 2.0, si bien el contenido NSFW y la desalineacion intencionada condicionan su uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo en este repositorio); otras cuantizaciones en el repo de mradermacher |
| Idiomas soportados | No disponibles (orientado a japones segun el nombre del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que deriva de Qwen3.8-27B, un transformer denso de aproximadamente 27 mil millones de parametros. El sufijo "JP" indica un ajuste orientado al idioma japones y "Roleplay-NSFW" senala un entrenamiento especifico para conversacion de rol con contenido adulto. El termino "Heretic" sugiere la aplicacion de tecnicas de abliteration o desalineacion para reducir los rechazos del modelo ante peticiones sensibles.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. La model card del espejo no incluye ninguna descripcion del proceso de entrenamiento, limitandose a documentar la procedencia del archivo.

## Capacidades

- Generacion de texto conversacional en japones, con enfasis en roleplay multi-turno.
- Contenido NSFW y narrativa para adultos, tras el proceso de desalineacion.
- Conversacion de rol con mantenimiento de personaje y contexto (longitud de contexto no confirmada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; el foco declarado es el japones.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Roleplay conversacional en japones: el modelo esta ajustado especificamente para mantener personajes y narrativa multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento conversacional.
- Ficcion interactiva para adultos: permite generar narrativa ramificada y dialogos de personajes con tematica NSFW en japones.
- Prototipado de chatbots de personaje: util para desarrolladores que necesiten evaluar tecnicas de desalineacion y su impacto en la coherencia conversacional.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio de como el ajuste fino modifica el comportamiento de rechazo de un modelo base.
- Archivo y preservacion: este repositorio concreto cumple la funcion de espejo para re-descarga fiable del cuantizado Q4_K_M.
- Evaluacion comparativa de cuantizaciones: permite contrastar el comportamiento del Q4_K_M frente a otras cuantizaciones del mismo modelo alojadas en el repositorio de mradermacher.
- Despliegue local con llama.cpp u Ollama: al estar en GGUF, puede ejecutarse en entornos de escritorio con suficiente memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 16-17 GB solo para los pesos, mas overhead de contexto KV; en la practica se recomienda disponer de 20-24 GB.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, A100 40 GB, H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090/4090) usando Q4_K_M; en tarjetas de 16 GB requeriria cuantizaciones mas agresivas u offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requieren conversion a otros formatos o soporte GGUF especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Heretic-JP-Roleplay-NSFW (este) | ~26,9 B | No disponible | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B (base) | ~27 B | No disponible | No disponible | HF |
| Otras cuantizaciones del mismo fine-tune (mradermacher) | ~26,9 B | No disponible | Apache 2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos equivalentes documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta disenado para generar material para adultos; no es apto para todos los publicos (etiqueta not-for-all-audiences).
- Desalineacion intencionada: el proceso "Heretic" reduce los rechazos, lo que implica mayor riesgo de generar contenido danino, sesgado o inapropiado sin filtros.
- Riesgo de alucinacion: no cuantificado, pero inherente a los modelos de lenguaje de este tamano.
- Idiomas: el foco es el japones; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no confirmada; puede limitar conversaciones de rol muy largas.
- Licencia Apache 2.0 declarada, pero el uso comercial de contenido NSFW puede estar sujeto a normativa local y a las condiciones de las plataformas de despliegue.
- Este repositorio es un espejo sin modificaciones; no hay garantia de mantenimiento ni soporte por parte de NTRanch.
- El modelo base Qwen3.8-27B no esta verificado en la informacion disponible; conviene confirmar su procedencia y licencia original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW
- Repositorio GGUF upstream (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-GGUF
