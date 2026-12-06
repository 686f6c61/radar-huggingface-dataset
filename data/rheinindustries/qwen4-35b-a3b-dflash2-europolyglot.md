# RheinIndustries/Qwen4-35B-A3B-DFlash2-EuroPolyglot

## Resumen

Qwen4-35B-A3B-DFlash2-EuroPolyglot es un modelo borrador (draft model) de decodificacion especulativa, no un modelo generativo autonomo. Lo publica RheinIndustries como parte de un estudio abierto sobre colocacion de tensores y servicio rapido de Qwen4-35B-A3B en GPUs RTX 5090. Su funcion es proponer tokens candidatos que el modelo objetivo Qwen4-35B-A3B (con el adaptador LoRA EuroPolyglot) verifica en una sola pasada, acelerando la inferencia sin alterar la distribucion de salida del modelo grande.

El modelo deriva de RadixArk/Qwen4-35B-A3B-Dflash2, un borrador que extrae estados ocultos de cinco capas de atencion completa (19, 23, 27, 31 y 35) del Qwen4-35B-A3B original. Tras el ajuste fino del objetivo mediante LoRA, esos estados ocultos se desvian y el borrador congelado pierde eficacia; RheinIndustries reajusta el puente de caracteristicas (fc, hidden_norm) y el CandidateSelector sobre 23.527 tokens alineados del objetivo ajustado, en 12 idiomas y 66 pares de traduccion, durante 409,7 segundos en una RTX PRO 6000.

Es relevante porque cuantifica el fenomeno de deriva entre borrador y objetivo en decodificacion especulativa y demuestra que un reajuste ligero (menos de 400 millones de parametros, 0,8 GB en repositorio) recupera buena parte del rendimiento: Recall@16 del CandidateSelector pasa de 6,25% a 32,62%. La licencia Apache 2.0 y su naturaleza de componente auxiliar lo hacen directamente desplegable junto al modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash2 sobre Qwen4-35B-A3B (extraccion de estados ocultos de las capas 19, 23, 27, 31 y 35 del objetivo; puente de caracteristicas y CandidateSelector) |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 recomendados; FP4 block-16 desaconsejado por rendimiento (1,90x mas lento que FP8 en RTX 5090) |
| Idiomas soportados | 12 idiomas europeos (EuroGEC-12L) y 66 pares de traduccion (EuroMT) en el entrenamiento; lista exacta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa tipo DFlash2. No genera texto de forma independiente: consume estados ocultos intermedios del modelo objetivo Qwen4-35B-A3B en cinco capas de atencion completa y los proyecta mediante un puente de caracteristicas (fc y hidden_norm) hacia un CandidateSelector que propone los siguientes tokens. El modelo objetivo verifica esos candidatos en una pasada, de modo que la salida final conserva la distribucion del modelo grande.

El entrenamiento consiste en un reajuste del puente y del CandidateSelector sobre 23.527 tokens alineados generados por el objetivo ajustado (Qwen4-35B-A3B-EuroPolyglot-LoRA, denominado P2). Los datos proceden de los conjuntos publicos RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L, ambos CC BY-SA 4.0, con rollouts del propio objetivo. La motivacion es la deriva de estados ocultos: tras el ajuste fino del objetivo, la similitud coseno media de los estados extraidos cae a 0,7929 y la concordancia top-1 de token con la base congelada es del 91,74%. El reajuste se ejecuto en 409,7 segundos en una RTX PRO 6000.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone tokens candidatos para que Qwen4-35B-A3B-EuroPolyglot-LoRA los verifique.
- Alineacion especifica con el objetivo ajustado P2 (adaptador LoRA EuroPolyglot), no con el Qwen4-35B-A3B base.
- Cobertura multilingue europea: entrenado sobre datos de 12 idiomas (correccion gramatical, EuroGEC) y 66 pares de traduccion (EuroMT).
- Soporte de correccion gramatical y de errores (GEC) y traduccion como dominios de entrenamiento.
- No es un modelo de generacion autonoma: no debe usarse sin el modelo objetivo y su adaptador emparejado.
- No se documentan tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Servicio de traduccion de baja latencia: emparejado con Qwen4-35B-A3B-EuroPolyglot-LoRA, el borrador propone tokens en los 66 pares EuroMT y el objetivo los verifica, reduciendo el coste por token generado en despliegues multilingues.
- Correccion gramatical en produccion: en pipelines de GEC sobre los 12 idiomas de EuroGEC, la decodificacion especulativa mantiene la calidad del objetivo mientras acelera el throughput.
- Inferencia en RTX 5090 (sm_120a): el modelo esta pensado para el estudio de servicio rapido en esta GPU; en BF16 o FP8 el borrador aporta aceleracion, mientras que FP4 block-16 degrada el rendimiento (961,5 us frente a 506,3 us en FP8).
- Despliegue con TGI: la model card declara compatibilidad con text-generation-inference y endpoints, por lo que puede integrarse como borrador en un servidor TGI que sirva el objetivo.
- Investigacion en decodificacion especulativa: sirve como caso de estudio reproducible de co-adaptacion borrador-objetivo tras ajuste fino, con codigo y benchmarks abiertos en el repositorio de GitHub del autor.
- Evaluacion de deriva de estados ocultos: util para medir como afecta el ajuste fino del objetivo a la tasa de aceptacion del borrador y calibrar reajustes ligeros en lugar de reentrenamientos completos.
- Prototipado de asistentes multilingues europeos: combinado con el objetivo, permite iterar sobre tareas de traduccion y correccion sin reentrenar el modelo grande.

