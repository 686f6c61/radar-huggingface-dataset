# plotarmordev/Inkling-2-Mini-Temet-DFlash2

## Resumen

Inkling-2-Mini-Temet-DFlash2 es un checkpoint de decodificacion especulativa (draft model) publicado por el usuario plotarmordev para el modelo objetivo `thinkingmachines/Inkling-2-Mini`. No es un modelo de lenguaje autonomo: aporta unicamente los pesos auxiliares del "drafter" (unos 500 millones de parametros en 84 tensores BF16, 1,001 GB), que se cargan en memoria junto al modelo objetivo y proponen bloques candidatos de tokens que el modelo grande verifica. Su valor practico es acelerar la generacion de Inkling-2-Mini sin duplicar en disco los embeddings ni la cabeza de salida del modelo objetivo, que se toman prestados en tiempo de ejecucion.

La arquitectura se denomina `SemiARBlockCausalDFlash2` (model_type `temet_v6_coda_dflash2`): cinco capas con atencion de ventana deslizante de 2.048 tokens, convolucion causal dinamica agrupada y un selector de bajo rango que propone hasta tres mini-bloques de 8 tokens por pasada de verificacion. Lee estados ocultos del modelo objetivo en los taps `[5, 23, 41, 48]`. El autor ofrece dos variantes: la rama `main` (Temet R2, orientada a decodificacion de contexto largo de 32K) y la rama `r1` (Temet R1, orientada a prosa corta y prompts de tipo lookup).

Es relevante ahora porque la decodificacion especulativa con un drafter ligero es una de las tecnicas mas extendidas para reducir la latencia de modelos grandes en produccion, y este checkpoint incorpora optimizaciones especificas para Apple Silicon (Metal) y para las GPU GB10 de NVIDIA DGX Spark (SM121), con cuantizacion en tiempo de ejecucion (U8-NAX-g64, NVFP4) y un anillo de KV opcional `1024+64` que reduce el KV del drafter por stream de 41,94 MB a 11,49 MB en Metal. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemiARBlockCausalDFlash2 (`model_type`: temet_v6_coda_dflash2); drafter de 5 capas con atencion de ventana deslizante 2.048, 32 cabezas Q, 8 KV, 128 dim, SwiGLU 6.912, convolucion causal dinamica agrupada (kernel 2, grupo 16) y selector de bajo rango (rank 256, top_k 16) |
| Parametros totales | 500.296.448 (metadatos del Hub); pesos almacenados en 84 tensores BF16 = 1.000.601.952 bytes (1,001 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma independiente; el drafter usa ventana deslizante de 2.048 y se evaluo con prompts de hasta 32K junto a Inkling-2-Mini |
| Tipos de cuantizacion | BF16 (pesos publicados); cuantizacion en tiempo de ejecucion probada por el autor: U8-NAX-g64 con cabeza U8 de 65.536 filas y NVFP4 low-sync |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 84 tensores) |
| Modelo objetivo | thinkingmachines/Inkling-2-Mini (24 capas fisicas / 48 visitas en bucle; oculto 2.304; vocabulario 201.024 con padding / 200.058 sin padding; 19,526 GB) |
| Taps de estado oculto | [5, 23, 41, 48] (el tap 48 se lee en la normalizacion final tras la visita 47) |
| Bloques candidatos | mini_block_size = 8, train_num_blocks = 3, mask_token_id = 200056, final_logit_softcapping = 30.0, bypass_slot0_selector = true |
| Tamanio del repo | 2,0 GB |

## Arquitectura y entrenamiento

El checkpoint implementa un drafter semi-autorregresivo de bloques causales (`SemiARBlockCausalDFlash2`) de cinco capas sobre un espacio oculto de 2.304 dimensiones, con FFN SwiGLU de 6.912, 32 cabezas de consulta, 8 de clave/valor y dimension de cabeza 128, ventana deslizante de 2.048 y `rope_theta = 10000.0` con `rms_norm_eps = 1e-6`. Una convolucion causal dinamica agrupada (kernel 2, grupo de 16) con acarreo entre bloques cubre el modelado local que la ventana de atencion no captura. Un selector de bajo rango (rank 256, top_k 16, softcapping final de logits a 30,0 y bypass del selector en el slot 0) elige posiciones candidatas, y el modelo propone hasta tres mini-bloques de 8 tokens por cada pasada de verificacion del modelo objetivo.

