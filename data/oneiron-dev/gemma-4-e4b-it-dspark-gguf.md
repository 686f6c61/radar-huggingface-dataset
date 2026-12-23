# oneiron-dev/gemma-4-E4B-it-DSpark-GGUF

## Resumen

`oneiron-dev/gemma-4-E4B-it-DSpark-GGUF` es un modelo borrador (draft model) cuantizado en GGUF para decodificacion especulativa sobre `google/gemma-4-E4B-it`. Lo publica el usuario oneiron-dev y deriva del drafter DSpark de rasyosef, requantizado para consumir menos memoria y ejecutarse algo mas rapido en llama.cpp. No es un modelo de chat autonomo: se carga junto a Gemma 4 E4B y propone bloques de hasta 5 tokens que el modelo principal verifica en una sola pasada, aceptando el prefijo coincidente.

El paquete reporta una mejora de 1,72x en velocidad de decodificacion (de 180,00 a 310,04 tokens/s) medida en una RTX 4090 con un unico usuario, 80 prompts de MT-Bench y decodificacion greedy. El borrador ocupa unos 1,4 GB de VRAM adicionales sobre lo que ya requiere Gemma 4 E4B. Su relevancia practica es acotada: el propio autor marca el repositorio como superseded por `oneiron-dev/gemma-4-E4B-it-MTP-GGUF`, que declara 1,78x y menor uso de memoria, por lo que solo tiene sentido elegirlo si se necesita DSpark de forma especifica.

El repositorio tiene 3.978 descargas, 0 likes, licencia Apache 2.0, idioma declarado ingles y un tamano de 4,0 GB. Los metadatos del Hub indican 546.566.145 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa DSpark; arquitectura interna no detallada en la model card) |
| Parametros totales | 546.566.145 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096` para el servidor, no es una especificacion del modelo) |
| Tipos de cuantizacion | GGUF cuantizado; archivo recomendado `gemma-4-e4b-it-dspark-Q4_K_S_MW1Q8-hq4.gguf` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del borrador ni el proceso de entrenamiento. Se sabe que es un drafter DSpark, es decir, un modelo auxiliar que predice varios tokens futuros de forma especulativa para que el modelo objetivo (`google/gemma-4-E4B-it`) los valide en una sola pasada. El autor indica que partio del DSpark de rasyosef (`rasyosef/gemma-4-E4B-it-dspark`) y lo cuantizo para reducir memoria y aumentar ligeramente la velocidad. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica relevante es el mecanismo de decodificacion especulativa con verificacion en bloque: el borrador propone hasta 5 tokens (`--spec-draft-n-max 5`) y Gemma 4 E4B comprueba el bloque completo, conservando el prefijo que coincide. El autor advierte de un efecto secundario: verificar varios tokens a la vez puede desempatar empates muy ajustados entre dos tokens, de modo que el texto generado puede diferir ligeramente del que produciria Gemma sola incluso con decodificacion greedy.

## Capacidades

- Generacion de texto acelerada: no genera texto por si mismo en produccion, sino que acelera la decodificacion de Gemma 4 E4B mediante propuestas especulativas.
- Decodificacion especulativa DSpark: soporta bloques de hasta 5 tokens propuestos y verificados en una pasada.
- Integracion con llama.cpp: requiere una build de llama.cpp con soporte de `gemma4` y `--spec-type draft-dspark`.
- Compatibilidad limitada al modelo objetivo: solo funciona con Gemma 4 E4B; el autor indica explicitamente que no sirve con otros modelos.
- Soporte de tool calling: no disponible en la informacion proporcionada (depende del modelo objetivo, no del borrador).
- Capacidades de agente y razonamiento multi-paso: no disponibles en el borrador (las hereda el modelo principal).
- Capacidades multilingues: el borrador declara solo ingles; el comportamiento multilingue depende de Gemma 4 E4B.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada; el comando de ejemplo incluye `--no-mmproj`, lo que sugiere que no se carga el proyector multimodal del modelo principal.

## Casos de uso

- Inferencia local de un solo usuario en RTX 4090: cargar Gemma 4 E4B en Q4_K_M junto con este borrador y activar `--spec-type draft-dspark` para pasar de 180,00 a 310,04 tokens/s en decodificacion greedy, segun la medicion del autor.
- Asistentes conversacionales interactivos de baja latencia: en escenarios de chat individual con prompts cortos o medios, la aceleracion de decodificacion reduce el tiempo hasta el primer bloque completo de respuesta, util para interfaces en tiempo real.
- Evaluacion y benchmarking de decodificacion especulativa: el repositorio sirve como referencia reproducible para comparar DSpark frente a MTP en llama.cpp con el mismo modelo objetivo y el mismo hardware.
- Despliegue en estaciones de trabajo con VRAM ajustada: el borrador anade unos 1,4 GB sobre Gemma 4 E4B, por lo que es viable en tarjetas de 16-24 GB que ya ejecutan el modelo principal en cuantizacion Q4.
- Generacion de texto por lotes pequenos con un unico flujo: en pipelines donde la latencia por token importa y no hay concurrencia, la decodificacion especulativa aporta ganancia sin cambiar el modelo de calidad.
- Experimentacion con cuantizaciones hibridas GGUF: el archivo `Q4_K_S_MW1Q8-hq4.gguf` permite estudiar el equilibrio entre precision del borrador, memoria y tasa de aceptacion de tokens.

## Benchmarks y rendimiento

| Metrica | Gemma 4 E4B solo | Con DSpark | Mejora |
|---|---|---|---|
| Velocidad de decodificacion (tokens/s) | 180,00 | 310,04 | 1,72x |
| Memoria pico con borrador | no disponible | 5056 MiB | no disponible |
| Mejora por categoria (MT-Bench) | no disponible | no disponible | 1,309x (roleplay) a 2,834x (matematicas) |
| Comparacion con MTP (referencia del autor) | no disponible | no disponible | 1,72x (DSpark) frente a 1,78x (MTP) |

Condiciones de medida declaradas por el autor: RTX 4090, un unico usuario, 80 prompts de MT-Bench, decodificacion greedy, tasas ponderadas con los ajustes de benchmark (no los valores por defecto del servidor). El autor advierte que la comparacion 1,72x frente a 1,78x procede de conjuntos de prompts distintos y no debe leerse como una diferencia exacta.

## Requisitos de hardware

- VRAM adicional del borrador: aproximadamente 1,4 GB sobre lo que consume Gemma 4 E4B; memoria pico total reportada de 5056 MiB con el borrador cargado.
- GPU recomendada segun la medicion del autor: NVIDIA RTX 4090.
- Compatibilidad con GPU de consumo: si, siempre que quede margen de unos 1,4 GB tras cargar Gemma 4 E4B en Q4_K_M; no se especifican modelos concretos adicionales.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de `gemma4` y `--spec-type draft-dspark`; no se mencionan vLLM, TGI ni Ollama.
- Ajustes de lanzamiento del ejemplo: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 5 --spec-draft-p-min 0`.
- Throughput estimado: 310,04 tokens/s con DSpark frente a 180,00 tokens/s sin borrador en las condiciones de benchmark indicadas.
- Nota de concurrencia: el autor senala que el drafting suele beneficiar a un unico usuario; con varios usuarios puede ser mas rapido usar decodificacion por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Estado |
|---|---|---|---|---|---|---|
| oneiron-dev/gemma-4-E4B-it-DSpark-GGUF | Borrador DSpark GGUF | 546.566.145 | no disponible | 1,72x (310,04 tokens/s) | apache-2.0 | Superseded |
| oneiron-dev/gemma-4-E4B-it-MTP-GGUF | Borrador MTP GGUF | no disponible | no disponible | 1,78x, menor memoria | no disponible | Version recomendada por el autor |
| rasyosef/gemma-4-E4B-it-dspark | Borrador DSpark original | no disponible | no disponible | mas lento y con mas memoria que la version cuantizada | no disponible | Origen de este paquete |

