# oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF

## Resumen

Qwen3.5-9B-DFlash-v1-GGUF es un drafter de decodificacion especulativa en formato GGUF publicado por oneiron-dev, derivado de z-lab/Qwen3.5-9B-DFlash y disenado para acelerar la inferencia de Qwen/Qwen3.5-9B en llama.cpp. No es un modelo generativo autonomo: es un componente auxiliar que propone varios tokens por ronda para que el modelo objetivo los verifique en una sola pasada hacia adelante.

La innovacion principal de esta version v1 es el repacking del drafter DFlash (block size 16) a Q4_0 y el recorte de la cabeza de salida de vocabulario de 248.320 a 98.304 tokens mediante una tabla d2t en Q4_0. Segun las mediciones del autor en una RTX 4090, esto reduce la latencia por ronda de 11,433 ms a 10,633 ms y eleva el throughput de 146,22 tok/s (modelo plano) a 360,02 tok/s, un 2,462x, manteniendo una longitud de aceptacion viva de 3,828 tokens por ronda.

El modelo se distribuye bajo licencia Apache-2.0 con 2.309.023.232 parametros de pesos completos en el repositorio (2,3 GB), esta etiquetado solo para ingles y requiere emparejarse con el modelo objetivo Qwen3.5-9B para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash, block size 16, sobre transformer Qwen3.5 |
| Parametros totales | 2.309.023.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa -c 4096 |
| Tipos de cuantizacion | Q4_0 (cuerpo y cabeza d2t), Q3_K_M (variante de cuerpo); variantes con cabeza de vocabulario completo Q4_0 y d2t-65K |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El componente es un drafter DFlash de bloque 16 que se empareja con Qwen/Qwen3.5-9B para decodificacion especulativa. En cada ronda propone hasta 7 tokens candidatos (--spec-draft-n-max 7, --spec-draft-p-min 0) que el modelo objetivo verifica en un unico forward pass. La cabeza de salida original del drafter tiene 248.320 tokens de vocabulario, lo que consume una parte importante del ancho de banda de memoria por ronda en una GPU unica; esta release la sustituye por una tabla d2t de 98.304 tokens cuantizada a Q4_0.

El autor indica que se trata de la release v1 verificada de un ciclo de desarrollo iterativo; rondas adicionales de entrenamiento on-policy continuan por separado y se publicarian como un repositorio versionado nuevo si producen una mejora limpia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa para Qwen/Qwen3.5-9B en llama.cpp upstream mediante --spec-type draft-dflash.
- Propuesta de hasta 7 tokens por ronda con verificacion en una sola pasada del modelo objetivo.
- Longitud de aceptacion viva de 3,828 tokens por ronda en el benchmark de 80 prompts de google/IFEval en modo greedy.
- Soporte de muestreo no greedy: con T=1.0, top_p=0.95 y top_k=20 alcanza 325,60 tok/s (2,228x sobre plano) usando --spec-draft-sampling probabilistic.
- Variante de vocabulario completo Q4_0 incluida para prompts multilingues o con tokens raros (cero tokens descartados).
- No es un modelo de chat ni de generacion autonoma: no ofrece tool calling, agentes, vision ni razonamiento propio; esas capacidades dependen del modelo objetivo Qwen3.5-9B.

## Casos de uso