En lugar de procesar tokens desde cero, el drafter consume estados ocultos intermedios de Inkling-2-Mini en los taps [5, 23, 41, 48]; el tap 48 corresponde a la normalizacion final tras la visita 47 del bucle de capas 6-17 del objetivo. Los embeddings de tokens y la cabeza de salida se prestan en memoria del modelo objetivo cargado, de modo que en disco solo se almacenan los 84 tensores propios (repositorio de 2,0 GB). El autor publica dos variantes: la rama `main` (Temet R2), con mayores tasas de decodificacion en contexto de 32K, y la rama `r1` (Temet R1), mejor en prosa corta y prompts de tipo lookup. No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Inkling-2-Mini, verificados posteriormente por el modelo objetivo.
- Propuesta de mini-bloques de 8 tokens de forma semi-autorregresiva (hasta 3 bloques por pasada de verificacion).
- Lectura de estados ocultos intermedios del modelo objetivo en los taps [5, 23, 41, 48], lo que permite condicionar las propuestas a la representacion del modelo grande.
- Compatibilidad verificada de salida con decodificacion greedy y muestreo con semilla fija (`T=0.7`, `top_p=0.95`, `top_k` desactivado en el caso de NVIDIA DGX Spark): 1.790/1.790 respuestas y 229.120/229.120 IDs de token coincidentes en Apple M5 Ultra; 1.427/1.427 y 276/276 en DGX Spark GB10.
- Optimizaciones especificas de plataforma: cuantizacion U8-NAX-g64 con cabeza U8 de 65.536 filas en Metal y NVFP4 low-sync en GB10 (SM121), con anillo KV `1024+64` opcional.
- No es un modelo autonomo: no genera texto por si solo, no tiene capacidades propias de vision, audio, tool calling o agentes independientes del modelo objetivo.

## Casos de uso

- Acelerar la generacion de Inkling-2-Mini en produccion: integrando el drafter en un motor compatible (TensorFold), cada ciclo propone bloques de hasta 24 tokens (3 x 8) que el objetivo verifica en una sola pasada, reduciendo el numero de iteraciones de decodificacion frente a la generacion autoregresiva pura.
- Servidores de chat con contexto de 32K: en la rama `main` (Temet R2) el autor midio 144,0 tok/s en Apple M5 Ultra con anillo `1024+64` y 82,55 tok/s (seis prompts de 32K) / 94,73 tok/s (tres prompts de 32K a `2048+0`) en DGX Spark GB10, escenario adecuado para asistentes conversacionales con historiales largos.
- Entornos de codificacion en local sobre Apple Silicon: drafter optimizado para Metal con pesos residentes fijos de 833,75 MB (U8-NAX-g64) y KV reducido de 41,94 MB a 11,49 MB por stream, util en IDE o terminal con GPU integrada.
- Procesamiento de prompts de consulta largos (lookup >2K): la rama `r1` mide 181,7 tok/s frente a 177,5 de R2 a `1024+64` en M5 Ultra, lo que la hace preferible para busqueda en documentos largos donde el modelo responde casi literalmente.
- Servicio multiturno con multiples streams concurrentes: el autor reporta 334,4 tok/s sostenidos con 8 streams solapados en una ola de chat de codigo de 32K (M5 Ultra) y 505,3 tok/s de pico con 4K en R1, escenario de servidores de bajo coste con lotes pequenos.
- Despliegue en estaciones DGX Spark GB10: recetas orientadas a SM121 con NVFP4 low-sync, util para desarrollo en escrita de escritorio con NVIDIA Blackwell y para evaluar latencia antes de migrar a servidores mayores.
- Pruebas A/B de motores de decodificacion especulativa: el checkpoint y los scripts de medicion comparan decodificacion con y sin drafter sobre los mismos prompts; los resultados permiten validar si la aceleracion compensa la perdida de divergencia en muestreo estocastico.

## Benchmarks y rendimiento

Todos los datos pertenecen a compilaciones privadas del motor TensorFold; el autor indica que no validan los cambios rebasados de TensorFold ni la receta pendiente para DGX Spark. El repositorio no publica leaderboards de conocimiento (MMLU, GSM8K, HumanEval).

| Metrica | Apple M5 Ultra (Temet R2) | NVIDIA DGX Spark GB10, SM121 (Temet R2) |
|---|---|---|
| Decodificacion 32K | 144,0 tok/s con anillo `1024+64` (+1,33 % vs R1 mismo anillo; +2,14 % vs R1 ventana BF16) | 82,55 tok/s en 6 prompts 32K a `1024+64`; 94,73 tok/s en 3 prompts 32K a `2048+0` (+3,80 % vs R1 mismo anillo; +7,08 % vs R1 ventana BF16) |
| Streams solapados | 334,4 tok/s sostenidos (8 streams, ola de chat de codigo 32K) | No disponible |
| Prosa corta no vista (T=0) | R1 151,3 tok/s vs R2 150,2 tok/s (-0,77 %) | Diferencia <0,2 % entre R1 y R2 a `2048+0` |
| Lookup >2K | R1 181,7 tok/s vs R2 177,5 tok/s (+2,3 %) | No disponible |
| 8 streams, pooled wall | R1 266,2 vs R2 258,4 tok/s (~3 %) | No disponible |
| Pesos residentes fijos | 833,75 MB (U8-NAX-g64, cabeza U8 65.536 filas) | NVFP4 low-sync |
| KV del drafter por stream | 11,49 MB con anillo `1024+64` (3,65x menos que 41,94 MB BF16; sin contar filas ancla) | 11,51 MB (3,64x menos; incluyendo filas ancla) |
| KV total 8 streams (Metal) | 929,78 MB (-243,63 MB) | No disponible |

