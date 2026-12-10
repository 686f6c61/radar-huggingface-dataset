# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 es un adaptador (overlay) publicado por WaveCut para el motor de inferencia NInfer-all. No es un modelo completo: son dos ficheros `.ninfer` de 141.725.696 bytes (0,13 GiB) cada uno que contienen los 488 tensores de un adaptador de bucle (looped transformer) de 35,4 millones de parametros en FP32, desarrollado originalmente por Jason Titus bajo el nombre Looped-DeepSeek-V4.1-Flash. Se aplica sobre artefactos cuantizados de DeepSeek-V4.1-Flash-1017 para hacer que los bloques 24-35 del modelo base se ejecuten dos veces por token.

El adaptador resuelve un problema concreto: aumentar la profundidad efectiva de computo de un modelo MoE cuantizado sin duplicar pesos. Lo hace reentrando el nucleo del transformer desde el estado que dejo la primera pasada, mediante una entrada sobre cada uno de los cuatro flujos de hiper-conexion, y anadiendo actualizaciones de rango 16 a las proyecciones query, key/value y output de la atencion y al experto compartido, tanto en el nucleo como en los bloques 36-39. El resultado es un modelo que visita 52 bloques por token en lugar de 40.

Es relevante porque demuestra una via de escalado en inferencia (recurrencia de profundidad) sobre un MoE de gran tamano ya cuantizado a 1,75 bits, con un coste de almacenamiento minimo (0,13 GiB) y sin tocar los expertos enrutados. Requiere NInfer-all `2026-12-03.1` o superior; las versiones estandar de NInfer no leen estos overlays.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (recurrent-depth) sobre MoE DeepSeek-V4.1-Flash; adaptador con actualizaciones LoRA de rango 16 |
| Parametros totales | 35,4 M (adaptador, FP32, por checkpoint); el modelo base no se incluye en el repo |
| Parametros activos | no disponible (depende del MoE base DeepSeek-V4.1-Flash) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; los bases compatibles son IQ1_M (1,75 bits) e IQ2_XXS, con tabla Engram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propio de NInfer-all); no contiene pesos base ni tokenizer |

## Arquitectura y entrenamiento

El adaptador implementa recurrencia de profundidad sobre un transformer MoE. En concreto, hace que los bloques 24-35 del modelo base se ejecuten dos veces por token: la segunda pasada reentra el nucleo desde el estado latente que dejo la primera, a traves de una entrada sobre cada uno de los cuatro flujos de hiper-conexion. Ademas, suma actualizaciones de rango 16 (tipo LoRA) a las proyecciones query, key/value y output de la atencion y al experto compartido, tanto en el nucleo como en los bloques 36-39. El adaptador no modifica ningun experto enrutado, lo que permite aplicarlo sobre builds con expertos podados (como el build Coder IQ2_XXS).

