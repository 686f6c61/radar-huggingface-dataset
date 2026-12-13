# oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF

## Resumen

Ornith-1.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev, que acelera la inferencia del modelo objetivo ornith-ai/Ornith-1.5-9B en llama.cpp. No es un modelo de proposito general: es un componente auxiliar que propone tokens candidatos que el modelo grande verifica, reduciendo el coste por token generado sin alterar la distribucion de salida.

Tecnicamente es un DFlash2 con block_size=16, 6 capas y 8 target taps, destilado a partir de ornith-ai/Ornith-1.5-9B-DFlash mediante rollouts on-policy en BF16 completo, con alineacion causal estricta de contexto y destilacion KL dispersa top-64 mas destilacion de selector de candidatos por pares. La variante destacada incorpora VocaTrim (recorte de vocabulario con tabla d2t) y se distribuye en cuantizaciones GGUF de 4 y 8 bits.

Su relevancia es practica: en MT-Bench held-out sobre una RTX 4090 alcanza 321,06 tok/s frente a 142,28 tok/s del objetivo sin borrador (2,257x), con 3,64 tokens aceptados por paso y cero divergencias greedy de margen amplio. El repo pesa 9,8 GB, la licencia es MIT y solo declara soporte de ingles. Conviene notar una discrepancia: la model card describe un modelo de 9B, pero el dato de safetensors del repo indica 1.470.621.184 parametros totales (aproximadamente 1,47B), coherente con un borrador de 6 capas y no con un modelo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model para decodificacion especulativa), block_size=16, 6 capas, 8 target taps |
| Parametros totales | 1.470.621.184 (dato de safetensors del repo); la nomenclatura del modelo indica 9B, discrepancia no resuelta en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos de despliegue usan -c 4096) |
| Tipos de cuantizacion | Q4_K_M, Q4_0-mix (Q8_0 en selector y proyecciones conv), Q8_0; cabeza Q4_0 con d2t de 98304 o 131072 tokens; variante full-vocabulary de 248320 tokens |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 para decodificacion especulativa en llama.cpp, con block_size=16, 6 capas y 8 target taps. Se inicializa (warm start) desde ornith-ai/Ornith-1.5-9B-DFlash y se adapta sobre rollouts on-policy en BF16 completo, con alineacion causal estricta de contexto. El objetivo de entrenamiento combina una KL dispersa top-64 con destilacion de selector de candidatos por pares.

La exportacion aplica cuantizacion de vocabulario completo y, en las variantes VocaTrim, cabezas de borrador recortadas con tabla d2t propia de llama.cpp upstream. Los ficheros VocaTrim reducen el vocabulario de la cabeza a 98304 o 131072 tokens, lo que baja el coste por paso del borrador a cambio de una ligera perdida de longitud de aceptacion (3,64 frente a 4,10-4,15 tokens aceptados). El borrador comparte embeddings y lm_head con el modelo objetivo en la variante full-vocabulary.

## Capacidades

- Aceleracion de inferencia: propone tokens candidatos que el modelo objetivo Ornith-1.5-9B verifica, con ganancias medidas de hasta 2,257x en tok/s.
- Decodificacion especulativa compatible con llama.cpp upstream mediante --spec-type draft-dflash2, sin parches de motor ni cambios en el cliente.
- Soporte de muestreo greedy y no greedy (probabilistic draft), con --spec-draft-sampling probabilistic.
- Ajuste de profundidad de borrador mediante --spec-draft-n-max (6 seleccionado en el conjunto de desarrollo).
- No es un modelo de chat autonomo: no genera respuestas por si mismo, solo borradores para el modelo objetivo.
- Capacidades multilingues: solo ingles declarado.
- No dispone de tool calling, agentes, vision ni audio por si mismo; hereda el comportamiento del modelo objetivo al que acelera.

## Casos de uso

- Servicio de chat de baja latencia en produccion: desplegar el borrador junto a Ornith-1.5-9B-Q4_K_M con llama-server y -md para reducir el tiempo por token en conversaciones multi-turno, manteniendo la calidad del objetivo.
- Generacion de codigo en IDE o CI: la categoria coding alcanza 362,19 tok/s (2,543x) con 4,12 tokens aceptados, adecuado para autocompletado y generacion de parches en pipelines.
- Extraccion de datos estructurados: es la categoria con mayor ganancia (444,00 tok/s, 3,124x, 5,19 tokens aceptados), util para procesar lotes de documentos y devolver JSON u otros formatos.
- Razonamiento matematico por lotes: 417,53 tok/s (2,935x) en la categoria math, apropiado para evaluaciones masivas o generacion de soluciones paso a paso.
- Despliegue en una sola GPU consumer: el conjunto objetivo mas borrador ganador mas cache KV q8_0 ocupa 7876 MiB de VRAM pico, por lo que cabe en una RTX 4090 de 24 GB con margen.
- Evaluacion comparativa de tecnicas de aceleracion: usar las distintas variantes (Q4_K_M, Q4_0-mix, Q8_0, d2t 98K/131K) para medir el equilibrio entre velocidad y tasa de aceptacion en un hardware concreto.
- Reduccion de coste en inferencia por tokens: al multiplicar el throughput por mas de 2x, disminuye el coste por token servido en endpoints compatibles.

## Benchmarks y rendimiento

Resultados held-out en MT-Bench (80 prompts, 8 categorias balanceadas, decoding greedy, un usuario, cache KV q8_0, RTX 4090, llama.cpp upstream):

