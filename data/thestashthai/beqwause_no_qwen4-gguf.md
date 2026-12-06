# thestashthai/BeQwause_no_qwen4-GGUF

## Resumen

BeQwause_no_qwen4-125B-LoopUD-IQ2_XL es una cuantización GGUF de tipo "loop-aware" del modelo Qwen3.8-Flash-Next (125B-A6B, 512 expertos, 48 capas), publicada por el usuario thestashthai bajo el paraguas del proyecto Canopy Seed. El objetivo declarado es hacer viable la inferencia de un MoE de 176.900 millones de parámetros totales en una única GPU de consumo (RTX 4070 Ti SUPER de 16 GB) con 64 GB de RAM DDR5, mediante una receta de cuantización dinámica que protege las capas del núcleo recurrente.

La pieza diferencial no es el modelo base, sino la receta `LoopUD-IQ2_XL`: un esquema de cuantización mixta (IQ3_XXS, IQ4_NL, IQ2_S, Q2_0, Q8_0 y BF16 según el componente) calibrado con una matriz de importancia de Unsloth, que reserva mayor precisión para las capas L16–L31 (el núcleo recurrente que se recorre dos veces bajo decodificación en bucle T=2) y para la capa final L47. El resultado es un archivo de 70,71 GiB y 3,43 bits por peso.

