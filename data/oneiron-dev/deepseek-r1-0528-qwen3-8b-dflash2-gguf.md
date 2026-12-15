# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF

## Resumen

DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF es un modelo borrador (draft model) de decodificacion especulativa en formato GGUF, publicado por oneiron-dev, destinado a acelerar la inferencia de `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` en `llama.cpp`. No es un modelo generativo autonomo, sino un componente auxiliar de 5 capas que propone tokens candidatos en bloques de 16 (`block_size=16`) que el modelo objetivo verifica en un unico pase. Se apoya en la tecnica DFlash2 con cinco taps de atencion sobre el modelo objetivo (`[1, 9, 17, 25, 33]`) y `mask_token_id=151655`.

El modelo parte de `arbora-anon/arbora-qwen3-8b-dflash2-drafter` (Apache-2.0) y se adapta sobre trayectorias on-policy de DeepSeek-R1 en BF16 completo, incluyendo trazas de razonamiento con etiquetas think, mediante un selector de candidatos residual tied-delta y destilacion KL dispersa top-64. Su relevancia practica es directa: en una RTX 4090 con el objetivo en Q4_K_M y cache KV `q8_0`, eleva el rendimiento de 156,25 a 276,98 tok/s (1,773x) con un sobrecoste de 1.628 MiB de VRAM y sin parches al motor.

La publicacion incluye variantes con VocaTrim (recorte de vocabulario destino a 65K, 98K, 114K y 131K) y distintas cuantizaciones del cuerpo, con la variante `Q4_0-mix + VocaTrim d2t-98K Q4_0` como mejor resultado medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash2 de 5 capas para decodificacion especulativa sobre DeepSeek-R1-0528-Qwen3-8B (block_size=16, taps [1, 9, 17, 25, 33]) |
| Parametros totales | 1.572.324.608 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma nativa; en las pruebas se uso `-c 4096` sobre el modelo objetivo |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2 (con selector y convolucion en Q8_0 o F16); cabezal Q4_0 en variantes VocaTrim |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 de 5 capas que condiciona su prediccion a cinco taps del modelo objetivo (`[1, 9, 17, 25, 33]`), con `block_size=16` y `mask_token_id=151655`. Se inicializa desde `arbora-anon/arbora-qwen3-8b-dflash2-drafter` y se adapta en BF16 completo sobre trayectorias on-policy generadas por DeepSeek-R1-0528-Qwen3-8B, incluidas las trazas de razonamiento con etiquetas think. El entrenamiento emplea un selector de candidatos residual tied-delta y destilacion KL dispersa top-64.

La innovacion principal es la combinacion de DFlash2 con VocaTrim: el vocabulario destino se recorta a 65K, 98K, 114K o 131K entradas para reducir el coste del cabezal de salida del borrador. La variante d2t-98K con cuerpo Q4_0-mix y cabezal Q4_0 obtiene el mejor rendimiento medido. El borrador se carga con `-md` y `--spec-type draft-dflash2` en `llama.cpp` b12377 o superior, sin modificaciones del motor ni del cliente.

## Capacidades

- Aceleracion de decodificacion especulativa de DeepSeek-R1-0528-Qwen3-8B en llama.cpp con bloques de 16 tokens candidatos.
- Verificacion en un unico pase sobre el vocabulario completo (151.936 tokens) en las variantes sin recorte.
- Compatibilidad con decodificacion greedy y con muestreo probabilistico del borrador (`--spec-draft-sampling probabilistic`) para el ajuste recomendado T=0.6, top_p=0.95.
- Soporte de cache KV cuantizada (`q8_0`) y Flash Attention en el servidor llama.cpp.
- No es un modelo conversacional ni genera respuestas por si mismo: no dispone de tool calling, agentes ni capacidades multilingues propias.
- Capacidad de razonamiento: hereda la distribucion del objetivo al estar entrenado sobre sus trazas, incluidas las etiquetas think.

## Casos de uso

