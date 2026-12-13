# trimaster83/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF modificada del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta version concreta la publica el usuario trimaster83 (referenciado en la model card como SC117) y aplica una tecnica de "abliteracion" sobre las proyecciones de escritura del flujo residual en las capas intermedias L8-L33, con el objetivo de eliminar los mecanismos de rechazo aprendidos durante el alineamiento. El resultado es una variante "uncensored" orientada a red-teaming y generacion sin restricciones.

El modelo base combina 35B parametros totales con 3B activos por token (arquitectura MoE), e incorpora componentes adicionales como vision, prediccion multi-token (MTP) y un mecanismo PLE de n-gramas por capa de 20.5B. La cuantizacion se ha realizado con el formato dinamico de Unsloth (UD) usando su imatrix oficial, manteniendo los tipos GGML originales por capa. Segun la model card, 834 de los 912 tensores permanecen byte-identicos al modelo oficial, y solo 78 tensores han sido modificados.

La relevancia de esta ficha radica en documentar una practica creciente en el ecosistema open source: la publicacion de variantes abliteradas de modelos grandes para investigacion de seguridad, evaluacion de sesgos y pruebas de robustez. Es importante senalar que el autor del modelo base es Qwen, mientras que esta version es un derivado no oficial publicado por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, MTP y PLE de n-gramas por capa |
| Parametros totales | 35B (34.531.328 segun safetensors del repo) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (tag "long-context" sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinamico Unsloth (UD), 9 tiers; GSQ-RCO 12-16G y NVFP4 disponibles en repos hermanos |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 272.4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 3B. Incorpora tres componentes adicionales: un modulo de vision (pipeline image-text-to-text), prediccion multi-token (MTP) para decodificacion especulativa, y un mecanismo PLE de n-gramas por capa de 20.5B parametros que actua como memoria de contexto extendida. El contexto se describe como "long-context" en los tags, aunque no se especifica la cifra exacta.

Esta version concreta aplica abliteracion sobre 78 proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas x 3 escritores), partiendo de BF16 sin perdida y recuantizando con la imatrix oficial de Unsloth a los tipos GGML originales por capa. Segun la model card, los 834 tensores restantes (incluido el PLE de la Shard-2 y los pesos MTP) permanecen byte-identicos al modelo oficial, verificado mediante auditoria blake2b. El autor reporta una sincronizacion de pesos MTP con el modelo oficial Qwen (commit e45bb952) sin delta de tamano. No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun los tags del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Generacion de codigo y matematicas, capacidades habituales en la familia Qwen.
- Soporte de contexto largo (tag "long-context", sin cifra publicada).
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante MTP (prediccion multi-token).
- Al estar abliterado, responde sin los rechazos tipicos del modelo alineado, lo que lo hace util para red-teaming.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (el modelo base Qwen suele soportarlo, pero no se documenta aqui).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo alineado rechazaria, lo que facilita la identificacion de fallos en filtros y clasificadores de contenido en pipelines de moderacion.
- Investigacion sobre alineamiento y abliteracion: comparar las respuestas del modelo abliterado con las del oficial permite medir que comportamientos dependen de las proyecciones del flujo residual en L8-L33.
- Pruebas de robustez de sistemas de moderacion: generar grandes volumenes de texto no filtrado para estresar clasificadores y detectar falsos negativos.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas sensibles donde el modelo alineado introduce rechazos no deseados.
- Analisis de sesgos: al eliminar la capa de rechazo, se pueden estudiar sesgos latentes del modelo base que quedaban enmascarados por el alineamiento.
- Despliegue local con llama.cpp: gracias al formato GGUF y a los 3B parametros activos, cabe en equipos de consumo para experimentacion offline.
- Evaluacion comparativa de cuantizaciones: los 9 tiers UD permiten medir la degradacion de calidad segun el nivel de cuantizacion en tareas de razonamiento y generacion multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del tier GGUF elegido; el repo completo ocupa 272.4 GB, pero al ser MoE con 3B activos los tiers bajos pueden caber en GPU de consumo. No se especifican cifras por tier en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por tamano, los tiers altos requieren A100/H100 o multiples GPU, mientras que los tiers bajos podrian ejecutarse en RTX 4090 o similares.
- Cabe en consumer GPU: probablemente en tiers bajos, pero sin confirmacion en la model card.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | 3B | no disponible | Apache 2.0 | Variante abliterada, GGUF UD |
| Qwen/Qwen4-35B-A3B (oficial) | 35B | 3B | no disponible | Apache 2.0 | Modelo base alineado, con rechazos |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | Apache 2.0 | Cuantizacion GGUF oficial de Unsloth |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B | 3B | no disponible | Apache 2.0 | Variante abliterada en 12-16G, repo hermano |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del alineamiento, por lo que el modelo puede generar contenido danino, ofensivo o ilegal; no es apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en temas donde el modelo alineado activaba mecanismos de cautela.
- Idiomas limitados a ingles y chino; el castellano no esta oficialmente soportado.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base (Qwen) no respalda esta variante derivada; conviene revisar las condiciones de uso del modelo original.
- No se documentan datos de benchmarks, por lo que no hay evidencia publicada del impacto de la abliteracion en calidad o seguridad.
- El repo es muy grande (272.4 GB) y la descarga completa puede ser costosa; conviene seleccionar un tier concreto.
- La model card esta redactada por un tercero y contiene afirmaciones de auditoria (blake2b, byte-identico) que no han sido verificadas de forma independiente en esta ficha.
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/trimaster83/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
