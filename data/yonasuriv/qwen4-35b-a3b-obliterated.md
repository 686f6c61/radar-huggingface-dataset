# yonasuriv/Qwen4-35B-A3B-OBLITERATED

## Resumen

`yonasuriv/Qwen4-35B-A3B-OBLITERATED` es una conversion a GGUF del checkpoint `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B`. Se trata de un modelo de tipo MoE (Mixture of Experts) con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, segun la nomenclatura del identificador, aunque los metadatos del Hub reportan 55.518.065.792 parametros totales en los pesos. La variante "OBLITERATED" es una modificacion del checkpoint original (denominada BT6 en la model card) que, segun el autor, presenta un comportamiento de rechazo reducido.

El artefacto publicado es una cuantizacion mixta `Q4_K_M` en tres shards GGUF que suman 32.897.838.880 bytes (32,9 GB), pensada para ejecutarse con llama.cpp en CPU o GPU. El autor la etiqueta explicitamente como "research preview, text only, not release-qualified": solo se han verificado la estructura GGUF, los checksums SHA-256, la carga del tokenizador y una prueba de humo de generacion en CPU con contexto de 4.096 tokens. No se han evaluado la calidad tras cuantizacion, la seguridad, la inferencia en GPU ni el contexto largo, y no se incluyen vision ni MTP.

Su relevancia actual es limitada pero concreta: permite ejecutar un modelo MoE de gran tamano en hardware modesto mediante cuantizacion agresiva, y sirve como caso de estudio sobre derivados "sin filtros" de modelos abiertos, con las advertencias de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre y de la estructura GGUF: 40 bloques, 882 tensores) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nomenclatura del modelo: 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la documentacion) |
| Longitud de contexto | No disponible de forma oficial; la prueba de humo se realizo con 4.096 tokens y el contexto largo no se ha evaluado |
| Tipos de cuantizacion | Q4_K_M mixto: embedding IQ4_NL, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base Qwen4) |
| Formato de pesos | GGUF en 3 shards (32.897.838.880 bytes en total); origen en BF16 safetensors de 3 shards (111.929.471.344 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), segun la nomenclatura `35B-A3B` y la estructura del GGUF (40 bloques, 882 tensores). El checkpoint fuente fue convertido con `llama.cpp` PR #33626 usando `--outtype bf16 --no-mtp` y posteriormente cuantizado a partir del maestro BF16 GGUF. El perfil es solo texto y sin MTP (Multi-Token Prediction); el checkpoint modificado de origen no contiene tensores MTP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base Qwen4-35B-A3B. La modificacion "OBLITERATED" (BT6) aplicada por `OBLITERATUS` altera el comportamiento del modelo para reducir los rechazos, pero no se documenta el metodo exacto de ablacion. La cuantizacion Q4_K_M no empleo matriz de importancia (imatrix) y mezcla precisiones por tensor (IQ4_NL, Q8_0, Q4_K, BF16 y F32).

## Capacidades

- Generacion de texto conversacional en formato chat (la model card indica compatibilidad con plantilla de tokenizador de Qwen4).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Qwen4-35B-A3B, aunque no verificadas en este artefacto.
- Comportamiento de rechazo reducido respecto al modelo original, segun la model card del checkpoint fuente.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No incluye vision.
- No incluye MTP (prediccion multi-token).
- Soporte de tool calling, agentes y capacidades multilingues: no documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre comportamiento de modelos sin filtros: el artefacto permite estudiar como la modificacion BT6 afecta a las tasas de rechazo y a la calidad general, comparando contra el Qwen4-35B-A3B original en un entorno controlado.
- Ejecucion local en CPU de un MoE grande: con 32,9 GB en Q4_K_M y la configuracion `-ngl 0 -t 32 -c 4096` documentada, se puede desplegar en estaciones de trabajo con RAM suficiente (64 GB o mas) sin GPU.
- Pruebas de integracion con llama.cpp: sirve para validar releases de llama.cpp con soporte Qwen4 (PR #33626 o posteriores) y verificar la carga de GGUF multi-shard.
- Evaluacion de cuantizacion sin imatrix: util para medir el impacto de un recetario Q4_K_M mixto (IQ4_NL + Q8_0 + Q4_K + BF16 + F32) sobre la perplejidad y la calidad de generacion frente al maestro BF16.
- Generacion de texto offline en entornos aislados: al ser un GGUF autocontenido con checksums verificados, encaja en pipelines air-gapped donde no se permite descargar pesos en tiempo de ejecucion.
- Base para fine-tuning o destilacion experimental: el checkpoint fuente en BF16 safetensors (111,9 GB) permite trabajar con los pesos completos antes de cuantizar, aunque este repositorio solo publica la version GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de benchmark del checkpoint fuente son "source-reported" y no constituyen afirmaciones sobre este GGUF. Tampoco se ha evaluado la retencion de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada: 32,9 GB para los pesos Q4_K_M; con overhead de contexto y buffers, se recomienda al menos 40 GB de memoria total.
- Configuracion probada: CPU con `-ngl 0 -t 32 -c 4096` en llama.cpp.
- GPU: no testeada. Por tamano, encaja en A100 40/80 GB, H100, L40S 48 GB o dos RTX 4090 de 24 GB en modo split; no cabe en una unica GPU consumer de 24 GB junto con contexto.
- Consumer GPU: posible en RTX 3090/4090 solo con cuantizaciones mas agresivas no publicadas en este repo, o con descarga parcial de capas a CPU.
- Despliegue: llama.cpp (PR #33626 o release validada con soporte Qwen4). vLLM, TGI y Ollama no estan documentados para este artefacto.
- Latencia y throughput: no disponibles; solo se confirma que la generacion de humo en CPU con 128 tokens y temperatura 0 funciona.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| yonasuriv/Qwen4-35B-A3B-OBLITERATED (este) | 55,5B totales / 3B activos (nominal 35B-A3B) | No disponible (probado a 4.096) | GGUF Q4_K_M, 32,9 GB | Apache 2.0 | Derivado modificado, sin vision ni MTP, research preview |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B totales | No disponible | BF16 safetensors, 111,9 GB | Apache 2.0 | Checkpoint fuente, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 55,5B totales / 3B activos | No disponible | safetensors | Apache 2.0 | Modelo base original, con comportamiento de rechazo estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de calificacion: "research preview, text only, not release-qualified". No se ha evaluado la calidad ni la seguridad tras la cuantizacion.
- Comportamiento de rechazo reducido: la model card advierte de que el checkpoint fuente reduce los rechazos. Se recomienda usar system prompts explicitos del operador, pasarelas de politica y registro de auditoria; las barreras de seguridad a nivel de aplicacion son responsabilidad del operador.
- Inferencia en GPU no testeada; el contexto largo mas alla de 4.096 tokens no se ha probado.
- Sin vision y sin MTP; no apto para tareas multimodales ni para decodificacion especulativa basada en MTP.
- Riesgo de alucinacion: no evaluado en este artefacto; aplican los riesgos habituales de un modelo de lenguaje sin verificacion factual.
- Sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; la model card no detalla cobertura linguistica.
- Licencia: Apache 2.0 heredada, pero se debe revisar tambien la licencia y los terminos de uso aceptable del modelo base Qwen4 antes de redistribuir.
- Paridad de tokenizador: la paridad token a token con el tokenizador nativo/Jinja no se ha evaluado.
- Cero descargas y cero likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yonasuriv/Qwen4-35B-A3B-OBLITERATED
- Checkpoint fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (PR #33626, commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06)
