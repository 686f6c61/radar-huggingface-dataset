# nuvoid/radiance-pplx-decider-flash-v1.3-iq8r

## Resumen

`nuvoid/radiance-pplx-decider-flash-v1.3-iq8r` es un contenedor de pesos en formato Radiance (RAD2) del modelo de decisión `pplx-decider-flash-v1.3`, publicado originalmente por Perplexity bajo licencia Apache-2.0. La conversión la realiza el usuario `nuvoid` con la herramienta `rad-convert` (imagen `stilldeadcode/radiance 2.9.0`) y cuantización IQ8R (`w8a8_fwht128`, receta rtn de 8 reglas). El artefacto resultante ocupa 5,16 GiB (5.540.282.368 bytes) y se sirve en el motor Radiance mediante el endpoint `POST /v1/systemone`, con arquitectura declarada `readout`.

No es un modelo generativo de texto: es un modelo de decisión (decision model) que responde a peticiones de decisión estructuradas. El contenedor lleva incorporados en sus metadatos la plantilla de lectura `pplx` y la temperatura de calibración `1.3303`, extraída del `decision_config.json` del modelo original. Su relevancia radica en que permite desplegar el modelo de decisión de Perplexity en el runtime Radiance con pesos ya cuantizados y listos para servir, con un límite de 64 preguntas por petición en `/v1/systemone`.

El modelo no incluye información pública sobre arquitectura interna, número de parámetros, contexto de entrenamiento ni idiomas soportados en la información disponible; la ficha refleja únicamente los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `readout` (familia readout del motor Radiance; arquitectura interna del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la configuración de ejemplo del motor usa `max-model-len 32768`) |
| Tipos de cuantizacion | IQ8R (`w8a8_fwht128`, receta rtn de 8 reglas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), 5,16 GiB (5.540.282.368 bytes) |

## Arquitectura y entrenamiento

La model card declara la arquitectura `readout` dentro del contenedor RAD2, pero no detalla la arquitectura interna del modelo base `perplexity-ai/pplx-decider-flash-v1.3`. Se trata de un modelo de decisión: el motor Radiance lo expone en `POST /v1/systemone` con el tipo de decisión `readout`, y no realiza generación de texto. La plantilla de lectura (`pplx`) y la temperatura de calibración (`1.3303`) están fijadas en los metadatos del contenedor.

La conversión se realizó el 2026-12-10 con `rad-convert` sobre la imagen `stilldeadcode/radiance 2.9.0`, aplicando la cuantización IQ8R (`w8a8_fwht128`, receta rtn de 8 reglas) y los parámetros `decision.type=readout`, `decision.readout.template=pplx` y `decision.readout.temperature=1.3303`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Modelo de decisión: responde a peticiones de decisión estructuradas mediante el tipo de decisión `readout` en `POST /v1/systemone`.
- Sin generación de texto: la model card indica explícitamente "decision requests; no text generation".
- Límite de petición: Radiance admite como máximo 64 preguntas por petición en `/v1/systemone`.
- Plantilla de lectura `pplx` y temperatura de calibración `1.3303` incorporadas en los metadatos del contenedor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación y enrutamiento de consultas: el modelo puede recibir un lote de hasta 64 preguntas por petición y devolver decisiones estructuradas, útil para enrutar consultas de usuario hacia el pipeline o modelo adecuado sin invocar un generador de texto.
- Filtrado previo en pipelines RAG: usar el modelo como decisor para determinar si una consulta requiere recuperación documental o puede responderse directamente, reduciendo coste frente a un LLM generativo.
- Moderación y etiquetado por lotes: procesar hasta 64 elementos por llamada para asignar etiquetas de decisión en tareas de moderación o clasificación, con la temperatura de calibración ya fijada en el contenedor.
- Decisión binaria o multiopción en flujos de negocio: evaluar solicitudes (aprobación, prioridad, categoría) mediante el tipo `readout`, integrando la respuesta en sistemas de gestión sin necesidad de generar explicaciones textuales.
- Enrutamiento de agentes: decidir qué herramienta o subagente debe atender una petición antes de invocar un modelo generativo, aprovechando el bajo coste de un modelo de decisión dedicado.
- Servicio de decisión de baja latencia en flota Radiance: la configuración de ejemplo (`priority 50`, `ttl 10m`, `tp 1`, `max-num-seqs 8`, `max-model-len 32768`, `park: { ram: never }`) indica un despliegue orientado a servir peticiones concurrentes moderadas con el modelo residente en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 5,16 GiB en cuantización IQ8R; se requiere al menos esa cantidad de memoria más el overhead del motor Radiance (no se especifica cifra exacta).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamaño de 5,16 GiB es compatible con GPUs de 8 GB o más, pero no se documenta soporte oficial.
- Opciones de despliegue: motor Radiance (`POST /v1/systemone`), con la configuración de ejemplo `priority 50`, `ttl 10m`, `tp 1`, `max-num-seqs 8`, `max-model-len 32768`, `park: { ram: never }`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión en formato Radiance o equivalentes de Perplexity).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto; solo atiende peticiones de decisión en `/v1/systemone`.
- Límite de 64 preguntas por petición en el endpoint `/v1/systemone` de Radiance.
- Arquitectura interna, número de parámetros, contexto de entrenamiento e idiomas no están documentados en la información disponible.
- El contenedor es una conversión de terceros (`nuvoid`) del modelo original de Perplexity; la fidelidad de la cuantización IQ8R respecto al modelo original no está verificada en la información disponible.
- Licencia Apache-2.0 heredada del modelo original; permite uso comercial con las obligaciones de atribución de dicha licencia.
- Alucinación y sesgos: no evaluables con la información disponible al no ser un modelo generativo y no publicarse evaluaciones.
- Verificar la integridad del artefacto con el sha256 indicado (`bbd2aff16719386c2c9a99d0050cf85e164bd6ac2c26c1bb54331be772ec392a`) antes del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nuvoid/radiance-pplx-decider-flash-v1.3-iq8r
- Modelo original: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Organización Perplexity en Hugging Face: https://huggingface.co/perplexity-ai
- Motor Radiance (referencia en la model card): `stilldeadcode/radiance` (imagen 2.9.0)