Incluye un mecanismo denominado LoopCD (LoopCD-Hidden) que pondera la ultima pasada con un coeficiente omega (0,3 por defecto en el checkpoint `r5a-000250`, 0 en `r5a-000300`) y una referencia configurable (`prev` o `first`). Las peticiones con thinking desactivado se ejecutan sin LoopCD. El numero de pasadas es fijo en el arranque (1 a 8; por defecto 2), y cada pasada mantiene latentes de ventana propios. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con profundidad de computo ampliada (dos pasadas sobre el nucleo, 52 visitas de bloque por token a T=2).
- Modo thinking con LoopCD activo; sin thinking, el modelo opera como el base.
- Procesamiento de imagenes: el adaptador preserva la torre de vision del base.
- Decodificacion especulativa mediante el drafter DSpark del artefacto base.
- Context lookup y cache de contexto del modelo base.
- Servidor compatible con las APIs de OpenAI y Anthropic en el puerto 8080.
- Gestion de expertos en memoria de host o en disco con cache en GPU.
- Soporte de 1 a 64 peticiones concurrentes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento de varios pasos en produccion: el bucle anade profundidad efectiva sin cargar mas pesos, util para tareas de razonamiento encadenado donde el base se queda corto en pasadas unicas.
- Despliegue en una sola GPU de consumo: con el artefacto IQ1_M y residencia de expertos en host, cabe en una RTX 4090, lo que permite servir un MoE grande en hardware de gama alta consumer.
- Investigacion en recurrencia de profundidad: permite comparar el comportamiento del base frente al bucle (1 a 8 pasadas) con el mismo artefacto y sin reentrenar, aislando el efecto de la profundidad.
- Evaluacion de tecnicas de adaptacion de bajo rango: el adaptador de 35,4 M es un caso de estudio de LoRA r=16 aplicado a atencion y experto compartido sobre un MoE cuantizado.
- Servicio con API compatible OpenAI/Anthropic: integrable en pipelines existentes que ya hablan esos protocolos, con thinking activable por peticion.
- Inferencia con vision: al conservar la torre de vision del base, sirve para tareas multimodales sobre el mismo despliegue.
- Pruebas de decodificacion especulativa: el drafter DSpark sigue operativo bajo el bucle, util para medir el impacto del bucle en la aceptacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificaciones de correccion (una pasada reproduce los logits del base bit a bit, y dos y tres pasadas de un overlay con omega a cero tambien) y mediciones en una RTX 4090 (450 W) con el artefacto IQ1_M y KV en BF16, limitadas por la lectura de expertos desde disco (53.156 MiB leidos del artefacto en cada paso, con 56.092 MiB fijados en memoria). No se proporcionan cifras de throughput ni de latencia.

## Requisitos de hardware

- VRAM: depende del artefacto base. El adaptador en si ocupa 0,13 GiB. Con IQ1_M y residencia de expertos en host, la model card reporta ejecucion en una RTX 4090 (450 W) con 80 GiB de memoria de host disponibles.
- GPU recomendadas: RTX 4090 validada en las mediciones; para el modelo base completo, no disponible.
- Cabe en GPU consumer: si, al menos en RTX 4090 con el artefacto IQ1_M y expertos en host o disco.
- Despliegue: NInfer-all (release build o imagen Docker desde `2026-12-03.1`), con `ninfer-serve`, `ninfer` y `ninfer-perplexity`. Stock NInfer y versiones anteriores no leen los overlays.
- Opciones clave: `--loop-adapter`, `--loop-passes` (1-8, por defecto 2), `--loop-cd-omega` (auto/0-1), `--loop-cd-ref` (prev/first), `--expert-residency host|disk`.
- Latencia y throughput: no disponibles; las tasas estan limitadas por las lecturas de expertos desde disco segun la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 | 35,4 M (adaptador) | no disponible | Recurrencia de profundidad sobre MoE | MIT | Hugging Face, requiere NInfer-all |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MoE estandar | no disponible | Hugging Face |
| Looped-DeepSeek-V4.1-Flash (sliderforthewin) | 35,4 M por checkpoint (adaptador) | no disponible | Version original del adaptador de bucle | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no contiene pesos base ni tokenizer; sin un artefacto DeepSeek-V4.1-Flash compatible y NInfer-all `2026-12-03.1` o superior no funciona.
- Solo dos artefactos base estan documentados como compatibles (GSQ-RCO IQ1_M e IQ2_XXS), ambos con tabla Engram IQ4_NL.
- El numero de pasadas es fijo en el arranque; no se puede ajustar por peticion.
- Las mediciones publicadas estan limitadas por la lectura de expertos desde disco, por lo que el rendimiento real dependera de la configuracion de residencia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponible.
- Licencia MIT para el adaptador; las condiciones del modelo base deben verificarse por separado.
- La model card incluye una solicitud de patrocinio del autor; no afecta al uso tecnico pero conviene tenerla en cuenta al evaluar el proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3
- Modelo base original del adaptador: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentacion del bucle (matematicas y opciones): https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-deepseek-v41
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Artefacto base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Artefacto base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
