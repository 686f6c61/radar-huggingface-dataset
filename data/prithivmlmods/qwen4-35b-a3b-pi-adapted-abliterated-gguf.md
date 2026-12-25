# prithivMLmods/Qwen4-35B-A3B-pi-adapted-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-pi-adapted-abliterated-GGUF es la version cuantizada en GGUF del checkpoint fusionado Qwen4-35B-A3B-pi-adapted-abliterated, derivado de Qwen/Qwen4-35B-A3B mediante la tecnica de *abliteration* y la fusion de un adaptador LoRA entrenado por harness-hub. El adaptador se entreno con AsyncGRPO (aprendizaje por refuerzo) en entornos Harbor/OpenEnv para actuar como base del agente de programacion **pi** en tareas de ingenieria de software y terminal. Este repositorio lo publica prithivMLmods como conversion GGUF lista para llama.cpp.

El modelo es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos (segun el nombre, no verificado en este repositorio), con arquitectura mixta de capas de atencion completa y capas de atencion lineal, ademas de torre de vision, capacidad multimodal imagen-texto, atencion MTP (Multi-Token Prediction) para decodificacion especulativa y modo de esfuerzo de razonamiento (low/high/xhigh). La licencia Apache-2.0 permite uso comercial.

Su relevancia radica en combinar tres piezas poco habituales: un agente especializado en tareas de terminal y SWE-bench, MTP integrado en el propio GGUF (sin modelo borrador externo) y cuantizaciones desde Q4_K_S (34,7 GB) hasta Q8_K_XL (80,4 GB), con archivos mmproj separados para vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion completa y de atencion lineal, torre de vision y cabezas MTP (Multi-Token Prediction) |
| Parametros totales | 35B (segun nombre; recuento no verificado) |
| Parametros activos | 3B (segun nombre; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q4_K_S, Q8_0, Q8_K_XL; mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + archivos mmproj para vision |

## Arquitectura y entrenamiento

El checkpoint fusionado procede de Qwen/Qwen4-35B-A3B en una variante *abliterated* (sin rechazo) y de la fusion de un adaptador LoRA con r=32 y alpha=64 sobre las proyecciones q_proj, k_proj, v_proj y o_proj de las 10 capas de atencion completa; los expertos, las capas de atencion lineal y la torre de vision permanecen congelados. La fusion aplica la actualizacion estandar W + (alpha/r)·B@A en fp32 y vuelve a castear a BF16, conservando el diseño de shards, los nombres de tensores y todos los tensores MTP del modelo base.

El adaptador se entreno con AsyncGRPO (variante asincrona de GRPO) en entornos Harbor/OpenEnv cubriendo simultaneamente los tres niveles de esfuerzo de razonamiento (low, high, xhigh). Destaca el soporte nativo de MTP dentro de los propios pesos GGUF: las cabezas adicionales predicen varios tokens futuros en un unico pase, permitiendo decodificacion especulativa sin modelo borrador separado, acelerando la inferencia local.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (low, high, xhigh).
- Capacidades de agente: razonamiento multipaso, uso de herramientas y ejecucion de tareas en terminal y entornos de ingenieria de software.
- Entrada multimodal imagen-texto a traves de los archivos mmproj (vision de imagenes).
- Codigo y resolucion de problemas de software engineering (SWE-bench, Terminal-Bench).
- Soporte de tool calling / function calling orientado a agentes (tag `agents`, `harness-adapter`).
- Decodificacion especulativa integrada via MTP GGUF (`speculative-decoding`, `mtp-repacking`).
- Idiomas: ingles unicamente.

## Casos de uso

- Agente de programacion en terminal: el modelo puede ejecutar tareas de tipo Terminal-Bench usando el modo de esfuerzo adecuado; el adaptador informa de un 9-11 % menos de tokens generados por intento resuelto en Terminal-Bench 2.1.
- Resolucion automatica de incidencias en repositorios (SWE-bench): con el modo `xhigh` el adaptador reporta 76,4 % en Terminal-Bench 2.1 y 84,3 % en SWE-bench Pro (avg@3), lo que lo hace adecuado para pipelines de reparacion de bugs asistida.
- Integracion en pipelines de CI/CD con tool calling: los 7-17 % menos de llamadas a herramientas por intento reducen el coste de ejecucion en entornos automatizados.
- Asistentes de desarrollo con imagen: al incluir torre de vision, permite analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces para generar codigo o diagnosticos.
- Despliegue local rapido: al ser GGUF con MTP integrado, encaja en estaciones de trabajo con llama.cpp / llama-cli para experimentacion sin infraestructura de servidor.
- Servidores de inferencia compatibles con endpoints: los tags `text-generation-inference` y `endpoints_compatible` permiten servirlo detras de APIs tipo OpenAI.

## Benchmarks y rendimiento

Los datos proceden del adaptador base (entrenado sobre Qwen/Qwen4-35B-A3B estandar) segun la model card; no se han re-evaluado sobre este checkpoint fusionado abliterated.

| Esfuerzo | Terminal-Bench 2.1 (avg@3) | SWE-bench Pro (hard 51) (avg@3) |
|---|---|---|
| low | 62,4 % | 65,0 % |
| high | 68,6 % | 69,3 % |
| xhigh | 76,4 % | 84,3 % |

Mejoras de eficiencia medidas con pi sobre el adaptador: 9-11 % menos tokens de salida en Terminal-Bench 2.1 y 19-33 % menos en SWE-bench Pro por intento resuelto; 7-17 % menos llamadas a herramientas. Precision avg@3 dentro del ruido respecto al modelo base.

## Requisitos de hardware

- VRAM para Q4_K_S (~34,7 GB en disco; ~35-40 GB en VRAM con overhead de contexto y mmproj, estimacion).
- VRAM para Q4_K_M (~36,1 GB en disco; ~37-42 GB en VRAM, estimacion).
- VRAM para Q8_0 (~60 GB en disco; ~62-68 GB en VRAM, estimacion).
- VRAM para Q8_K_XL (~80,4 GB en disco; ~82-90 GB en VRAM, estimacion).
- mmproj adicional: 903 MB (BF16) o 614 MB (Q8_0) para vision.
- GPU recomendadas: H100 80 GB para Q8_K_XL; A100 80 GB para Q8_0/Q8_K_XL; A100 40 GB no cabe en Q8; para Q4_K_S/M se recomienda A100 80 GB, H100, o configuraciones multi-GPU consumer.
- Consumer GPU: no cabe en una sola RTX 4090 (24 GB) con estas cuantizaciones; sera necesaria descarga a CPU/RAM con `n_cpu_moe` o dividir entre varias GPU.
- Despliegue: llama.cpp (llama-cli, llama-server), Llama.cpp con MTP para decodificacion especulativa; tags mencionan text-generation-inference y endpoints compatibles.
- Latencia/throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | Checkpoint abliterated + adaptador pi para agentes de terminal, con MTP GGUF |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | Apache-2.0 | Base comunitaria sin adaptador ni abliteration |
| harness-hub/Qwen4-35B-A3B-pi-adapted | 35B / 3B activos | no disponible | Apache-2.0 (heredada) | Version con LoRA sin fusionar; requiere motor con soporte LoRA |
| Otros modelos MoE de ~30B en GGUF (p. ej. Qwen3-30B-A3B) | ~30B / ~3B activos | no disponible | Apache-2.0 | Alternativa similar en tamano, sin adaptador abliterated |

## Limitaciones y advertencias

- La abliteration elimina controles de rechazo: el modelo puede producir contenido sensible; no es apropiado para despliegues en produccion sin filtros adicionales.
- Riesgo de alucinacion y de comportamiento impredecible en dominios no cubiertos por el entrenamiento GRPO (software/terminal).
- Solo soporte de ingles.
- La eficiencia y precision reportadas (menos tokens, avg@3) se midieron sobre el adaptador con el modelo base sin abliterar; no hay reevaluacion en este checkpoint.
- El recuento de parametros (35B/3B) proviene del nombre; no ha sido verificado en los archivos del repositorio.
- El checkpoint fusionado pesa 212,7 GB en el repo; descarga y almacenamiento son significativos.
- Contexto, latencia y throughput no disponibles; conviene validarlos antes de produccion.
- Tamano de repo muy elevado y descargas 0 / 1 like indican modelo muy reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-pi-adapted-abliterated-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- llama.cpp: https://github.com/ggml-org/llama.cpp
