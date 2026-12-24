# wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s

## Resumen
DeepSeek-V4.1-Flash-1017 (UD-IQ1_S para Radiance) es una conversion cuantizada de solo texto del checkpoint oficial mixture-of-experts (MoE) de DeepSeek, preparada por el usuario wimmmm para GPUs AMD RDNA4 mediante el runtime Radiance (no compatible con llama.cpp). El modelo original lo desarrolla DeepSeek; esta variante estática aplica cuantización UD-IQ1_S a los expertos enrutados y mantiene ciertos componentes pequenos en precision mayor, ofreciendo un artefacto de 243.21 GiB con contexto configurado de 1,048,576 tokens (1M) que no admitia edicion de comportamiento ni abliteration.

La relevancia inmediata radica en la posibilidad de ejecutar un MoE de escala masiva (contexto de 1M) sobre hardware AMD de 32 GiB por GPU usando un despliegue tiered (pesos en disco, pool de host y KV cache FP8). El repo ocupa 261.1 GB y se distribuye empaquetado para el runtime Radiance con un template de chat «rebaked» integrado. Los expertos enrutados emplean una mezcla de IQ1_S e IQ2_XXS; atención y expertos compartidos usan Q6_K/Q5_K/Q8_0, y embeddings/head Q6_K. La plantilla no implementa toggle de razonamiento («etiquetas think») ni tool/function calling.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE (checkpoint original); expertos enrutados cuantizados, atencion/shared experts mixtos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1,048,576 tokens (configurado; en la practica las pruebas usan 100k) |
| Tipos de cuantizacion | UD-IQ1_S (34 gate/up, 20 down), IQ2_XXS (6 gate/up, 20 down), Q6_K/Q5_K/Q8_0 (atencion y shared experts), Q6_K (embeddings/head), IQ4_NL (Engram), algunos tensores en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Radiance (`.rad`, `deepseek41-vanilla-baked.rad`, 243.21 GiB); no GGUF/llama.cpp |

## Arquitectura y entrenamiento
Se trata de una conversion cuantizada del checkpoint MoE oficial DeepSeek-V4.1-Flash-1017. El runtime de destino es Radiance (fork de baKon, build `bakon-ds41-novl`), que gestiona la ejecución tensor-parallel (TP4) con KV cache FP8, colocación tiered de expertos (`placement: expert_tiered`), pool de host y tier de discos (`weights-disk-tier: true`). No se aplicaron ediciones de comportamiento: sin abliteration, sin reintegración de visión ni «DSpark» (la «DSpark» y la visión se omiten y la decodificación especulativa está desactivada; `num-speculative-tokens: 0`).

El proceso de cuantización usó una importance matrix específica del release (de `unsloth/DeepSeek-V4.1-Flash-1017-GGUF`) y las estadísticas de gate/up se fusionaron y se propagaron a nombres por experto. Los expertos enrutados usan una mezcla de IQ1_S e IQ2_XXS; el texto describe el nombre del quant resultante como referido a los expertos enrutados, no al archivo completo. El pipeline de chat fue «rebaked» con el fork, de modo que no hace falta un archivo Jinja externo; la plantilla no ofrece toggle de razonamiento ni llamadas a herramientas, y los benchmarks históricos pedían respuestas directas. No consta información sobre composición del dataset, número de tokens de entrenamiento ni técnicas de RLHF/DPO.

## Capacidades
- Generacion de texto en un único turno; el template integrado guia respuestas directas (los benchmarks históricos se solicitaron así).
- Razonamiento y matemáticas básicas (la comprobación de humo responde correctamente a `17 + 25` con `42`).
- Contexto largo: configuración de 1M tokens; una prueba separada de "needle" a 100k pasó en el fork (no valida 1M de recuperación).
- Multilingüismo: no disponible.
- Tool calling / function calling: no implementado en la plantilla de chat.
- Agentes / multi-step reasoning: no habilitado por defecto (decodificación especulativa desactivada y sin herramientas en la plantilla).
- Visión y audio: no disponibles (se omite el componente de visión; solo texto).
- Modo «thinking»: no disponible (la plantilla no incluye toggle de razonamiento).

