# ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por ZedHez, destilado a partir de NVIDIA Nemotron-Labs-Cascade-3-30B-A3B y del profesor looped Dory2.0-4B ejecutado con 4 bucles recurrentes (k=4). El objetivo es incorporar razonamiento matematico refinado por bucle en un MoE estandar 30B-A3B sin anadir modulos de bucle en inferencia ni coste de computo adicional por token.

Con 31,58B parametros totales y 3B activos, la arquitectura NemotronH combina 23 capas Mamba-2, 6 capas de atencion NoPE GQA y 23 capas MoE con 128 expertos enrutados (top-6, ReLU2) mas un experto compartido. El modelo se distribuye como packs BASALTMF v3 con cuantizacion NVFP4 en expertos y MXFP8 o NVFP4 en densas, ademas de un drafter DFlash 2 para decodificacion especulativa sin perdida (drift de 0.000 logprobs).

Es relevante porque demuestra que la destilacion dirigida a las capas densas nativas (699,4M parametros en capas 14-37) puede recuperar capacidades de razonamiento de un profesor recurrente con latencia 1x. En matematicas de olimpiada, la tasa pass@1 en modo produccion pasa de 44,72% a 60,42% (+15,70 puntos), y las truncaciones por exceso de pensamiento caen de 26,9% a 0,0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH hibrida: 23 Mamba-2 + 6 NoPE GQA + 23 MoE (128 expertos enrutados top-6 ReLU2 + 1 compartido), 52 capas |
| Parametros totales | 31,58B |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (metadatos nativos); estresado hasta 131K en una RTX 5090 |
| Tipos de cuantizacion | NVFP4 en expertos enrutados + MXFP8 en densas; NVFP4 en expertos enrutados + NVFP4_PLANES en densas (--mlp-nvfp4); packs BASALTMF v3 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada de NVIDIA Nemotron-Labs-Cascade-3 y Dory2.0) |
| Formato de pesos | BASALTMF v3 (.basalt), con bloque drafter DFlash 2 incluido |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (clase `NemotronHForCausalLM`, 52 capas). La destilacion sustituye la necesidad de anadir bucles recurrentes al grafo de inferencia: se ajustan directamente los pesos densos de las capas 14-37 (699.416.896 parametros: proyecciones, convoluciones y normas Mamba-2, Q/K/V/O de atencion NoPE, expertos compartidos, pre-norms y routers). Quedan congelados el bloque de entrada 0-13, el bloque de salida 38-51, el embedding de tokens, todos los expertos MoE enrutados (58,75 GB) y la cabeza `lm_head`.

El profesor es NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 con k=4 bucles mediante Elastic Latent Recurrence, ejecutado con el motor Basalt (pack NVFP4). Se muestrearon 240 problemas duros de olimpiada, universidad y concurso desde `nvidia/OpenMathReasoning` (solo shards de train; eval retenido). El profesor genero 1 traza greedy por problema y se conservaron 164 trazas verificadas con respuesta exacta correcta y sin truncar (841.856 tokens). El entrenamiento uso 2 epocas (328 secuencias, 1,68M tokens), `max_seq_len = 7168`, AdamW con lr 1.5e-5 coseno y 10% de warmup, weight decay 0.01, betas (0.9, 0.95), grad clip 1.0, pesos maestro FP32, ancla KL beta=0.05 frente a logits congelados de Cascade-3 (KL final aproximada de 0.31) y perdida CE sobre tokens de asistente con temperature=0. Se ejecuto en 2x RTX 5090 (32 GB) + 2x RTX 3090 (24 GB), con MoE fusionado `F.grouped_mm`, scan Mamba-2 SSD por chunks, checkpointing por capa y perdida `lm_head` exacta por chunks, en 25,4 minutos a aproximadamente 1.108 tok/s.

## Capacidades

- Generacion de texto en ingles orientada a razonamiento matematico, con especial refuerzo en problemas de olimpiada, nivel universitario y concurso.
- Razonamiento de multiples pasos con reduccion de truncamientos por sobrepensamiento: las truncaciones en matematicas duras caen de 26,9% a 0,0%.
- Codificacion agentica (etiqueta `agentic-coding` en la metadata del modelo).
- Decodificacion especulativa sin perdida integrada mediante el bloque DFlash 2 incluido en el pack (drift de logprobs de 0.000 frente a `--spec 0`).
- Formatos de cuantizacion de baja precision (NVFP4 y MXFP8) compatibles con hardware Blackwell y H100.
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Resolucion de problemas de olimpiada y concurso matematico: el modelo fue destilado especificamente sobre 164 trazas verificadas de problemas de OpenMathReasoning, con pass@1 de 60,42% en modo produccion y pass@4 de 83,33% en matematicas duras; apto para generadores de soluciones y evaluadores automaticos.
- Pipeline de verificacion de demostraciones: el modelo mantiene una tasa reducida de truncamientos (0,0%) y longitudes de salida de 6.380 tokens de media, lo que permite generar cadenas completas sin cortes en entornos de evaluacion.
- Servir modelos de razonamiento con presupuesto de tokens controlado: al eliminar el bucle recurrente en inferencia, el coste por token es el de un MoE 3B activo, adecuado para entornos con limites estrictos de latencia.
- Generacion de codigo agentico con ventana de contexto muy grande: la ventana nativa de 1.048.576 tokens permite mantener repositorios y transcripciones largas; estresado hasta 131K en una sola RTX 5090.
- Inferencia en hardware de consumo: los packs de 17,84-18,43 GiB caben en GPU de 24 GB y 32 GB, habilitando despliegue local de un MoE de razonamiento de 30B.
- Recuperacion aumentada con contexto extenso: la ventana de 1M tokens permite ingestar documentacion o historiales extensos sin troceado agresivo, manteniendo la naturaleza hibrida Mamba-2 de bajo coste cuadratico.