- Servicio de inferencia interactiva en una unica GPU: desplegar `llama-server` con el objetivo Q4_K_M y el borrador d2t-98K para pasar de 156,25 a 276,98 tok/s en una RTX 4090, con 6.986 MiB de VRAM pico.
- Generacion de codigo en produccion: la categoria coding alcanza 330,22 tok/s (2,112x) con longitud de aceptacion 3,69, adecuada para asistentes de autocompletado con latencia baja.
- Extraccion estructurada de datos: la categoria extraction logra 353,70 tok/s (2,269x) y aceptacion 3,99, util en pipelines de parseo de documentos con salida JSON.
- Razonamiento matematico por lotes: math llega a 480,82 tok/s (3,083x) con aceptacion 5,45, el mejor caso del borrador, apropiado para evaluaciones offline de problemas aritmeticos.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el sobrecoste del borrador es de 1.628 MiB frente a 5.358 MiB del objetivo solo, lo que permite servir en tarjetas de 8-12 GB con cuantizacion Q4.
- Reduccion de coste en endpoints compatibles: el modelo esta marcado como `endpoints_compatible`, por lo que puede integrarse en servidores llama.cpp expuestos como API compatible con OpenAI sin cambios en el cliente.
- Evaluacion comparativa de tecnicas de especulacion: las variantes Q8_0, Q4_K_M, Q4_0-mix y Q4_0_D2 con distintos recortes de vocabulario permiten medir el compromiso entre precision del borrador y velocidad en un mismo banco de pruebas.

## Benchmarks y rendimiento

Resultados en RTX 4090 con `llama.cpp` upstream, banco `question.jsonl` (80 prompts MT-Bench, decodificacion greedy, un usuario, `-c 4096`, cache KV `q8_0`), orden simetrico A/B/B/A y dos ejecuciones en frio del objetivo solo (dispersion A/A del 0,16%). Ancho de borrador `--spec-draft-n-max 15`.

| Brazo | tok/s ponderados | vs Plain (IC bootstrap) | vs ngram-mod | Long. aceptacion | Divergencias >0,50 |
|---|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones) | 156,25 | base | — | — | — |
| `ngram-mod` | 156,73 | 1,003x | base | — | — |
| 5L DFlash2 Q8_0 (152K) | 265,49 | 1,699x [1,593; 1,822] | 1,694x | 3,13 | 0 |
| 5L DFlash2 Q4_K_M (152K) | 274,36 | 1,756x [1,646; 1,883] | 1,750x | 3,11 | 0 |
| 5L DFlash2 Q4_0-mix (152K) | 272,21 | 1,742x [1,634; 1,866] | 1,737x | 3,12 | 0 |
| 5L DFlash2 Q4_0_D2 (152K) | 271,54 | 1,738x [1,629; 1,863] | 1,732x | 3,12 | 0 |
| Q4_0-mix + VocaTrim d2t-65K | 274,00 | 1,754x [1,644; 1,880] | 1,748x | 3,02 | 0 |
| Q4_0-mix + VocaTrim d2t-98K | 276,98 | 1,773x [1,661; 1,902] | 1,767x | 3,08 | 0 |
| Q4_0-mix + VocaTrim d2t-114K | 276,35 | 1,769x [1,658; 1,897] | 1,763x | 3,09 | 0 |
| Q4_0-mix + VocaTrim d2t-131K | 275,19 | 1,761x [1,651; 1,889] | 1,756x | 3,09 | 0 |
| Q4_0_D2 + VocaTrim d2t-98K | 275,74 | 1,765x [1,653; 1,894] | 1,759x | 3,08 | 0 |

Desglose por categoria de la variante ganadora (Q4_0-mix + VocaTrim d2t-98K):

| Categoria | tok/s ponderados | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 330,22 | 2,112x | 3,69 |
| extraction | 353,70 | 2,269x | 3,99 |
| humanities | 226,22 | 1,445x | 2,50 |
| math | 480,82 | 3,083x | 5,45 |
| reasoning | 303,46 | 1,942x | 3,39 |
| roleplay | 224,21 | 1,437x | 2,48 |
| stem | 263,17 | 1,681x | 2,93 |
| writing | 201,11 | 1,286x | 2,22 |

