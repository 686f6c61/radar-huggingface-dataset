# oneiron-dev/Qwen3.5-2B-DFlash2-GGUF

## Resumen

Qwen3.5-2B-DFlash2-GGUF es una conversión a formato GGUF de un modelo borrador (draft model) para decodificación especulativa sobre Qwen/Qwen3.5-2B. Lo publica oneiron-dev (Oneiron), y deriva del modelo rasyosef/Qwen3.5-2B-DFlash2, un borrador entrenado con la técnica DFlash2 con `block_size=8`. Su función no es generar respuestas de forma autónoma, sino acelerar la inferencia del modelo objetivo Qwen3.5-2B en llama.cpp mediante el tipo de especulación `draft-dflash2`, disponible a partir del build `b12377`.

El modelo está pensado para inferencia local en una sola GPU (RTX 4090 de 24 GB o tarjetas menores para objetivos de 2B), en cargas de un solo usuario centradas en código, matemáticas, razonamiento y chat. La propuesta es concreta: cargar el borrador junto al objetivo cuantizado con `-md` y `--spec-type draft-dflash2`, sin parches ni cambios en el cliente. Según las mediciones del autor en una RTX 4090, la variante Q8_0 del borrador eleva el throughput de 358,50 tok/s a 501,22 tok/s (1,399x frente a decodificación plana) con un pico de 2902 MiB de VRAM.

