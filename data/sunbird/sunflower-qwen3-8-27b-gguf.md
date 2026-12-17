# Sunbird/Sunflower-Qwen3.8-27B-GGUF

## Resumen

Sunflower-Qwen3.8-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo Sunbird/Sunflower-Qwen3.8-27B, un modelo de generacion de texto de 27B parametros (26.895.998.464 pesos en los metadatos del Hub) desarrollado por Sunbird y construido sobre la arquitectura Qwen3.8, un transformer hibrido con atencion. Su proposito principal es la traduccion y el procesamiento de texto en un amplio conjunto de lenguas africanas y ugandesas (mas de 60 idiomas listados en la model card, junto con ingles y frances), un nicho habitualmente mal cubierto por los modelos generalistas.

La relevancia de esta ficha concreta es practica: ofrece pesos GGUF listos para llama.cpp y runtimes compatibles, con cuantizaciones Q4_K_M, Q6_K y Q8_0 generadas mediante importance matrix, lo que permite ejecutar el modelo en hardware de consumo o en servidores modestos sin perder calidad apreciable respecto a bf16. El modelo es solo de texto: el encoder de vision del modelo base no esta incluido en estos ficheros. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8, transformer hibrido con atencion (segun la model card) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servidor usa -c 16384) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, importance matrix (imatrix) |
| Idiomas soportados | 69 idiomas, entre ellos eng, fra, afr, zul, nya, swa, xho, som, pcm, lin, sot, mlg, ibo, amh, hau, yor, kin, tsn, lug, sna, nbl, run, nyo, ewe, luo, xog, ach, orm, nyn, kik, cgg, aka, ttj, bem, ruc, bam, laj, rub, gwr, teo, kdi, lgg, wol, myx, kab, nuj, adh, bfa, tlj, lsm, koo, alz, kdj, dag, keo, ber, mhi, ful, rwm, luc, luy, led, din, dga, kpz, pko, ikx, kln, kau, kpo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

Tamano de los ficheros publicados:

| Fichero | Cuantizacion | Tamano | Perplejidad vs bf16 |
|---|---|---|---|
| `sunflower-qwen3.8-27b-q4_k_m.gguf` | Q4_K_M | 16,7 GB | +1,3% |
| `sunflower-qwen3.8-27b-q6_k.gguf` | Q6_K | 22,1 GB | sin perdida medible |
| `sunflower-qwen3.8-27b-q8_0.gguf` | Q8_0 | 28,6 GB | sin perdida medible |
| `sunflower-qwen3.8-27b-imatrix.gguf` | importance matrix | 23 MB | no aplica |

## Arquitectura y entrenamiento

La model card describe la arquitectura como Qwen3.8, un modelo de atencion hibrida. No se detallan en la informacion disponible el numero de capas, la dimension del modelo, el mecanismo exacto de atencion hibrida ni la composicion del dataset de entrenamiento del modelo base. Tampoco se indica si hubo fases de RLHF, DPO u otro alineamiento.

Lo que si se documenta es el proceso de cuantizacion: los pesos se convirtieron con llama.cpp (commit `c873d17`, diciembre de 2026) y las variantes Q4_K_M y Q6_K emplean una importance matrix calculada sobre 540.000 tokens de datos propios de Sunbird en formato de chat, que incluyen traducciones e instrucciones en sus lenguas africanas, trazas de razonamiento y llamadas a herramientas. La perplejidad se midio sobre 2.148 frases de test de SALT-68 en todos sus idiomas, con una referencia bf16 de 24,99 y un margen de ±0,39: Q4_K_M obtiene 25,30, mientras que Q6_K y Q8_0 obtienen 24,97, es decir, sin perdida medible frente a bf16.

El modelo base incluye un encoder de vision que no se ha incluido en esta distribucion GGUF, que es exclusivamente de texto. La plantilla de chat va embebida en los ficheros GGUF.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla embebida en el GGUF.
- Traduccion entre ingles, frances y un amplio conjunto de lenguas africanas y ugandesas (mas de 60 idiomas).
- Modo de razonamiento ("thinking") controlable: el modelo decide por prompt cuanto pensar, y puede desactivarse con `--reasoning-budget 0` para tareas como traduccion.
- Llamadas a herramientas (tool calls), segun la descripcion del dataset de calibracion de la importance matrix.
- Instrucciones y conversaciones multi-turno.
- Generacion con decodificacion greedy recomendada para traduccion y temperatura alrededor de 0,7 para generacion abierta.
- Sin capacidades de vision, audio ni multimodalidad en esta distribucion GGUF.

