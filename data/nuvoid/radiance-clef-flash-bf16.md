# nuvoid/radiance-clef-flash-bf16

## Resumen

`nuvoid/radiance-clef-flash-bf16` es una conversion al formato de contenedor Radiance (RAD2) del modelo de decision Clef-Flash de Cloudflare, un modelo de 9B parametros publicado bajo licencia Apache-2.0. No es un modelo de generacion de texto: se sirve a traves del endpoint `POST /v1/systemone` de Radiance 2.9.0, que atiende peticiones de decision estructuradas en lugar de producir continuaciones libres.

El artefacto contiene un unico fichero `clef-flash-bf16.rad` de 17,76 GiB (19.072.491.520 bytes) en precision bf16 sin cuantizacion, generado con la herramienta `rad-convert` a partir del repositorio original `Cloudflare/clef-flash` (commit `22b75507`). La conversion fusiona el cabezal `joint_head.safetensors` del repositorio fuente y fija el metadato `decision.type=clef`.

Su relevancia es acotada pero concreta: permite desplegar Clef-Flash en el motor Radiance sin depender del formato original de pesos, con carga medida en aproximadamente 5,5 segundos y un consumo de unos 18,13 GiB de memoria en una sola GPU AMD R9700. La ventana de contexto practica es de 32.768 tokens, limitada por el propio cabezal del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `clef` (segun metadato de conversion); tipo transformer no confirmado |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (`max-model-len` recomendado; el cabezal rechaza prompts mas largos) |
| Tipos de cuantizacion | bf16 sin cuantizacion (receta de cuantizacion no aplicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), 17,76 GiB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original: la model card solo identifica el identificador de arquitectura `clef` en el contenedor RAD2 y el tipo de modelo como `decision-model`. No se especifican capas, mecanismo de atencion, datos de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de conversion: `rad-convert` con `--arch clef`, fusion del fichero `joint_head.safetensors` mediante `--add` y asignacion del metadato `decision.type=clef`. El resultado es un fichero bf16 sin perdida adicional por cuantizacion, con hash SHA-256 `fa6eae77cefc1c6d4c93c3df8b22c6ed6ee0d1af7e9d40d6e451bd6122f9ce14`. La fecha de conversion es el 29 de noviembre de 2026, sobre el commit `22b75507` del repositorio fuente.

## Capacidades

- Modelo de decision: responde a peticiones estructuradas de decision, no genera texto libre.
- Endpoint dedicado `POST /v1/systemone` en Radiance 2.9.0.
- Procesamiento por lotes de preguntas dentro de una misma peticion, con un limite de 64 preguntas por request.
- Contexto de hasta 32.768 tokens por peticion.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No se documenta soporte multilingue ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion y enrutamiento de peticiones en un sistema de agentes: el modelo evalua preguntas de decision empaquetadas (hasta 64 por request) y devuelve la decision, lo que encaja en pipelines de Hindsight que antes agrupaban hasta 700 preguntas y ahora deben dividirse en lotes.
- Filtrado previo en pipelines de recuperacion: con 32.768 tokens de contexto puede evaluar fragmentos largos y decidir si son relevantes antes de invocar un modelo generativo, reduciendo coste de inferencia.
- Control de calidad en produccion: decision binaria o categorica sobre salidas de otros modelos, sirviendose en flota con `priority: 50`, `max-num-seqs: 8` y `ttl: 10m`.
- Despliegue en infraestructura AMD: al cargar en una R9700 con unos 18,13 GiB, es viable en nodos ai1 con GPUs Radeon sin depender de CUDA.
- Servicio de decision de baja latencia: la carga en 5,5 segundos y el uso de `tp: 1` permiten arranques rapidos y escalado horizontal por instancia.
- Evaluacion de politicas o reglas en un sistema de moderacion: el modelo actua como arbitro de decisiones estructuradas dentro de un flujo ya existente en Radiance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18,13 GiB en inferencia con bf16 (medido en Radiance 2.9.0).
- GPU recomendadas: AMD Radeon R9700 (medicion oficial en 2x R9700, con carga en una sola tarjeta); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de gama alta con al menos 20 GB de memoria; no cabe en tarjetas de 16 GB o menos en bf16.
- Opciones de despliegue: Radiance 2.9.0 mediante `fleet.yaml` con `tp: 1`, `max-num-seqs: 8`, `max-model-len: 32768` y `park: { ram: never }`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se informa del tiempo de carga (aproximadamente 5,5 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nuvoid/radiance-clef-flash-bf16 | 9B | 32.768 | RAD2 | Apache-2.0 | Conversion de Cloudflare/clef-flash para Radiance |
| Cloudflare/clef-flash | 9B | no disponible | safetensors (original) | Apache-2.0 | Modelo fuente, commit `22b75507` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican modelos comparables de decision en la informacion disponible |

## Limitaciones y advertencias

- No es un modelo de generacion de texto: no puede usarse para chat, redaccion ni completado de codigo.
- Limite duro de 64 preguntas por peticion en `/v1/systemone`; flujos que empaquetan hasta 700 preguntas requieren troceado previo.
- El cabezal rechaza prompts de mas de 32.768 tokens, por lo que el contexto efectivo no se puede ampliar por configuracion.
- Dependencia exclusiva del motor Radiance 2.9.0: el formato RAD2 no es portable a otros runners sin reconversion.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue; al ser un modelo de decision, el riesgo se traslada a decisiones erroneas en produccion.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo fuente; conviene conservar la atribucion a Cloudflare.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026: no hay evidencia de uso en produccion fuera del autor.
- La conversion no aplica cuantizacion, por lo que el despliegue exige al menos 20 GB de memoria por instancia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-clef-flash-bf16
- Modelo fuente: https://huggingface.co/Cloudflare/clef-flash
- Perfil del autor del modelo fuente: https://huggingface.co/Cloudflare
- Imagen de conversion: stilldeadcode/radiance (referenciada en la model card, sin URL directa)
