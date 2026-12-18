# zjj1993/Qwen4-35B-A3B-oQ4e-mtp-ChainTuned

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-ChainTuned es un checkpoint de ajuste fino parcial publicado por el usuario zjj1993 sobre el modelo base mlx-community/Qwen4-35B-A3B-oQ4e-mtp. No se trata de un modelo nuevo: el modelo principal Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos, arquitectura MoE segun su nomenclatura) permanece intacto y solo se reemplaza la cabeza MTP (Multi-Token Prediction) utilizada como modelo borrador en decodificacion especulativa. El repo contiene unicamente los dos shards safetensors que albergan esa cabeza, con 26 tensores MTP sustituidos y el resto de pesos identico bit a bit al checkpoint base.

La relevancia del ajuste es de rendimiento en inferencia, no de capacidades: la cabeza original es buena en el primer borrador pero debil en los borradores encadenados (2.o, 3.o, etc.), lo que limita la profundidad adaptativa de oMLX. Esta cabeza se entrena por autodestilacion sobre esos pasos encadenados y mejora la tasa de aceptacion de 70,5 % a 73,9 % y los tokens por verificacion de 2,16 a 2,51, con ganancias medidas de +6 % en prompts de chat y +13 % en contextos de agente con herramientas en Apple Silicon. El formato es MLX (oQ4e, cuantizacion 4 bits) y la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos) segun nomenclatura del modelo base; cabeza MTP de decodificacion especulativa |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible (contextos de agente de ~6.000 tokens usados en las pruebas) |
| Tipos de cuantizacion | oQ4e (4 bits, proyecciones en 8 bits afines) |
| Idiomas soportados | no disponibles oficialmente; la cabeza se entreno principalmente en ingles, chino y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); 2 shards, 10,1 GB en total |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales y 3B activos, con una cabeza MTP integrada que actua como modelo borrador para decodificacion especulativa con aceptacion exacta: al ser el borrador una parte del propio modelo objetivo, las salidas mantienen la distribucion del modelo base. El repo ajustado no modifica el cuerpo del modelo, solo la cabeza MTP, con 26 tensores reemplazados mientras los 256 expertos MTP y todo lo que queda fuera de `mtp.*` son identicos bit a bit al checkpoint original.

El entrenamiento de la cabeza se realizo por autodistilacion sobre los pasos encadenados del borrador (segundo, tercero, etc.), que es donde la cabeza original flaquea. La conversion desde un GGUF MTP de llama.cpp a checkpoint oQ4e se documento en el script `tools/gguf_mtp_to_omlx.py`, incluyendo el mapeo de tensores (`nextn.eh_proj` a `mtp.fc_embedding`/`mtp.fc_hidden`, `hc_{attn,ffn}_down_inject` a `input_mix_weight_down`/`block_inject_weight`, `indexer.q_proj`+`indexer.k_proj` a `indexer.index_qk_proj`), la conversion de pesos RMSNorm de la convencion de llama.cpp (`w`) a la de MLX (`w - 1`) y la recuantizacion de cada tensor con el ajuste del checkpoint base. En Strata (proyecciones Q4_0) se recomienda la cabeza v5 (cuantizacion-aware), mientras que en oMLX (proyecciones 8 bits) la v3 es la que mejor mide.

## Capacidades

- Decodificacion especulativa acelerada en Apple Silicon con oMLX, con aceptacion exacta respecto al modelo objetivo.
- Generacion de texto, razonamiento y codigo heredados del modelo base Qwen4-35B-A3B (no modificados).
- Contextos de agente con herramientas (pruebas con ~6.000 tokens y tool calling en el escenario de agente).
- Mejora de borradores encadenados en profundidad 2, 3 y superiores, que es lo que habilita la profundidad adaptativa de oMLX.
- Multilingue limitado por el entrenamiento de la cabeza: ingles, chino y codigo principalmente.
- No anade capacidades nuevas al modelo base; solo cambia el comportamiento del borrador MTP.

## Casos de uso

