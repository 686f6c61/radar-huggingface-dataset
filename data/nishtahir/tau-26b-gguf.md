# nishtahir/tau-26b-GGUF

## Resumen

tau-26b-GGUF es un modelo de prediccion de ediciones de codigo (next-edit prediction) y relleno de huecos (fill-in-the-middle) obtenido mediante ajuste fino con LoRA sobre el modelo base google/gemma-4-26B-A4B, un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parametros totales. Lo publica el usuario nishtahir en Hugging Face como un unico archivo GGUF cuantizado en Q8_0 (25,0 GiB), pensado para inferencia local con llama.cpp y para integrarse como proveedor de autocompletado en el editor Zed mediante su formato de prompt Zeta 2.1.

El modelo resuelve un problema muy concreto: dado un repositorio con historial de ediciones, un cursor y un contexto de codigo, predecir que lineas o bloques deben modificarse (next-edit) o completar un hueco (FIM). Su relevancia practica radica en que ofrece una alternativa abierta y ejecutable en una sola GPU de 32 GB, aunque los datos publicados por el autor muestran que sacrifica calidad de edicion frente a modelos especializados mas pequenos como zeta-2.1, a cambio de un rendimiento muy superior en tareas de completado pass@1.

El modelo se distribuye bajo licencia Gemma y su model card no declara la lista de idiomas soportados; el entrenamiento se centra en codigo fuente en 10 lenguajes de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) heredado de google/gemma-4-26B-A4B; 128 expertos con pesos base congelados y adaptadores LoRA en atencion y MLP denso |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (valor usado en la configuracion de referencia y en los benchmarks) |
| Tipos de cuantizacion | GGUF Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible (el entrenamiento usa codigo fuente en 10 lenguajes de programacion) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B, una arquitectura MoE de 128 expertos. El ajuste fino se realizo con LoRA de rango 64, alpha 128 y dropout 0,05 aplicado a las capas de atencion y al MLP denso del modelo de lenguaje, dejando los pesos de los 128 expertos sin modificar. Se entrenaron 470 pasos de 64 filas (30.080 filas, una sola pasada) con tasa de aprendizaje 5e-5 y planificador coseno; los pesos publicados corresponden al paso 360, donde se alcanzo la mejor perdida de validacion (0,132).

Los datos de entrenamiento estan en formato Zeta 2.1 y se componen de cinco fuentes: ediciones atomicas destiladas de reescrituras de commits por agentes (`agent`), JetBrains/nessie-set (`nessie`), continuedev/instinct-data (`instinct`), zed-industries/zeta (`zeta`) y huecos de tipo fill-in-the-middle extraidos de ficheros fuente de The Stack en 10 lenguajes (`fim`). Las filas de validacion y test provienen de repositorios reservados, y ningun fichero de `fim` comparte una ventana de 6 lineas con HumanEval ni con SAFIM. El formato de prompt es Zeta 2.1 (`zeta2_1`), que codifica sufijo FIM, prefijo, historial de ediciones en formato diff, nombre de fichero, bloques delimitados por marcadores especiales y posicion del cursor.

## Capacidades

- Prediccion de ediciones de codigo (next-edit prediction): reescribe los bloques delimitados por marcadores especiales y devuelve la nueva posicion del cursor.
- Relleno de huecos (fill-in-the-middle) con prefijo y sufijo, en modo single-line, multi-line y span aleatorio.
- Codigo en 10 lenguajes de programacion segun la composicion del dataset FIM.
- Uso de historial de ediciones en formato diff como parte del prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues en lenguaje natural: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Autocompletado en el editor Zed: el modelo se conecta como proveedor `open_ai_compatible_api` contra un servidor llama.cpp local en `http://localhost:8080/v1/completions` con `prompt_format: zeta2_1` y `max_output_tokens: 512`; es el caso de uso principal documentado por el autor.
- Relleno de huecos en pipelines de generacion de codigo: con pass@1 de 0,874 en HumanEval single-line y 0,660 en multi-line, es adecuado para completar funciones o expresiones a partir de prefijo y sufijo en herramientas de scaffolding.
- Edicion asistida con contexto de repositorio: el prompt Zeta 2.1 admite historial de ediciones en diff, por lo que puede integrarse en flujos que propongan cambios coherentes con commits recientes.
- Inferencia local en estacion de trabajo con una GPU de 32 GB: el archivo Q8_0 de 25,0 GiB cabe en una unica GPU con contexto de 8.192 tokens, lo que permite despliegue sin dependencia de la nube.
- Prototipado de asistentes de codigo en investigacion: al estar bajo licencia Gemma y en formato GGUF, sirve para experimentar con decodificacion greedy y comparar formatos de prompt frente a modelos como zeta-2.1.
- Servicio interno de completado para equipos pequenos: mediante `llama-server` con `-ngl 99 --special`, se puede exponer una API compatible con OpenAI para clientes internos, aceptando la latencia p50 de 820 ms medida en el benchmark interno.
- Evaluacion comparativa de modelos de next-edit: el autor publica el conjunto de resultados `tau-eval suite`, util como referencia para validar replicas o variantes cuantizadas.

## Benchmarks y rendimiento

