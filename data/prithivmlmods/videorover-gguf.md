# prithivMLmods/VideoRover-GGUF

## Resumen

VideoRover-GGUF es la version cuantizada en formato GGUF de VideoRover, un agente de razonamiento sobre video de mundo abierto de aproximadamente 8B parametros (9B contando el codificador de vision), presentado en agosto de 2026 en el articulo arXiv:2608.23329. El modelo original lo desarrolla Kling-Keye-Official y esta afinado a partir de Qwen/Qwen3-VL-8B-Instruct sobre el conjunto de datos SFT y RL de Kling-Keye-Official/VideoRover. Esta ficha cubre la redistribucion GGUF publicada por prithivMLmods el 20 de diciembre de 2026.

La propuesta tecnica de VideoRover es unificar "Thinking-with-Videos" y "Deep Research" en un unico estado de investigacion compartido: el modelo coordina de forma adaptativa recortes de video, busqueda de texto e imagen y navegacion web para reunir evidencia visual localizada y conocimiento externo antes de sintetizar la respuesta final. Se publica junto con su dataset de entrenamiento y la suite de evaluacion VideoRover-Bench bajo licencia MIT, orientado a respuesta de preguntas sobre video en mundo abierto y a pipelines de investigacion multimodal con agentes.

El repositorio GGUF ocupa 83,3 GB e incluye cuantizaciones desde Q2_K (3,28 GB) hasta BF16 (16,4 GB), ademas de ficheros de proyeccion multimodal (mmproj) para las capacidades de vision y video en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL, tag `qwen3_vl`) con codificador de vision y proyeccion multimodal |
| Parametros totales | 8.190.735.360 (~8,19B en pesos; ~9B incluyendo el codificador de vision segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q4_K_M, Q4_K_S, Q4_1, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyeccion multimodal en bf16, f16 y q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa safetensors via transformers |

## Arquitectura y entrenamiento

VideoRover parte de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal con codificador de vision, y se afina sobre el dataset de SFT y RL de Kling-Keye-Official/VideoRover. La model card indica que el entrenamiento combina aprendizaje supervisado (SFT) y aprendizaje por refuerzo (RL), aunque no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas concretas como DPO o RLHF.

La innovacion principal es el bucle agente de investigacion: el modelo mantiene un estado de investigacion compartido entre el razonamiento sobre el video (recorte adaptativo de fotogramas o segmentos) y la busqueda externa (texto, imagen y navegacion web), de modo que decide que evidencia necesita antes de responder. El repositorio GGUF anade los ficheros `mmproj` (bf16, f16 y q8_0) necesarios para que llama.cpp procese las entradas de vision y video junto con los pesos del LLM.

## Capacidades

- Razonamiento sobre video en mundo abierto: respuesta de preguntas sobre contenido de video con evidencia visual localizada.
- Recorte adaptativo de video: seleccion de segmentos o fotogramas relevantes como parte del proceso de razonamiento.
- Busqueda externa: busqueda de texto e imagen y navegacion web para complementar la evidencia visual.
- Razonamiento agente multi-paso: coordinacion de varias herramientas dentro de un estado de investigacion compartido antes de la respuesta final.
- Modo "thinking" sobre video: la model card describe "Thinking-with-Videos" como capacidad central (etiquetas think en el chat template del modelo base).
- Procesamiento multimodal video-texto-a-texto (pipeline `video-text-to-text`).
- Generacion de texto conversacional en ingles.
- Compatible con llama.cpp (`llama-cli`, `llama-server`) y con text-generation-inference segun los tags del repositorio.

## Casos de uso

- Analisis de grabaciones de vigilancia o trafico: el modelo puede localizar el segmento relevante de un video largo mediante recorte adaptativo y responder preguntas concretas sobre eventos, vehiculos o personas, apoyandose en busqueda web si necesita contexto externo.
- Verificacion de contenidos virales: dado un clip, el agente busca en la web el origen o cobertura del evento y contrasta la evidencia visual con fuentes externas antes de emitir una conclusion.
- Asistencia a investigacion academica sobre video: extraccion de evidencia visual de grabaciones de experimentos o entrevistas combinada con busqueda bibliografica y de imagenes para responder preguntas de investigacion.
- Soporte a catalogacion y archivo audiovisual: generacion de descripciones y respuestas sobre material de archivo, con la ventaja de que el bucle de recorte permite inspeccionar solo los tramos relevantes en lugar de procesar el video completo.
- Educacion y e-learning: tutoria sobre videos didacticos, respondiendo preguntas del alumno y ampliando con busquedas web cuando el contenido del video no basta.
- Pipelines de analisis de producto y UX: revision de grabaciones de sesiones de usuario o demos de producto para responder preguntas de evaluacion, con despliegue local via llama.cpp en infraestructura propia.
- Moderacion y revision de contenido audiovisual: clasificacion y justificacion de clips con evidencia visual citada, integrable en flujos de revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la suite VideoRover-Bench como acompanante del modelo, pero no incluye cifras de evaluacion en el repositorio GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + proyeccion multimodal + overhead de contexto): Q2_K ~3,3 GB + 0,75 GB de mmproj q8_0; Q4_K_M ~5,0 GB + 0,75 GB; Q5_K_M ~5,9 GB + 1,16 GB; Q6_K ~6,7 GB + 1,16 GB; Q8_0 ~8,7 GB + 1,16 GB; BF16 ~16,4 GB + 1,16 GB. A estas cifras hay que sumar la KV cache del contexto y los tensores de vision del video procesado.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y contextos largos de video; L40S o RTX 6000 Ada para Q8_0/Q6_K con margen; RTX 4090 (24 GB) para Q8_0, Q6_K o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizaciones Q3_K_M a Q5_K_M (la proyeccion mmproj anade ~0,75-1,16 GB); en 6-8 GB solo con Q2_K o Q3_K_S y contextos cortos. En CPU es viable con Q4_K_M o inferiores, con latencia alta.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con `--mmproj` apuntando al fichero de proyeccion; Ollama y otros frontales basados en llama.cpp; text-generation-inference aparece en los tags del repo, aunque el formato GGUF apunta a llama.cpp como via principal. El modelo base en safetensors puede servirse con transformers/vLLM.
- Latencia y throughput estimados: no disponibles. El coste dominante en este modelo es el preprocesado de fotogramas de video y las llamadas de busqueda del bucle agente, no solo la decodificacion de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoRover-GGUF (esta ficha) | ~8,19B (~9B con vision) | No disponible | Agente de razonamiento sobre video con busqueda web | MIT | GGUF en HF; base en Kling-Keye-Official/VideoRover |
| Qwen3-VL-8B-Instruct | ~8B | No disponible | VLM generalista (modelo base de VideoRover) | No disponible en la informacion | HF (Qwen) |
| VideoRover-Bench | No aplica (suite de evaluacion) | No aplica | Evaluacion de razonamiento sobre video en mundo abierto | MIT (segun model card) | Publicada junto al modelo |

La comparativa con alternativas concretas de agentes de video de mundo abierto no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es Qwen3-VL-8B-Instruct, del que VideoRover hereda la arquitectura y al que anade el bucle de investigacion con herramientas.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar con precision cargas de video largos.
- Riesgo de alucinacion en las respuestas que dependen de busqueda web: el agente puede citar o sintetizar informacion externa incorrecta, por lo que conviene verificar las fuentes en produccion.
- Las cuantizaciones Q2_K y Q3 degradan la calidad de forma notable segun la propia model card; para tareas de razonamiento se recomienda Q4_K_M o superior.
- El bucle agente depende de herramientas externas (busqueda de texto/imagen, navegacion web) cuya disponibilidad, coste y latencia condicionan el sistema completo.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla de conservar el aviso de copyright, pero el modelo base Qwen3-VL y los datasets asociados pueden tener terminos propios que deben revisarse.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta: es una redistribucion reciente y poco validada por la comunidad.
- El procesamiento de video (fotogramas, recortes y proyeccion multimodal) consume VRAM adicional no incluida en el tamano del fichero de pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/VideoRover-GGUF
- Modelo base: https://huggingface.co/Kling-Keye-Official/VideoRover
- Articulo: arXiv:2608.23329 (segun la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