La relevancia actual está en que ofrece una vía práctica de aceleración para modelos pequeños en hardware de consumo, con cuantizaciones Q8_0 y Q4_K_M ya listas en el repo (0,6 GB en total) y licencia Apache 2.0. El dato de parámetros totales registrado en safetensors es de 354.243.584, coherente con un borrador ligero y no con un modelo de 2B completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 (`block_size=8`) sobre arquitectura Qwen3.5; pesos en GGUF para llama.cpp |
| Parametros totales | 354.243.584 (dato real en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como spec propia; el ejemplo de uso emplea `-c 4096` sobre el objetivo Qwen3.5-2B |
| Tipos de cuantizacion | Q8_0 (387.585.952 bytes) y Q4_K_M (217.536.416 bytes) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificación especulativa basado en DFlash2, con `block_size=8`, es decir, propone bloques de tokens candidatos que el modelo objetivo verifica en paralelo. Comparte los embeddings y el `lm_head` del objetivo Qwen3.5-2B, lo que reduce el coste de memoria y alinea el vocabulario entre borrador y verificador. Los pesos se distribuyen como conversiones GGUF del modelo original de rasyosef, verificadas y medidas por Oneiron.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la verificación multi-fila de bloques paralelos dentro de llama.cpp upstream, junto con la opción de muestreo probabilístico (`--spec-draft-sampling probabilistic`) para decodificación no greedy. El autor reporta 0 divergencias por encima de un margen de logit de 0,50 en las 80 peticiones del conjunto de evaluación.

## Capacidades

- Aceleración de decodificación del objetivo Qwen3.5-2B mediante especulación de bloques paralelos (tipo `draft-dflash2`).
- Integración directa en llama.cpp upstream desde el build `b12377`, sin parches ni cambios de cliente.
- Funcionamiento con decodificación greedy y con muestreo no greedy (modo probabilístico).
- Soporte de caché KV cuantizada (`q8_0` en K y V) en el ejemplo de despliegue.
- Orientado a cargas de un solo usuario en código, matemáticas, razonamiento y chat.
- Idiomas: únicamente inglés según la model card.
- No es un modelo de propósito general: no se documentan tool calling, agentes, visión ni audio para este borrador.

## Casos de uso

- Asistente de código local en una RTX 4090: cargar Qwen3.5-2B-Q4_K_M como objetivo y este borrador Q8_0 con `-md` permite autocompletado y generación de código a mayor velocidad (1,336x en la categoría coding según el autor), manteniendo todo en una sola GPU.
- Resolución de problemas matemáticos interactivos: la categoría math es la que más se beneficia (1,770x, longitud de aceptación 4,16), idónea para tutores o calculadoras paso a paso en local.
- Extracción de información estructurada: con 1,450x en extraction y longitud de aceptación 3,42, encaja en pipelines que convierten texto no estructurado en JSON o tablas sobre documentos.
- Chat y roleplay de baja latencia: 1,343x en roleplay y 1,325x en writing permiten conversaciones multi-turno fluidas en hardware de consumo.
- Razonamiento y STEM en entornos sin conexión: 1,456x en reasoning y 1,323x en stem hacen viable desplegar el objetivo 2B en portátiles con GPU modesta para análisis técnico offline.
- Servidor de inferencia monousuario autoalojado: con `llama-server`, `-np 1`, `-fa on` y caché KV `q8_0`, se obtiene un endpoint compatible con clientes OpenAI a 501,22 tok/s de pico en RTX 4090, adecuado para prototipos y demos.
- Evaluación comparativa de técnicas de especulación: sirve como borrador de referencia para medir ganancias frente a `ngram-mod` o decodificación plana en distintos dominios.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con llama.cpp upstream, run `NE-098-qwen35-2b-mtbench80-v4`, 80 prompts, decodificación greedy, un solo usuario, `-c 4096` y caché KV `q8_0`:

| Arm | tok/s ponderados | vs Plain (IC bootstrap) | vs `ngram-mod` | Longitud de aceptación | Divergencias con margen > 0,50 |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 358,50 | baseline | — | — | — |
| `ngram-mod` | 335,11 | 0,935x | baseline | — | — |
| DFlash2 Q4_K_M | 467,56 | 1,305x [1,257; 1,357] | 1,395x | 3,18 | 0 |
| DFlash2 Q8_0 | 501,22 | 1,399x [1,349; 1,453] | 1,496x | 3,20 | 0 |

Desglose por categoría para DFlash2 Q8_0:

| Categoría | vs Plain | Longitud de aceptación |
|---|---:|---:|
| coding | 1,336x | 3,03 |
| extraction | 1,450x | 3,42 |
| humanities | 1,297x | 2,91 |
| math | 1,770x | 4,16 |
| reasoning | 1,456x | 3,30 |
| roleplay | 1,343x | 3,03 |
| stem | 1,323x | 2,98 |
| writing | 1,325x | 3,08 |

Pico de VRAM con objetivo Qwen3.5-2B-Q4_K_M, borrador ganador y caché KV `q8_0` (`-c 4096`): 2902 MiB. La dispersión entre las dos ejecuciones planas en frío fue del 6,12%.

## Requisitos de hardware

- VRAM estimada: 2902 MiB de pico con objetivo Q4_K_M, borrador Q8_0 y caché KV `q8_0` a contexto 4096.
- GPU recomendadas: RTX 4090 (24 GB) para las cifras publicadas; el autor indica que tarjetas menores son válidas para objetivos de 2B.
- Cabe en GPU de consumo: sí, con el objetivo de 2B cuantizado; el borrador Q8_0 ocupa 387.585.952 bytes y el Q4_K_M 217.536.416 bytes.
- Despliegue: llama.cpp upstream `b12377` o superior con `llama-server` y `--spec-type draft-dflash2`; requiere también el objetivo Qwen3.5-2B en GGUF (el ejemplo usa `unsloth/Qwen3.5-2B-GGUF`).
- Throughput: 501,22 tok/s ponderados con Q8_0 en RTX 4090; 467,56 tok/s con Q4_K_M; 358,50 tok/s en decodificación plana.
- Alta concurrencia: para 2-4 slots, usar `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso, la decodificación plana es más rápida.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento reportado | Licencia |
|---|---|---:|---|---|---|
| Qwen3.5-2B-DFlash2-GGUF (este) | Borrador especulativo DFlash2 | 354.243.584 | no disponible (ejemplo a 4096) | 501,22 tok/s con Q8_0 en RTX 4090 (1,399x vs plano) | apache-2.0 |
| `ngram-mod` (método integrado en llama.cpp) | Especulación por n-gramas | no aplica | no disponible | 335,11 tok/s (0,935x vs plano) | según llama.cpp |
| Qwen3.5-2B (objetivo, `unsloth/Qwen3.5-2B-GGUF`) | Modelo generativo denso | 2B (nominal) | no disponible en la información | 358,50 tok/s plano en RTX 4090 | según model card del objetivo |

No se dispone de datos de otros borradores DFlash2 comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat autónomo: su única función es actuar como borrador de Qwen3.5-2B; fuera de ese uso los pesos carecen de sentido práctico.
- Alta concurrencia: con batching intenso, la decodificación plana supera a la especulativa; hay que ajustar los flags indicados o desactivar la especulación.
- Empates cercanos en greedy: la verificación multi-fila puede invertir argmax casi empatados en matmuls cuantizados; el autor verificó 0 divergencias con margen de logit superior a 0,50, pero el riesgo persiste en umbrales menores.
- Idiomas: solo inglés según la model card; no se garantiza calidad multilingüe.
- Dependencia de versión: requiere llama.cpp `b12377` o superior con soporte de `--spec-type draft-dflash2`; versiones anteriores no lo cargarán.
- Datos de benchmarks limitados a un único conjunto de 80 prompts y una sola GPU (RTX 4090); la extrapolación a otros hardware o cargas no está validada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo y del borrador original de rasyosef por separado.
- Las sesiones de investigación del agente detrás del release se ofrecen bajo licencia aparte (contacto del autor); no forman parte del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.5-2B
- Borrador original: https://huggingface.co/rasyosef/Qwen3.5-2B-DFlash2
- GGUF del objetivo usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto del autor: contact@oneiron.dev
