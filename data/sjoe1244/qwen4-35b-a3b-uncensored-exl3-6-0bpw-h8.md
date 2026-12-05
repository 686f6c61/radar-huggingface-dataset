# sjoe1244/Qwen4-35B-A3B-Uncensored-exl3-6.0bpw-h8

## Resumen

Qwen4-35B-A3B-Uncensored-exl3-6.0bpw-h8 es una cuantizacion EXL3 realizada por sjoe1244 sobre la version abliterated (sin rechazos) del modelo Qwen4-35B-A3B de Alibaba. El modelo base original es un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales (entrada de imagen y texto), y esta variante concreta elimina los mecanismos de rechazo del modelo original mediante la tecnica de abliteration, aplicada por el usuario OpenUncensored.

La cuantizacion emplea ExLlamaV3 1.7.0 con un esquema mixto de precisiones: 6.0 bits por peso (bpw) en el decoder MoE, 8 bpw en la cabeza de salida (`lm_head`) y 4 bpw en el codificador de vision. Se ha eliminado intencionadamente la cabeza MTP (Multi-Token Prediction) del modelo original, ya que tras la eliminacion de rechazos genera borradores de baja calidad. Se conserva la tabla de embeddings n-gram de K=6 original (15,7 GB) que el modelo usa como componente auxiliar.