| Armazon | tok/s ponderados | vs Plain | Longitud aceptada | VRAM pico (MiB) | Divergencias de margen amplio |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 142,28 | baseline | — | — | — |
| ngram-mod | 143,90 | 1,011x | — | — | — |
| DFlash v1 Q4_K_M | 305,12 | 2,144x | 4,07 | — | — |
| DFlash2 Q8_0 (vocabulario completo) | 289,65 | 2,036x | 4,15 | 8544 | 0 |
| DFlash2 Q4_K_M (vocabulario completo) | 299,27 | 2,103x | 4,11 | 7868 | 0 |
| DFlash2 Q4_0-mix (vocabulario completo) | 295,31 | 2,076x | 4,10 | 7928 | 0 |
| DFlash2 Q4_0-mix VocaTrim d2t-98K | 321,06 | 2,257x | 3,64 | 7876 | 0 |
| DFlash2 Q4_K_M VocaTrim d2t-98K | 320,58 | 2,253x | 3,66 | 7816 | 0 |
| DFlash2 Q4_0-mix VocaTrim d2t-131K | 318,25 | 2,237x | 3,64 | 8012 | 0 |
| DFlash2 Q4_K_M VocaTrim d2t-131K | 319,61 | 2,246x | 3,66 | 7952 | 0 |
| DFlash2 Q8_0 VocaTrim d2t-98K | 305,18 | 2,145x | 3,65 | 8492 | 0 |

Desglose por categoria de DFlash2 Q4_0-mix VocaTrim d2t-98K:

| Categoria | tok/s ponderados | vs Plain | Longitud aceptada |
|---|---:|---:|---:|
| coding | 362,19 | 2,543x | 4,12 |
| extraction | 444,00 | 3,124x | 5,19 |
| humanities | 259,82 | 1,826x | 2,91 |
| math | 417,53 | 2,935x | 4,80 |
| reasoning | 323,00 | 2,267x | 3,65 |
| roleplay | 273,62 | 1,924x | 3,10 |
| stem | 298,46 | 2,098x | 3,36 |
| writing | 280,98 | 1,976x | 3,15 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo plano 142,27 tok/s; borrador greedy 273,87 tok/s (1,925x, 3,09 aceptados); borrador probabilistico 298,29 tok/s (2,097x, 3,39 aceptados).

## Requisitos de hardware

- VRAM estimada: 7876 MiB con objetivo Q4_K_M, borrador ganador y cache KV q8_0; el objetivo solo consume 5530 MiB y el borrador anade 2346 MiB.
- GPU recomendadas: RTX 4090 (hardware de medida); cualquier GPU con al menos 8 GB libres para el conjunto completo en Q4.
- Cabe en GPU consumer: si, con al menos 8 GB de VRAM para la configuracion Q4; las variantes Q8_0 requieren hasta 8544-8492 MiB.
- Despliegue: llama.cpp upstream con soporte de --spec-type draft-dflash2; se usa llama-server con -md, -ngl 99 -ngld 99, -fa on y cache KV q8_0. No se mencionan vLLM, Ollama ni TGI para este borrador.
- Latencia y throughput: 321,06 tok/s en la variante Q4_0-mix VocaTrim d2t-98K; 142,28 tok/s sin borrador; el objetivo plano mas borrador mantiene cero divergencias greedy de margen amplio.
- Profundidad de borrador: --spec-draft-n-max 6, seleccionada en un conjunto de desarrollo sintetico de 8 prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s en MT-Bench, RTX 4090) | Licencia |
|---|---|---:|---:|---|
| DFlash2 Q4_0-mix VocaTrim d2t-98K (este) | 1,47B (dato de repo) | no disponible | 321,06 (2,257x) | MIT |
| DFlash v1 Q4_K_M (aminya/Ornith-1.5-9B-DFlash-GGUF) | no disponible | no disponible | 305,12 (2,144x) | no disponible |
| ngram-mod | no aplica | no disponible | 143,90 (1,011x) | no disponible |
| Objetivo plano (Ornith-1.5-9B-Q4_K_M) | 9B (segun nomenclatura) | no disponible | 142,28 | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Ornith-1.5-9B y llama.cpp con soporte draft-dflash2 no produce respuestas utiles.
- Solo ingles declarado; el rendimiento en otros idiomas no esta documentado.
- Las variantes VocaTrim reducen la longitud de aceptacion (3,64-3,66) frente a las de vocabulario completo (4,10-4,15); el equilibrio velocidad/aceptacion depende de la carga.
- El muestreo no greedy exige anadir --spec-draft-sampling probabilistic; con muestreo greedy el borrador rinde peor en esa configuracion (273,87 frente a 298,29 tok/s).
- Los benchmarks se midieron en una unica RTX 4090 con llama.cpp upstream y cache KV q8_0; el rendimiento en otro hardware o backend no esta verificado.
- Existe una discrepancia entre la nomenclatura de 9B y los 1.470.621.184 parametros del repo; conviene verificar el modelo objetivo antes de dimensionar el despliegue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un borrador, la calidad final la determina el modelo objetivo.
- Licencia MIT permite uso comercial, pero el modelo base y el objetivo pueden tener condiciones propias que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo base DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Modelo objetivo GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- DFlash v1 GGUF (comparativa): https://huggingface.co/aminya/Ornith-1.5-9B-DFlash-GGUF