## Requisitos de hardware

- Memoria: los pesos del drafter suman 1,001 GB en BF16; con cuantizacion U8-NAX-g64 los pesos residentes bajan a 833,75 MB. Deben cargarse junto a Inkling-2-Mini (19,526 GB en BF16), cuyo peso domina el requisito total.
- Apple Silicon: probado en Apple M5 Ultra con backend Metal; existe variante CUDA para recursos de computo NVIDIA.
- NVIDIA: probado en DGX Spark GB10 (SM121) con NVFP4 low-sync; el autor indica compatibilidad general con CUDA, pero no detalla otras GPU.
- GPU de consumo: no hay datos publicados para RTX 4090 u otras GPU de gama alta de consumo; el requisito real lo marca el modelo objetivo (19,526 GB en BF16), por lo que en una tarjeta de 24 GB solo seria viable con Inkling-2-Mini cuantizado, opcion no documentada en la informacion disponible.
- Motores de despliegue: TensorFold (motor del autor, con estado de integracion pendiente para estos checkpoints), u otro runtime compatible con decodificacion especulativa que cargue pesos auxiliares de drafter. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (144,0 tok/s en 32K en M5 Ultra; 82,55-94,73 tok/s en GB10).
- Nota critica de runtime: segun el autor, las compilaciones publicas de TensorFold todavia no cargan estos checkpoints; las mediciones se realizaron con compilaciones privadas anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Temet-DFlash2 (R2, este) | 500M (drafter) | Ventana 2.048; probado con prompts de 32K | 144,0 tok/s (M5 Ultra, 32K); 82,55-94,73 tok/s (GB10) | Apache 2.0 | Hugging Face, rama `main`; rama `r1` con R1 |
| Inkling-2-Mini-Temet-DFlash2 R1 | 500M (drafter) | Ventana 2.048 | Mejor en prosa corta y lookup: 151,3 tok/s prosa, 181,7 tok/s lookup (M5 Ultra) | Apache 2.0 | Rama `r1` del mismo repositorio |
| Inkling-2-Mini (objetivo, sin drafter) | No disponible en la informacion | No disponible | No disponible; el repo pesa 19,526 GB en BF16 | No disponible | huggingface.co/thinkingmachines/Inkling-2-Mini |
| Otros drafter especulativos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo y un runtime compatible no genera texto; las compilaciones publicas de TensorFold aun no cargan estos checkpoints.
- Divergencia en muestreo: la verificacion por bloques puede producir tokens distintos a los de una ejecucion sin drafter con la misma semilla; las coincidencias de tokens reportadas aplican solo a los ajustes probados (greedy y `T=0.7`, `top_p=0.95`, `top_k` desactivado).
- Las mediciones proceden de compilaciones privadas de TensorFold, con control BF16 en el orden A/B/A2 y punto medio de dos ejecuciones; el autor advierte que no validan los cambios actuales del motor ni la receta pendiente para DGX Spark.
- Los pesos estan acoplados a una revision concreta de Inkling-2-Mini (hash SHA-256 `65e60f51...` de `model-00001-of-00001.safetensors`, revisones `5703cc20`, `ed40e7da`, `7a67ae23`); cambios en el modelo objetivo pueden invalidar el drafter.
- El archivo de pesos prefijado que aparece en la model card importa estados ocultos en taps especificos y un vocabulario de 201.024 con padding; no es portable a otros modelos objetivo.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento; no se puede evaluar su comportamiento multilingue.
- Riesgo de alucinacion: el drafter no introduce hechos por si mismo, pero las propuestas que el objetivo acepta en bloque pueden saltarse correcciones que una generacion token a token habria hecho; la verificacion del objetivo mitiga pero no elimina el riesgo en muestreo estocastico.
- Licencia Apache 2.0: permite uso comercial, pero debe cumplirse tambien la licencia del modelo objetivo y del motor de inferencia.
- Estado de publicacion temprana: 0 descargas y 0 likes en el momento de la consulta; el autor no ha detallado soporte en ecosistemas como vLLM o llama.cpp.
- Las etiquetas de razonamiento del modelo objetivo no se documentan aqui; los tests indican `0` tokens de pensamiento en los ajustes medidos.

## Enlaces

- Hugging Face: https://huggingface.co/plotarmordev/Inkling-2-Mini-Temet-DFlash2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Paper referenciado en tags: arxiv:2602.06036
- Rama R1: https://huggingface.co/plotarmordev/Inkling-2-Mini-Temet-DFlash2/tree/r1