## Casos de uso

- Traduccion automatica de contenido hacia y desde lenguas africanas: el modelo cubre decenas de idiomas de Uganda y Africa subsahariana con un unico checkpoint; se usaria con thinking desactivado y decodificacion greedy para maximizar velocidad sin perder calidad, segun la propia model card.
- Localizacion de documentacion y productos: traduccion de manuales, interfaces y textos legales a idiomas como luganda, suajili, zulú o yoruba, aprovechando la licencia Apache 2.0 para uso comercial.
- Atencion al ciudadano multilingue: despliegue con `llama-server` en modo compatible con OpenAI para servir conversaciones en lenguas locales en administraciones publicas u ONG.
- Procesamiento de contenido en redes sociales y medios: clasificacion, resumen y respuesta en idiomas africanos de baja representacion, donde los modelos generalistas rinden peor.
- Asistentes con razonamiento para tareas de analisis: dejando el modo thinking activado, el modelo puede resolver problemas de varios pasos y emitir trazas de razonamiento.
- Integracion en pipelines con tool calling: el modelo puede invocar funciones en flujos automatizados (por ejemplo, consultas a bases de datos o APIs) gracias a su entrenamiento en llamadas a herramientas.
- Ejecucion en entornos con recursos limitados: con Q4_K_M (16,7 GB) se puede servir en una sola GPU de 24 GB o en CPU con llama.cpp, lo que facilita prototipos y despliegues en paises con infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perplejidad en SALT-68:

| Modelo | Perplejidad SALT-68 (2.148 frases) |
|---|---|
| bf16 (referencia) | 24,99 |
| Q4_K_M | 25,30 |
| Q6_K | 24,97 |
| Q8_0 | 24,97 |

Margen de medida: ±0,39.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-18 GB con Q4_K_M, 22-23 GB con Q6_K y 29-30 GB con Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q4_K_M y Q6_K; Q8_0 requiere GPUs de 32 GB o mas o reparto entre varias.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y similares con Q4_K_M o Q6_K; Q4_K_M tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con `--jinja`), y runtimes compatibles con GGUF que incluyan una build reciente de llama.cpp; el modelo es compatible con endpoints estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota importante: la arquitectura Qwen3.8 hibrida requiere una build reciente de llama.cpp; builds antiguas y runtimes que las empaquetan fallaran al cargar los ficheros.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sunflower-Qwen3.8-27B-GGUF | 26,9B | no disponible | Apache 2.0 | GGUF |
| Sunflower-Qwen3.8-27B (base) | 26,9B | no disponible | Apache 2.0 | safetensors |
| Alternativas de 27B generalistas | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible modelos comparables documentados con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo texto: el encoder de vision del modelo base no esta incluido; no se puede usar para tareas multimodales con estos ficheros.
- La model card remite a la del modelo base para evaluaciones, limitaciones y guia de uso completa; esta ficha GGUF no las reproduce.
- Requiere una build reciente de llama.cpp por la arquitectura Qwen3.8 hibrida; versiones antiguas fallan al cargar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a cualquier modelo de lenguaje; conviene validacion humana en traduccion de contenido sensible.
- La cobertura de idiomas es amplia pero desigual: los idiomas con menos datos de entrenamiento pueden tener calidad inferior; no se publican metricas por idioma.
- El modo thinking debe desactivarse para traduccion segun la recomendacion del autor; dejarlo activo incrementa la latencia sin mejora de calidad en esa tarea.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en productos derivados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sunbird/Sunflower-Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Sunbird/Sunflower-Qwen3.8-27B
- llama.cpp (runtime requerido, build reciente): no se proporciona URL en la informacion disponible
- El resto de resultados de la busqueda web corresponden a productos homonimos sin relacion (Mozilla Sunbird, un plugin de Discord y el articulo de Wikipedia sobre el ave sunbird) y no se incluyen como enlaces relevantes.