Es relevante para desarrolladores que necesitan desplegar un modelo MoE multimodal de gran contexto en hardware de consumo (una unica RTX 5090 de 32 GB) sin filtros de seguridad integrados, aceptando la responsabilidad legal y etica que ello implica. El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que es una publicacion muy reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con vision encoder y tabla de embeddings n-gram K=6 |
| Parametros totales | 14.068.576.000 (reportado en safetensors; el nombre del modelo indica 35B-A3B, discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens en el modelo base; en esta cuantizacion carga hasta 196.608 tokens en 32 GB de VRAM (262.144 no cabe) |
| Tipos de cuantizacion | EXL3: 6.0 bpw decoder, 8 bpw lm_head, 4 bpw vision, codebook mul1, escalas automaticas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidad de entrada multimodal (texto e imagen), pipeline `image-text-to-text`. Incluye componentes especificos de la familia Qwen4: una cabeza MTP (Multi-Token Prediction) para decodificacion especulativa, un codificador de vision y una tabla de embeddings n-gram de K=6 almacenada como `ngram_embedding.safetensors` (15,7 GB). El tokenizer original de Qwen4 requiere `trust_remote_code` porque incluye un codificador de chat en Python; esta cuantizacion incluye ficheros `tokenizer-compat` para cargadores basados en Jinja.

Sobre el entrenamiento original no se aporta informacion en la model card (numero de tokens, composicion del dataset, RLHF/DPO). La unica transformacion documentada es la abliteration aplicada por OpenUncensored para eliminar los rechazos, seguida de la cuantizacion EXL3 con calibracion de 250 filas x 2048 columnas. La cabeza MTP fue descartada en la conversion porque, segun el autor, tras la eliminacion de rechazos genera borradores de baja calidad; exllamav3 ofrece `util/convert_mtp.py` para reanadirla a posteriori. Los tensores de embedding por capa se verificaron identicos al modelo original (137/137), por lo que se reutiliza la tabla n-gram stock.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activado por defecto (razonamiento breve antes de la respuesta).
- Entrada de imagenes (vision, image-text-to-text) con codificador cuantizado a 4 bpw.
- Aritmetica y resolucion de preguntas con trampa (verificado en las pruebas del autor).
- Prosa corta y generacion de texto general.
- Sin filtros de seguridad integrados (abliterated): puede producir contenido sensible o inapropiado.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Decodificacion especulativa via MTP: no disponible en esta cuantizacion (cabeza eliminada).

## Casos de uso

- Despliegue local en una unica GPU de consumo: el modelo cabe en una RTX 5090 de 32 GB con contexto de 131.072 tokens (unos 30,6 GB de VRAM), lo que permite ejecutar un MoE multimodal de gran contexto en una workstation personal sin cluster.
- Procesamiento de documentos largos con imagenes: la ventana de hasta 196.608 tokens y la entrada de vision permiten analizar informes, PDFs escaneados o capturas junto con texto extenso en una sola pasada.
- Generacion creativa sin restricciones de contenido: para investigacion sobre alineacion, red teaming o generacion de ficcion adulta donde los filtros del modelo original resultan un obstaculo (con las advertencias legales correspondientes).
- Analisis de imagenes tecnicas: el codificador de vision a 4 bpw permite describir diagramas, graficos o capturas de pantalla en flujos de documentacion tecnica.
- Servicio de inferencia con TabbyAPI: integracion en un endpoint OpenAI-compatible mediante TabbyAPI (commit `5a9afb1` o posterior) con `ngram_ram: true` para evitar lecturas de disco por token.
- Prototipado de asistentes conversacionales de contexto largo: gracias al modo thinking y a la ventana extendida, adecuado para asistentes que mantienen historiales extensos de conversacion.
- Investigacion sobre abliteration: comparar el comportamiento del modelo original frente a la version sin rechazos en tareas de seguridad y evaluacion de sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones de VRAM y velocidad en una RTX 5090 (32 GB) con TabbyAPI `5a9afb1` y exllamav3 1.7.0:

| Contexto | VRAM usada | Resultado |
|---|---|---|
| 131.072 tokens | ~30,6 GB | Carga, ~195 tokens/s de generacion |
| 196.608 tokens | ~31,4 GB | Carga |
| 262.144 tokens | no disponible | No cabe en 32 GB |

## Requisitos de hardware

- VRAM estimada: ~30,6 GB para contexto de 131.072 tokens; ~31,4 GB para 196.608 tokens; 262.144 tokens no cabe en 32 GB.
- GPU recomendadas: una RTX 5090 (32 GB) es el minimo verificado por el autor; GPUs con 48 GB o mas (A6000, L40S, A100 80 GB, H100) permitirian contexto completo y mayor margen.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en GPUs de 24 GB (RTX 4090, 3090) no cabe con el contexto probado y requeriria reducir `max_seq_len`.
- Opciones de despliegue: TabbyAPI con exllamav3 1.7.0 o superior (unica via soportada por el formato EXL3); llama.cpp, Ollama, vLLM y TGI no soportan EXL3.
- Memoria del sistema: la tabla n-gram (15,7 GB) se carga en RAM del sistema con `ngram_ram: true` (unos 16 GB), nunca en VRAM.
- Rendimiento medido: ~195 tokens/s de generacion en RTX 5090 con contexto de 131.072 tokens y decodificacion especulativa desactivada.
- Configuracion de referencia: `cache_mode: "8,6"`, `vision: true`, `ngram_ram: true`, `draft_mode: disabled`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-exl3-6.0bpw-h8 (este) | 14.068.576.000 reportados | 262.144 (196.608 en 32 GB) | Apache 2.0 | Hugging Face, EXL3 | Cuantizacion 6 bpw, sin MTP, abliterated |
| Qwen/Qwen4-35B-A3B (original) | no disponible | 262.144 | Apache 2.0 | Hugging Face | Modelo base con filtros de seguridad y MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | no disponible | 262.144 | Apache 2.0 | Hugging Face | Version abliterated en BF16, sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Filtros de seguridad eliminados: la abliteration suprime los rechazos, por lo que el modelo puede generar contenido sensible, ofensivo o inapropiado; la responsabilidad de uso recae en el operador.
- Discrepancia de parametros: el nombre indica 35B-A3B pero safetensors reporta 14.068.576.000 parametros; no se aclara en la model card si se refiere a parametros totales del MoE o a otra metrica.
- Sin validacion comunitaria: 0 descargas y 0 likes; no hay evidencia externa de calidad o estabilidad.
- Cabeza MTP eliminada: no hay decodificacion especulativa integrada; el rendimiento medido (~195 tokens/s) es sin draft.
- Contexto limitado en 32 GB: 262.144 tokens no caben en una RTX 5090; hay que reducir `max_seq_len`.
- Dependencia estricta de versiones: requiere exllamav3 1.7.0+ y TabbyAPI `main` desde 2026-12-04 (commit `5a9afb1`); versiones anteriores no cargaran el modelo.
- Tokenizer no estandar: el tokenizer original requiere `trust_remote_code`; para cargadores Jinja hay que usar los ficheros `tokenizer-compat` incluidos.
- RAM del sistema: `ngram_ram: true` consume unos 16 GB de RAM; sin el, las lecturas de disco por token degradan la latencia.
- Idiomas y benchmarks no documentados: no hay informacion sobre cobertura linguistica ni resultados de evaluacion estandar.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de OpenUncensored sobre contenido sensible siguen aplicando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sjoe1244/Qwen4-35B-A3B-Uncensored-exl3-6.0bpw-h8
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- README del tokenizer (incluido en el repo): README-tokenizer.md
