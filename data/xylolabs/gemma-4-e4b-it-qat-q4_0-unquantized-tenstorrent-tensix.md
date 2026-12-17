# Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix` es una exportación empaquetada en bloques (*tile-packed*) en formato `bfloat8_b` del modelo `google/gemma-4-E4B-it-qat-q4_0-unquantized`, preparada específicamente para ejecutarse en aceleradores NPU Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime `tensix-runner`. El autor es Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. El pipeline declarado es `any-to-any`, con soporte declarado de inglés y coreano.

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero, sino un artefacto de despliegue: traduce los pesos de un Gemma 4 E4B (variante instruct, cuantización QAT q4_0 sin cuantizar en origen) a un formato de coma flotante por bloques (`bfloat8_b`) compatible con las unidades Tensix. El repositorio ocupa 12,3 GB y contiene una única carpeta utilizable, `bfp8-packed/`, de 12,268 GB.

El interés práctico está en la eficiencia energética y el rendimiento en hardware alternativo a GPU: en un chip Blackhole p300c se miden 3.075 tok/s de prefill (pp512) y 53,77 tok/s de decodificación con 66,2 W de consumo, lo que da 1,088 J/token. Es una alternativa de inferencia de bajo consumo para entornos con NPU Tenstorrent, no un modelo nuevo con capacidades distintas del Gemma 4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, variante E4B instruct); pesos empaquetados en tiles Tensix con `bfloat8_b` en atención y MLP y `bf16` en cabeza, embeddings, audio, visión y resto |
| Parametros totales | no disponible (la nomenclatura E4B sugiere ~4B efectivos, sin cifra confirmada en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido decodificaciones con 4.096 tokens de contexto, tg128 d4096) |
| Tipos de cuantizacion | `bfloat8_b` (block-floating-point de 8 bits) en atención y MLP; `bf16` en el resto; base QAT q4_0 sin cuantizar en origen |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`); desmpaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El artefacto deriva de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un modelo Gemma 4 de la familia E4B en variante instruct y con cuantización consciente del entrenamiento (QAT) en q4_0, exportado sin cuantizar. Sobre esa base, Xylolabs aplica una conversión a coma flotante por bloques de 8 bits (`bfloat8_b`) para las capas de atención y MLP, manteniendo en `bf16` la cabeza de salida, los embeddings y las torres de audio y visión. Los tensores se reorganizan en tiles propios del formato Tensix, de modo que el runtime `ttnn`/`tt-metal` pueda consumirlos sin reempaquetado en tiempo de carga.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base; esos datos corresponden a la model card de Google y no aparecen en la información proporcionada. La innovación técnica destacable de esta exportación es el formato `bfloat8_b` empaquetado: la model card reporta una divergencia media de KL de 0,0014 y un Top-1 del 98,41 % frente al modelo de referencia, y una coincidencia de 32/32 tokens greedy con `transformers`. La conversión es reversible: el repositorio `tensix-bfp-gptq` permite desempaquetar a `bf16`.

## Capacidades

- Generación de texto y modo instruct conversacional (etiquetas think del modelo base, no verificadas en esta exportación).
- Pipeline `any-to-any` declarado, con torres de visión y audio presentes en los pesos; no obstante, la model card indica que las torres de audio y visión todavía no se ejecutan en dispositivo.
- Razonamiento, código y matemáticas heredados del Gemma 4 E4B instruct (sin benchmarks específicos publicados para esta exportación).
- Soporte multilingüe limitado a inglés y coreano según el campo `language`.
- Ejecución en NPU Tenstorrent Tensix mediante `tensix-runner` (versión `e4361257` o superior) y el stack `tt-metal`/`ttnn` (probado con `ttnn 0.83.0`).
- Compatibilidad declarada con `transformers` (tag `endpoints_compatible`), aunque la ejecución práctica documentada es vía `tensix-runner`.
- No se documenta soporte de tool calling, function calling ni flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: desplegar el modelo en un TT-QuietBox 2 o en un chip Blackhole p300c para servir texto con 66,2 W de consumo y 1,088 J/token, útil en entornos con restricciones térmicas o de presupuesto energético.
- Servicio de chat en inglés o coreano: usar la variante instruct para conversaciones multi-turno con prompts de hasta 4.096 tokens, aprovechando los 52,63 tok/s medidos en tg128 d4096.
- Evaluación de hardware alternativo a GPU: emplear el artefacto como carga de referencia para medir rendimiento de `ttnn`/`tt-metal` en prefill (3.075 tok/s en pp512) y decodificación, con coincidencia greedy verificada frente a `transformers`.
- Prototipado de pipelines multimodales en el futuro: los pesos incluyen torres de visión y audio en `bf16`, por lo que el repositorio sirve como base para cuando el soporte en dispositivo de esas torres esté disponible.
- Investigación en cuantización por bloques: el formato `bfloat8_b` con KL media de 0,0014 y Top-1 del 98,41 % permite estudiar el impacto de la cuantización de 8 bits por bloques en modelos instruct de ~4B.
- Despliegue en entornos air-gapped: al ser un repositorio autocontenido de 12,3 GB con licencia Apache 2.0, puede descargarse y ejecutarse sin dependencias de servicios en la nube.
- Integración en aplicaciones de código o razonamiento en inglés: al heredar el comportamiento instruct de Gemma 4 E4B, puede usarse para generación de código y resolución de problemas en inglés, siempre que el hardware Tensix esté disponible.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `fc5416c`, `ttnn 0.83.0`; coincidencia con `transformers` en 32/32 tokens greedy). Solo prompts de texto.

| Carpeta | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 3.075 | 53,77 | 52,63 | 66,2 | 1,088 |

| Métrica de fidelidad | Valor |
|---|---:|
| KL media frente al modelo de referencia | 0,0014 |
| Top-1 (%) | 98,41 |
| Coincidencia greedy con `transformers` | 32/32 tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y, por la mención en la model card, Wormhole). No es un artefacto para GPU convencional sin desempaquetado previo.
- Tamaño en disco: 12,268 GB para la carpeta `bfp8-packed/` (12,3 GB el repositorio completo).
- VRAM estimada para inferencia: no disponible; el consumo medido en dispositivo es de 66,2 W con 180 W TDP de la plataforma.
- GPU recomendadas: no aplica; para ejecución en GPU sería necesario desempaquetar a `bf16` con `tensix_bfp.packed unpack` y usar el modelo base de Google.
- Cabe en GPU de consumo: no disponible para este formato; el modelo base Gemma 4 E4B en `bf16` rondaría los 8-9 GB, pero no se confirma en la información proporcionada.
- Opciones de despliegue: `tensix-runner` (versión `e4361257` o superior) sobre `tt-metal`/`ttnn` 0.83.0; descarga con `hf download` incluyendo `bfp8-packed/*`.
- Latencia y throughput: 3.075 tok/s en pp512, 53,77 tok/s en tg128 con contexto 0 y 52,63 tok/s con contexto 4.096 en un Blackhole p300c.
- Limitación de dispositivo: las torres de audio y visión no se ejecutan todavía en dispositivo; solo se han probado prompts de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix | no disponible (~4B efectivos por nomenclatura) | no disponible (probado a 4.096) | 3.075 tok/s pp512, 53,77 tok/s tg128 en Blackhole p300c | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |
| Gemma 4 E4B instruct en `bf16` (desempaquetado) | no disponible | no disponible | no disponible | Apache 2.0 (según este repositorio) | Requiere conversión desde este repositorio |

No se dispone de datos de benchmarks de calidad ni de modelos comparables de la misma categoría (exportaciones para NPU Tenstorrent) en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está acoplado a hardware Tenstorrent Tensix y al runtime `tensix-runner` (`e4361257`+); no es directamente ejecutable en GPU o CPU sin desempaquetado a `bf16`.
- Las torres de visión y audio están presentes en los pesos pero no se ejecutan en dispositivo; el pipeline `any-to-any` no está operativo de extremo a extremo en esta exportación.
- Solo se han validado prompts de texto y una coincidencia greedy de 32/32 tokens; no hay evaluación de calidad a gran escala.
- Idiomas soportados limitados a inglés y coreano; no se declara español.
- La cuantización `bfloat8_b` introduce una divergencia medida de KL 0,0014 y Top-1 del 98,41 %, que puede acumularse en generaciones largas o tareas sensibles.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 4 E4B; no se documentan mitigaciones específicas en esta exportación.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 con cambios listados en `NOTICE`; conviene revisar ese archivo antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