- Servidores de inferencia de baja latencia en una sola GPU: emparejar el drafter con Qwen3.5-9B Q4_K_M en llama-server para pasar de 146,22 a 360,02 tok/s en una RTX 4090, adecuado para aplicaciones interactivas con requisitos de tiempo por token estrictos.
- Generacion de codigo asistida: en el conjunto HumanEval de 20 prompts el drafter alcanza 467,66 tok/s (3,214x sobre plano, 1,0707x sobre el competidor publico mas rapido), lo que lo hace util para autocompletado en IDE o pipelines de revision de codigo.
- Resolucion de problemas matematicos: en GSM8K de 20 prompts mide 481,13 tok/s (3,300x sobre plano), apropiado para servicios de tutoria o verificacion matematica por lotes.
- Despliegue en estaciones de trabajo con una unica RTX 4090: el pico de VRAM medido es de 7702 MiB para la variante v1, frente a 5562 MiB del modelo plano, un incremento asumible en GPUs de 24 GB.
- Evaluacion de instruction following: el benchmark principal usa 80 prompts deterministas de google/IFEval, escenario representativo de tareas de seguimiento de instrucciones con formato estricto.
- Entornos con muestreo estocastico: con temperatura 1.0 y top_p 0.95 el drafter mantiene 2,228x sobre plano, por lo que sirve para chatbots y generacion creativa donde no se usa decodificacion greedy.
- Prompts multilingues o con tokens raros: la variante de vocabulario completo Q4_0 evita cualquier perdida de tokens, a costa de 8032 MiB de VRAM y 344,50 tok/s.

## Benchmarks y rendimiento

Benchmark pareado simetrico en una RTX 4090 con llama.cpp upstream, 80 prompts deterministas de google/IFEval, un usuario, decodificacion greedy, cache KV q8_0 y dos baselines en frio con 0,38% de dispersion A/A.

| Modelo | Repositorio / tipo | tok/s ponderado | vs plano [IC 95%] | vs mas rapido publico [IC 95%] | Aceptacion viva | ms/ronda | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones) | unsloth/Qwen3.5-9B-GGUF | 146,22 | baseline | — | — | — | 5562 |
| ngram-mod | ggml-org/llama.cpp | 144,39 | 0,988x | — | — | — | 5562 |
| Anbeeld DFlash Q4_K_M (mas rapido publico) | Anbeeld/Qwen3.5-9B-DFlash-GGUF | 339,38 | 2,321x | baseline | 3,880 | 11,433 | 7514 |
| Cuerpo Q4_0 + cabeza Q4_0 centrada, vocabulario completo | draft-dflash, n=7, p=0 | 344,50 | 2,356x [2,270; 2,443] | 1,0151x [1,0057; 1,0250] | 3,848 | 11,170 | 8032 |
| Cuerpo Q4_0 + cabeza d2t-65K Q4_0 centrada | draft-dflash, n=7, p=0 | 350,82 | 2,399x [2,312; 2,489] | 1,0337x [1,0222; 1,0451] | 3,737 | 10,653 | 7630 |
| Cuerpo Q3_K_M + cabeza d2t-98K Q4_0 centrada | draft-dflash, n=7, p=0 | 349,83 | 2,393x [2,309; 2,478] | 1,0308x [1,0214; 1,0403] | 3,742 | 10,697 | 7594 |
| Cuerpo Q4_0 + cabeza d2t-98K Q4_0 centrada | draft-dflash, n=7, p=0 | 357,80 | 2,447x [2,357; 2,538] | 1,0543x [1,0436; 1,0651] | 3,832 | 10,709 | 7702 |
| Cuerpo Q4_0 + cabeza d2t-98K Q4_0 sin centrar (v1) | draft-dflash, n=7, p=0 | 360,02 | 2,462x [2,372; 2,553] | 1,0608x [1,0493; 1,0724] | 3,828 | 10,633 | 7702 |

Conjuntos adicionales en la misma ejecucion pareada:

| Conjunto | Plano tok/s | Mas rapido publico tok/s | Drafter v1 tok/s | vs plano | vs mas rapido publico [IC 95%] | Aceptacion viva v1 |
|---|---:|---:|---:|---:|---:|---:|
| HumanEval (20 prompts) | 145,52 | 436,79 | 467,66 | 3,214x | 1,0707x [1,0525; 1,0893] | 5,125 |
| GSM8K (20 prompts) | 145,79 | 450,43 | 481,13 | 3,300x | 1,0682x [1,0422; 1,0915] | 5,323 |
| Muestreo no greedy (16 prompts) | 146,13 | 307,82 | 325,60 | 2,228x | 1,0578x | 3,492 |

