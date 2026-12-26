# Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD es un contenedor cuantizado de terceros del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Pearcenator. El modelo original es un transformer MoE de 763.000 millones de parametros totales con aproximadamente 32.000 millones activos, 40 capas con atencion MLA dispersa YOCO-RCO, 384 expertos, una capa Engram PLE de 2 niveles, un drafter de bloques DSpark de 3 etapas y una torre de vision ViT nativa de 32 capas. El contenedor esta empaquetado en formato `.rad` para el motor de inferencia Radiance (C++/HIP) sobre GPU AMD RDNA4 (gfx1201).

La relevancia de este repositorio reside en que demuestra inferencia de un modelo de 763B en 4 GPU de consumo profesional (AMD Radeon AI PRO R9700 de 32 GB) mediante cuantizacion multi-tasa IQR-V4 (`u4`/`u3`/`u2`), MLA rotado en INT8 y decodificacion especulativa acoplada. El autor reporta 115,7 tok/s de decodificacion ponderada y 122 ms de latencia p50 al primer token en el release gate del 16 de diciembre de 2026.

La model card indica explicitamente que este contenedor V1 es legacy y recomienda migrar al contenedor V2 (`Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD`), de 236,09 GiB, con 121,2 tok/s en modo 20-pass y 7.441,0 tok/s de prefill a 64K. El repositorio ocupa 270,5 GB y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA dispersa YOCO-RCO, 40 capas, capa Engram PLE de 2 niveles, drafter DSpark de 3 etapas y torre ViT de 32 capas |
| Parametros totales | 763.000 millones (modelo base) |
| Parametros activos | Aproximadamente 32.000 millones |
| Longitud de contexto | 400.000 tokens (preset TP4 / 256 GiB RAM); 131.072 tokens en presets con 128-192 GiB de RAM; 65.536 y 32.768 tokens en presets mas reducidos |
| Tipos de cuantizacion | IQR-V4 multi-tasa (`u4`/`u3`/`u2`), MLA rotado en INT8, GPTQ; contenedor V2 a 1,83 bpw |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propio del motor Radiance); tamano del repo 270,5 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina 40 capas de atencion MLA (Multi-head Latent Attention) dispersa con diseno YOCO-RCO (You Only Cache Once con atencion de contexto recurrente), una capa Engram PLE que incorpora memoria de conocimiento adicional y un MoE de 384 expertos con enrutamiento disperso. Sobre esa base, el repositorio anade dos componentes: un drafter de bloques DSpark de 3 etapas acoplado al modelo principal para decodificacion especulativa, y una torre de vision ViT nativa de 32 capas que habilita el pipeline image-text-to-text.

El contenedor emplea cuantizacion multi-tasa IQR-V4 en la que distintas partes del modelo usan precisiones `u4`, `u3` o `u2` segun su sensibilidad, complementada con MLA rotado en INT8 y GPTQ. La puerta KLD se mide contra el contenedor IQR-V4 de las olas 0-2, no contra el modelo nativo. La model card no detalla el dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO sobre el modelo base; todos esos datos proceden del modelo original de DeepSeek y no se incluyen en este repositorio.

## Capacidades

- Generacion de texto en modo chat con plantilla `deepseek41-1214-minja.jinja` que soporta `reasoning_effort` con valores `max` y `xhigh`.
- Razonamiento en modo thinking controlado por la plantilla, con etiquetas think en la salida.
- Generacion y edicion de codigo, con la model card enmarcandolo en tareas de file editing y code.
- Razonamiento matematico, con rendimiento reportado en el perfil `math`.
- Procesamiento de vision mediante torre ViT nativa de 32 capas (pipeline image-text-to-text).
- Decodificacion especulativa acoplada (drafter DSpark de 3 etapas, cinco tokens propuestos por paso).
- Contexto largo de hasta 400.000 tokens en el preset TP4 con 256 GiB de RAM host.
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling y funcion calling: no confirmado en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 400.000 tokens de ventana, el modelo puede ingerir libros tecnicos completos o repositorios enteros y responder preguntas sobre ellos sin trocear la entrada. El prefill medido a 64K es de 3.926 tok/s en el preset TP4 de esta ficha.
- Revision de codigo en pipelines CI/CD: el modelo genera codigo y edita ficheros (139,3 tok/s reportados en la tarea de file editing en el build de 15 de diciembre), lo que lo hace util para revisiones automatizadas en repositorios grandes.
- Atencion al cliente con vision: la torre ViT permite al modelo analizar capturas, recibos o formularios adjuntos en conversaciones de soporte, con la longitud de contexto necesaria para mantener un historial largo.
- Asistente de investigacion multi-turno: los tiempos de turno de seguimiento reportados (2,06-2,79 s en el preset TP4) permiten conversaciones interactivas sobre contextos de hasta 26.000 tokens.
- Extraccion estructurada a JSON: el perfil JSON reporta 139,3 tok/s en el build de diciembre, adecuado para tareas de extraccion de datos sobre formularios o documentos escaneados tratados por la torre de vision.
- Resumen y destilacion de informacion: la tarea de summarization reporta 109,9 tok/s; con el contexto de 400.000 tokens se pueden resumir corpus completos en una sola pasada.
- Despliegue en infraestructura AMD no-NVIDIA: el contenedor permite aprovechar GPU RDNA4 en entornos donde CUDA no esta disponible, usando el motor Radiance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card aporta unicamente cifras de inferencia del propio contenedor:

| Metrica | Valor medido (preset TP4 / 256 GiB RAM, 4 x R9700) |
|---|---|
| Decodificacion ponderada single-stream | 115,7 tok/s |
| Time to first token (p50) | 122 ms |
| Prefill en frio a 16K | 3.558 tok/s (prompt de 11.834 tokens) |
| Prefill en frio a 32K | 4.151 tok/s (prompt de 23.613 tokens) |
| Prefill en frio a 64K | 3.894 tok/s (prompt de 47.056 tokens) |
| Paso mediate decode+verify (build anterior) | 23,80 ms, 2,29 tok/step aceptados (DSpark de 5 tokens) |

| Tarea (build 15 dic 2026) | tok/s |
|---|---|
| JSON | 139,3 |
| File editing | 130,7 |
| Summarization | 109,9 |
| Math | 101,5 |
| Code | 100,7 |
| Reasoning | 81,1 |

| Preset | Contexto | Code tok/s | Prose tok/s | Reasoning tok/s | Prefill 16K |
|---|---:|---:|---:|---:|---:|
| TP4 / 256 GiB | 400.000 | 115,7 | — | — | 3.926 |
| TP4 / 192 GiB | 131.072 | 141,2 | 65,6 | 135,4 | 4.869 |
| TP4 / 128 GiB | 131.072 | 139,5 | 65,6 | 135,9 | 4.571 |
| TP3 / 256 GiB | 262.144 | 106,4 | 49,8 | 101,8 | 2.972 |

## Requisitos de hardware

- VRAM: 4 GPU de 32 GB (128 GiB total) como minimo para el contenedor de 251,94 GiB con el reparto de expertos en RAM host; el contenedor V2 ocupa 236,09 GiB con 9,51 GiB/card de KV en cache.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GB (RDNA4, gfx1201), cuatro unidades en configuracion tensor-parallel TP4. La model card recoge tambien presets medidos con TP3 (mas rapido con TP4 en todos los perfiles).
- GPU de consumo: no cabe en una GPU de consumo individual; requiere al menos cuatro tarjetas de 32 GB y un pool de RAM host de 64-256 GiB segun el preset.
- RAM host: entre 64 GiB (contexto 32.768) y 256 GiB (contexto 400.000).
- Despliegue: exclusivamente motor Radiance (C++/HIP) con el repositorio Pearcenator/RadianceTP4-Lab (main, PR #52 o superior). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 122 ms p50 al primer token; tiempos de turno de seguimiento de 2,06-4,46 s segun preset y tamano de contexto.
- Throughput: 115,7 tok/s ponderado en TP4/256, hasta 141,2 tok/s en TP4/192; el contenedor V2 reporta 121,2 tok/s y 7.441,0 tok/s de prefill a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (V1) | 763B totales / ~32B activos | Hasta 400.000 | MIT | `.rad` (Radiance) | 1.828 descargas, 13 likes |
| Contenedor V2 del mismo autor | 763B totales / ~32B activos | Hasta 400.000 | MIT | `.rad` (Radiance) | Recomendado por el autor, 236,09 GiB |
| Modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 | 763B totales / ~32B activos | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face oficial |

No hay datos de comparativas de rendimiento contra otros modelos cuantizados o de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Contenedor legacy: la model card recomienda explicitamente usar el contenedor V2 en lugar de este.
- Requiere un motor de inferencia especifico (Radiance) y GPU AMD RDNA4; no es portable a NVIDIA sin conversiones no documentadas.
- La puerta KLD se mide contra el contenedor IQR-V4 de las olas 0-2, no contra el modelo nativo, por lo que no se garantiza fidelidad al modelo original de DeepSeek en todos los dominios.
- Dependencias fragiles: la model card exige el commit `main` de RadianceTP4-Lab (PR #52 o superior) y re-descargar la plantilla `deepseek41-1214-minja.jinja` para corregir errores de `reasoning_effort` y de comparaciones encadenadas.
- Reproducibilidad: la cifra de 115,7 tok/s exige activar la linea `expert-profile` en el fichero de configuracion; sin ella el rendimiento no se reproduce.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado en este contenedor.
- Riesgo de alucinacion inherente a modelos de esta familia; no se aportan tasas de error medidas en la informacion disponible.
- Licencia MIT: uso comercial permitido, pero la licencia del modelo base y de los componentes del motor Radiance deben verificarse por separado (no disponible en esta ficha).
- Tamano del repositorio (270,5 GB) y requisitos de RAM host (hasta 256 GiB) lo hacen inviable en estaciones de trabajo convencionales.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD
- Contenedor V2 recomendado: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Repositorio RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Repositorio RadianceDeepSeek41 (presets): https://github.com/Pearcenator/RadianceDeepSeek41
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
