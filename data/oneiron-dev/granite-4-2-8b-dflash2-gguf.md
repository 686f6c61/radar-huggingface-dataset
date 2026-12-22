# oneiron-dev/granite-4.2-8b-dflash2-GGUF

## Resumen

Granite 4.2 8B DFlash2 es un modelo borrador (draft model) en formato GGUF desarrollado por oneiron-dev, pensado para acelerar la inferencia de ibm-granite/granite-4.2-8b mediante decodificación especulativa en llama.cpp. No es un modelo generativo independiente: se ejecuta en paralelo al modelo objetivo, propone los siguientes tokens y Granite los verifica en un solo paso, conservando únicamente los que acepta. Su función es reducir la latencia de decodificación en tareas de tool calling, código y razonamiento.

El modelo se distribuye bajo licencia Apache 2.0, con 740.468.736 parámetros declarados en los metadatos del Hub y un tamaño de repositorio de 1,9 GB. La variante recomendada Q4_K_M ocupa 0,44 GB en disco y añade aproximadamente 1,8 GB de VRAM sobre lo que consume Granite 4.2 8B (esta cifra corresponde al archivo BF16 más grande, no al cuantizado). Requiere llama.cpp b12377 o superior, que incorpora el tipo de especulación `draft-dflash2` mediante el PR #32016.

Según las mediciones del autor sobre 52 prompts retenidos en una RTX 4090, el borrador aporta una aceleración ponderada por tokens de 1,32x (de 144.377 a 190.618 tok/s) y una media por prompt de 1,66x. El mayor beneficio se observa en tool calls (2,47x), mientras que el chat abierto se ralentiza ligeramente (0,97x). Es relevante ahora porque permite mejorar el throughput de Granite 4.2 8B en despliegues de un solo usuario sin cambiar de modelo ni de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (draft model) sobre Granite 4.2 8B; arquitectura interna no disponible |
| Parametros totales | 740.468.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el ejemplo de despliegue usa `-c 2048`) |
| Tipos de cuantizacion | GGUF, con variante Q4_K_M recomendada y archivo BF16 mencionado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter diseñado específicamente para Granite 4.2 8B y no funciona con otros modelos. Su mecánica es la decodificación especulativa: el borrador genera una secuencia corta de tokens candidatos (hasta 7 con `--spec-draft-n-max 7`) y el modelo objetivo los valida en un único paso de forward, aceptando el prefijo coincidente. El autor indica que buscó en Hugging Face el 24 de noviembre de 2026 y no encontró otro drafter para Granite 4.2 8B, y que la búsqueda de n-gramas integrada en llama.cpp no produjo aceleración en sus pruebas.

No se han publicado en la información disponible detalles sobre la arquitectura interna del borrador (número de capas, dimensión, mecanismo de atención), el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El modelo se declara como finetune de ibm-granite/granite-4.2-8b en los metadatos del Hub.

## Capacidades

- Aceleración de la decodificación de Granite 4.2 8B mediante decodificación especulativa en llama.cpp.
- Mayor ganancia en tool calls (2,47x según el autor), seguida de código y razonamiento (aproximadamente 1,5x).
- Mantiene la ganancia con muestreo a temperatura 0,7 y 1,0.
- Funciona con decodificación greedy, aunque puede alterar el texto exacto que produciría Granite por sí solo.
- No aporta capacidades generativas propias: todas las capacidades (generación de texto, tool calling, razonamiento, código) provienen del modelo objetivo Granite 4.2 8B.
- Soporte de un solo usuario simultáneo con la configuración recomendada; con 4 a 8 usuarios requiere flags específicos y por encima de 8 usuarios el autor recomienda no usar el borrador.

## Casos de uso

