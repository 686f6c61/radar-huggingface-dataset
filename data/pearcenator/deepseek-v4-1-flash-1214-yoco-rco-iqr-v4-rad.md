# Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD es una cuantizacion multirrata IQR-V4 del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Pearcenator. El modelo original es un transformer MoE de 763.000 millones de parametros totales con aproximadamente 32.000 millones activos, 40 capas con atencion MLA dispersa YOCO-RCO, 384 expertos, una capa Engram PLE de 2 capas, un borrador de bloques DSpark de 3 etapas y una torre de vision ViT nativa de 32 capas.

Esta version concreta esta empaquetada en el formato `.rad` para el motor de inferencia C++/HIP Radiance, disenado para GPUs AMD RDNA4 (`gfx1201`). Emplea cuantizacion GPTQ con modos `u4`/`u3`/`u2`, MLA rotada en INT8 y un esquema de cuantizacion acoplado de 3 etapas DSpark. El contenedor ocupa 251,94 GiB y esta pensado para ejecutarse en configuraciones multi-GPU con hasta 4 tarjetas AMD Radeon AI PRO R9700 de 32 GB y 256 GiB de RAM de sistema.

Su relevancia radica en que demuestra inferencia de un modelo MoE de gran escala con ventana de contexto de hasta 400.000 tokens sobre hardware AMD consumer/prosumer, con metricas publicadas de decodificacion de 115,7 tok/s ponderados y 122 ms de tiempo hasta el primer token en configuracion TP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA dispersa YOCO-RCO (40 capas), 384 expertos, Engram PLE de 2 capas, borrador DSpark de 3 etapas y torre ViT de 32 capas |
| Parametros totales | 763B |
| Parametros activos | ~32B |
| Longitud de contexto | Hasta 400.000 tokens (segun preset; 32.768 a 400.000) |
| Tipos de cuantizacion | GPTQ multirrata IQR-V4 (`u4`/`u3`/`u2`), MLA rotada INT8, `coded_u4` sin perdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), 251,94 GiB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | radiance |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 763B parametros totales con ~32B activos, organizado en 40 capas con atencion MLA (Multi-head Latent Attention) dispersa bajo el esquema YOCO-RCO, 384 expertos por capa y una capa Engram PLE de 2 capas. Incluye un borrador de bloques DSpark de 3 etapas para decodificacion especulativa acoplada de 5 tokens y una torre de vision ViT nativa de 32 capas que habilita la entrada image-text-to-text.