## Benchmarks y rendimiento

Metricas de validacion sobre rollouts retenidos del objetivo P2, publicadas en la model card:

| Metrica de validacion (rollouts P2 retenidos) | DFlash2 congelado | DFlash2-EuroPolyglot | Cambio |
|---|---:|---:|---:|
| MSE del puente de caracteristicas ↓ | 0,1491 | 0,1092 | -26,7% |
| Coseno del puente de caracteristicas ↑ | 0,8522 | 0,8868 | +0,0346 |
| Perdida de validacion del CandidateSelector ↓ | 6,2317 | 5,9961 | -0,2356 |
| Recall@16 del CandidateSelector ↑ | 6,25% | 32,62% | 5,22x |

Micro-benchmarks de inferencia en RTX 5090 (sm_120a, L2 en frio, tras una pasada de verificacion del objetivo que vacia la L2):

| Precision | Tiempo |
|---|---:|
| BF16 | 340,0 us |
| FP8 | 506,3 us |
| FP4 block-16 | 961,5 us |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo es un borrador y no se evalua como generador autonomo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB; en BF16 los 395 millones de parametros requieren aproximadamente 0,8 GB, y en FP8 alrededor de 0,4 GB, ademas de la memoria del modelo objetivo Qwen4-35B-A3B.
- GPU recomendadas: RTX 5090 (objetivo del estudio, arquitectura Blackwell sm_120a), RTX PRO 6000 (usada para el reajuste) y, en general, GPUs con soporte BF16 o FP8.
- Cabe en GPU de consumo: si, el borrador por si solo cabe en cualquier GPU consumer moderna; el conjunto con el objetivo de 35B-A3B requiere cuantizacion o mayor VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI, declarado en la model card) y el codigo propio del autor (crates/qwen4_sm120_infer) para RTX 5090.
- Precision: usar BF16 o FP8; no cuantizar a FP4 block-16, que resulta 1,90x mas lento que FP8 y 2,83x mas lento que BF16 en las pruebas del autor.
- Latencia y throughput: los micro-benchmarks del borrador van de 340,0 us (BF16) a 961,5 us (FP4 block-16) por operacion; no se publican cifras de throughput de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-EuroPolyglot | 395,2 M | no disponible | Borrador especulativo alineado a P2 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Borrador DFlash2 original, congelado | no disponible | Hugging Face |
| Qwen4-35B-A3B-EuroPolyglot-LoRA | no disponible | no disponible | Adaptador LoRA del objetivo (P2) | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales (A3B, MoE) | no disponible | Modelo objetivo base | no disponible | Hugging Face |

La comparativa se limita al ecosistema del propio estudio; no se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen4-35B-A3B y el adaptador P2 emparejado, su salida no es utilizable como generacion de texto.
- Acoplamiento estricto: esta co-adaptado a los rollouts de P2; si se cambia el adaptador o el objetivo, la tasa de aceptacion del borrador puede degradarse de forma similar a la deriva observada (coseno 0,7929 y 91,74% de concordancia top-1 en el caso congelado).
- Recall@16 del CandidateSelector aun en 32,62%: dos tercios de los candidatos no se recuperan en la ventana de 16, lo que limita la aceleracion efectiva.
- Precision: el uso de FP4 block-16 penaliza el rendimiento en RTX 5090; hay que mantener BF16 o FP8.
- Idiomas: la cobertura se limita a los 12 idiomas y 66 pares de traduccion del entrenamiento; el rendimiento fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion: inherente al modelo objetivo, no al borrador; la verificacion del objetivo preserva la distribucion, pero no corrige los sesgos del modelo grande.
- Datos de entrenamiento bajo CC BY-SA 4.0: conviene revisar las obligaciones de atribucion y compartir igual si se redistribuyen los datos derivados, aunque los pesos se publican como Apache 2.0.
- Sin descargas ni likes en Hugging Face en el momento de la consulta y con fecha de creacion en diciembre de 2026; validacion externa practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DFlash2-EuroPolyglot
- Modelo base del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador objetivo emparejado (P2): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Dataset EuroGEC-Real-12L: https://huggingface.co/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/RheinIndustries/EuroMT-Clean-12L
