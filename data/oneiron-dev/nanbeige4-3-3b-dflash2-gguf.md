# oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF

## Resumen

Nanbeige4.3-3B-DFlash2-GGUF es un modelo borrador (*draft model*) en formato GGUF para decodificacion especulativa sobre el modelo objetivo Nanbeige4.3-3B. Lo publica el usuario oneiron-dev y deriva de la conversion en BF16 del borrador oficial Nanbeige/Nanbeige4.3-3B-Dflash2 (licencia Apache 2.0). Su proposito no es generar respuestas por si mismo, sino proponer tokens que el modelo objetivo verifica en paralelo, acelerando la inferencia en llama.cpp.

El borrador emplea la arquitectura DFlash2 con `block_size=8`, cinco capas de atencion completa y cinco *target taps* distribuidos sobre las 44 capas en bucle del objetivo. La variante principal aplica cuantizacion sensible (`Q4_0_D2`, con selector y proyecciones de convolucion causal en F16) y reduce la cabeza `lm_head` de 166.144 tokens a 32K, 65K o 98K mediante `d2t` nativo, lo que recorta el ancho de banda de la cabeza sin tocar el motor.

La relevancia actual es doble: por un lado, demuestra una aceleracion de hasta 2,338x sobre decodificacion simple en una RTX 4090 (298,06 tok/s frente a 127,48 tok/s); por otro, esta version esta marcada como **superseded** y el propio autor recomienda migrar a Nanbeige4.3-3B-DFlash2-v1-GGUF, que alcanza 272 tok/s con 2,16x de aceleracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (borrador especulativo sobre transformer en bucle; `block_size=8`, 5 capas de atencion completa, 5 target taps sobre 44 capas) |
| Parametros totales | 973.141.248 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de ejecucion usa `-c 65536` para el objetivo |
| Tipos de cuantizacion | Q4_0-mix (vocabulario completo), Q4_0_D2 (selector y convoluciones en F16), VocaTrim d2t 32K/65K/98K en Q4_0 y Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 disenado para acompanar a Nanbeige4.3-3B, un objetivo de 3B con 44 capas en bucle. El borrador consta de cinco capas de atencion completa, opera con bloques de 8 tokens y consume cinco *target taps* extraidos de las capas del objetivo. La variante `Q4_0_D2` preserva sensibilidad manteniendo en F16 el selector y las proyecciones de convolucion causal, mientras que `VocaTrim d2t` reduce la cabeza de vocabulario de 166.144 a 32K, 65K o 98K tokens mediante un mapeo nativo `d2t`, sin parches en el motor.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la informacion proporcionada no los detalla. La innovacion tecnica destacable es la combinacion de cuantizacion selectiva por sensibilidad y recorte de vocabulario en la cabeza del borrador, que reduce el coste de memoria y ancho de banda manteniendo la verificacion exacta del objetivo. El borrador se ejecuta con `--spec-type draft-dflash2` en llama.cpp upstream (b13171 / v1.1.0 o superior).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Nanbeige4.3-3B (no es un modelo de generacion autonoma).
- Verificacion exacta delegada en el modelo objetivo: el borrador no altera la distribucion final del objetivo.
- Compatible con muestreo greedy y no greedy (`--spec-draft-sampling probabilistic` mejora la aceptacion en `T=0.6`, `top_p=0.95`, `top_k=20`).
- Soporte de tool calling, agentes y razonamiento multi-paso: heredado del objetivo, no implementado por el borrador.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: usar el borrador junto a Nanbeige4.3-3B-Q6_K con `--spec-type draft-dflash2` para pasar de 127,48 tok/s a 298,06 tok/s en una RTX 4090, reduciendo latencia en servicios de chat.
- Servidores de atencion al cliente con contexto largo: el ejemplo de ejecucion fija `-c 65536` y `-np 1`, por lo que el borrador acelera conversaciones multi-turno de hasta 65K tokens con verificacion exacta del objetivo.
- Generacion de codigo en pipelines de CI/CD: en la categoria `coding` el borrador alcanza 286,56 tok/s (2,248x) con longitud aceptada de 3,58, adecuado para autocompletado y revision de codigo en lote.
- Extraccion estructurada de datos: la categoria `extraction` logra 378,68 tok/s (2,987x) y 4,80 tokens aceptados por paso, el mejor rendimiento por categoria, util para parseo de documentos y formularios.
- Razonamiento matematico y STEM en entornos interactivos: `math` alcanza 350,87 tok/s (2,748x) y `reasoning` 335,98 tok/s (2,635x), apropiado para tutores o asistentes de resolucion de problemas.
- Despliegue en estaciones de trabajo con GPU consumer: el pico de VRAM con objetivo Q6_K, borrador ganador y cache KV `q8_0` es de 5034 MiB, lo que permite ejecutar el conjunto en una RTX 4090 de 24 GB con margen amplio.
- Evaluacion comparativa de borradores especulativos: el repositorio incluye el protocolo de benchmark (MT-Bench 80, orden A/B/B/A, dos lineas base en frio), util para reproducir y comparar variantes de cuantizacion.

## Benchmarks y rendimiento

Benchmark en RTX 4090 con llama.cpp b13171, 80 prompts de MT-Bench, decodificacion greedy, cache KV `q8_0`:

