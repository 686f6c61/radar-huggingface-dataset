# netprojects/SenseNova-6.8-Code2Video-MLX-8bit

## Resumen

SenseNova 6.8 Code2Video es un modelo de lenguaje y visión de 27B de parámetros desarrollado por SenseTime (SenseNova) y afinado a partir de Qwen3.8-27B. Su especialidad es la creación de vídeo programático: el modelo planifica una pieza audiovisual, escribe las escenas como código, las renderiza con las herramientas de la skill `code-video` de SenseNova, inspecciona los fotogramas resultantes y revisa el resultado de forma iterativa a lo largo de múltiples turnos de agente.

La ficha que nos ocupa no es el checkpoint original, sino una conversión a MLX realizada por NetProjects (Internet Projects Ltd), pensada para ejecutarse en Apple Silicon. Esta build concreta cuantiza el modelo de lenguaje a 8 bits (afín, grupo 64) y mantiene la torre de visión en bf16, dando un total de 29,5 GB en disco. Conserva el escalado YaRN rope (factor 2) del config original, por lo que soporta contextos largos: se ha verificado la recuperación exacta de un dato situado en un prompt de 65.586 tokens.

Es relevante porque permite ejecutar localmente en un Mac un modelo agéntico multimodal de 27B orientado a generación de vídeo por código, con paridad casi total respecto a bf16 en turnos de agente reales (98,3% de mismo siguiente token) y con soporte de tool calling a través de un endpoint compatible con OpenAI servido por `mlx_vlm.server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B como base), con torre de visión; pipeline image-text-to-text |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | contexto largo con YaRN rope scaling factor 2; verificado 65.586 tokens en la build 8-bit |
| Tipos de cuantizacion | 8-bit afín grupo 64 (LM) + bf16 (torre de visión); existen builds 4-bit, 6-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es SenseNova 6.8 Code2Video, un fine-tune de Qwen3.8-27B de SenseTime orientado a agentes que generan vídeo escribiendo código. La arquitectura es un transformer multimodal con torre de visión, capaz de recibir texto e imágenes y producir texto (incluidos bloques de código y llamadas a herramientas). El checkpoint upstream se distribuye sin cabeza de multi-token prediction (MTP), por lo que estas builds tampoco la incluyen.

Esta conversión MLX aplica cuantización afín de 8 bits con grupo de 64 al modelo de lenguaje y deja la torre de visión en bf16. Mantiene el escalado YaRN rope (factor 2) del config original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card de la conversión no los detalla y remite a la model card original. NetProjects verifica que todos los ficheros de pesos de la revisión upstream (`0f99ab0`) coinciden con los hashes SHA-256 del Hub.

## Capacidades

- Generación de texto y razonamiento en modo agente, con planificación de escenas, tiempos y colores para piezas audiovisuales.
- Generación de código como mecanismo principal de creación: escribe escenas en código y las renderiza con las herramientas de la skill `code-video`.
- Visión: descripción y revisión de imágenes y fotogramas renderizados (`--image frame.png`), lo que permite bucles de revisión visual.
- Tool calling / function calling: emite bloques `<tool_call>` de Qwen3 bien formados, con función y argumentos correctos.
- Servido como endpoint local compatible con OpenAI mediante `mlx_vlm.server`, con `finish_reason: tool_calls` en las respuestas de herramienta.
- Razonamiento multi-paso: bucles de planificar, escribir, renderizar, inspeccionar y revisar a lo largo de múltiples turnos.
- Contexto largo: recuperación exacta de un dato en un prompt de 65.586 tokens (verificado en la build 8-bit).
- Capacidades multilingües: no disponible (no enumeradas en la información).

## Casos de uso

- Motion design programático: el modelo planifica una pieza de tipografía cinética (por ejemplo, una intro de 10 segundos para la palabra ORBIT con escenas, tiempos y colores) y entrega el código de las escenas listo para renderizar.
- Vídeos explicativos y data stories: genera escenas animadas a partir de datos o guiones, útil para equipos que quieren producir contenido audiovisual íntegramente en código y versionarlo en un repositorio.
- Revisión automática de renders: se le pasa un fotograma (`--image frame.png`) y pide cambios de layout, colores o jerarquía visual, integrándose en un bucle de refinamiento antes de publicar.
- Agente local en Mac para pipelines creativos: con `mlx_vlm.server` se expone un endpoint compatible con OpenAI y se conecta un harness de agente que le da la skill `code-video`, todo sin salir del portátil.
- Prototipado rápido de vídeo en Apple Silicon: la build 8-bit (29,5 GB) cabe en un MacBook Pro con 128 GB de memoria unificada, lo que permite iterar localmente sin GPU dedicada.
- Automatización de tareas de generación de código con herramientas: al emitir `<tool_call>` correctos, puede integrarse en pipelines que ejecutan código en sandbox y devuelven resultados para el siguiente turno.
- Evaluación de calidad de cuantización: sirve como referencia para comparar 4/6/8-bit frente a bf16 en turnos de agente reales (NLL y paridad de siguiente token).

## Benchmarks y rendimiento

La model card de la conversión no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de paridad de cuantización frente a bf16 sobre 20 turnos de agente de las trayectorias de producción de SenseNova (`trajectories/all.openai.jsonl`), con plantilla de chat, esquemas de herramientas y hasta 16K tokens de contexto por turno (10.406 tokens puntuados):

| Build | Tamano | Mismo siguiente token que bf16 (turnos de agente) | NLL vs bf16 (turnos de agente) |
|---|---|---|---|
| 6-bit (recomendada) | 22,8 GB | 96,8% | ±0,000 |
| 8-bit (esta build) | 29,5 GB | 98,3% | −0,001 |
| 4-bit | 16,1 GB | 91,7% | +0,032 |
| bf16 | 54,7 GB | referencia | referencia |

Prueba adicional de paridad de token sobre 12 prompts fijos (878 posiciones con teacher forcing): 99,1% (8-bit), 98,7% (6-bit) y 97,3% (4-bit) de mismo siguiente token que bf16.

## Requisitos de hardware

- Memoria: la build 8-bit ocupa 29,5 GB en disco; en inferencia necesita memoria unificada suficiente para pesos más caché KV. Verificada en un MacBook Pro M5 Max con 128 GB.
- GPU: exclusivamente Apple Silicon (MLX). No está pensada para CUDA; para A100/H100 habría que usar el checkpoint original o una conversión distinta.
- Consumer GPU: no aplica en el sentido habitual (NVIDIA); en Apple Silicon cabe en equipos con memoria unificada amplia (128 GB verificado). La build 6-bit (22,8 GB) es más holgada y la recomendada por el autor para trabajo de agente.
- Despliegue: `mlx-vlm>=0.7.11` para generación (`mlx_vlm.generate`) y servidor (`mlx_vlm.server`, API compatible con OpenAI con tool calls). Entorno verificado: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles (la model card no publica cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/SenseNova-6.8-Code2Video-MLX-8bit (esta ficha) | 27,36B | largo con YaRN factor 2 (verificado 65.586 tokens) | 8-bit, 29,5 GB | Apache-2.0 | Hugging Face |
| netprojects/SenseNova-6.8-Code2Video-MLX-6bit | 27,36B | idem | 6-bit, 22,8 GB | Apache-2.0 | Hugging Face |
| netprojects/SenseNova-6.8-Code2Video-MLX-4bit | 27,36B | idem | 4-bit, 16,1 GB | Apache-2.0 | Hugging Face |
| sensenova/SenseNova-6.8-Code2Video (original) | 27,36B | idem | bf16 (referencia) | Apache-2.0 | Hugging Face |

No se dispone de datos para comparar con alternativas de otros fabricantes en la misma categoría (generación de vídeo por código) dentro de la información proporcionada.

## Limitaciones y advertencias

- Solo Apple Silicon: al ser una conversión MLX, no se ejecuta en CUDA ni en GPUs NVIDIA sin otra conversión.
- Cuantización: la build 8-bit presenta una desviación mínima frente a bf16 (NLL −0,001, 98,3% de paridad), pero no es idéntica al original; para máxima fidelidad existe la build bf16 (54,7 GB).
- Ejecución de código generado: el modelo escribe y ejecuta código de renderizado; debe correrse en un sandbox controlado y revisarse los renders antes de publicarlos, tal como advierte el autor.
- Sin cabeza MTP: el checkpoint upstream no la incluye, por lo que no hay decodificación especulativa basada en MTP.
- Idiomas: no se enumeran en la información; no se puede confirmar el soporte multilingüe más allá de lo que herede de Qwen3.8-27B.
- Sesgos y alucinación: no documentados en la información disponible; al ser un modelo generativo de código y visión, existe riesgo de errores en el código generado y en la interpretación de fotogramas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` (créditos a SenseTime SenseNova y Alibaba Cloud) y las condiciones del modelo base.
- No afiliado a SenseTime ni Alibaba Cloud: la conversión la publica NetProjects (Internet Projects Ltd).
- Contexto: aunque se verifican 65.586 tokens, el rendimiento en contextos muy largos más allá de esa cifra no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-8bit
- Modelo base original: https://huggingface.co/sensenova/SenseNova-6.8-Code2Video
- Repositorio GitHub de SenseNova (skill, guías y prompts): https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video
- Build 6-bit (recomendada): https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-bf16
- Otro modelo SenseNova en MLX: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
