# RedHatAI/GLM-5.3-speculator.dflash2-preview

## Resumen

GLM-5.3-speculator.dflash2-preview es un modelo borrador (draft model) para decodificacion especulativa, publicado por RedHatAI como complemento del modelo generativo zai-org/GLM-5.3. No es un modelo autonomo: su funcion es proponer tokens candidatos que el modelo verificador GLM-5.3 valida en paralelo, acelerando la generacion sin alterar la distribucion de salida del modelo grande. Se implementa con el algoritmo DFlash2 y una red troncal de 5 capas de tipo qwen3 (clase DFlash2DraftModel), con 2.037.834.368 parametros en BF16.

El modelo es relevante porque la decodificacion especulativa se ha convertido en la tecnica estandar para reducir la latencia en despliegues de modelos grandes en produccion. Un borrador pequeno y bien entrenado permite aceptar varios tokens por paso de verificacion, multiplicando el throughput efectivo del verificador sin reentrenarlo. En este caso, el borrador esta disenado especificamente para GLM-5.3, de arquitectura GlmMoeDsaForCausalLM, y se publica como preview con resultados de aceptacion medidos sobre 8 GPU NVIDIA H200 en TP8.

La ficha describe un artefacto de infraestructura de inferencia, no un chatbot: sus metricas relevantes son la longitud y tasa de aceptacion, no la calidad de las respuestas. Debe desplegarse siempre junto a GLM-5.3 y con la configuracion de vLLM indicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel con backbone de 5 capas tipo qwen3; verifier GlmMoeDsaForCausalLM |
| Parametros totales | 2.037.834.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 en config; 131.072 tokens en la evaluacion de serving |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16); libreria speculators |
| Algoritmo | DFlash2 (decodificacion especulativa) |
| Modelo verificador | zai-org/GLM-5.3 (FP8 nativo, computo y KV cache en BF16) |
| Tokens especulativos | 8 en propuesta greedy; 7 en el ejemplo de despliegue |
| Version de libreria registrada | Speculators 0.8.0.dev222 |
| Hardware de validacion | 8 x NVIDIA H200 (TP8) para aceptacion; 4 x NVIDIA B300 (TP4) para curvas historicas de speedup |
| Tamano del repo | 12,2 GB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre una red troncal de 5 capas de tipo qwen3, empaquetada en la clase DFlash2DraftModel bajo el algoritmo DFlash2. Su unico cometido es predecir los siguientes tokens de forma barata para que el verificador GLM-5.3 los acepte o rechace en bloque. La configuracion serializada registra la version Speculators 0.8.0.dev222, que identifica la version de libreria anotada en el config y no necesariamente el entorno completo de entrenamiento.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un borrador de decodificacion, el objetivo de entrenamiento es la prediccion de tokens del verificador, no el alineamiento conversacional. El autor indica que el computo de entrenamiento fue proporcionado por Verda. La evaluacion se realizo con propuesta greedy, 8 tokens especulativos, verificacion adaptativa desactivada en las tablas de aceptacion y activada en las graficas de rendimiento, junto con MTP nativo.

## Capacidades

- Propuesta de tokens para verificacion por GLM-5.3: genera hasta 8 tokens candidatos por paso especulativo.
- Aceleracion de decodificacion: reduce el numero de pasos de verificacion necesarios por token aceptado.
- Compatibilidad con verificacion adaptativa (adaptive verification) y con MTP nativo del verificador.
- Integracion con vLLM mediante `--speculative-config` con metodo `dflash`.
- Metricas de aceptacion por peticion mediante `--per-request-spec-decode-metrics summary`.
- Soporte del chat template fijado de GLM-5.3 y del endpoint `/v1/chat/completions`.
- No genera respuestas de forma autonoma: no tiene capacidades de razonamiento, codigo, vision ni tool calling por si mismo; hereda las del verificador.

## Casos de uso

- Serving de GLM-5.3 en produccion con baja latencia: desplegar el borrador junto al verificador en vLLM permite aceptar varios tokens por paso y reducir el tiempo por token en cargas interactivas.
- Atencion al cliente automatizada: con contexto de serving de 131.072 tokens, el par verificador-borrador mantiene conversaciones multi-turno largas con menor latencia percibida.
- Generacion de codigo en pipelines: los resultados de aceptacion en HumanEval (longitud de aceptacion 5,14 a temperatura 0) indican que el borrador es especialmente util en dominios de codigo.
- Razonamiento matematico y STEM: GSM8K y MATH500 muestran las mayores longitudes de aceptacion (5,99 y 5,81 a temperatura 0), por lo que el borrador aporta mas en cargas de razonamiento.
- RAG y resumen de documentos: las categorias rag (4,97) y summarization (4,63) de SPEED-Bench presentan buena aceptacion, adecuadas para pipelines de recuperacion aumentada.
- Despliegue multi-GPU con tensor parallelism: la configuracion validada con TP8 en 8 x H200 y TP4 en 4 x B300 sirve de referencia para clusters de inferencia.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: las tablas de aceptacion por posicion permiten analizar el rendimiento de DFlash2 frente a MTP nativo.

