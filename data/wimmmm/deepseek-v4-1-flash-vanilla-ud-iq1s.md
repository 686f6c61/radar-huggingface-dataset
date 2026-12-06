# wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por DeepSeek. Esta ficha concreta, publicada por el usuario wimmmm, no es un modelo nuevo entrenado desde cero, sino un contenedor de cuantizacion del checkpoint oficial empaquetado en formato `.rad` (Radiance) para su despliegue sobre GPUs AMD con arquitectura RDNA4 (gfx1201). El contenedor emplea la receta de cuantizacion UD-IQ1_S, con expertos enrutados en iq1_s/iq2_xxs, capas de atencion y compartidas en q6_K–q8_0 y tabla Engram en iq4_nl.

La relevancia de este artefacto es doble. Por un lado, permite ejecutar un modelo de gran tamano (243 GiB en disco) en hardware AMD de consumo profesional mediante el stack Radiance, sin depender de CUDA. Por otro, se presenta como una version "vanilla" byte-fiel al comportamiento del modelo oficial, es decir, sin el paso de abliteration que aplican otras variantes de la comunidad, lo que la hace adecuada para evaluaciones que requieran reproducir el comportamiento original.

El modelo base es multimodal (pipeline image-text-to-text) y sirve un contexto de 393.216 tokens, aunque la longitud nativa del modelo es de 1.048.576 tokens. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (arch `deepseek41`), multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens servidos (nativa 1.048.576) |
| Tipos de cuantizacion | UD-IQ1_S: expertos enrutados iq1_s/iq2_xxs, atencion/compartidas q6_K–q8_0, tabla Engram iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor Radiance RAD2), 243 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts, identificado en el contenedor con el nombre de arquitectura `deepseek41`. Segun la model card, el checkpoint incorpora componentes diferenciados: expertos enrutados, capas de atencion y compartidas, y una "tabla Engram". Tambien menciona un "DSpark drafter" que se omite en esta receta de cuantizacion, lo que sugiere la existencia de un modulo de decodificacion especulativa en el modelo original que aqui no se incluye (de ahi `num-speculative-tokens: 0` y `spec-ngram: 0` en la configuracion de servicio).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Esta ficha describe un artefacto de cuantizacion y empaquetado, no el proceso de entrenamiento del modelo base. La innovacion tecnica destacable del contenedor es el uso de una imatrix de Unsloth (UD-IQ1_S) para preservar calidad en una cuantizacion muy agresiva, combinada con una colocacion jerarquica de expertos (`expert_tiered`) que permite descargar pesos a disco (`weights-disk-tier: true`) para reducir requisitos de VRAM.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto.
- Procesamiento de contexto largo: sirve hasta 393.216 tokens, con recuperacion verificada en pruebas de needle retrieval a 100k tokens.
- Plantilla de chat embebida: el contenedor incluye el chat template, sin necesidad de ficheros jinja externos.
- Despliegue multi-GPU con tensor parallelism: la configuracion de referencia usa `tp: 4` con `tp-wire: exact`.
- Cache de prefijos: soporta `prefix-cache-mib: 4096` para reutilizacion de contexto en conversaciones multi-turno.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de fidelidad del modelo oficial: al ser byte-fiel y sin abliteration, sirve para reproducir el comportamiento del checkpoint oficial de DeepSeek-V4.1-Flash-1017 en entornos AMD, comparando resultados con la version sin cuantizar.
- Procesamiento de documentos largos con imagenes: con 393.216 tokens de contexto y entrada multimodal, permite analizar informes extensos que combinen texto y figuras en una sola pasada.
- Recuperacion sobre corpus masivos: la prueba de needle retrieval a 100k tokens valida su uso en tareas de question answering sobre grandes volumenes de documentacion.
- Despliegue en infraestructura AMD: el stack Radiance con ROCm y gfx1201 permite servir el modelo en 4× Radeon AI PRO R9700, una alternativa a las soluciones basadas en CUDA.
- Servicio multi-usuario moderado: con `max-num-seqs: 4` y 172,7 tok/s agregados en 4 streams, es adecuado para cargas de baja concurrencia con requisitos de latencia estables.
- Investigacion sobre cuantizacion extrema: la receta UD-IQ1_S con expertos en iq1_s permite estudiar la degradacion de calidad en modelos MoE de gran tamano comprimidos a 243 GiB.
- Reproduccion de pipelines con cache de prefijos: util en asistentes conversacionales donde el mismo contexto inicial se reutiliza entre turnos.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la inferencia sobre 4× AMD Radeon AI PRO R9700 (gfx1201), con limite de potencia retirado o a 300 W, medidos el 2026-12-05.

