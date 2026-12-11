# svdhub/ReadyArt_Wicked-Tutu-27B_LoRA

## Resumen

ReadyArt_Wicked-Tutu-27B_LoRA es un adaptador LoRA extraído mediante descomposición en valores singulares (SVD) del modelo ReadyArt/Wicked-Tutu-27B, que a su vez es un ajuste fino del modelo base Qwen/Qwen3.8-27B. Lo publica el usuario svdhub en Hugging Face bajo licencia Apache 2.0. El adaptador está pensado para reproducir el comportamiento del modelo ajustado original sin necesidad de cargar los pesos completos, reduciendo el espacio en disco a 1,3 GB.

El modelo está orientado a generación de texto en inglés con fines de roleplay explícito, contenido erótico (ERP), terror y violencia, y se etiqueta explícitamente como "unaligned" y "nsfw". No es un modelo de propósito general: su uso previsto son aplicaciones creativas y de ficción para adultos, no tareas de asistencia técnica, código o razonamiento estructurado.

La relevancia de esta ficha es acotada: se trata de un adaptador de bajo rango (rank 128) con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica más allá de la model card mínima. La información disponible sobre el proceso de entrenamiento, los datos utilizados y las capacidades reales es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen/Qwen3.8-27B; extraido por SVD a rango 128 |
| Parametros totales | no disponible (el adaptador ocupa 1,3 GB en el repositorio; los parametros del modelo base no se detallan en la informacion disponible) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.8-27B, sin especificar en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base al que se aplique) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se generó extrayendo, mediante SVD con rango 128, la diferencia entre el modelo ajustado ReadyArt/Wicked-Tutu-27B y su base Qwen/Qwen3.8-27B. Este procedimiento aproxima el ajuste fino original con matrices de bajo rango, de modo que el adaptador puede aplicarse sobre el modelo base para recuperar un comportamiento cercano al del modelo ajustado.

No se dispone de información sobre el dataset de ajuste fino, el número de tokens utilizados, la composición de los datos ni si hubo etapas de RLHF o DPO. La model card no documenta hiperparámetros de entrenamiento, método de alineación ni innovaciones técnicas más allá de la extracción SVD. Tampoco se detalla la arquitectura interna del modelo base Qwen/Qwen3.8-27B (número de capas, dimensión oculta, mecanismo de atención), por lo que cualquier dato al respecto quedaría fuera de la información proporcionada.

## Capacidades

- Generación de texto en inglés orientada a narrativa de ficción y roleplay.
- Contenido explícito para adultos: escenarios eróticos (ERP) y temática NSFW.
- Narrativa de terror y violencia, según las etiquetas declaradas por el autor.
- Comportamiento "unaligned": el ajuste busca reducir las restricciones de seguridad del modelo base en los dominios citados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Escritura de ficción para adultos: el adaptador permite generar narrativa explícita y escenas de roleplay en inglés, que es el dominio para el que fue ajustado el modelo original.
- Roleplay conversacional de personajes: útil en entornos de entretenimiento para adultos donde se requiere mantener una persona ficticia con tono consistente a lo largo de turnos.
- Narrativa de terror y suspense: las etiquetas de Horror y Violence indican que el ajuste cubre descripciones explícitas de violencia y atmósferas de terror, adecuadas para relatos de género.
- Prototipado de experiencias interactivas para adultos: desarrolladores que construyan ficción interactiva pueden aplicar el LoRA sobre Qwen/Qwen3.8-27B para obtener un tono más libre que el del modelo base.
- Investigación sobre alineación y seguridad: el adaptador sirve como ejemplo de ajuste "unaligned" para estudiar cómo un LoRA de bajo rango modifica el comportamiento de rechazo del modelo base.
- Experimentación con extracción SVD de ajustes finos: el artefacto es un caso práctico de cómo destilar un finetune completo en un adaptador de rango 128 y evaluar la fidelidad de la aproximación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende enteramente del modelo base Qwen/Qwen3.8-27B, que debe cargarse junto con el adaptador. No se dispone de cifras específicas en la información proporcionada.
- GPU recomendadas: no disponible. El requisito vendrá determinado por el tamaño y la cuantización del modelo base, no por el adaptador (1,3 GB).
- ¿Cabe en GPU de consumo? No disponible. Depende del modelo base y de la cuantización aplicada; el adaptador en sí es ligero.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con el ecosistema PEFT de Hugging Face y con frameworks que soporten carga de adaptadores LoRA (por ejemplo, transformers con PEFT). No se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svdhub/ReadyArt_Wicked-Tutu-27B_LoRA | LoRA (rango 128) sobre Qwen/Qwen3.8-27B | no disponible | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| ReadyArt/Wicked-Tutu-27B | Finetune completo del que se extrae el LoRA | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación de dependencia entre ellos.

## Limitaciones y advertencias

- Contenido explícito: el modelo está etiquetado como nsfw, explicit y not-for-all-audiences; no debe desplegarse en entornos accesibles a menores ni en productos sin control de edad.
- Comportamiento "unaligned": el ajuste busca reducir los mecanismos de rechazo del modelo base, lo que puede producir respuestas dañinas o inapropiadas fuera del contexto de ficción.
- Riesgo de alucinación: no hay documentación que lo evalúe; al ser un adaptador de roleplay, la fidelidad factual no es un objetivo del ajuste.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: apache-2.0 permite uso comercial del adaptador, pero el uso comercial de contenido explícito está sujeto a la legislación aplicable y a las políticas de las plataformas de despliegue; además, deben respetarse los términos del modelo base Qwen/Qwen3.8-27B.
- Fidelidad de la extracción SVD: al aproximar el finetune con rango 128, el comportamiento puede diferir del modelo original ReadyArt/Wicked-Tutu-27B.
- Madurez: cero descargas y cero likes, sin benchmarks ni validación externa; no se recomienda para producción sin evaluación propia.
- Falta de documentación: no se detallan datos de entrenamiento, sesgos conocidos ni limitaciones de contexto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/svdhub/ReadyArt_Wicked-Tutu-27B_LoRA
- Modelo del que se extrae el LoRA: https://hf.co/ReadyArt/Wicked-Tutu-27B
- Modelo base: https://hf.co/Qwen/Qwen3.8-27B
