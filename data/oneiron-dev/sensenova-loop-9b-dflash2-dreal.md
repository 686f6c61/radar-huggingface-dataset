# oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL

## Resumen

SenseNova-Loop-9B-DFlash2-DREAL es un drafter de decodificación especulativa (speculative decoding) para el modelo objetivo `sensenova/SenseNova-Loop-9B`. Lo publica el usuario `oneiron-dev` y se distribuye bajo licencia Apache-2.0. No es un modelo generativo autónomo: es un modelo auxiliar pequeño que propone varios tokens candidatos por paso, que el modelo objetivo verifica de forma exacta antes de aceptarlos. Su función es acelerar la inferencia greedy del modelo grande sin alterar la distribución de salida.

El drafter parte de `sensenova/SenseNova-Loop-9B-DFlash2` (warm start) y se post-entrena con un objetivo de aceptación esperada on-policy denominado D-REAL, junto con regularización TVP con annealing. El entrenamiento se realizó en una única RTX 4090. El repositorio incluye además un runtime propio en PyTorch y Triton para GPU única que fusiona el enrutamiento Sinkhorn mHC del modelo looped, la recurrencia Gated DeltaNet de verificación y la actualización causal conv1d, sin depender de `flash-linear-attention` ni de `causal_conv1d`.

El resultado medido es una aceleración de hasta 2,90x en decodificación greedy BF16 a batch size 1 sobre una RTX 4090, con verificación exacta por parte del modelo objetivo. Es relevante para quienes despliegan SenseNova-Loop-9B en hardware de consumo y necesitan reducir latencia de decodificación sin sacrificar corrección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped con enrutamiento mHC Sinkhorn, Gated DeltaNet y conv1d causal (drafter de decodificacion especulativa DFlash2) |
| Parametros totales | 967.264.768 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | sensenova/SenseNova-Loop-9B-DFlash2 (warm start); objetivo: sensenova/SenseNova-Loop-9B (revision ca05fa026b14) |
| Tamano del repositorio | 1.9 GB |

## Arquitectura y entrenamiento

El drafter es un modelo auxiliar de decodificación especulativa que reutiliza el layout exacto de tensores de servicio de `sensenova/SenseNova-Loop-9B-DFlash2`, lo que permite usarlo tanto con el entrypoint Python incluido (`modeling_dflash2_loop9b.py`) como con motores DFlash2 de terceros. Internamente incorpora los componentes del modelo looped objetivo: enrutamiento mHC Sinkhorn, recurrencia Gated DeltaNet con traza de verificación y actualización conv1d causal. El runtime incluido (`triton_sensenova_kernels.py`) fusiona estas operaciones en kernels Triton para GPU única, sin requerir `flash-linear-attention` ni `causal_conv1d`.

El post-entrenamiento usa un objetivo de aceptación esperada on-policy (D-REAL) con regularización TVP annealed, partiendo del drafter stock. Los datos de entrenamiento fueron únicamente el split de entrenamiento de GSM8K (MIT) y prompts propios del autor bajo Apache-2.0; no se tocó ARC-Challenge ni el split held-out. La verificación es exacta: cada token emitido se valida contra el modelo objetivo con rollback auditado de la caché Gated DeltaNet y KV.

## Capacidades

- Decodificación especulativa para `SenseNova-Loop-9B`: propone bloques de tokens candidatos (k configurable entre 5 y 15) que el modelo objetivo verifica de forma exacta.
- Aceleración de decodificación greedy en BF16 a batch size 1, con hasta 2,90x de speedup medido en RTX 4090.
- Verificación exacta con rollback de caché (Gated DeltaNet y KV), de modo que la salida emitida es la del modelo objetivo.
- Runtime autocontenido en PyTorch + Triton para GPU única, sin dependencias de `flash-linear-attention` ni `causal_conv1d`.
- Compatible con el entrypoint incluido (`generate_lossless`) y con motores DFlash2 downstream gracias al layout de tensores idéntico al drafter stock.
- No es un modelo generativo autónomo: no soporta tool calling, agentes, visión ni audio por sí mismo; hereda las capacidades del modelo objetivo que asiste.

## Casos de uso