## Limitaciones y advertencias

- Repositorio superseded: el autor recomienda usar `oneiron-dev/gemma-4-E4B-it-MTP-GGUF`, mas rapido y con menor consumo de memoria.
- Dependencia estricta del modelo objetivo: solo funciona con Gemma 4 E4B y no con otros modelos.
- Cambios en la salida: la verificacion en bloque puede desempatar empates ajustados entre tokens, alterando ligeramente el texto respecto a Gemma sola incluso con decodificacion greedy; si se necesita exactamente la salida del modelo principal, hay que prescindir del drafting.
- Beneficio limitado en concurrencia: con varios usuarios, la decodificacion por lotes puede superar al drafting.
- Requisito de version de llama.cpp: hace falta una build con soporte de `gemma4` y `--spec-type draft-dspark`; no funciona en versiones antiguas.
- Memoria adicional: unos 1,4 GB de VRAM extra que pueden impedir el despliegue en GPU con poco margen.
- Idioma: el borrador declara solo ingles; el soporte multilingue depende del modelo principal.
- Sesgos y alucinacion: no hay informacion especifica del borrador; los riesgos heredados son los de Gemma 4 E4B.
- Licencia: Apache 2.0 en este repositorio; deben revisarse aparte los terminos de `google/gemma-4-E4B-it` para uso comercial del modelo objetivo.
- Datos no disponibles: arquitectura interna, contexto nativo, proceso de entrenamiento y benchmarks por categoria mas alla del rango 1,309x-2,834x.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-DSpark-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Borrador DSpark original: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark
- Version recomendada (MTP): https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-GGUF
- GGUF de Gemma 4 E4B usado en los ejemplos: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-DSpark-GGUF/resolve/main/oneiron-release.json