Resultados publicados por el autor en `tau-eval suite` (split valid), pesos GGUF Q8_0 sobre NVIDIA RTX 5090 con `llama-server`, decodificacion greedy y contexto de 8.192 tokens. La puntuacion headline es la media de los tres scores de next-edit (line F0.5 con precision ponderada); `no_edit` y `p50 ms` se miden en el conjunto `internal`.

| Modelo | Headline | zeta-eval | nessie | internal | pass@1 | no_edit | p50 ms |
|---|---|---|---|---|---|---|---|
| zeta-2.1-q8 | 0.578 | 0.681 | 0.551 | 0.501 | 0.474 | 0.944 | 201 |
| sweep-1.5b-q8 | 0.433 | 0.479 | 0.479 | 0.341 | 0.400 | 0.806 | 445 |
| tau-26b-q8 | 0.330 | 0.331 | 0.350 | 0.307 | 0.650 | 0.694 | 820 |

Desglose de pass@1 por benchmark (HumanEval infilling y SAFIM, con tests ejecutados):

| Benchmark | tau-26b-q8 | zeta-2.1-q8 | Delta (bootstrap pareado al 95 %) |
|---|---|---|---|
| humaneval-single | 0.874 | 0.461 | +0.413 [+0.379, +0.445] |
| humaneval-multi | 0.660 | 0.282 | +0.378 [+0.332, +0.428] |
| humaneval-span | 0.700 | 0.598 | +0.102 [+0.054, +0.148] |
| safim-block | 0.450 | 0.480 | -0.030 [-0.074, +0.012] |
| safim-control | 0.564 | 0.548 | +0.016 [-0.024, +0.056] |

## Requisitos de hardware

- VRAM estimada: 25,0 GiB para el archivo Q8_0; el autor indica que cabe en una GPU de 32 GB con contexto de 8.192 tokens.
- GPU recomendadas: NVIDIA RTX 5090 (usada en los benchmarks publicados) o cualquier GPU con al menos 32 GB de VRAM.
- GPU de consumo: no cabe en tarjetas de 24 GB o menos en Q8_0; no se han publicado otras cuantizaciones para reducir el requisito.
- Opciones de despliegue: llama.cpp (`llama-server -m tau-26b-Q8_0.gguf --port 8080 -c 8192 -ngl 99 --special`), con integracion directa en Zed como proveedor compatible con la API de OpenAI. vLLM, Ollama y TGI no estan documentados para este artefacto.
- Latencia y throughput: p50 de 820 ms en el conjunto `internal` con decodificacion greedy sobre RTX 5090, aproximadamente 4 veces mas lento que zeta-2.1-q8 (201 ms). El throughput en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Headline next-edit | pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tau-26b-q8 | 25,2 B (MoE) | 8.192 | 0.330 | 0.650 | gemma | GGUF Q8_0 en Hugging Face |
| zeta-2.1-q8 | no disponible | no disponible | 0.578 | 0.474 | no disponible en la informacion (zed-industries/zeta se cita como Apache-2.0) | no disponible |
| sweep-1.5b-q8 | 1,5 B (segun nombre del modelo) | no disponible | 0.433 | 0.400 | Apache-2.0 (sweepai/sweep-next-edit-1.5B) | no disponible |

tau-26b supera claramente a zeta-2.1 en completado de codigo (pass@1 0,650 frente a 0,474), pero queda por detras en next-edit (headline 0,330 frente a 0,578) y es unas 4 veces mas lento. Frente a sweep-1.5b, tau-26b gana en pass@1 y pierde en headline de next-edit.

## Limitaciones y advertencias

- Next-edit inferior a zeta-2.1: headline -0,248 con intervalo del 95 % [-0,312, -0,180]. Encuentra mas lineas correctas (recall en nessie 0,395 frente a 0,312) pero edita con demasiada frecuencia y escribe de mas (precision en nessie 0,340 frente a 0,681).
- Las ediciones largas tienen baja precision y el 11 % de las respuestas en `nessie` son invalidas.
- Latencia p50 de 820 ms, unas 4 veces superior a zeta-2.1-q8 (201 ms).
- En SAFIM block el rendimiento es ligeramente inferior a zeta-2.1 (-0,030), con intervalo que incluye el cero.
- Ventana de contexto limitada a 8.192 tokens en la configuracion publicada.
- Licencia Gemma: deben revisarse sus condiciones de uso comercial antes de desplegar en produccion.
- No se declaran idiomas naturales soportados ni sesgos conocidos en la informacion disponible.
- Unica cuantizacion publicada (Q8_0), lo que impide ejecutarlo en GPUs de menos de 32 GB sin cuantizar por cuenta propia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nishtahir/tau-26b-GGUF
- Repositorio del proyecto: https://github.com/nishtahir/tau
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Dataset JetBrains/nessie-set: https://huggingface.co/datasets/JetBrains/nessie-set
- Dataset zed-industries/zeta: https://huggingface.co/datasets/zed-industries/zeta
- Dataset continuedev/instinct-data: https://huggingface.co/datasets/continuedev/instinct-data
- Paper FIM (Bavarian et al., 2022): https://arxiv.org/abs/2207.14255
- Paper SAFIM (Gong et al., 2024): https://arxiv.org/abs/2403.04814
- Modelo sweepai/sweep-next-edit-1.5B: https://huggingface.co/sweepai/sweep-next-edit-1.5B
