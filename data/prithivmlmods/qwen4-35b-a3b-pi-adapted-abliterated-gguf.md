# prithivMLmods/Qwen4-35B-A3B-pi-adapted-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-pi-adapted-abliterated-GGUF es una cuantizacion en formato GGUF de un checkpoint BF16 fusionado por prithivMLmods a partir del adaptador LoRA `harness-hub/Qwen4-35B-A3B-pi-adapted` y una variante "abliterated" (sin rechazo) de `Qwen/Qwen4-35B-A3B`. El adaptador original se entreno con aprendizaje por refuerzo AsyncGRPO en entornos Harbor/OpenEnv para actuar como backbone del agente de programacion **pi** en tareas de ingenieria de software y terminal, y la fusion elimina la dependencia de soporte LoRA en el motor de inferencia.

El modelo es un MoE de 35B parametros totales con 3B activos, con atencion completa en 10 capas y atencion lineal en el resto, torre de vision congelada y cabezas de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los pesos. El repo distribuye cuantizaciones Q4_K_M, Q4_K_S, Q8_0 y Q8_K_XL, ademas de dos ficheros mmproj (BF16 y Q8_0) para las capacidades de vision. Su relevancia actual radica en combinar un agente de codigo optimizado para reducir tokens de salida y llamadas a herramientas con un formato GGUF listo para llama.cpp, sin censura y con decodificacion especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (10 capas de atencion completa + capas de atencion lineal), con MTP |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q4_K_S, Q8_0, Q8_K_XL; mmproj en BF16 y Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 212,7 GB) |

## Arquitectura y entrenamiento

El checkpoint base `Qwen/Qwen4-35B-A3B` es un MoE con 10 capas de atencion completa y el resto de atencion lineal, torre de vision y cabezas MTP para decodificacion especulativa. Sobre el se entreno un adaptador LoRA (r = 32, alpha = 64) que afecta unicamente a `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 10 capas de atencion completa, dejando congelados los expertos, las capas de atencion lineal y la torre de vision. El entrenamiento uso AsyncGRPO en entornos Harbor/OpenEnv, cubriendo simultaneamente los tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`), con el objetivo de servir como backbone del agente pi en tareas de software y terminal.

La fusion se realizo aplicando la actualizacion estandar `W + (alpha/r)·B@A` por tensor en fp32 y convirtiendo de nuevo a BF16, conservando el layout de shards, los nombres de tensores y todos los tensores MTP. Posteriormente se aplico la eliminacion de rechazo (abliteration) y la cuantizacion con llama.cpp. Segun la model card del adaptador, bajo pi el modelo usa entre un 9 y un 11 % menos de tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % menos en SWE-bench Pro (hard 51) por intento resuelto, con un 7-17 % menos de llamadas a herramientas; estas cifras se midieron sobre el base `Qwen/Qwen4-35B-A3B` y no se han reevaluado en este checkpoint fusionado.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Generacion de codigo y resolucion de tareas de ingenieria de software y terminal como agente pi.
- Soporte de tool calling y function calling, orientado a entornos de agentes (Harbor/OpenEnv).
- Razonamiento multi-paso y ejecucion de tareas agenticas.
- Capacidades de vision mediante los ficheros mmproj (pipeline image-text-to-text).
- Decodificacion especulativa integrada mediante cabezas MTP en los pesos GGUF.
- Modelo "abliterated"/"uncensored": rechazo reducido o eliminado.
- Soporte multilingue limitado al ingles (`en`).

## Casos de uso

- Agente de programacion autonomo en terminal: el modelo esta optimizado para pi y reduce llamadas a herramientas y tokens de salida, lo que abarata tareas largas de edicion y ejecucion de comandos.
- Resolucion de issues en repositorios: con tool calling y razonamiento multi-paso puede inspeccionar ficheros, aplicar parches y ejecutar pruebas dentro de un bucle agentico.
- Integracion en pipelines de CI/CD: al reducir entre un 7 y un 17 % las llamadas a herramientas, encaja en flujos con presupuesto de tokens acotado para revisiones de codigo o correccion automatica de fallos.
- Despliegue local en llama.cpp: los GGUF Q4_K_M y Q4_K_S permiten servir el modelo en estaciones de trabajo sin GPU de datacenter, con decodificacion especulativa MTP para acelerar la generacion.
- Analisis de capturas y diagramas tecnicos: los ficheros mmproj habilitan entrada de imagen para describir interfaces, leer mensajes de error en pantalla o interpretar diagramas de arquitectura.
- Asistencia de terminal interactiva: con niveles de esfuerzo `low` para tareas rapidas y `xhigh` para depuracion compleja, se adapta a distintos presupuestos de latencia.
- Evaluacion de modelos sin censura: util en investigacion sobre comportamiento de modelos abliterated y en tareas donde el rechazo del modelo base resulta limitante.

## Benchmarks y rendimiento

Resultados reportados en la model card del adaptador (medidos sobre `Qwen/Qwen4-35B-A3B`, no reevaluados en este checkpoint):

| Benchmark | Esfuerzo | Adaptador pi | Base |
|---|---|---|---|
| Terminal-Bench 2.1 (avg@3) | low | 62,4 % | 65,0 % |
| Terminal-Bench 2.1 (avg@3) | high | 68,6 % | 69,3 % |
| Terminal-Bench 2.1 (avg@3) | xhigh | 76,4 % | 84,3 % |
| SWE-bench Pro (hard 51) | low | 65,0 % | no disponible |
| SWE-bench Pro (hard 51) | high | 69,3 % | no disponible |
| SWE-bench Pro (hard 51) | xhigh | 84,3 % | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36,1 GB para Q4_K_M, 34,7 GB para Q4_K_S, 60 GB para Q8_0 y 80,4 GB para Q8_K_XL, mas 0,6-0,9 GB adicionales para el mmproj si se usa vision.
- GPU recomendadas: A100 80 GB o H100 para Q8_K_XL y Q8_0; A6000 48 GB o dos RTX 4090 en paralelo para Q4_K_M y Q4_K_S.
- No cabe en una GPU de consumo individual de 24 GB en las cuantizaciones publicadas; requeriria offload a CPU o reparto entre varias GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), text-generation-inference y transformers; el formato GGUF con MTP permite decodificacion especulativa sin modelo draft separado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-abliterated-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Adaptador pi fusionado, abliterated, MTP |
| harness-hub/Qwen4-35B-A3B-pi-adapted | 35B totales / 3B activos | no disponible | no disponible | LoRA sobre BF16 | Requiere soporte LoRA; sin abliteration |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | safetensors | Modelo base sin adaptador pi |

No se dispone de datos comparativos de rendimiento frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina o reduce el rechazo, por lo que el modelo puede generar contenido inapropiado o danino sin filtros; no es adecuado para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de lenguaje; las tareas agenticas de codigo deben validarse con pruebas automaticas.
- Solo soporta ingles (`en`); el rendimiento en otros idiomas no esta garantizado.
- Los datos de reduccion de tokens y llamadas a herramientas proceden del adaptador sobre el modelo base y no se han reevaluado tras la fusion y la abliteration.
- La longitud de contexto no esta documentada en la informacion disponible.
- El tamano del repo (212,7 GB) implica requisitos de almacenamiento considerables para descargar todas las cuantizaciones.
- El recuento de parametros no esta verificado y procede del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-pi-adapted-abliterated-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/prithivMLmods