## Benchmarks y rendimiento

Resultados del autor en matematicas duras (60 problemas retenidos) y comparativa con la base sin destilar:

| Metrica | Cascade-3 base | DoryDistilled-Basalt | Delta |
|---|---|---|---|
| Hard Olympiad/College pass@1 (temp=0.7, Basalt auto) | 44,72% | 60,42% | +15,70 pts |
| Hard Olympiad/College pass@1 (temp=0,0, Basalt) | 33,33% | 45,00% | +11,67 pts |
| Hard Olympiad/College pass@1 (temp=0,0, GGUF) | 30,00% | 45,00% | +15,00 pts |
| Truncaciones por presupuesto de tokens | 26,9% | 0,0% | -26,9 pts |
| Longitud media de salida (tokens) | 6.949 | 6.380 | -569 |
| pass@4 (matematicas duras, Basalt) | 71,67% (pass@6 base) | 83,33% | +11,66 pts |
| pass@1 del profesor Dory2.0-4B@k4 | — | 75,00% (referencia) | — |

El pass@4 de 83,33% supera tanto el pass@6 del Cascade-3 original (71,67%) como el pass@1 del propio profesor Dory2.0-4B@k4 (75,00%). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los packs pesan 17,84 GiB (NVFP4_PLANES) y 18,43 GiB (MXFP8); con contexto activo se requiere margen adicional.
- GPU recomendadas: NVIDIA Blackwell (NVFP4 nativo), H100 (MXFP8); el autor ejecuto el entrenamiento en 2x RTX 5090 (32 GB) + 2x RTX 3090 (24 GB) con 63,16 GB de pesos BF16 residentes.
- Cabe en GPU de consumo: si, en modelos de 24 GB y 32 GB (RTX 3090, RTX 4090, RTX 5090) usando los packs cuantizados.
- Opciones de despliegue: motor Basalt (formato `--spec`, `--mlp-nvfp4`, `--answer-room auto`); grafo Nemotron-H estandar; compatible en el ciclo de destilacion con GGUF (mencionado en benchmarks).
- Latencia y throughput: 1x latencia respecto a Cascade-3 base (sin bucles); el entrenamiento midio aproximadamente 1.108 tok/s. No se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destaca en |
|---|---|---|---|---|
| Cascade-3-30B-A3B (base) | 31,58B / 3B activos | 1.048.576 | OpenMDW-1.1 | Referencia sin destilar; pass@1 44,72% en matematicas duras |
| Cascade-3-30B-A3B-DoryDistilled-Basalt | 31,58B / 3B activos | 1.048.576 | OpenMDW-1.1 | pass@1 60,42%; truncamientos 0,0% |
| Dory2.0-4B-BF16 (profesor) | 4B densos con bucles k | no disponible | OpenMDW-1.1 | pass@1 75,00% con k=4; requiere bucles en inferencia |
| Cascade-3-30B-A3B-Basalt (ZedHez) | 31,58B / 3B activos | no disponible | OpenMDW-1.1 | Version cuantizada sin distilacion Dory2 |

## Limitaciones y advertencias

- Entrenamiento con solo 240 problemas y 164 trazas verificadas (841.856 tokens): la senal de destilacion es estrecha y centrada en matematicas; el refuerzo en otros dominios no esta documentado.
- Sesgos conocidos: no se reportan analisis de sesgo; el conjunto de entrenamiento es matematico y en ingles.
- Riesgo de alucinacion: el modelo no incluye mecanismos de verificacion de respuesta; las trazas son codigos de razonamiento sin garantia de exactitud en produccion.
- Limitaciones de idioma: no se documenta la lista de idiomas soportados; el dataset de entrenamiento es matematico en ingles.
- Restricciones de licencia: OpenMDW-1.1 heredada de NVIDIA Nemotron-Labs-Cascade-3 y Dory2.0; deben revisarse las condiciones de uso comercial y redistribucion aplicables.
- Caveat de produccion: los benchmarks comparativos se ejecutaron en packs Basalt con layout de cuantizacion identico; resultados en GGUF u otras cuantizaciones difieren (ver tabla) y el modo greedy no garantiza la misma calidad.
- La longitud de contexto de 1.048.576 es un metadato nativo identico a la base; el estres real documentado llega a 131K tokens en una RTX 5090.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-DoryDistilled-Basalt
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante DFlash2 base: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Profesor Dory2.0-4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Pack Basalt sin destilar del autor: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset de entrenamiento: nvidia/OpenMathReasoning (shards de train)