- Servicio de chat local en Mac con oMLX: activando MTP y Trust Remote Code, la cabeza mejora el throughput de decodificacion en ~6 % en prompts de chat (259,4 frente a 244,1 tok/s en Mac Studio M5 Ultra) sin cambiar la distribucion de salida.
- Agentes con herramientas en local: en contextos de ~6.000 tokens con tool calling la ganancia medida es de ~13 % (261,1 frente a 230,7 tok/s), porque los borradores encadenados se aceptan mas a menudo (2,51 tokens por verificacion frente a 2,16).
- Pipelines de inferencia en Apple Silicon donde la latencia de decodificacion es el cuello de botella: sustituir solo la cabeza MTP permite ganar velocidad sin reentrenar ni recuantizar el modelo principal.
- Evaluacion de tecnicas de decodificacion especulativa: el repo y su codigo asociado sirven como caso reproducible de autodistilacion de cabezas MTP y de conversion GGUF a oQ4e.
- Despliegue de modelos Qwen4-35B-A3B en entornos con memoria unificada de Apple (10,1 GB de checkpoint cuantizado a 4 bits) para asistencia de codigo y tareas de razonamiento.
- Experimentacion con profundidad adaptativa de borrador: al mejorar la aceptacion en pasos encadenados, el modo adaptativo de oMLX puede profundizar mas sin degradar el rendimiento.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Mac Studio M5 Ultra con oMLX 0.8.5, muestreo T=1,0, top-p 0,95, top-k 20, una peticion a la vez, dos rondas alternas por cabeza:

| Cabeza MTP | Chat (24 prompts) | Agente con herramientas (8, ~6K tokens) | Borradores aceptados | Tokens por verificacion |
|---|---:|---:|---:|---:|
| stock (oQ4e-mtp) | 244,1 tok/s | 230,7 tok/s | 70,5 % | 2,16 |
| esta cabeza | 259,4 tok/s (+6 %) | 261,1 tok/s (+13 %) | 73,9 % | 2,51 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el ajuste no altera el modelo principal.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint completo ocupa 10,1 GB en oQ4e (4 bits), por lo que el modelo base cargado ronda ese tamano mas la sobrecarga de contexto y de la cabeza MTP.
- GPU recomendadas: el autor mide en Mac Studio M5 Ultra; al ser un formato MLX/oMLX, el despliegue objetivo es Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para ~10 GB de pesos mas contexto; no hay datos de despliegue en GPU NVIDIA.
- Opciones de despliegue: oMLX (activando Trust Remote Code y MTP en los ajustes del modelo); existe una variante GGUF/Strata de la misma cabeza para llama.cpp.
- Latencia y throughput: 259,4 tok/s en chat y 261,1 tok/s en agente con herramientas en Mac Studio M5 Ultra con oMLX 0.8.5; no hay datos para otros equipos.
- Instalacion: descargar el base `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` en la revision `1818a053e7a73515b84be7661dd628c4db7e375f` y superponer los dos shards safetensors de este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (stock) | 35B totales / 3B activos | no disponible | 244,1 tok/s chat, 230,7 tok/s agente; 70,5 % aceptacion | Apache-2.0 | Hugging Face (mlx-community) |
| Qwen4-35B-A3B-oQ4e-mtp-ChainTuned (este) | 35B totales / 3B activos | no disponible | 259,4 tok/s chat, 261,1 tok/s agente; 73,9 % aceptacion | Apache-2.0 | Hugging Face (zjj1993) |
| Qwen4-35B-A3B-MTP-ChainTuned (GGUF/Strata, v5) | 35B totales / 3B activos | no disponible | +5 % chat, +10 % agente (segun autor) | Apache-2.0 | Hugging Face (zjj1993) |

## Limitaciones y advertencias

- La cabeza se entreno principalmente en ingles, chino y codigo; en otros idiomas la ganancia puede ser menor y el autor recomienda medir con prompts propios.
- El repo no es autonomo: solo contiene dos shards con la cabeza MTP; hay que descargar el modelo base en la revision exacta y superponerlos.
- Requiere Trust Remote Code y MTP activados en oMLX; sin ello no se usa la cabeza ajustada.
- El formato oQ4e es especifico de MLX/oMLX; para llama.cpp o Strata existe la variante GGUF v5, que mide mejor en proyecciones Q4_0.
- No cambia la calidad ni las capacidades del modelo base, solo la velocidad de decodificacion especulativa; los riesgos de sesgo y alucinacion son los del modelo Qwen4-35B-A3B original.
- Repo con 0 descargas y 2 likes en el momento de la consulta; sin pipeline declarado ni idiomas listados en los metadatos.
- Las cifras de rendimiento provienen de un unico equipo (Mac Studio M5 Ultra) y una unica configuracion de muestreo; no hay datos de otros hardware.

## Enlaces

- Repo Hugging Face: https://huggingface.co/zjj1993/Qwen4-35B-A3B-oQ4e-mtp-ChainTuned
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Variante GGUF/Strata (v5): https://huggingface.co/zjj1993/Qwen4-35B-A3B-MTP-ChainTuned
- Codigo de entrenamiento y conversion: https://github.com/zengjiajun0623/qwen4-mtp-chaintune
- oMLX: https://github.com/jundot/omlx
