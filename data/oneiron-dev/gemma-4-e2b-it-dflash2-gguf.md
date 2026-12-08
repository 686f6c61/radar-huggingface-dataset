# oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF

## Resumen

Gemma-4-E2B-it DFlash2 es un modelo borrador (draft model) en formato GGUF para decodificacion especulativa sobre `google/gemma-4-E2B-it` en `llama.cpp`. Lo publica `oneiron-dev` (Oneiron) como conversion del modelo `rasyosef/gemma-4-E2B-it-dflash2` con `block_size=8`, bajo licencia Apache 2.0. No es un modelo de proposito general: su funcion es acelerar la inferencia del modelo objetivo mediante el tipo de especulacion `draft-dflash2`, sin necesidad de parches ni cambios en el cliente.

El modelo cuenta con 323.042.560 parametros (unos 323 M) y comparte los embeddings y el `lm_head` del modelo objetivo, por lo que su huella es reducida: el repo ocupa 0,6 GB y el fichero Q8_0 pesa 359 MB. Esta pensado para inferencia local en una sola GPU, desde una RTX 4090 de 24 GB hasta tarjetas mas modestas que puedan alojar el objetivo de 2B.

Su relevancia practica esta en el rendimiento medido: en un benchmark retenido de 80 prompts con decodificacion greedy sobre RTX 4090, la variante Q8_0 alcanza 312,31 tok/s frente a 223,49 tok/s del objetivo sin especulacion, un factor de 1,398x con intervalo de confianza bootstrap de [1,347, 1,453]. Las ganancias son especialmente altas en matematicas (1,781x) y extraccion (1,662x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador de decodificacion especulativa DFlash2, `block_size=8`) |
| Parametros totales | 323.042.560 (aprox. 323 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como propiedad del borrador; el benchmark usa `-c 4096` en el servidor |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en la tecnica DFlash2, con `block_size=8`, derivado de `rasyosef/gemma-4-E2B-it-dflash2` y asociado al objetivo `google/gemma-4-E2B-it`. Comparte los embeddings y el `lm_head` del modelo objetivo, lo que explica su tamano contenido de unos 323 M de parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion principal es la integracion nativa en `llama.cpp` upstream: se carga con el flag `-md` y `--spec-type draft-dflash2` a partir de la version `b12377`, sin necesidad de parches ni modificaciones en el cliente. El sistema admite verificacion multi-fila de tokens candidatos y, para muestreo no greedy, un modo probabilistico (`--spec-draft-sampling probabilistic`). La longitud de aceptacion en vivo medida fue de 3,08 tokens por paso con Q8_0.

## Capacidades

- Aceleracion de inferencia del objetivo `gemma-4-E2B-it` mediante decodificacion especulativa DFlash2.
- Generacion de texto heredada del modelo objetivo (chat, codigo, matematicas, razonamiento, extraccion, roleplay, escritura, STEM) con el objetivo de 2B.
- Soporte de verificacion multi-fila de tokens candidatos durante la decodificacion.
- Compatibilidad con muestreo greedy y con muestreo probabilistico (`--spec-draft-sampling probabilistic`).
- Integracion con `llama-server` y endpoints compatibles (`endpoints_compatible`).
- No dispone de capacidades propias de vision, audio ni tool calling; estas dependen exclusivamente del modelo objetivo.

## Casos de uso

- Aceleracion de asistentes de codigo en local: sobre una RTX 4090, el borrador Q8_0 rinde 1,484x en la categoria coding, lo que reduce la latencia percibida en autocompletado y generacion de funciones en un unico flujo de usuario.
- Resolucion de problemas matematicos paso a paso: con 1,781x de aceleracion en math y una longitud de aceptacion de 4,03 tokens, es el escenario donde mas se amortiza el borrador en inferencia interactiva.
- Extraccion estructurada de datos: la categoria extraction alcanza 1,662x, adecuada para pipelines que convierten texto libre en JSON o campos tabulares con el modelo objetivo.
- Chat multi-turno de un solo usuario: con 1,190x en roleplay y 1,242x en writing, mejora la fluidez en conversaciones locales sin sacrificar calidad, manteniendo el objetivo de 2B.
- Razonamiento y tareas STEM en estaciones de trabajo modestas: el pico de VRAM medido con objetivo Q4_K_M, borrador ganador y cache KV q8_0 a `-c 4096` es de 3000 MiB, lo que permite desplegarlo en GPUs de gama media.
- Despliegue en `llama-server` con endpoints compatibles: util para prototipos y demos que ya usan la API de llama.cpp y quieren ganar throughput sin cambiar el cliente.
- Evaluacion comparativa de tecnicas de especulacion: sirve como referencia reproducible frente a `ngram-mod` o Unsloth MTP en el mismo build de llama.cpp.

## Benchmarks y rendimiento

Benchmark retenido del autor: `NE-109-gemma4-e2b-mtbench80-v5`, 80 prompts en 8 categorias balanceadas, decodificacion greedy, un solo usuario, `-c 4096`, cache KV `q8_0`, RTX 4090, llama.cpp upstream. Orden A/B/B/A por bloques con dos lineas base en frio (dispersion A/A del 3,29%).

| Variante | Tok/s ponderados | vs Plain (IC bootstrap) | vs `ngram-mod` | Longitud de aceptacion en vivo |
|---|---:|---:|---:|---:|
| Objetivo sin especulacion (dos ejecuciones en frio) | 223,49 | linea base | — | — |
| `ngram-mod` | 222,91 | 0,997x | linea base | — |
| Unsloth MTP | 360,68 | 1,614x | — | 3,14 |
| DFlash2 Q4_K_M | 297,63 | 1,332x [1,283, 1,385] | 1,335x | 3,04 |
| DFlash2 Q8_0 | 312,31 | 1,398x [1,347, 1,453] | 1,401x | 3,08 |

Desglose por categoria para DFlash2 Q8_0:

| Categoria | vs Plain | Longitud de aceptacion en vivo |
|---|---:|---:|
| coding | 1,484x | 3,22 |
| extraction | 1,662x | 3,78 |
| humanities | 1,295x | 2,79 |
| math | 1,781x | 4,03 |
| reasoning | 1,398x | 3,11 |
| roleplay | 1,190x | 2,66 |
| stem | 1,323x | 2,86 |
| writing | 1,242x | 2,73 |

## Requisitos de hardware

- VRAM pico medida: 3000 MiB con objetivo `gemma-4-E2B-it-Q4_K_M`, borrador ganador y cache KV `q8_0` a `-c 4096`.
- GPU de referencia del benchmark: RTX 4090 (24 GB); el autor indica que sirve para tarjetas mas pequenas con objetivos de 2B.
- Cabe en GPUs de consumo: si, con margen amplio en tarjetas de 8 GB o superiores al usar objetivo Q4_K_M.
- Despliegue: `llama-server` de `llama.cpp` version `b12377` o superior, con `-md`, `-ngl 99`, `-ngld 99`, `-fa on` y `--spec-type draft-dflash2`.
- Throughput medido: 312,31 tok/s ponderados con Q8_0 y 297,63 tok/s con Q4_K_M, frente a 223,49 tok/s sin especulacion.
- Concurrencia: para dos a cuatro slots simultaneos, el autor recomienda `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso, la decodificacion por lotes sin especulacion es mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Rendimiento (vs Plain) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 Q8_0 (este) | 323 M | Borrador DFlash2, `block_size=8` | 1,398x | Apache 2.0 | GGUF en HF |
| DFlash2 Q4_K_M (este) | 323 M | Borrador DFlash2, `block_size=8` | 1,332x | Apache 2.0 | GGUF en HF |
| Unsloth MTP | no disponible | Borrador MTP | 1,614x | no disponible | llama.cpp |
| `ngram-mod` | no aplica | Especulacion por n-gramas | 0,997x | integrado en llama.cpp | llama.cpp |

El borrador Unsloth MTP supera en throughput bruto a DFlash2 Q8_0 en este benchmark (360,68 frente a 312,31 tok/s), aunque DFlash2 ofrece mayor ganancia relativa en math y extraction segun el desglose por categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el resto de idiomas depende del objetivo y no esta validado.
- No es un modelo autonomo: requiere cargarse junto al objetivo `gemma-4-E2B-it` y no aporta capacidades propias mas alla de la aceleracion.
- Con alta concurrencia (dos a cuatro slots) el rendimiento puede degradarse; bajo batching intenso, la decodificacion sin especulacion es mas rapida.
- En empates cercanos al argmax, la verificacion multi-fila puede alterar la eleccion en matmuls cuantizados; el autor verifico que las divergencias del run tenian margen de logit superior a 0,50 y cero divergencias al replicar secuencialmente.
- Requiere `llama.cpp` `b12377` o superior; versiones anteriores no reconocen `--spec-type draft-dflash2`.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo de 2B, no caracterizados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `google/gemma-4-E2B-it` antes de desplegar en produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado fuera del benchmark del autor.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Borrador original: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
- Objetivo cuantizado usado en el benchmark: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Sitio del autor: https://oneiron.dev
