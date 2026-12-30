# seudonym/gemma-4-31B-it-DFlash2-MLX

## Resumen

`seudonym/gemma-4-31B-it-DFlash2-MLX` es un modelo borrador (draft model) para decodificacion especulativa de tipo DFlash-2, empaquetado en formato MLX para ejecucion nativa en Apple Silicon. No es un modelo autonomo: se usa como companero de `google/gemma-4-31B-it` (o de cuantizaciones derivadas como `Jundot/gemma-4-31B-it-oQ6e-mtp`) para proponer bloques de tokens que el modelo objetivo verifica en paralelo, acelerando la generacion.

Lo publica el usuario `seudonym` a partir de `RedHatAI/gemma-4-31B-it-speculator.dflash2`: los pesos `safetensors` son identicos bit a bit al upstream (2.747.321.856 parametros en `bfloat16`, 5,49 GB, 81 tensores), y solo se ha normalizado el `config.json` para MLX/oMLX. El repositorio ocupa 5,5 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia es practica: permite acelerar inferencia de Gemma 4 31B en equipos Apple con MLX sin reentrenar nada, con mejoras medidas de entorno al +21 % en tok/s en modo escritura no-thinking sobre M5 Max, y con cuantizacion al vuelo del borrador a 4 bits (grupo 64) para reducir el ancho de banda de memoria del drafter aproximadamente 4 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash-2 (5 capas, `is_causal=false`, `hidden_size=5376`, `intermediate_size=21504`, `head_dim=256`), empaquetado con `model_type: "qwen3"` en MLX |
| Parametros totales | 2.747.321.856 (2,75 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo borrador dependiente del modelo objetivo) |
| Tipos de cuantizacion | Pesos distribuidos en `bfloat16`; cuantizacion al vuelo a 4 bits con `group_size=64` soportada en oMLX (`dflash_draft_quant_enabled`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (81 tensores `bfloat16`), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo es un borrador de 5 capas con atencion no causal (`is_causal=false`) y `head_dim=256`, pensado para predecir bloques de tokens que el verificador valida. El configuracion normalizada incluye `num_target_layers=60`, `dflash_config` en el nivel superior y `target_layer_ids: [0, 16, 28, 46, 58]` (convertidos desde indices 1-based del upstream). Tambien se anade `input_embedding_scale: 0.013638618139749524` (1/sqrt(5376)) para replicar el escalado de embeddings de Gemma 4, y se omite el logit softcap (`final_logit_softcapping: 30.0`) para coincidir con el entrenamiento del borrador.

Los datos de entrenamiento no estan disponibles en la informacion proporcionada. Los pesos provienen sin modificaciones de `RedHatAI/gemma-4-31B-it-speculator.dflash2` (Apache-2.0), identificados por el hash `sha256: 3e82ec115f31020a81a69c6145aee727996ea9d83664f6285728e6bff0dd6b0f`. No consta informacion sobre volumen de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) empleadas en el borrador.

## Capacidades

- Generacion especulativa de bloques de tokens (drafting) para el verificador `google/gemma-4-31B-it` y sus cuantizaciones.
- Integracion con el pipeline DFlash-2 de oMLX (`dflash_block_size: 8`, `dflash_verify_mode: "adaptive"`).
- Cuantizacion al vuelo del borrador a 4 bits con `group_size=64` para reducir trafico de memoria.
- Compatibilidad con `mlx-vlm` y `omlx`.
- No es un modelo autonomo: no genera texto de usuario final por si mismo, no hace razonamiento directo, no soporta tool calling propio ni agentes; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Mac con Gemma 4 31B: configurar el borrador en oMLX como `dflash_draft_model` del checkpoint `oQ6e` para elevar el rendimiento en escritura de texto de 26,5 a 32,1 tok/s (+21 %) en M5 Max 128 GB.
- Servicio de chat en Apple Silicon para desarrolladores que trabajan con modelos abiertos: usar el borrador junto a `Jundot/gemma-4-31B-it-oQ6e-mtp` para mantener latencias razonables en un unico equipo sin GPU dedicada.
- Evaluacion de decodificacion especulativa: comparar el throughput con y sin DFlash-2 usando `dflash_block_size=8` y `dflash_verify_mode="adaptive"` en tareas de prosa muestreada con `temp=1.0`.
- Investigacion en tecnicas de borrador: reproducir el setup sobre un verificador de 31B con cuantizacion de borrador a 4 bits y medir la tasa de aceptacion frente a los baselines de MTP integrado (41-61 tok/s en `oQ4-mtp` en la misma plataforma).
- Integracion en entornos oMLX multi-modelo: declarar el borrador como modelo oculto (`is_hidden: true`) para usarlo solo como auxiliar del modelo objetivo sin exponerlo como endpoint de usuario.
- Punto de partida para portar DFlash-2 a otros verificadores: reutilizar el config normalizado (escalado de embedding, `target_layer_ids`, `dflash_config`) y adaptar los pesos al nuevo modelo objetivo.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Apple M5 Max 128 GB con `oMLX 0.8.7`, sobre verificador `Jundot/gemma-4-31B-it-oQ6e-mtp`, cuantizacion del borrador Q4 al vuelo con `group_size=64` y `mtp_enabled: false`:

| Carga | Sin especulacion | Con DFlash-2 (borrador Q4) | Notas |
|---|---:|---:|---|
| Escritura / no-thinking | 26,5 tok/s | 32,1 tok/s (+21 %) | Prosa muestreada, `temp=1.0` |
| Thinking 4 suites oficiales | no disponible | 58,3-64,8 tok/s | MATH-500 99,2 %, HumanEval+ 96,3 %, AIME 83,3 %, LCB test6 70,3 % |

El autor tambien anota que MTP integrado en `gemma-4-31B-it-oQ4-mtp` ofrece 41-61 tok/s en M5 Max, y que DFlash-2 se evaluo especificamente para acelerar el checkpoint mayor de 6 bits (`oQ6e`).

Resultados de benchmarks adicionales del borrador (tasa de aceptacion, por ejemplo) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Espacio en disco: 5,5 GB para el repositorio (5,49 GB para `model.safetensors`).
- Memoria unificada: el borrador en `bfloat16` ocupa aproximadamente 5,5 GB; con cuantizacion al vuelo a 4 bits `group_size=64` se reduce el ancho de banda efectivo del drafter alrededor de 4 veces.
- Plataforma recomendada: Apple Silicon (probado en M5 Max con 128 GB de memoria unificada). No hay datos sobre otros chips.
- Despliegue: libreria MLX, con soporte en `mlx-vlm` y oMLX 0.8.7 o superior. vLLM, llama.cpp, Ollama o TGI no estan mencionados como compatibles en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks (26,5 -> 32,1 tok/s en escritura; 58,3-64,8 tok/s en modo thinking con cuatro suites).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `seudonym/gemma-4-31B-it-DFlash2-MLX` | 2,75 B | no disponible | 32,1 tok/s en escritura; 58-65 tok/s en thinking (M5 Max) | Apache-2.0 | Hugging Face, libreria `mlx` |
| `RedHatAI/gemma-4-31B-it-speculator.dflash2` | 2,75 B (identicos) | no disponible | mismo setup upstream | Apache-2.0 | Hugging Face |
| MTP integrado en `gemma-4-31B-it-oQ4-mtp` | no disponible | no disponible | 41-61 tok/s en M5 Max | no disponible | Hugging Face |
| `google/gemma-4-31B-it` (verificador, no competidor) | 31 B (nominal) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa directa con otros borradores para Gemma 4 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador dependiente: no funciona como modelo de chat autonomo sin un verificador compatible (`google/gemma-4-31B-it` o derivados).
- Codigo experimental de inferencia: requiere oMLX 0.8.7+ con `dflash_enabled` y el configuracton exacta de `dflash_draft_model`, `dflash_block_size` y `dflash_verify_mode` para obtener la aceleracion documentada.
- Los benchmarks se midieron en una unica configuracion (M5 Max 128 GB, `oMLX 0.8.7`); la generalizacion a otros equipos o versiones de software no esta verificada.
- No hay datos de sesgos, alucinacion ni comportamiento multilingue del borrador: al no generar texto final, esos riesgos recaen sobre el modelo objetivo.
- La cuantizacion al vuelo a 4 bits debe habilitarse explicitamente; sin ella el borrador usa pesos `bfloat16` y el beneficio de ancho de banda es menor.
- La licencia Apache-2.0 cubre los pesos derivados del upstream y el empaquetado; conviene revisar igualmente la licencia del modelo objetivo y su uso en productos comerciales.
- El config original del upstream usaba indices 1-based y un logit softcap de 30,0 que aqui se eliminan; mezclar configuraciones sin aplicar la normalizacion descrita puede degradar la aceptacion del borrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/gemma-4-31B-it-DFlash2-MLX
- Modelo base (borrador upstream): https://huggingface.co/RedHatAI/gemma-4-31B-it-speculator.dflash2
- Modelo verificador: https://huggingface.co/google/gemma-4-31B-it
- Verificador cuantizado usado en la evaluacion: https://huggingface.co/Jundot/gemma-4-31B-it-oQ6e-mtp
- Espacio de benchmarks en Apple Silicon: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Paper o blog con detalles del entrenamiento DFlash-2: no disponible
