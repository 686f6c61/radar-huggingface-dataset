# z-uo/Inkling-2-Mini-GGUF-DSpark

## Resumen

Inkling-2-Mini-GGUF-DSpark es un repositorio de cuantizaciones GGUF del modelo borrador (draft model) para decodificacion especulativa DSpark, disenado para acelerar la inferencia de Thinking Machines Lab Inkling 2 Mini bajo llama.cpp. No se trata de un modelo conversacional autonomo, sino de un componente auxiliar que propone tokens candidatos que el modelo objetivo valida en paralelo, reduciendo el numero de pasos de decodificacion autoregresiva.

El autor del repositorio es el usuario comunitario z-uo, mientras que el modelo base (thinkingmachines/Inkling-2-Mini) pertenece a Thinking Machines Lab. Los pesos del modelo objetivo se obtienen de la cuantizacion de Unsloth (unsloth/Inkling-2-Mini-GGUF). El repositorio contiene tres ficheros GGUF con cuantizaciones Q2_K, Q3_K y Q4_K_M, con un total de 368.489.482 parametros en el modelo base en safetensors y un tamano de repositorio de aproximadamente 1.0 GB.

Su relevancia es practica: permite desplegar Inkling 2 Mini con decodificacion especulativa nativa en llama.cpp (flag `--spec-type draft-dspark`), lo que tipicamente mejora el throughput en entornos con GPU NVIDIA de gama alta. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa DSpark sobre Inkling 2 Mini) |
| Parametros totales | 368.489.482 (modelo base en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo borrador. Por su funcion, se trata de un modelo auxiliar de tipo draft que opera junto al modelo objetivo Inkling 2 Mini dentro del motor de decodificacion especulativa DSpark de llama.cpp. El flujo consiste en que el borrador propone entre 1 y 3 tokens candidatos por paso (`--spec-draft-n-min 1`, `--spec-draft-n-max 3`) y el modelo objetivo los verifica en una sola pasada, aceptando los que coinciden con su propia distribucion.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o destilacion. Tampoco se especifica si el borrador se entreno especificamente para Inkling 2 Mini o si es una adaptacion de otro modelo. La innovacion tecnica destacable es el propio mecanismo DSpark integrado en llama.cpp, que requiere compilacion con soporte CUDA y la flag `--spec-type draft-dspark`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: no genera respuestas finales por si mismo, sino propuestas que el modelo objetivo valida.
- Aceleracion de inferencia en llama.cpp: reduce el numero de pasos autoregresivos efectivos cuando la tasa de aceptacion es alta.
- Compatibilidad con el servidor `llama-server` y su API compatible con OpenAI (`--jinja` habilita plantillas de chat).
- Integracion con Docker Compose mediante la imagen oficial `ghcr.io/ggml-org/llama.cpp:full-cuda`.
- Soporte de cuantizaciones de bajo bit (Q2_K, Q3_K, Q4_K_M) para minimizar el coste de VRAM del borrador.
- No dispone de capacidades propias de vision, audio, tool calling ni agentes; estas dependen del modelo objetivo Inkling 2 Mini.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Inkling 2 Mini con el borrador DSpark en llama-server permite aumentar el throughput de generacion en GPUs NVIDIA con 32 GB o mas de VRAM, manteniendo la calidad del modelo objetivo.
- Servicio de chat de baja latencia: al reducir el numero de pasos de decodificacion, se mejora el tiempo hasta el primer token efectivo en conversaciones multi-turno con contexto largo, siempre que el modelo objetivo lo soporte.
- Despliegue en contenedores: el repositorio incluye un `compose.yaml` listo para usar con reservas de GPU NVIDIA, lo que simplifica el despliegue reproducible en infraestructura con Docker.
- Entornos de investigacion sobre decodificacion especulativa: sirve como banco de pruebas para medir tasas de aceptacion y ganancias de throughput con distintas cuantizaciones del borrador (Q2_K frente a Q4_K_M).
- Optimizacion de costes en inferencia: al ocupar el borrador poco espacio (repositorio de 1.0 GB en total), se puede mantener en VRAM junto al modelo objetivo cuantizado en UD-Q4_K_M sin desplazar capas a CPU.
- Pruebas de integracion con clientes compatibles con OpenAI: al exponer `llama-server` un endpoint compatible, se puede conectar a SDKs existentes para validar el rendimiento antes de migrar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el borrador ocupa poco espacio (el repositorio completo es de 1.0 GB); la VRAM dominante la determina el modelo objetivo Inkling 2 Mini cuantizado, no el draft.
- GPU recomendadas: NVIDIA con 32 GB o mas de VRAM segun la model card (por ejemplo, A100 40/80 GB, H100, RTX A6000). El soporte requiere CUDA y una build de llama.cpp con DSpark.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; la recomendacion explicita de 32 GB+ VRAM sugiere que modelos como RTX 4090 (24 GB) pueden quedarse cortos con el modelo objetivo en cuantizaciones altas.
- Opciones de despliegue: llama.cpp nativo (`llama-server`) con `--spec-type draft-dspark`, o Docker Compose con `ghcr.io/ggml-org/llama.cpp:full-cuda`.
- Parametros de inferencia sugeridos en la model card: `--spec-draft-n-max 3`, `--spec-draft-n-min 1`, `-ngl 99`, `-ngld 99`, `-fa on`, `--temp 0.10`, `--top-k 50`, `--repeat-penalty 1.05`.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptacion del borrador y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z-uo/Inkling-2-Mini-GGUF-DSpark | 368,5 M (base) | no disponible | Borrador DSpark para Inkling 2 Mini | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo objetivo | no disponible | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | Cuantizaciones del modelo objetivo | no disponible | Hugging Face |

No se dispone de informacion sobre otros borradores de decodificacion especulativa comparables (por ejemplo, variantes EAGLE o Medusa) para Inkling 2 Mini en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Inkling 2 Mini no produce respuestas utiles; su unica funcion es proponer tokens candidatos.
- Dependencia de build especifica: requiere una version de llama.cpp con soporte DSpark y CUDA; las builds estandar pueden no incluir la flag `--spec-type draft-dspark`.
- Requisito de VRAM elevado: la model card recomienda 32 GB o mas, lo que excluye muchas GPUs de consumo.
- Sin datos de benchmarks: no hay evidencia publicada en la informacion disponible sobre la tasa de aceptacion ni la ganancia real de throughput.
- Idiomas y contexto no documentados: al no indicarse, no se puede garantizar el comportamiento multilingue ni la ventana de contexto efectiva.
- Riesgo de alucinacion: heredado del modelo objetivo; el borrador no corrige errores, solo acelera la decodificacion.
- Licencia Apache 2.0 en el repositorio del borrador, pero la licencia del modelo objetivo (thinkingmachines/Inkling-2-Mini) no se detalla en la informacion disponible y debe verificarse antes de uso comercial.
- Repositorio comunitario: autor individual (z-uo) sin garantias de mantenimiento ni soporte oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/z-uo/Inkling-2-Mini-GGUF-DSpark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones del modelo objetivo: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen Docker de llama.cpp: https://ghcr.io/ggml-org/llama.cpp