- Servicio de inferencia de baja latencia en GPU de consumo: desplegar `SenseNova-Loop-9B` en una RTX 4090 con el drafter para reducir el tiempo de decodificación greedy de 11,43 a 33,16 tok/s, útil en asistentes interactivos de un solo usuario.
- Generación de código en local: acelerar la producción de parches y autocompletado en un IDE con hardware consumer, manteniendo la verificación exacta del modelo objetivo para no degradar la corrección del código.
- Razonamiento matemático interactivo: usar k=15 para maximizar tokens aceptados (4,50 de media) en tareas tipo GSM8K, donde la decodificación greedy es el modo habitual.
- Prototipado e investigación en decodificación especulativa: el runtime Triton incluido y el layout compatible con DFlash2 permiten experimentar con distintos valores de k y medir aceptación sin montar dependencias CUDA adicionales.
- Evaluación de pipelines de verificación exacta: servir como banco de pruebas para validar rollback de caché Gated DeltaNet/KV en entornos de investigación.
- Despliegue en estaciones de trabajo con una sola GPU: al no requerir `flash-linear-attention` ni `causal_conv1d`, simplifica la instalación en entornos con restricciones de dependencias y acelera la puesta en marcha.

## Benchmarks y rendimiento

Resultados held-out del run `LP-062e-sensenova-dflash2-dreal-eval` sobre 48 prompts no vistos (GSM8K test y ARC-Challenge test), BF16, batch size 1, decodificación greedy, RTX 4090:

| Decoder | Decode tok/s | Speedup vs nativo | Tokens aceptados medios | Coincidencia exacta de secuencia |
|---|---:|---:|---:|---:|
| Objetivo nativo | 11.43 | 1.0000x | n/a | 1.0000 |
| Drafter stock (k=5) | 27.47 | 2.4039x | 3.6852 | 0.7083 |
| Drafter stock (k=7) | 30.32 | 2.6535x | 4.0384 | 0.7083 |
| Drafter post-entrenado (k=5) | 27.33 | 2.3915x | 3.7376 | 0.7083 |
| Drafter post-entrenado (k=7) | 31.03 | 2.7152x | 4.0854 | 0.7083 |
| Drafter post-entrenado (k=11) | 33.01 | 2.8882x | 4.3726 | 0.7083 |
| Drafter post-entrenado (k=15) | 33.16 | 2.9048x | 4.4974 | 0.6875 |

El mejor brazo post-entrenado (k=15) alcanza 33,16 tok/s frente a 11,43 tok/s nativos (2,9048x) con 4,4974 tokens aceptados por paso de verificación, frente a 30,32 tok/s (2,6535x) y 4,0384 tokens del drafter stock con k=7. La coincidencia exacta de secuencia greedy fue de 0,6875 (1,0000 exacta o explicada por un empate cercano en el top-4 de logits BF16 entre GEMV de token único y GEMM de verificación por bloques).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el drafter pesa unos 1,9 GB en safetensors y se ejecuta en BF16 junto al modelo objetivo de 9B, por lo que la VRAM total depende principalmente del objetivo.
- GPU recomendadas: RTX 4090 (única GPU usada en la evaluación). No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, al menos en una RTX 4090 junto al modelo objetivo en BF16; no se documentan otros modelos de consumo.
- Opciones de despliegue: entrypoint Python incluido (`modeling_dflash2_loop9b.py`) con kernels Triton (`triton_sensenova_kernels.py`); compatible con motores DFlash2 downstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,16 tok/s en el mejor brazo (k=15) frente a 11,43 tok/s nativos, a batch size 1, BF16 y greedy en RTX 4090. No se midieron batch mayores ni motores C++/CUDA externos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-DFlash2-DREAL | 967M (drafter) | no disponible | Drafter especulativo post-entrenado (D-REAL) | Apache-2.0 | Hugging Face (oneiron-dev) |
| sensenova/SenseNova-Loop-9B-DFlash2 | no disponible | no disponible | Drafter especulativo stock | no disponible | Hugging Face (sensenova) |
| sensenova/SenseNova-Loop-9B | 9B (nominal) | no disponible | Modelo objetivo generativo | no disponible | Hugging Face (sensenova) |

No se dispone de datos de benchmarks de otros drafters de la misma categoría en la información proporcionada para una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- Atado a la revisión `ca05fa026b14` de `sensenova/SenseNova-Loop-9B`; otros checkpoints del objetivo requieren verificación separada.
- Mediciones solo a batch size 1, decodificación greedy y BF16 en una RTX 4090; el throughput en batch mayores o con motores C++/CUDA externos diferirá.
- No se midieron muestreo no greedy ni servicio multi-turno de contexto largo.
- La coincidencia exacta de secuencia greedy fue de 0,6875 en el brazo k=15; el resto se explica por empates cercanos en el top-4 de logits BF16, no por errores de verificación, pero conviene auditar en producción.
- No es un modelo generativo autónomo: no debe usarse como sustituto del modelo objetivo.
- No se documentan sesgos, cobertura de idiomas ni comportamiento de alucinación propios; dependen del modelo objetivo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera del entorno medido.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL
- Modelo base (warm start): https://huggingface.co/sensenova/SenseNova-Loop-9B-DFlash2
- Modelo objetivo: https://huggingface.co/sensenova/SenseNova-Loop-9B