Comprobacion con muestreo no greedy (T=0,6, top_p=0,95, 16 prompts): objetivo solo 156,00 tok/s; borrador ganador con muestreo greedy del draft 269,99 tok/s (1,731x, aceptacion 3,02); con `--spec-draft-sampling probabilistic` 281,63 tok/s (1,805x, aceptacion 3,15).

VRAM pico con objetivo Q4_K_M, borrador ganador y cache KV `q8_0` a `-c 4096`: 6.986 MiB (objetivo solo 5.358 MiB; sobrecoste del borrador 1.628 MiB).

## Requisitos de hardware

- VRAM estimada: 6.986 MiB en pico para objetivo Q4_K_M + borrador d2t-98K + cache KV `q8_0` con contexto de 4.096; el borrador anade unos 1.628 MiB sobre los 5.358 MiB del objetivo solo.
- GPU recomendadas: RTX 4090 (configuracion medida); cualquier GPU con al menos 7-8 GB de VRAM libre para el conjunto completo en Q4.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con el objetivo en Q4_K_M y contexto moderado; en 12 GB o mas con margen para contextos mayores o cache KV en F16.
- Opciones de despliegue: `llama-server` de `llama.cpp` b12377 o superior con `-md`, `--spec-type draft-dflash2`, `-ngl 99 -ngld 99`, `-fa on` y `--cache-type-k/v q8_0`. No se documentan soportes para vLLM, TGI ni Ollama.
- Latencia y throughput: 276,98 tok/s ponderados de media en 80 prompts (1,773x sobre 156,25 tok/s del objetivo solo); pico por categoria de 480,82 tok/s en math y minimo de 201,11 tok/s en writing. Con muestreo probabilistico se alcanzan 281,63 tok/s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF | Borrador especulativo DFlash2 | 1,57B | no disponible (pruebas a 4.096) | 276,98 tok/s (1,773x) en RTX 4090 | Apache-2.0 | GGUF en Hugging Face |
| `ngram-mod` (incluido en llama.cpp) | Borrador n-grama | no aplica | no aplica | 156,73 tok/s (1,003x) | MIT (llama.cpp) | Incluido en llama.cpp |
| arbora-anon/arbora-qwen3-8b-dflash2-drafter | Borrador DFlash2 base | no disponible | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Decodificacion especulativa clasica (draft de menor tamano del mismo familia) | Borrador generico | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

El borrador supera a `ngram-mod` en 1,767x en el mismo banco y con el mismo objetivo, y es la unica alternativa con datos publicados de velocidad y aceptacion para este objetivo concreto en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` y con `llama.cpp` b12377 o superior; no puede usarse con otros objetivos ni con motores que no implementen `--spec-type draft-dflash2`.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta medido.
- Las ganancias dependen de la categoria: en writing (1,286x) y roleplay (1,437x) el margen es mucho menor que en math (3,083x) o extraction (2,269x).
- El banco de evaluacion es reducido (80 prompts MT-Bench) y de un solo usuario; el rendimiento con concurrencia (`-np` mayor que 1) no esta documentado.
- El sobrecoste de VRAM de 1.628 MiB puede impedir el despliegue en GPUs con menos de 8 GB libres.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base DeepSeek-R1-0528-Qwen3-8B tiene su propia licencia que debe verificarse por separado antes de produccion.
- Riesgo de divergencia del borrador: el autor reporta 0 divergencias con margen de logit superior a 0,50 en el banco, pero no se documenta el comportamiento fuera de distribucion ni con prompts adversariales.
- Las variantes VocaTrim recortan el vocabulario destino (65K-131K de 151.936 tokens); no se detalla el impacto en tokens raros o fuera del recorte.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo no genera respuestas propias; solo se reportan metricas de velocidad y aceptacion.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Borrador original: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- GGUF del objetivo usado en las pruebas: https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