| Arm | tok/s ponderados | vs Plain (IC bootstrap) | vs `ngram-mod` | Long. aceptada | VRAM pico (MiB) | Divergencias del borrador |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (Nanbeige4.3-3B-Q6_K) | 127,48 | baseline | — | — | 3988 | — |
| `ngram-mod` | 135,24 | 1,061x | baseline | — | — | — |
| Oficial Q8_0 | 287,16 | 2,253x | — | 3,72 | — | — |
| Oficial Q4_K_M | 296,13 | 2,323x | — | 3,71 | — | — |
| DFlash2 Q4_0-mix (vocab completo) | 298,06 | 2,338x [2,233; 2,446] | 2,204x | 3,73 | 5034 | 0 |
| DFlash2 Q4_0_D2 (vocab completo) | 296,28 | 2,324x [2,220; 2,434] | 2,191x | 3,73 | 5132 | 0 |
| Q4_0_D2 + d2t-32K Q4_0 | 277,78 | 2,179x [2,087; 2,278] | 2,054x | 3,33 | 5274 | 0 |
| Q4_0_D2 + d2t-65K Q4_0 | 292,87 | 2,297x [2,198; 2,402] | 2,166x | 3,54 | 5368 | 0 |
| Q4_0_D2 + d2t-98K Q4_0 | 297,65 | 2,335x [2,232; 2,442] | 2,201x | 3,62 | 5486 | 0 |
| Q4_0_D2 + d2t-32K Q8_0 | 278,41 | 2,184x [2,090; 2,283] | 2,059x | 3,36 | 5322 | 0 |
| Q4_0_D2 + d2t-65K Q8_0 | 290,79 | 2,281x [2,183; 2,385] | 2,150x | 3,56 | 5464 | 0 |

Desglose por categoria para DFlash2 Q4_0-mix (vocab completo):

| Categoria | tok/s ponderados | vs Plain | Long. aceptada |
|---|---:|---:|---:|
| coding | 286,56 | 2,248x | 3,58 |
| extraction | 378,68 | 2,987x | 4,80 |
| humanities | 272,18 | 2,133x | 3,40 |
| math | 350,87 | 2,748x | 4,41 |
| reasoning | 335,98 | 2,635x | 4,22 |
| roleplay | 261,77 | 2,051x | 3,26 |
| stem | 245,53 | 1,926x | 3,06 |
| writing | 301,55 | 2,361x | 3,77 |

Muestreo no greedy (`T=0.6`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo simple 127,68 tok/s; borrador greedy 251,46 tok/s (1,970x, 3,15 de longitud aceptada); borrador probabilistico 280,50 tok/s (2,197x, 3,51).

## Requisitos de hardware

- VRAM pico medida con objetivo Nanbeige4.3-3B-Q6_K, borrador ganador y cache KV `q8_0`: 5034 MiB; el objetivo solo consume 3988 MiB, por lo que el borrador anade 1046 MiB.
- GPU de referencia del benchmark: NVIDIA RTX 4090 (24 GB). Cabe con holgura en GPU consumer de gama alta; el pico de 5 GB sugiere compatibilidad con tarjetas de 8 GB o superiores, aunque no se han publicado mediciones en otras GPU.
- Opciones de despliegue: llama.cpp upstream (v1.1.0 / b13171 o superior) con `llama-server`, `-ngl 99 -ngld 99`, `-fa on` y `--spec-type draft-dflash2`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 298,06 tok/s ponderados en RTX 4090 con decodificacion greedy; 280,50 tok/s con muestreo probabilistico; `--spec-draft-n-max 7` seleccionado en un conjunto de desarrollo disjunto de 8 prompts sinteticos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 4090) | Licencia | Estado |
|---|---|---|---|---|---|
| oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF (este) | 973M | no disponible | 298,06 tok/s, 2,338x | Apache 2.0 | Superseded |
| oneiron-dev/Nanbeige4.3-3B-DFlash2-v1-GGUF | no disponible | no disponible | 272 tok/s, 2,16x | no disponible | Recomendado por el autor |
| Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF (oficial) | no disponible | no disponible | 287,16 tok/s (Q8_0) / 296,13 tok/s (Q4_K_M) | Apache 2.0 | Vigente |
| `ngram-mod` (linea base en llama.cpp) | no aplica | no disponible | 135,24 tok/s, 1,061x | no disponible | Linea base |

La comparativa entre este repositorio y la v1 no es homogenea: el propio autor advierte que se midieron en conjuntos o con medidas distintas y no constituyen una comparacion equivalente.

## Limitaciones y advertencias

- Version obsoleta: la model card marca explicitamente este release como superseded y recomienda Nanbeige4.3-3B-DFlash2-v1-GGUF. No debe usarse en nuevos despliegues.
- Dependencia estricta del motor: requiere llama.cpp upstream con soporte `nanbeige` y `--spec-type draft-dflash2` (b13171 / v1.1.0 o superior); no funciona en versiones anteriores.
- No es un modelo autonomo: no genera respuestas finales ni tiene capacidades propias de razonamiento, tool calling o agentes; todo ello depende del modelo objetivo.
- Idiomas limitados a ingles y chino segun los metadatos del Hub.
- Riesgo de alucinacion: no aplica de forma directa al borrador, ya que el objetivo verifica cada token; el riesgo reside en el modelo objetivo.
- El rendimiento depende del dominio: `stem` (1,926x) y `roleplay` (2,051x) muestran las ganancias mas bajas, mientras que `extraction` (2,987x) y `math` (2,748x) son las mas altas.
- El recorte de vocabulario (`d2t-32K`) reduce la longitud aceptada de 3,73 a 3,33 y el throughput a 277,78 tok/s, ademas de incrementar ligeramente la VRAM pico (5274 MiB frente a 5034 MiB).
- No se han publicado mediciones en GPU distintas de la RTX 4090 ni datos de latencia en otros motores de inferencia.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF
- Version recomendada (v1): https://huggingface.co/oneiron-dev/Nanbeige4.3-3B-DFlash2-v1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Borrador oficial GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- Borrador oficial (pesos): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
