# SC117/Qwen4-35B-A3B-abliterated-Basalt

## Resumen
Qwen4-35B-A3B-abliterated-Basalt es una variante de baja censura (abliterated) de Qwen4-35B-A3B, publicada por el usuario SC117 sobre el modelo base jesdga/Qwen4-35B-A3B-Basalt. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text) con soporte de razonamiento y modo think.

La modificacion consiste en alterar de forma precisa un subconjunto de pesos para reducir los rechazos (refusals) del modelo, manteniendo la mayor capacidad original posible. El empaquetado emplea el formato propietario Basalt con cuantizacion NVFP4 y datos incluidos de PLE, vision, MTP y DFlash 2, pensado para entornos Blackwell, y con una variante MXFP8 pendiente de publicacion.

Es relevante ahora por su enorme traccion (cerca de 1,88 millones de descargas y 197 likes en menos de un mes desde su creacion el 7 de diciembre de 2026) y por cubrir un nicho concreto: red-teaming, evaluacion de seguridad y despliegue sin filtros en hardware Blackwell con cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con vision, MTP, DFlash 2 y PLE integrados en el empaquetado Basalt |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (activo); MXFP8 pendiente de publicacion; variantes GGUF publicadas por el autor (UD, GSQ-RCO) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propio de la libreria basalt, con datos PLE, vision, MTP y DFlash 2); GGUF en repositorios separados |
| Tamano del repositorio | 146,7 GB |
| Libreria | basalt |
| Modelo base | jesdga/Qwen4-35B-A3B-Basalt (finetune) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un MoE de 35B parametros totales y 3B activos, lo que reduce mucho el coste computacional por token respecto a un denso del mismo tamano. La variante Basalt anade soporte de vision (procesamiento image-text-to-text), MTP (multi-token prediction), DFlash 2 (mecanismo de decodificacion acelerada) y PLE (datos de embeddings posicionales/parametros ligeros), todo empaquetado en ficheros `.basalt` completos que incluyen estos modulos.

El ajuste realizado por SC117 es un proceso de abliteration: identificacion y modificacion quirurgica de un subconjunto de pesos responsables de los rechazos, con el objetivo de minimizar el impacto sobre el resto de capacidades. La model card menciona tecnicas de tensor-transplant y delta-patch. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF o DPO en el modelo base o en este finetune. Los tamanos de fichero se mantienen identicos a los packs Basalt superiores.

## Capacidades
- Generacion de texto y razonamiento, con soporte de modo think (etiquetas think en el modelo base).
- Entrada de imagen y texto (image-text-to-text), incluyendo descripcion y comprension visual.
- Capacidad de codigo y matematicas segun las caracteristicas del Qwen4 base (no detalladas explicitamente en la model card).
- Soporte multilingue limitado a ingles y chino.
- Modo de baja censura (uncensored) orientado a red-teaming y evaluacion de seguridad.
- Decodificacion acelerada mediante DFlash 2 y multi-token prediction (MTP).
- Compatible con tool calling y agentes segun la familia Qwen4 (no confirmado explicitamente en la informacion disponible).

## Casos de uso
- Red-teaming y evaluacion de seguridad: el modelo esta disenado para producir respuestas que los modelos alineados rechazan, lo que permite a equipos de seguridad sondeear riesgos de otro modo difíciles de elicitar mecanismos de seguridad.
- Investigacion en alineacion y abliteration: sirve como referencia experimental para comparar habilidades y rechazos frente al modelo base y cuantificar la perdida de capacidad introducida por la intervencion de pesos.
- Despliegue de asistente multimodal en hardware Blackwell: la cuantizacion NVFP4 y los datos de vision permiten inferencia image-text-to-text de un MoE de 35B con 3B activos en GPU de nueva generacion.
- Generacion de codigo y tareas tecnicas: el MoE de 3B activos ofrece coste bajo por token en pipelines de autocompletado o generacion de codigo, siempre que se verifique el comportamiento sin filtros.
- Atencion al cliente o chatbots en ingles o chino: la velocidad derivada de 3B activos y del MTP/DFlash 2 favorece latencia baja en conversaciones multi-turno.
- Pipelines de datos sinteticos y aumentacion de datasets: el modelo puede generar contenido sin las restricciones habituales para construir conjuntos de datos de entrenamiento o fuzzing.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de variantes NVFP4, GGUF UD y GSQ-RCO permite estudiar la degradacion de calidad por esquema de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- GPU Blackwell recomendadas para el formato Basalt/NVFP4 (la model card indica explicitamente que solo esta pensado para configuraciones Basalt/Blackwell).
- VRAM estimada: para un MoE de 35B totales en NVFP4, el peso completo del repositorio es de 146,7 GB; en despliegue practico conviene consultar los tamanoes de cada pack Basalt, no disponibles de forma individual en la informacion proporcionada.
- Opciones GGUF del autor (UD, GSQ-RCO, Strata, Swift) permiten despliegue con llama.cpp y Ollama segun el tamano de cuantizacion elegido, aunque las cifras concretas de VRAM por fichero no constan.
- No se confirma que quepa en GPUs de consumo tipo RTX 4090; la cuantizacion NVFP4 apunta a hardware Blackwell, mientras que las variantes GGUF facilitan uso en tarjetas consumer segun la cuantizacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | HF, NVFP4; GGUF en repos separados |
| jesdga/Qwen4-35B-A3B-Basalt (modelo base) | 35B / 3B activos | no disponible | sin benchmarks publicados | no disponible | HF |
| Qwen4-35B-A3B original | 35B / 3B activos | no disponible | no disponible en esta ficha | no disponible | HF (familia Qwen4) |

## Limitaciones y advertencias
- El modelo ha sido deliberadamente abliterated: los rechazos de seguridad se han reducido, lo que implica un mayor riesgo de generar contenido danino o inapropiado y de ser explotado para elicitar respuestas prohibidas.
- Riesgo de alucinacion y degradacion de calidad tras la intervencion de pesos; no hay benchmarks que cuantifiquen el impacto exacto.
- Soporte multilingue limitado a ingles y chino; no se confirma castellano.
- El formato Basalt y la cuantizacion NVFP4 estan restringidos a configuraciones Blackwell; no son directamente portables a otros stacks.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de alineacion debe ser tenida en cuenta en cualquier integracion en produccion: conviene una capa de moderacion.
- No disponible: longitud de contexto, datos de entrenamiento y resultados de benchmarks.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante GGUF UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GGUF GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Swift GSQ-RCO: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Documentacion tecnica: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/TECHNICAL.md
- Checksums: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/SHA256SUMS.txt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/README.zh-CN.md