Es relevante ahora porque demuestra una vía práctica para ejecutar arquitecturas MoE de gran tamaño con "recurrent-depth looping" en hardware de consumo, con cifras verificadas de rendimiento (70,9 tok/s de decodificación, 74,8 % de aceptación de decodificación especulativa MTP) y una evaluación honesta de sus compromisos: el modelo puntúa 24/26 en el suite del autor, por debajo del 26/26 de la referencia de Unsloth, con una perplejidad WikiText-2 de 3,907 frente a 2,530.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con "looped LM" (recurrent-depth looping), basada en Qwen3.8-Flash-Next: 48 capas, 512 expertos, núcleo recurrente L16–L31 |
| Parametros totales | 176.943.899.520 (~176,9 B) |
| Parametros activos | 6 B (denominación 125B-A6B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoopUD-IQ2_XL (mezcla: IQ3_XXS, IQ4_NL, IQ2_S, Q2_0, Q8_0, BF16, F32); 3,43 BPW; archivo de 70,71 GiB |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (archivo GGUF); recetas Apache-2.0 |
| Formato de pesos | GGUF (70,71 GiB) + receta `llama-quantize --tensor-type-file` en `recipes/qfn_loop_ud_iq2_xl.txt` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 48 capas y 512 expertos, del que se activan 6 B de parámetros por token (125B-A6B). La particularidad que explota esta ficha es el "looped LM": un núcleo de 16 capas (L16–L31) que se recorre dos veces en decodificación (T=2), lo que duplica el cómputo efectivo de esas capas sin aumentar el número de parámetros. El autor no documenta el número de tokens de entrenamiento ni la composición del dataset del modelo base, y esta cuantización no introduce entrenamiento adicional: es un proceso puramente de compresión.

La innovación técnica está en la receta de cuantización. Se calibra desde el GGUF Q8_0 de Unsloth (175,3 GiB) usando su matriz de importancia completa (926/926 entradas). Las capas del núcleo recurrente (L16–L31) y la capa final (L47) reciben IQ3_XXS en `gate`/`up` e IQ4_NL en `down`; las capas no recurrentes (L00–L15, L32–L46) bajan a IQ2_S y Q2_0 para mantener el conjunto de expertos en 38,79 GiB; el backbone denso, la atención, los expertos compartidos y la salida se conservan en Q8_0, BF16 o F32. La tabla de embeddings por capa (PLE, `per_layer_token_embd`, ~27 GiB) se cuantiza a IQ4_NL y se transmite desde RAM o disco en cada consulta, sin coste de VRAM. El autor reconoce un compromiso: al gastar IQ4_NL en los 16 `ffn_down_exps` del núcleo, las capas tempranas (L00–L04) y tardías (L32–L46) caen a Q2_0 sin matriz de importancia, lo que eleva la perplejidad.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, heredados del modelo base Qwen3.8-Flash-Next.
- Codificación en Python con verificación unitaria: 8/8 en el suite del autor.
- Razonamiento matemático de nivel olimpiada: 9/10 en el suite del autor.
- Tool calling y function calling: 7/8 en el arnés BoB/Hermes del autor.
- Decodificación especulativa MTP (multi-token prediction) con 74,8 % de aceptación.
- Ejecución en modo "looped" T=2 sobre el núcleo recurrente, soportado mediante un parche local sobre Adamant.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modo "thinking": no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo local: el modelo alcanza 8/8 en pruebas unitarias de algoritmia Python, por lo que puede integrarse en un flujo de generación y verificación de funciones con tests automáticos en una sola RTX 4070 Ti SUPER y 64 GB de RAM, sin depender de la nube.
- Agente con tool calling en local: el 7/8 en el arnés BoB/Hermes y el soporte de function calling permiten construir agentes que consulten APIs o ejecuten comandos en un entorno controlado, con la ventaja de que los datos no salen del equipo.
- Razonamiento matemático asistido: con 9/10 en problemas de olimpiada, es adecuado para tutores o validadores de demostraciones en entornos educativos o de investigación que requieran confidencialidad.
- Prototipado de investigación sobre MoE y looping: al ser una cuantización de un modelo con núcleo recurrente, sirve para experimentar con decodificación T=2, decodificación especulativa y presupuestos de expertos en hardware asequible.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la velocidad de 70,9 tok/s permiten tareas de revisión, generación de tests o parcheo automático en un runner con GPU de consumo.
- Evaluación comparativa de recetas de cuantización: la receta exacta publicada en `recipes/` y las métricas de perplejidad permiten reproducir y contrastar estrategias de cuantización dinámica sobre el mismo modelo base.
- Despliegue de chat conversacional con contexto largo: aunque la longitud de contexto no está documentada, la arquitectura del modelo base y el modo conversacional permiten conversaciones multi-turno; conviene verificar el límite real antes de producción.

## Benchmarks y rendimiento

Evaluación del autor sobre 26 tareas programáticas (10 de matemáticas de olimpiada, 8 de código Python con tests unitarios, 8 de tool calling BoB/Hermes) y perplejidad WikiText-2 con 5.100 tokens, en RTX 4070 Ti SUPER 16 GB + 64 GB DDR5, modo T=2:

| Modelo (T=2) | Tamano expertos | Puntuacion total | Matematicas | Codigo | Harness | Decode tok/s | Aceptacion MTP | PPL WikiText-2 (T=1 / T=2) |
|---|---|---|---|---|---|---|---|---|
| BeQwause_no_qwen4 (LoopUD-IQ2_XL) | 38,79 GiB | 24/26 | 9/10 | 8/8 (100 %) | 7/8 | 70,9 | 74,8 % | 3,907 / 4,242 |
| Broot-65B LoopUD-IQ4_XS (256 exp) | 29,00 GiB | 25/26 | 10/10 | 8/8 (100 %) | 7/8 | 58,4 | 71,3 % | 7,226 / 7,637 |
| Qwen3.8-FN UD-IQ2_XS (referencia Unsloth) | 38,79 GiB | 26/26 | 10/10 | 8/8 (100 %) | 8/8 | 74,3 | no disponible | 2,530 / 2,742 |

El propio autor señala que la referencia de Unsloth conserva mejor la calidad porque protege las capas tempranas y tardías con IQ2_XS ponderado por matriz de importancia, mientras que esta receta las degrada a Q2_0. La perplejidad es un 54 % superior a la referencia (3,907 frente a 2,530), aunque la velocidad de decodificación es comparable (70,9 frente a 74,3 tok/s).

## Requisitos de hardware

- VRAM: el diseño apunta a 16 GB de VRAM; los expertos ocupan 38,79 GiB y se sirven desde RAM, mientras que la PLE (~27 GiB) se transmite desde RAM o disco sin coste de VRAM.
- RAM: 64 GB DDR5 es el mínimo declarado por el autor ("64 GB-RAM-safe"); el archivo completo pesa 70,71 GiB, por lo que se recomienda almacenamiento rápido (NVMe) para la PLE.
- GPU probada: una RTX 4070 Ti SUPER de 16 GB. Por arquitectura (Adamant es un fork para Ada Lovelace y Ampere), se espera compatibilidad con RTX 4090, RTX 3090 y GPUs Ampere/Ada de gama alta; A100 y H100 no están documentadas para este motor concreto.
- Cabe en GPU de consumo: sí, en el escenario validado de 16 GB de VRAM más 64 GB de RAM del sistema.
- Motor de despliegue: Adamant (fork de Basalt, a su vez fork de Strata), con un parche local para soporte de adaptador de bucle T=2. No se documenta compatibilidad con vLLM, llama.cpp estándar, Ollama o TGI; el formato es GGUF y la receta usa `llama-quantize`, pero la ejecución en bucle requiere el motor específico.
- Rendimiento medido: 70,9 tok/s de decodificación y 74,8 % de aceptación MTP en el hardware de referencia. No se publican cifras de latencia de prefill ni de throughput con lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (suite 26 tareas) | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BeQwause_no_qwen4 LoopUD-IQ2_XL | 176,9 B totales / 6 B activos | no disponible | 24/26 | 3,907 | Qwen Community 1.0 | GGUF en Hugging Face |
| Broot-65B LoopUD-IQ4_XS | 65 B (256 expertos) | no disponible | 25/26 | 7,226 | no disponible | GGUF en Hugging Face |
| Qwen3.8-Flash-Next UD-IQ2_XS (Unsloth) | 176,9 B totales / 6 B activos | no disponible | 26/26 | 2,530 | Qwen Community 1.0 | GGUF en Hugging Face |

La comparativa se limita a las alternativas evaluadas por el propio autor; no hay datos públicos de otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Pérdida de calidad medible: la perplejidad WikiText-2 sube de 2,530 (referencia Unsloth) a 3,907, y el suite de 26 tareas baja de 26/26 a 24/26; el propio autor atribuye la caída a la cuantización Q2_0 sin matriz de importancia en las capas L00–L04 y L32–L46.
- Dependencia de un motor no estándar: la ejecución en bucle T=2 requiere Adamant con un parche local del autor; no se garantiza funcionamiento en llama.cpp, Ollama, vLLM o TGI.
- Requisito de memoria del sistema: 64 GB de RAM es el mínimo declarado; con menos, la PLE y los expertos no caben y el modelo no arrancará o lo hará con intercambio a disco.
- Licencia restrictiva: Qwen Community License 1.0 impone condiciones para Model-as-a-Service, negocios de asistencia con IA y productos comerciales de gran escala; es necesario leer el texto completo antes de un uso comercial.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni longitud de contexto, lo que impide garantizar calidad multilingüe o conversaciones largas.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual ni de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Madurez: el repositorio tiene 0 likes y fue creado y actualizado en diciembre de 2026; es un artefacto de investigación de un autor individual, no un modelo con soporte de producción.
- Reproducibilidad: las métricas provienen del suite propio del autor y no de benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K), por lo que no son directamente comparables con otras fichas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thestashthai/BeQwause_no_qwen4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Write-up técnico de Canopy Seed: https://canopyseeds.com/knowledge/broot-65b-looped-quant/
- Paper LoopREAP: https://canopyseeds.com/knowledge/loopreap-looped-moe-pruning/
- Repositorio BoB en GitHub: https://github.com/tyoung515-svg/bob
- Colección de la familia Broot: https://huggingface.co/collections/thestashthai/the-broot-looped-moe-family-6b103189e5212571902dbb5b
- Modelo hermano Broot-65B-A6B-GGUF: https://huggingface.co/thestashthai/Broot-65B-A6B-GGUF
- Motor Adamant: https://github.com/nixcat-dev/adamant
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Strata: https://github.com/Niko1221/Strata
