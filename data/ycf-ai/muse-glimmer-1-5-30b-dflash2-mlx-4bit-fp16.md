# YCF-AI/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit-FP16

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit-FP16 es un modelo borrador (draft model) para decodificación especulativa, publicado por YCF-AI el 29 de diciembre de 2026. No es un modelo de chat autónomo: se usa como acompañante de un modelo objetivo de la familia Muse-Glimmer-1.5-30B en el runtime oMLX sobre Apple Silicon. Su función es proponer tokens candidatos que el modelo anfitrión verifica en bloque, acelerando la decodificación sin cambiar la distribución de salida.

El repositorio es un reempaquetado en FP16 del borrador cuantizado `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`, derivado a su vez del modelo oficial `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. La conversión afecta a 117 tensores BF16 que pasan a FP16, mientras que 36 tensores cuantizados U32 se mantienen byte a byte. El resultado es un único fichero `model.safetensors` de 1.870.223.906 bytes (1,74 GiB).

La relevancia práctica es concreta: en un Apple M1 Ultra, que carece de soporte nativo de BF16, este reempaquetado eleva la decodificación del modelo anfitrión de 46,7 tok/s en modo greedy y 28,4 tok/s en modo muestreado hasta 60,5 tok/s y 54,7 tok/s respectivamente, con tasas de aceptación del 80,5 % al 83,2 %. El alcance declarado de parámetros (30B en el nombre del repositorio) no está verificado y no debe usarse para inferir el tamaño en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DFlash-2 para decodificación especulativa sobre MLX; arquitectura interna del transformer no disponible |
| Parametros totales | No disponible (el nombre del repositorio indica 30B, pero el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit QAT pre-cuantizado en 36 tensores U32; tensores flotantes en FP16 (117 tensores convertidos desde BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con política de uso de Meta, USAGE_POLICY.md) |
| Formato de pesos | safetensors, MLX, un único fichero `model.safetensors` (1.870.223.906 bytes) |

## Arquitectura y entrenamiento

El repositorio contiene un modelo borrador DFlash-2, es decir, un modelo auxiliar que predice varios tokens futuros de forma anticipada para que el modelo anfitrión los valide en una sola pasada. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas ni mecanismo de atención del borrador. Tampoco se detalla la composición del conjunto de datos de entrenamiento ni el proceso de alineación.

La innovación técnica documentada es el procedimiento de conversión: sobre la base del borrador QAT INT4 de `seudonym`, se convierten 117 tensores BF16 a FP16 con un valor absoluto máximo de 18,125, sin NaN ni Inf y con 105 casos de underflow no nulo a cero. Los 36 tensores cuantizados U32 se conservan sin modificar y se actualiza `config.json` con `dtype = "float16"`. El motivo del cambio es que el M1 Ultra no ejecuta BF16 de forma nativa, de modo que pasar los tensores flotantes a FP16 elimina conversiones en caliente durante la verificación especulativa.

La integración se realiza en oMLX mediante los parámetros `dflash_enabled`, `dflash_draft_model`, `dflash_draft_quant_enabled` (debe permanecer en `false`), `dflash_block_size` (recomendado 8) y `dflash_verify_mode` (recomendado `adaptive`).

## Capacidades

- Generación de tokens candidatos para decodificación especulativa en bloque; no genera respuestas por sí solo.
- Verificación adaptativa (`adaptive`) o modo `dflash`, configurable desde oMLX.
- Bloques de borrador de tamaño fijo (8 tokens recomendado) o automáticos.
- Aceleración de código y razonamiento, con 4,06 a 4,64 tokens aceptados por ciclo en estas tareas.
- Compatibilidad con cualquier modelo anfitrión `Muse-Glimmer-1.5-30B` en MLX.
- No dispone de tool calling, agentes, visión, audio ni capacidades multilingües propias, al no ser un modelo independiente.

## Casos de uso

- Acelerar la inferencia local de código en Apple Silicon: el borrador propone bloques de 8 tokens que el anfitrión valida, alcanzando 4,06 a 4,64 tokens por ciclo en tareas de programación en un M1 Ultra.
- Reducir la latencia percibida en asistentes de chat locales: con `verify_mode="adaptive"` el muestreo sube de 28,4 a 54,7 tok/s, lo que hace viable la generación interactiva en equipos M1 Ultra sin GPU dedicada.
- Despliegue en pipelines de razonamiento paso a paso: el modo greedy mejora un 29,5 %, útil cuando se ejecutan cadenas de pensamiento largas con temperatura cero.
- Evaluación de estrategias de especulación: permite comparar tamaños de bloque (6, 8, 10, 16 y automático) y modos de verificación sin reentrenar el anfitrión.
- Reproducción de resultados con integridad verificable: el repositorio incluye `SHA256SUMS` y `weights.sha256`, lo que permite auditar la conversión en entornos de CI.
- Servicio multiusuario experimental en oMLX: admite concurrencia con verificación de una sola línea (41,2 a 77,6 tok/s), aunque con limitaciones conocidas en las versiones 0.8.8 y 0.8.9.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de decodificación del anfitrión medidas en un Apple M1 Ultra:

| Metrica | Borrador BF16 original | Borrador FP16 (este repo) | Mejora |
|---|---|---|---|
| Decodificación greedy | 46,7 tok/s | 60,5 tok/s | +29,5 % |
| Decodificación muestreada | 28,4 tok/s | 54,7 tok/s | +92,6 % |
| Tasa de aceptación | No disponible | 80,5 % - 83,2 % | No aplica |
| Tokens aceptados por ciclo (código y razonamiento) | No disponible | 4,06 - 4,64 | No aplica |

Datos adicionales de ablación en M1 Ultra: `verify_mode="adaptive"` rinde 54,7 tok/s frente a 24,3 tok/s de `verify_mode="dflash"`; `block_size=8` supera a 6, 10, 16 y al tamaño automático. En modo concurrente en oMLX 0.8.8/0.8.9 se observa un rango de 41,2 a 77,6 tok/s con verificación de una sola línea.

## Requisitos de hardware

- Espacio en disco: 1,74 GiB para el único fichero `model.safetensors`, además del anfitrión.
- VRAM o memoria unificada: no cuantificada para el anfitrión completo; el borrador ocupa 1,74 GiB, a sumar a la del modelo objetivo.
- Hardware objetivo: Apple Silicon con MLX, validado específicamente en M1 Ultra. No hay datos para M1, M2, M3, M4 ni para GPUs NVIDIA o AMD.
- No es desplegable en CUDA con vLLM o TGI en el estado actual, porque los pesos están en formato MLX y el mecanismo es propio de oMLX.
- Runtime: oMLX (0.8.8 y 0.8.9 probados), con `dflash_verify_mode="adaptive"` y `dflash_block_size=8`.
- Latencia y throughput: ver la tabla de benchmarks; el throughput depende del modelo anfitrión y del modo de verificación.

## Comparativa con modelos similares

No se dispone de alternativas comparables con datos verificables en la información proporcionada. Se incluyen como referencia interna los modelos de la misma familia:

| Modelo | Funcion | Formato | Tamano repo | Licencia |
|---|---|---|---|---|
| Este repositorio (DFlash2 MLX 4bit FP16) | Borrador especulativo | MLX safetensors FP16 + U32 | 1,74 GiB | Apache-2.0 |
| `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` | Borrador especulativo upstream (BF16) | MLX safetensors | No disponible | No disponible |
| `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` | Modelo base de la familia | No disponible | No disponible | No disponible |
| `YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX` | Modelo anfitrión emparejado | MLX | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de chat: requiere un anfitrión compatible de la familia Muse-Glimmer-1.5-30B y el runtime oMLX. Usarlo en solitario no produce respuestas coherentes.
- No activar `dflash_draft_quant_enabled`: los pesos ya están pre-cuantizados en 4 bits QAT y una segunda cuantización degrada la precisión.
- Solo disponible para Apple Silicon con MLX; no hay pesos para PyTorch, GGUF, CUDA ni vLLM.
- Las mejoras de rendimiento están medidas únicamente en M1 Ultra; no se garantizan en otros chips.
- En oMLX 0.8.8 y 0.8.9 la concurrencia de DFlash se limita a verificación de una sola línea; el equipo espera el soporte de tree drafting en oMLX 0.8.10.
- El recuento de parámetros no está verificado y no debe usarse para estimar consumo de memoria del anfitrión.
- Licencia Apache-2.0 sujeta además a `USAGE_POLICY.md` de Meta; conviene revisar ambas antes de un uso comercial.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados específicos del borrador.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YCF-AI/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit-FP16
- Modelo anfitrión emparejado: https://huggingface.co/YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Borrador upstream: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Ficheros citados en la model card: `LICENSE`, `USAGE_POLICY.md`, `CHANGES.md`, `README-upstream.md`, `release-metrics.json`, `SHA256SUMS`, `weights.sha256`
