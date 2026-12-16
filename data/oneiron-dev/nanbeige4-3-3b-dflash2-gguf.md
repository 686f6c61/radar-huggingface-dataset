# oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF

## Resumen

Nanbeige4.3-3B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario oneiron-dev a partir del modelo base Nanbeige/Nanbeige4.3-3B y de su variante oficial DFlash2. Su funcion no es generar texto de forma autonoma, sino acelerar la inferencia del modelo objetivo Nanbeige4.3-3B en llama.cpp mediante el mecanismo DFlash2 (`--spec-type draft-dflash2`), que verifica en paralelo rafagas de hasta 7 tokens en una sola pasada de las 44 capas del target.

El artefacto se distribuye en formato GGUF y combina cuantizacion Q4_0 con preservacion de sensibilidad (proyecciones de selector y convolucion causal en F16) y una tecnica propia de recorte de vocabulario denominada VocaTrim d2t, que reduce el `lm_head` del borrador de 166.144 tokens a cabezas de 32K, 65K o 98K. Segun las mediciones del autor en una RTX 4090, el borrador Q4_0-mix eleva el rendimiento del target de 127,48 a 298,06 tok/s (2,338x) con una longitud de aceptacion media de 3,73 tokens y 5.034 MiB de VRAM pico.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como la via practica para reducir la latencia de modelos de 3B en hardware de consumo, y este paquete ofrece un borrador listo para usar en `llama.cpp` upstream (b13171 / v1.1.0+) sin parches al motor, con licencia Apache 2.0 y pesos derivados de la conversion BF16 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DFlash2 sobre target "looped" de 44 capas; `block_size=8`, 5 capas de atencion completa, 5 taps sobre el target |
| Parametros totales | 973.141.248 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del borrador; el ejemplo de ejecucion usa `-c 65536` para el target |
| Tipos de cuantizacion | Q4_0 (cuerpo Q4_0_D2, cabeza Q4_0); selector y proyecciones de convolucion causal en F16; variantes de cabeza VocaTrim d2t en Q4_0 y Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa disenado para el target Nanbeige4.3-3B, que emplea una arquitectura "looped" de 44 capas. El borrador DFlash2 opera con `block_size=8`, dispone de 5 capas de atencion completa y consume 5 taps distribuidos a lo largo de las 44 capas del target, lo que le permite proponer rafagas paralelas de hasta 7 tokens que el modelo objetivo verifica en una unica pasada. La verificacion es exacta respecto al target, de modo que la decodificacion especulativa no altera la distribucion de salida.

La innovacion principal del paquete es la combinacion de dos tecnicas. Por un lado, la cuantizacion Q4_0_D2 preserva en F16 el selector y las proyecciones de convolucion causal, que son las componentes mas sensibles a la cuantizacion en este tipo de borradores. Por otro, VocaTrim d2t reduce la cabeza `lm_head` del borrador, que originalmente cubre 166.144 tokens, a cabezas de 32K, 65K o 98K mediante un mapeo nativo `d2t` soportado por llama.cpp, lo que disminuye el ancho de banda de la cabeza sin modificar el motor. Los pesos derivan de la conversion BF16 oficial Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto acelerada como borrador especulativo para el target Nanbeige4.3-3B en llama.cpp.
- Verificacion exacta de tokens propuestos: el autor reporta 0 divergencias greedy de margen amplio atribuibles al borrador.
- Decodificacion especulativa con profundidad configurable (`--spec-draft-n-max 7`) y muestreo greedy o probabilistico (`--spec-draft-sampling probabilistic`).
- Compatibilidad con `llama-server` y el formato de plantilla `--jinja`.
- Soporte de cache KV cuantizada (`q8_0`) en la configuracion de referencia.
- Capacidades multilingues heredadas del target: ingles y chino.
- No dispone de capacidades propias de vision, audio, tool calling ni modo de razonamiento: su funcion es exclusivamente acelerar al modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia en hardware de consumo: desplegando el target Nanbeige4.3-3B-Q6_K junto con este borrador en una RTX 4090 se alcanzan 298,06 tok/s con 5.034 MiB de VRAM pico, lo que permite atender conversaciones interactivas con `llama-server` y una unica ranura (`-np 1`).
- Generacion de codigo asistida en IDE: la categoria coding del benchmark rinde 286,56 tok/s (2,248x sobre el target sin borrador) con 3,58 tokens aceptados por paso, adecuado para autocompletado y generacion de fragmentos en local.
- Extraccion estructurada de informacion: la categoria extraction alcanza 378,68 tok/s (2,987x) y 4,80 tokens aceptados por paso, el mejor resultado por categoria, lo que la hace idonea para pipelines de parseo de documentos y formularios.
- Razonamiento matematico y tareas STEM en local: math rinde 350,87 tok/s (2,748x) y reasoning 335,98 tok/s (2,635x), con lo que se pueden ejecutar cadenas de razonamiento largas en una GPU de consumo sin degradar la calidad del target.
- Evaluacion comparativa de tecnicas de aceleracion: el repo incluye brazos de benchmark con `ngram-mod`, Q8_0, Q4_K_M y las variantes VocaTrim, utiles como referencia reproducible para medir el impacto de cuantizar el borrador.
- Despliegue con muestreo no greedy: con `--spec-draft-sampling probabilistic` y temperatura 0,6 se obtienen 280,50 tok/s (2,197x) frente a 251,46 tok/s del borrador greedy, relevante para aplicaciones de escritura creativa y roleplay donde se requiere diversidad.
- Reduccion de ancho de banda en entornos con memoria limitada: las cabezas VocaTrim de 32K y 65K permiten recortar el coste de la cabeza del borrador a cambio de una ligera perdida de aceptacion (3,33 y 3,54 tokens frente a 3,73).

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con llama.cpp upstream b13171, 80 prompts de MT-Bench, decodificacion greedy, un solo usuario y cache KV `q8_0`:

| Brazo | tok/s ponderados | vs Plain (IC bootstrap) | Long. aceptacion | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| Plain target (Q6_K, dos ejecuciones en frio) | 127,48 | baseline | — | 3988 |
| `ngram-mod` | 135,24 | 1,061x | — | — |
| Official Q8_0 (Dflash2-GGUF) | 287,16 | 2,253x | 3,72 | — |
| Official Q4_K_M (Dflash2-GGUF) | 296,13 | 2,323x | 3,71 | — |
| DFlash2 Q4_0-mix (vocabulario completo) | 298,06 | 2,338x [2,233; 2,446] | 3,73 | 5034 |
| DFlash2 Q4_0_D2 (vocabulario completo) | 296,28 | 2,324x [2,220; 2,434] | 3,73 | 5132 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-32K Q4_0 | 277,78 | 2,179x [2,087; 2,278] | 3,33 | 5274 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 292,87 | 2,297x [2,198; 2,402] | 3,54 | 5368 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 297,65 | 2,335x [2,232; 2,442] | 3,62 | 5486 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-32K Q8_0 | 278,41 | 2,184x [2,090; 2,283] | 3,36 | 5322 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 290,79 | 2,281x [2,183; 2,385] | 3,56 | 5464 |

Desglose por categoria para DFlash2 Q4_0-mix (vocabulario completo):

| Categoria | tok/s ponderados | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 286,56 | 2,248x | 3,58 |
| extraction | 378,68 | 2,987x | 4,80 |
| humanities | 272,18 | 2,133x | 3,40 |
| math | 350,87 | 2,748x | 4,41 |
| reasoning | 335,98 | 2,635x | 4,22 |
| roleplay | 261,77 | 2,051x | 3,26 |
| stem | 245,53 | 1,926x | 3,06 |
| writing | 301,55 | 2,361x | 3,77 |

Muestreo no greedy (T=0,6, top_p=0,95, top_k=20, 16 prompts): target plano 127,68 tok/s; borrador greedy 251,46 tok/s (1,970x, 3,15 de aceptacion); borrador probabilistico 280,50 tok/s (2,197x, 3,51 de aceptacion).

## Requisitos de hardware

- VRAM pico medida con target Nanbeige4.3-3B-Q6_K, borrador ganador y cache KV `q8_0`: 5.034 MiB (target solo: 3.988 MiB; sobrecoste del borrador: 1.046 MiB).
- GPU de referencia: NVIDIA RTX 4090 con `-ngl 99 -ngld 99` (todas las capas del target y del borrador en GPU).
- Cabe en GPU de consumo: si, con al menos 6 GB de VRAM libre para la configuracion medida; las variantes VocaTrim suben el pico hasta 5.486 MiB.
- No se han publicado mediciones en A100, H100 ni otras GPU en la informacion disponible.
- Despliegue: llama.cpp upstream (v1.1.0 / b13171 o superior) con soporte de `nanbeige` y `--spec-type draft-dflash2`; el ejemplo usa `llama-server` con `--jinja`, `-c 65536`, `-np 1` y `-fa on`.
- Throughput medido: 298,06 tok/s en RTX 4090; latencia por token no reportada de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF (este) | 973 M (borrador) | No disponible | 298,06 tok/s (2,338x) | Apache 2.0 | GGUF en Hugging Face |
| Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF (Q8_0 oficial) | No disponible | No disponible | 287,16 tok/s (2,253x) | Apache 2.0 | GGUF en Hugging Face |
| Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF (Q4_K_M oficial) | No disponible | No disponible | 296,13 tok/s (2,323x) | Apache 2.0 | GGUF en Hugging Face |
| `ngram-mod` (borrador n-gramas de llama.cpp) | No aplica | No disponible | 135,24 tok/s (1,061x) | No disponible | Integrado en llama.cpp |

## Limitaciones y advertencias

- Es un borrador especulativo, no un modelo autonomo: no debe usarse para generar texto sin el target Nanbeige4.3-3B, y su salida siempre se verifica contra el target.
- Requiere llama.cpp upstream b13171 / v1.1.0 o superior con soporte `nanbeige` y `--spec-type draft-dflash2`; en versiones anteriores no funciona.
- Los benchmarks provienen de un unico entorno (RTX 4090, 80 prompts de MT-Bench, un usuario, cache KV `q8_0`) y no se han validado en otras GPU ni en cargas concurrentes.
- El sobrecoste de VRAM del borrador es de 1.046 MiB en la configuracion medida, lo que puede impedir el despliegue en GPU con menos de 6 GB libres.
- Las variantes VocaTrim reducen la aceptacion (3,33 a 3,62 tokens frente a 3,73) y en algunos casos aumentan la VRAM pico respecto al borrador sin recorte.
- Con muestreo greedy el borrador rinde menos que con muestreo probabilistico (251,46 frente a 280,50 tok/s), por lo que la configuracion de muestreo debe elegirse segun el caso de uso.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del borrador; al heredar el comportamiento del target, aplican las limitaciones de Nanbeige4.3-3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la conversion oficial de la que derivan los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Borrador DFlash2 oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Conversion GGUF oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- Target GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