## Casos de uso
- Análisis documental de gran extensión (100k–1M tokens): resumir o comparar informes, expedientes o logs extensos aprovechando el contexto configurado de 1,048,576 tokens y el KV cache FP8; el 100k «needle test» soporta predicciones a este tamaño.
- Generación de código/boilerplate offline: unificar tareas de generación asistida sin integración de herramientas; útil en pipelines batch donde las respuestas directas son suficientes.
- Investigación sobre cuantización extrema: banco de pruebas para medir degradación de un MoE con expertos IQ1_S/IQ2_XXS y distintos componentes Q6_K/Q8_0, comparando con el checkpoint FP8/MXFP4 base.
- Servicio de chat interno con hardware AMD: desplegar en 4× Radeon AI PRO R9700 con TP4 y KV cache FP8; el throughput agregado limitado por cola (máx. 4 secuencias activas) encaja en cargas de baja concurrencia.
- Evaluación de contexto extremadamente largo en escenarios de búsqueda/recuperación: tests de aguja en pajar a 100k, verificando plantillas con precisión temprana y un proceso estable de carga (timeout de carga configurable a 3600s).
- Prototipado de despliegues tiered (disco + host pool): usar `host-pool-mib: 200000` y `weights-disk-tier: true` para validar arquitecturas de memoria para MoE en GPUs de 32 GiB.
- Reproducción de builds históricos y auditoría de cuantización: aplicar la verificación SHA-256 y llevar registro de digest de imagen (útil para efectos de reproducibilidad).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El README indica:
- Pruebas de humo: la ejecución con contexto de 1M falló al menos la prueba de velocidad de entrenamiento (se esperaba 120, sin más datos). En contextos más cortos se reportaron 6/8 respuestas limpias y dos ruidosas.
- Contexto largo: prueba de needle a 100k superada en el fork; no valida 1M de recuperación.
- Rendimiento de decodificación: una ejecución registrada por imagen, generación greedy, hasta 128 tokens por petición; se describe como "throughput agregado" sin cifras incluidas en la información disponible.

## Requisitos de hardware
- Tamaño: archivo de 243.21 GiB; repo total 261.1 GB. En disco se recomienda al menos 244 GiB más espacio de caché y runtime.
- Hardware de referencia probado: 4× Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GiB cada una), 251 GiB de RAM, 96 núcleos de CPU; TP4 con exact-tp-wire.
- VRAM/ memoria: el despliegue usa KV cache FP8, pool de host de 200,000 MiB y tier de pesos en disco; la configuración no cabe en una única GPU de consumo.
- GPUs recomendadas: AMD RDNA4 (gfx1201). No compatible con llama.cpp (no GGUF); no se aportan requisitos para NVIDIA.
- Opciones de despliegue: Podman con imagen `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d`; servidor Radiance con servidor HTTP local (127.0.0.1:8000), `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `kv-cache-dtype: fp8`, `prefix-cache-mib: 4096`, `max-model-len: 1048576`, `load-timeout: 3600s` y `num-speculative-tokens: 0`.
- Latencia y throughput: cifras no disponibles; el README indica que el throughput agregado se limita por cola (hasta 4 secuencias activas; 8 concurrentes incluyen espera).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-v4.1-flash-vanilla-ud-iq1s (esta ficha) | no disponible | 1,048,576 (configurado) | no publicado; 100k needle OK | MIT | Radiance (`.rad`) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | MIT | Hugging Face (checkpoint oficial FP8/MXFP4) |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | no disponible | MIT | GGUF (llama.cpp) |

## Limitaciones y advertencias
- Es una conversión cuantizada: no se aplicó abliteration ni edición de comportamiento; la cuantización extrema (IQ1_S) puede cambiar las salidas y aumentar la tasa de respuestas ruidosas o repetitivas (se reportaron 6/8 limpias en pruebas previas).
- La plantilla de chat rebaked no implementa toggle de razonamiento ni tool/function calling; los benchmarks históricos exigen respuestas directas, por lo que no sirve para flujos de agentes o llamadas a herramientas sin adaptación.
- Visión, audio y decodificación especulativa están desactivados o omitidos; el modelo es solo texto.
- El estilo de ejecución es de trusted-host: `--privileged`, seccomp deshabilitado, red host y binding local sin autenticación; es necesario aplicar restricciones de seguridad adicionales en entornos productivos.
- El fallo en la prueba de humo de 1M sugiere que el contexto extremo puede no ser fiable aunque esté configurado; el 100k needle no valida el 1M.
- Requiere entorno AMD RDNA4 y runtime Radiance (no llama.cpp); además necesita `/dev/kfd`, `/dev/dri`, permisos render/video, `ulimit memlock`, pool de host de ~200 GiB y espacio en disco para el modelo y la caché.
- La licencia es MIT, pero conviene verificar las condiciones del checkpoint base DeepSeek-V4.1-Flash-1017 y de la importance matrix de terceros para uso comercial.
- No hay datos de sesgos; el idioma no está documentado y la composición del dataset del preentrenamiento no se ha publicado.

## Enlaces
- [Hugging Face: wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s](https://huggingface.co/wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Importance matrix: unsloth/DeepSeek-V4.1-Flash-1017-GGUF](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF)
- [Runtime Radiance](https://codeberg.org/StillDeadcode/radiance)
- [Imagen del runtime (quay.io)](https://quay.io/repository/wvdschel/radiance?tab=tags)
- [Fork de Radiance, rama deepseek41-wip](https://codeberg.org/bakon/radiance/src/branch/deepseek41-wip)