En los mismos 16 prompts no greedy (T=1.0, top_p=0.95, top_k=20), con --spec-draft-sampling probabilistic se miden 325,45 tok/s (2,227x sobre plano, 3,492 de aceptacion viva). Divergencias greedy especificas del drafter: 0.

## Requisitos de hardware

- VRAM pico medida para la variante v1: 7702 MiB (frente a 5562 MiB del modelo objetivo plano) en una RTX 4090 con cache KV q8_0 y contexto de 4096.
- VRAM pico de la variante de vocabulario completo Q4_0: 8032 MiB.
- GPU recomendada segun los datos disponibles: NVIDIA RTX 4090 (24 GB). No hay mediciones publicadas en A100, H100 ni otras GPUs en la informacion proporcionada.
- Cabe en GPU consumer de 24 GB; no hay datos para GPUs de 8, 12 o 16 GB.
- Despliegue: llama.cpp upstream mediante llama-server con las opciones -ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash --spec-draft-n-max 7 --spec-draft-p-min 0.
- Throughput medido: 360,02 tok/s en IFEval greedy, 467,66 tok/s en HumanEval, 481,13 tok/s en GSM8K, 325,60 tok/s en muestreo no greedy.
- Latencia por ronda: 10,633 ms (v1) frente a 11,433 ms del competidor publico mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s en RTX 4090, IFEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF | 2.309.023.232 | no disponible | 360,02 | Apache-2.0 | GGUF en Hugging Face |
| Anbeeld/Qwen3.5-9B-DFlash-GGUF (Q4_K_M) | no disponible | no disponible | 339,38 | no disponible | GGUF en Hugging Face |
| z-lab/Qwen3.5-9B-DFlash (modelo base del drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ngram-mod (ggml-org/llama.cpp) | no aplica | no disponible | 144,39 | no disponible | incluido en llama.cpp |

La ventaja de esta release sobre el competidor publico mas rapido es de 1,0608x [1,0493; 1,0724] en IFEval, 1,0707x en HumanEval y 1,0682x en GSM8K, con un pico de VRAM de 7702 MiB frente a 7514 MiB.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con Qwen/Qwen3.5-9B y con soporte de --spec-type draft-dflash en llama.cpp; no sirve para generacion standalone.
- La tabla d2t de 98.304 tokens descarta parte del vocabulario original de 248.320 tokens; el autor recomienda la variante de vocabulario completo para prompts multilingues o con tokens raros.
- El modelo esta etiquetado unicamente para ingles; el soporte multilingue depende del modelo objetivo y de la variante elegida.
- La ganancia frente al competidor publico mas rapido es modesta (1,0608x en IFEval, con intervalos de confianza que no se solapan pero con margen estrecho); en entornos no optimizados puede no reproducirse.
- Los benchmarks del autor se limitan a una RTX 4090, llama.cpp upstream, cache KV q8_0 y contexto de 4096; no hay datos de escalado a batch mayor, contextos largos ni otras GPUs.
- Los conjuntos HumanEval y GSM8K tienen solo 20 prompts cada uno, por lo que sus cifras tienen menor robustez estadistica que las 80 prompts de IFEval.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados en ultima instancia del modelo objetivo Qwen3.5-9B.
- Licencia Apache-2.0 permite uso comercial, pero deben verificarse las condiciones del modelo objetivo y del drafter base z-lab/Qwen3.5-9B-DFlash, cuya licencia no figura en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-v1-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter base: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- GGUF del modelo objetivo usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Competidor publico mas rapido: https://huggingface.co/Anbeeld/Qwen3.5-9B-DFlash-GGUF
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Conjunto de evaluacion: https://huggingface.co/datasets/google/IFEval
