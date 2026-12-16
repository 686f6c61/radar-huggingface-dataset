# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario Xylolabs, orientada a la ejecución sobre aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30B parámetros totales y 3B activos por token, según la nomenclatura del identificador; combina capas de atención con capas Mamba-2, lo que se deduce de la descripción de la cuantización (expertos enrutados, atención, Mamba-2 y experto compartido).

La relevancia de esta ficha radica en que es un ejemplo de cuantización en bloque (block floating point, BFP) específica para hardware no-GPU: los pesos se empaquetan como tiles Tensix en `bfp4-packed/`, con expertos enrutados en `bfloat4_b` y atención, Mamba-2 y experto compartido en `bfloat8_b`. El repo ocupa 19,6 GB y se distribuye con licencia OpenMDW-1.1, la misma del modelo base. No es un modelo nuevo, sino un artefacto de despliegue para TT-NN/tt-metal.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc. ni a NVIDIA, y está pensado para desarrolladores que quieran servir el modelo en placas Blackhole o Wormhole mediante `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas de atención y Mamba-2 (deducido de la descripción de la cuantización); capas MTP excluidas (`num_nextn_predict_layers = 0`) |
| Parametros totales | 30B (según el identificador del modelo base; no verificado) |
| Parametros activos | 3B (A3B, según el identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 empaquetado: expertos enrutados `bfloat4_b`, atención/Mamba-2/experto compartido `bfloat8_b`, resto en `bf16`/`fp32` |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (código auxiliar bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); conversión a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 30B parámetros totales con 3B activos, con bloques de atención y de Mamba-2 (modelo de espacio de estados). La cuantización aplicada por Xylolabs es de tipo block floating point (BFP), una representación con exponente compartido por bloque: los expertos enrutados se almacenan en `bfloat4_b` (4 bits por elemento con exponente de bloque) y las capas más sensibles (atención, Mamba-2 y experto compartido) en `bfloat8_b`, mientras que el resto de tensores permanecen en `bf16`/`fp32`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card del artefacto cuantizado no los detalla. La innovación técnica destacable de esta publicación es el empaquetado en tiles Tensix para TT-NN y la calibración mediante GPTQ con métrica KL frente al BF16 original: la KL media reportada es de 0,0328 sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano. Los tensores MTP (multi-token prediction) se excluyen explícitamente.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento y respuesta a preguntas de propósito general, heredados del modelo base.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Decodificación trazada (traced decode) con coincidencia greedy-32 frente a transformers: 31+1/32 en 1 chip y 30+2/32 en TP2, con PCC por capa >= 0,999985 y >= 0,999979 respectivamente.
- Conversión reversible a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en placas Blackhole: el modelo se sirve en una TT-QuietBox 2 con 67,4 W de potencia medida y 0,690 J/token en decodificación, lo que lo hace adecuado para despliegues con restricciones energéticas donde una GPU no es viable.
- Servicio multi-chip con tensor parallelism: con TP2 en dos chips Blackhole se alcanzan 1.022,35 tok/s en prefill pp512 y 110,59 tok/s en decode tg128, útil para cargas de chat interactivo con varios usuarios.
- Evaluación de hardware Tenstorrent en laboratorio: el artefacto permite comparar fidelidad numérica (KL 0,0328 frente a BF16) y rendimiento real sobre Wormhole y Blackhole sin necesidad de convertir manualmente el modelo.
- Investigación en cuantización BFP: los scripts de `tensix-bfp-gptq` y las métricas de KL publicadas sirven como referencia para estudiar el impacto de `bfloat4_b` en expertos MoE.
- Despliegue en entornos sin GPU NVIDIA: al estar empaquetado para TT-NN, se puede integrar en pipelines de inferencia sobre hardware Tenstorrent, evitando dependencias de CUDA.
- Generación de texto multilingüe en producción: el soporte de seis idiomas permite atender consultas en español, francés, alemán, italiano y japonés con un único modelo cuantizado.
- Prototipado de aplicaciones de texto con presupuesto de memoria reducido: el repo de 19,6 GB empaquetado es sustancialmente menor que el BF16 del modelo base, lo que facilita su distribución y carga en nodos con memoria limitada.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decode trazado sin MTP):

| Configuración | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 (TP2) | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |

Fidelidad numérica: KL media de 0,0328 frente a BF16 sobre 8.188 posiciones (WikiText-2 test y Wikipedia en coreano). Coincidencia greedy-32 con transformers: 31+1/32 en 1 chip y 30+2/32 en TP2.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el artefacto está diseñado para memoria de aceleradores Tensix, no para GPU. El tamaño empaquetado del repo es de 19,6 GB.
- GPU recomendadas: no disponible; el modelo no está pensado para GPU NVIDIA/AMD en este formato.
- Compatibilidad con GPU de consumo: no disponible para este artefacto; para ejecutarlo en GPU habría que desempaquetarlo a BF16 con `tensix-bfp-gptq` y usar el modelo base.
- Aceleradores soportados: Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c / TT-QuietBox 2, 1 y 2 chips con TP2).
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` incluyendo `bfp4-packed/*`.
- Latencia y throughput: 854,89 tok/s de prefill pp512 y 91,09 tok/s de decode tg128 en 1 chip; 1.022,35 y 110,59 tok/s respectivamente en TP2 (ver tabla de benchmarks).
- Potencia y energía: 67,4 W y 0,690 J/token en 1 chip; 113,5 W y 0,977 J/token en TP2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Xylolabs BFP4) | 30B totales / 3B activos (según identificador) | no disponible | Tiles Tensix BFP4 para Wormhole/Blackhole | OpenMDW-1.1 | Hugging Face, 115 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | BF16, transformers | OpenMDW-1.1 | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es frente al modelo base BF16: este artefacto reduce el tamaño a 19,554 GB empaquetados con una KL media de 0,0328, a cambio de requerir hardware Tensix y herramientas específicas (`tensix-runner`, `tensix-kernels`). No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, que no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la model card; la KL de 0,0328 indica deriva numérica respecto a BF16, que puede acumularse en generaciones largas.
- Restricción de hardware: solo se ejecuta en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) con TT-NN 0.83.0 y versiones concretas de `tensix-runner` (`ce67aea`) y `tensix-kernels` (`02d7470`); no es portable a GPU sin desempaquetar a BF16.
- Los tensores MTP están excluidos (`num_nextn_predict_layers = 0`), por lo que no se puede usar decodificación especulativa multi-token con este artefacto.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en ventanas largas.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial; el código auxiliar es Apache 2.0, pero los pesos mantienen la licencia del modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. ni por NVIDIA; el soporte y las actualizaciones dependen de Xylolabs.
- El recuento de parámetros del identificador (30B totales / 3B activos) no está verificado en la model card; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Las métricas de rendimiento se han medido con batch 1 y decode trazado sin MTP; el throughput con lotes mayores no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