## Benchmarks y rendimiento

Los datos publicados son estadisticas de decodificacion (longitud y tasa de aceptacion), no puntuaciones de calidad. La longitud de aceptacion se define como 1 + tokens aceptados / pasos especulativos.

| Dataset (temperatura 0) | Longitud de aceptacion | Tasa de aceptacion |
|---|---:|---:|
| HumanEval | 5,1355 | 51,69% |
| GSM8K (128 prompts) | 5,9862 | 62,33% |
| MATH500 (100 prompts) | 5,8052 | 60,06% |
| MT-Bench | 3,4521 | 30,65% |

| Dataset (temperatura 1) | Longitud de aceptacion | Tasa de aceptacion |
|---|---:|---:|
| HumanEval | 4,6999 | 46,25% |
| GSM8K (128 prompts) | 5,7376 | 59,22% |
| MATH500 (100 prompts) | 5,2272 | 52,84% |
| MT-Bench | 3,0878 | 26,10% |

| SPEED-Bench (temperatura 0) | Longitud de aceptacion | Tasa de aceptacion |
|---|---:|---:|
| coding | 4,0971 | 38,71% |
| humanities | 3,8826 | 36,03% |
| math | 3,9028 | 36,28% |
| qa | 4,2508 | 40,64% |
| rag | 4,9694 | 49,62% |
| reasoning | 4,5232 | 44,04% |
| stem | 3,8932 | 36,17% |
| writing | 3,1636 | 27,04% |
| multilingual | 3,9722 | 37,15% |
| summarization | 4,6290 | 45,36% |
| roleplay | 2,9572 | 24,47% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval como accuracy, etc.) en la informacion disponible; las cifras anteriores son exclusivamente de aceptacion especulativa.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 4,1 GB en BF16 (2.037.834.368 parametros); el repo ocupa 12,2 GB.
- El requisito dominante es el del verificador GLM-5.3, que debe residir en memoria junto al borrador; el autor no detalla su huella de VRAM.
- Configuracion validada: 8 x NVIDIA H200 con tensor-parallel 8 para las tablas de aceptacion; 4 x NVIDIA B300 con TP4 para las curvas historicas de speedup.
- No se confirma que el par verificador-borrador quepa en GPU de consumo; el borrador por si solo si cabria, pero es inutil sin el verificador.
- Despliegue recomendado: vLLM con `--speculative-config` de metodo `dflash`, `--max-model-len 131072`, `--max-num-seqs 128`, `--max-num-batched-tokens 16384`, `--gpu-memory-utilization 0.9` y `--no-enable-prefix-caching`.
- Latencia y throughput: no se publican factores de speedup medidos en la informacion disponible; solo estadisticas de aceptacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| RedHatAI/GLM-5.3-speculator.dflash2-preview | Borrador DFlash2 para GLM-5.3 | 2,04 B | 1.048.576 (config) | no disponible | Hugging Face, preview |
| zai-org/GLM-5.3 | Verificador MoE (GlmMoeDsa) | no disponible | no disponible | no disponible | Hugging Face |
| MTP nativo de GLM-5.3 | Decodificacion especulativa integrada | no disponible | no disponible | no disponible | Incluido en el verificador |

No se dispone de datos de otros borradores comparables (por ejemplo, de la familia EAGLE o Medusa) en la informacion proporcionada; la comparacion cuantitativa con ellos no esta disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin GLM-5.3 desplegado junto a el no produce respuestas utiles.
- Es una version preview: el autor la etiqueta como tal y los resultados pueden cambiar en versiones posteriores.
- Las cifras publicadas son estadisticas de aceptacion, no medidas de calidad ni factores de speedup medidos; no deben interpretarse como ganancia de rendimiento directa.
- El rendimiento de aceptacion depende del dominio: roleplay (2,96) y writing (3,16) muestran aceptacion baja frente a GSM8K (5,99) o rag (4,97).
- La temperatura afecta a la aceptacion: a temperatura 1 todas las metricas bajan respecto a temperatura 0.
- La configuracion de referencia usa 7 tokens especulativos en el ejemplo de despliegue frente a 8 en las tablas de evaluacion; conviene validar la configuracion concreta.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar el repositorio.
- Idiomas soportados no disponibles; la categoria multilingual de SPEED-Bench muestra una aceptacion de 3,97, inferior a la de codigo o matematicas.
- El contexto maximo real depende del verificador y de la memoria disponible; la evaluacion se hizo con 131.072 tokens, no con el maximo del config.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-speculator.dflash2-preview
- Modelo base verificador: https://huggingface.co/zai-org/GLM-5.3
- Verda (proveedor de computo de entrenamiento): https://verda.com/