- Aceleración de agentes con tool calling: en flujos donde el modelo encadena llamadas a funciones, el borrador reduce la latencia de cada turno de generación (2,47x medido por el autor), lo que se traduce en ciclos de agente más rápidos en despliegues de un solo usuario.
- Asistentes de código en local: para autocompletado y generación de fragmentos de código sobre Granite 4.2 8B en una estación de trabajo con GPU consumer, el borrador aporta aproximadamente 1,5x de velocidad en tareas de código sin cambiar el modelo base.
- Razonamiento paso a paso en entornos interactivos: en prompts de razonamiento con respuestas de longitud media, la aceleración de aproximadamente 1,5x reduce el tiempo hasta el primer token completo percibido por el usuario.
- Servicio de inferencia para un único usuario en llama-server: con la configuración recomendada (`-np 1`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7`), se obtiene el máximo throughput documentado (190.618 tok/s ponderados frente a 144.377 sin borrador en RTX 4090).
- Despliegue en servidor con 4 a 8 usuarios concurrentes: usando los flags de servicio multiusuario documentados por el autor, se mantiene una ganancia moderada respecto a Granite solo, aunque inferior al caso de un usuario.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio incluye comandos exactos de benchmark y datos JSON (`oneiron-release.json`), lo que facilita reproducir las mediciones y comparar con otras estrategias como la búsqueda de n-gramas de llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una RTX 4090, con 52 prompts retenidos, una petición a la vez, el 26 de noviembre de 2026:

| Metrica | Granite 4.2 8B solo | Con DFlash2 Q4_K_M | Aceleracion |
|---|---|---|---|
| Tokens por segundo (ponderado por tokens) | 144.377 | 190.618 | 1,32x |
| Aceleracion media por prompt | - | - | 1,66x |
| Tool calls | - | - | 2,47x |
| Codigo y razonamiento | - | - | ~1,5x |
| Chat abierto | - | - | 0,97x (ligeramente mas lento) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son mediciones de velocidad de decodificación, no de calidad.

## Requisitos de hardware

- VRAM adicional: aproximadamente 1,8 GB sobre lo que consume Granite 4.2 8B, medido con el archivo BF16 del borrador; la variante Q4_K_M recomendada ocupa 0,44 GB en disco.
- GPU recomendada en las mediciones del autor: NVIDIA RTX 4090.
- Compatibilidad con GPU consumer: sí, siempre que quede margen de VRAM tras cargar Granite 4.2 8B (Q4_K_M) más el borrador. El autor advierte explícitamente de comprobar que la tarjeta tiene espacio suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`) en versión b12377 o superior, con `--spec-type draft-dflash2`, `--spec-draft-n-max 7` y `--spec-draft-p-min 0`. El ejemplo usa `-ngl 99 -ngld 99 -c 2048 -np 1 -fa on --jinja`.
- Throughput estimado: 190.618 tok/s ponderados con el borrador frente a 144.377 tok/s sin él, en el escenario de un usuario y 52 prompts retenidos.
- Escalado: con 4 o más peticiones simultáneas el rendimiento cae por debajo de Granite solo; entre 4 y 8 usuarios existen flags específicos que conservan parte de la ganancia, y por encima de 8 el autor recomienda ejecutar Granite sin borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Granite 4.2 8B DFlash2 (este) | Draft model para decodificacion especulativa | 740.468.736 | No disponible (depende del objetivo) | 1,32x ponderado por tokens; 2,47x en tool calls (RTX 4090) | Apache 2.0 | Hugging Face (GGUF) |
| Granite 4.2 8B (objetivo) | LLM generativo | No disponible en la informacion | No disponible | Linea base de las mediciones (144.377 tok/s) | No disponible en la informacion | Hugging Face (`ibm-granite/granite-4.2-8b-GGUF`) |
| Busqueda de n-gramas integrada en llama.cpp | Drafting sin modelo | No aplica | No aplica | Sin aceleracion en las pruebas del autor | MIT (llama.cpp) | Incluida en llama.cpp |
| Otros drafters para Granite 4.2 8B | Draft model | No disponible | No disponible | No disponible | No disponible | El autor no encontro ninguno en Hugging Face a 24 de noviembre de 2026 |

## Limitaciones y advertencias

- El borrador solo funciona con Granite 4.2 8B; no es compatible con otros modelos.
- Puede alterar el texto exacto que produciría Granite por sí solo: con el borrador, la redacción cambió en 36 de los 52 prompts de prueba, incluso con decodificación greedy. El autor atribuye cada cambio a un empate cercano entre tokens. Si se necesita el texto idéntico de Granite, hay que prescindir del borrador.
- En chat abierto el rendimiento empeora ligeramente (0,97x); si el caso de uso es solo conversación, el autor recomienda no usar drafting.
- Con 4 o más peticiones concurrentes el rendimiento cae por debajo de Granite solo; por encima de 8 usuarios no debe usarse.
- Requiere llama.cpp b12377 o superior con soporte de `--spec-type draft-dflash2`; versiones anteriores no son compatibles.
- Consume VRAM adicional (aproximadamente 1,8 GB con el archivo BF16), lo que puede impedir el despliegue en GPUs con poco margen tras cargar el modelo objetivo.
- El modelo declara únicamente inglés como idioma soportado; el comportamiento multilingüe depende por completo de Granite 4.2 8B.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del borrador.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/granite-4.2-8b-dflash2-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- GGUF del modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/granite-4.2-8b-dflash2-GGUF/resolve/main/oneiron-release.json
- Release de llama.cpp b12377: https://github.com/ggml-org/llama.cpp/releases/tag/b12377
- PR de llama.cpp con soporte draft-dflash2: https://github.com/ggml-org/llama.cpp/pull/32016
- Commit de llama.cpp usado en el benchmark: https://github.com/ggml-org/llama.cpp/commit/4c4a0f0