| Metrica | Valor |
|---|---|
| Decodificacion, 1 stream | 71,5 tok/s |
| Decodificacion, 4 streams | 172,7 tok/s agregados (43,2 por stream) |
| Prefill a 2k / 8k / 32k | 1.234 / 2.489 / 3.412 tok/s |
| Recuperacion needle a 100k tokens | PASS (prefill 2.227 tok/s) |
| Sondas de humo | 6/8 limpias, 2 ruidosas pero correctas |

Como referencia, la variante sin censura de la misma receta mide 69,6 tok/s en 1 stream y 171,6 tok/s en 4 streams, dentro del margen de ruido de esta build vanilla. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el contenedor ocupa 243 GiB en disco y la configuracion de referencia reserva `host-pool-mib: 16384` y usa `weights-disk-tier: true` para descargar pesos a disco.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 (gfx1201, RDNA4), la unica configuracion documentada.
- Compatibilidad con GPU de consumo: no consta soporte para GPUs consumer convencionales; el stack esta orientado a ROCm y RDNA4.
- Opciones de despliegue: Radiance 2.4.1 (`stilldeadcode/radiance:2.4.1`) para conversion con `rad-convert`, y la imagen `quay.io/wvdschel/radiance-bakon-deepseek41-wip:2.2.0-b8542e34455d` para servicio, ejecutada con podman y acceso a `/dev/kfd` y `/dev/dri`.
- Latencia y throughput: 71,5 tok/s en decodificacion de un stream y 172,7 tok/s agregados en cuatro streams, con prefill de 1.234 a 3.412 tok/s segun longitud de entrada.
- Requisitos de sistema: `--privileged`, `--network host`, `--ulimit memlock=-1`, `--security-opt seccomp=unconfined` y pertenencia a los grupos `render` y `video`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s | no disponible (MoE, 243 GiB en disco) | 393.216 servidos | 71,5 tok/s x1; 172,7 tok/s x4 en 4× R9700 | MIT | Hugging Face, contenedor `.rad` |
| bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad | no disponible (misma receta UD-IQ1_S) | no disponible | 69,6 tok/s x1; 171,6 tok/s x4 en 4× R9700 | no disponible | Contenedor `.rad` de la comunidad |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (oficial) | no disponible | 1.048.576 nativo | no disponible | no disponible | Hugging Face (modelo base) |

La comparativa se limita a las variantes de la misma familia presentes en la informacion. No se dispone de datos de benchmarks de calidad que permitan contrastar con modelos de otros desarrolladores.

## Limitaciones y advertencias

- El contenedor reduce la longitud de contexto servida a 393.216 tokens frente a los 1.048.576 nativos del modelo base; solicitudes por encima de ese limite no seran atendidas.
- La cuantizacion UD-IQ1_S es muy agresiva (expertos en iq1_s), lo que puede introducir degradacion de calidad respecto al checkpoint oficial; no se han publicado evaluaciones de calidad que la cuantifiquen.
- Dos de las ocho sondas de humo resultaron "ruidosas pero correctas", lo que indica una fiabilidad no perfecta en pruebas rapidas.
- El drafter DSpark se omite, por lo que no hay decodificacion especulativa activa (`num-speculative-tokens: 0`); el rendimiento depende exclusivamente del modo autoregresivo.
- La configuracion de referencia solo esta validada en 4× AMD Radeon AI PRO R9700 con gfx1201; no hay garantias en otras GPUs ni en entornos CUDA.
- El despliegue requiere contenedor privilegiado con acceso a dispositivos y red host, lo que supone una superficie de ataque mayor en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- La licencia MIT se declara a nivel de contenedor; conviene verificar las condiciones del modelo base oficial antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion de la comunidad sobre este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-vanilla-ud-iq1s
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante sin censura de referencia: https://huggingface.co/bakon3/DeepSeek-V4.1-Flash-1017-uncensored-rad
- Imagen de conversion Radiance: `stilldeadcode/radiance:2.4.1`
- Imagen de servicio: `quay.io/wvdschel/radiance-bakon-deepseek41-wip:2.2.0-b8542e34455d`
- Codigo fuente de Radiance: https://codeberg.org/bakon/radiance (rama `ds41-novl`, commit `b8542e34455d`)