El contenedor aplica cuantizacion GPTQ multirrata IQR-V4 con niveles `u4`/`u3`/`u2`, MLA rotada en INT8 y cuantizacion acoplada de 3 etapas DSpark. La compuerta KLD se mide contra el contenedor IQR-V4 Wave 0-2 en lugar del modelo nativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort` con niveles como `high`, `max`, `xhigh`).
- Generacion de codigo, edicion de archivos y matematicas.
- Vision: pipeline image-text-to-text con torre ViT nativa de 32 capas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante borrador DSpark de 3 etapas con 5 tokens acoplados.
- Ventana de contexto extensa de hasta 400.000 tokens con reanudacion de turnos de seguimiento desde el ultimo limite de 8.192 tokens o desde la instantanea de cola del prompt.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con una ventana de hasta 400.000 tokens, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, manteniendo el contexto entre turnos mediante la reanudacion desde limites de 8.192 tokens.
- Generacion y edicion de codigo en produccion: los benchmarks publicados muestran 115,7 tok/s ponderados y 130,7 tok/s en tareas de edicion de archivos, lo que permite integrarlo en pipelines de asistencia de codigo con baja latencia.
- Razonamiento matematico y resolucion de problemas: el modelo reporta 101,5 tok/s en tareas de matematicas y 81,1 tok/s en razonamiento, adecuado para asistencia tecnica con cadenas de razonamiento largas.
- Resumen y sintesis de informacion: con 109,9 tok/s en tareas de resumen, es viable para generacion de resumenes de documentos largos en entornos con GPU AMD RDNA4.
- Procesamiento de imagenes con texto: la torre ViT nativa y el pipeline image-text-to-text permiten describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados.
- Despliegue en infraestructura AMD: el contenedor esta optimizado para Radiance en `gfx1201`, lo que permite servir el modelo en granjas de Radeon AI PRO R9700 sin depender de CUDA.
- Evaluacion comparativa en investigacion: los presets medidos para 1, 2, 3 y 4 tarjetas con distintos niveles de RAM de sistema facilitan reproducir experimentos de escalado de contexto y throughput.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (gate de release del 16 de diciembre de 2026, 44 casos de exactitud en cuatro formas, 6.852 tokens generados):

| Metrica | Valor |
|---|---|
| Decodificacion ponderada single-stream (TP4, 4x32 GiB, 256 GiB RAM) | 115,7 tok/s |
| Tiempo hasta el primer token (p50) | 122 ms |
| Prefill en frio 16K / 32K / 64K | 3.558 / 4.151 / 3.894 tok/s |
| Mejor paso decodificacion+verificacion (build 15 dic) | 23,80 ms (2,29 tok/paso aceptados) |
| Decodificacion build 15 dic (ponderada) | 101,1 tok/s (JSON 139,3; edicion 130,7; resumen 109,9; matematicas 101,5; codigo 100,7; razonamiento 81,1) |

Presets medidos por numero de tarjetas:

| Tarjetas | Contexto | Secuencias | Codigo tok/s | Prosa tok/s | Razonamiento tok/s | Prefill 16K tok/s |
|---|---:|---:|---:|---:|---:|---:|
| 4 x 32 GiB, 256 GiB RAM | 400.000 | 16 | 115,7 (ponderado) | — | — | 3.926 |
| 4 x 32 GiB, 192 GiB RAM | 131.072 | 8 | 141,2 | 65,6 | 135,4 | 4.869 |
| 4 x 32 GiB, 128 GiB RAM | 131.072 | 6 | 139,5 | 65,6 | 135,9 | 4.571 |
| 3 x 32 GiB, 256 GiB RAM | 262.144 | 6 | 106,4 | 49,8 | 101,8 | 2.972 |
| 3 x 32 GiB, 192 GiB RAM | 131.072 | 6 | 106,0 | 50,0 | 101,9 | 3.519 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor completo ocupa 251,94 GiB, distribuibles en 4 tarjetas de 32 GiB (128 GiB VRAM) con 256 GiB de RAM de sistema, o en 3 tarjetas de 32 GiB (96 GiB VRAM) con 256 GiB de RAM.
- GPUs recomendadas: AMD Radeon AI PRO R9700 de 32 GB (RDNA4, `gfx1201`). El motor Radiance es C++/HIP, por lo que no se soporta CUDA de forma nativa en esta build.
- Configuraciones medidas: 1, 2, 3 y 4 tarjetas con 64, 96, 128, 192 o 256 GiB de RAM de sistema.
- No cabe en GPU consumer de gama unica; requiere configuracion multi-GPU.
- Opciones de despliegue: motor Radiance (C++/HIP) con configuraciones YAML en el repositorio RadianceDeepSeek41. Se requiere el commit `bf947001` o posterior de RadianceTP4-Lab y la plantilla `deepseek41-1214-minja.jinja` actualizada.
- Latencia y throughput: 122 ms p50 hasta el primer token y 115,7 tok/s ponderados en TP4 con 256 GiB de RAM; 141,2 tok/s en codigo con TP4 y 192 GiB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo) | 763B totales, ~32B activos | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD | 763B totales, ~32B activos | hasta 400.000 | MIT | Hugging Face (Pearcenator), formato `.rad` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El contenedor esta disenado exclusivamente para el motor Radiance sobre AMD RDNA4 (`gfx1201`); no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin conversion.
- La compuerta KLD se mide contra el contenedor IQR-V4 Wave 0-2, no contra el modelo nativo, por lo que la fidelidad respecto al original no esta cuantificada en la informacion disponible.
- Requiere el commit `bf947001` o posterior de RadianceTP4-Lab y la plantilla `deepseek41-1214-minja.jinja` actualizada; builds anteriores tenian errores que podian reducir silenciosamente `reasoning_effort` a `high` y la plantilla V1 fallaba con niveles enteros.
- El rendimiento depende fuertemente del preset: el contexto maximo de 400.000 tokens solo se alcanza con 4 tarjetas y 256 GiB de RAM; con 64 GiB de RAM el contexto baja a 32.768 tokens.
- La diferencia entre el pool de host de 77.824 MiB y el de 81.920 MiB configurado en el archivo no ha sido medida.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- La licencia MIT permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Repositorio RadianceDeepSeek41: https://github.com/Pearcenator/RadianceDeepSeek41
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
