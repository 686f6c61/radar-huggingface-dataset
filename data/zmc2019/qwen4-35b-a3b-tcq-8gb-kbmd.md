# ZMC2019/Qwen4-35B-A3B-TCQ-8GB-kbmd

## Resumen

Qwen4-35B-A3B-TCQ-8GB-kbmd es una cuantización extrema de 8 GB (7,996 GB exactos) del modelo MoE Qwen4-35B-A3B-FP8 de Qwen, publicada por el usuario ZMC2019. El objetivo es comprimir un modelo de mezcla de expertos de 35B parámetros totales y ~3B activos hasta un tamaño manejable en memorias muy limitadas, manteniendo el comportamiento de razonamiento largo y código del original. Para ello se aplica trellis-coded quantization (TCQ) de 16 estados con tail-biting, poda por energía de neuronas, refit por mínimos cuadrados de las matrices `down` y una asignación por experto mediante knapsack lagrangiano sobre un modelo de error medido.

El resultado ocupa 7,996 GB: 6,674 GB en expertos enrutados, 1,264 GB en matrices densas TCQ y 0,059 GB en matrices mantenidas en bf16, con `lm_head` a 6 bits y el embedding de tokens, PLE y MTP fuera del presupuesto. Frente a la cuantización de 8 GB anterior del mismo autor (e8_d4s025), mejora GPQA-Diamond (+2,5 puntos) y LiveCodeBench v6-hard (+4,2 puntos) con el mismo tamaño de almacenamiento.

Su relevancia ahora es práctica: permite servir un modelo MoE de clase 35B en GPUs de consumo mediante un build de sglang que decodifica los expertos al cargar (`SimLoader`) y los reempaqueta en bloques FP8. La licencia Apache-2.0 se mantiene del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) enrutada; artefacto cuantizado con TCQ y decodificador de referencia en Python |
| Parametros totales | ~35B (modelo base Qwen4-35B-A3B-FP8) |
| Parametros activos | ~3B (indicado por "A3B" en el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TCQ 16-bit-state con wrap-pinned tail-biting; experto por experto con plan (K neuronas conservadas, bits gate/up, bits down); `lm_head` a 6 bits; matrices densas en TCQ; algunas matrices en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Ficheros `.pt` de PyTorch (`experts/layer_XX.pt`, `dense/dense.pt`, `plan.pt`), decodificador `tcqdec.py` y `SHA256SUMS` |
| Tamano del repositorio | 8,0 GB (presupuesto: 7,996 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con ~35B parámetros totales y ~3B activos por token ("A3B"). La cuantización comprime las matrices de los expertos enrutados capa por capa: cada experto se codifica con un plan \((K, b_{13}, b_2)\) que fija cuántas neuronas se conservan y cuántos bits se asignan a las proyecciones gate/up y down. Las proyecciones gate/up se codifican en una base Hadamard de entrada, las neuronas con menor energía se podan y la matriz down se reajusta por mínimos cuadrados sobre activaciones de calibración. Se eliminan 1.046 expertos (salida cero).

El reparto de bits por experto se resuelve con un knapsack lagrangiano sobre un modelo de error medido y límites de bytes por capa. La calibración es multidominio: código 25 %, matemáticas 15 %, razonamiento 15 %, agéntico 15 %, herramientas 10 %, chat 10 % e instrucciones 10 %, con un blend de uso ponderado a ciencia de 0,25. Las matrices densas (atención, shared y `lm_head`) también se cuantizan con TCQ. No hay información sobre número de tokens de entrenamiento, RLHF/DPO ni innovaciones del modelo base en la card.

El repositorio es un artefacto de cuantización, no un checkpoint estándar de safetensors/GGUF: la inferencia se hace simuladamente, decodificando los expertos y reempaquetándolos a bloques FP8 al cargar.

## Capacidades

- Generación de texto y razonamiento de cadena larga (orientado a "long reasoning").
- Generación de código: evaluado en LiveCodeBench v6-hard.
- Razonamiento científico: evaluado en GPQA-Diamond.
- Tool calling / function calling: evaluado con BFCL v4 sin búsqueda web.
- Comprensión de contexto largo: evaluado en LongBench v2.
- Uso agéntico y flujos multi-paso (incluido en la mezcla de calibración y en BFCL).
- Descarga de pesos y decodificación reproducible mediante `tcqdec.py` (`decode_expert`, `decode_dense`, `SimLoader`).
- No se declaran capacidades de visión, audio ni modo "thinking" en la información disponible.

## Casos de uso

- Despliegue de un modelo MoE de 35B en una única GPU de consumo de 8-10 GB de VRAM: el presupuesto de 7,996 GB permite cargar el checkpoint decodificado a FP8 en tarjetas como RTX 4070/4080/4090, manteniendo una fracción del comportamiento de GPQA y LiveCodeBench del original.
- Asistente de código en entornos con memoria limitada: LiveCodeBench v6-hard pasa de 46,55 (FP8) a 41,63 (kbmd), suficiente para autocompletado y generación de parches en pipelines locales sin GPU de centro de datos.
- Agentes con tool calling en local: BFCL v4 cae solo de 71,92 a 70,66, lo que permite usar el modelo enrutando llamadas a funciones dentro de flujos agénticos en la misma máquina que ejecuta el modelo.
- Análisis de documentos extensos: LongBench v2 queda en 59,64 frente a 60,64 del FP8, con degradación mínima para resúmenes y QA sobre textos largos (siempre que la longitud de contexto del original lo permita).
- Investigación en cuantización: el repositorio incluye `plan.pt`, `tcqdec.py` y `SHA256SUMS`, lo que facilita reproducir la asignación de bits, comparar errores KL por experto y experimentar con el knapsack y la poda.
- Servicio simulado con sglang: el loader que envuelve el iterador de pesos del FP8 con `SimLoader` permite levantar el modelo sin un kernel TCQ nativo, útil para evaluación interna o prototipos.
- Evaluación de robustez de razonamiento científico: GPQA-Diamond a 81,06 frente a 85,73 del FP8 sirve como referencia para medir el coste de la cuantización extrema en tareas de conocimiento experto.

## Benchmarks y rendimiento

Los resultados provienen de la model card y usan los mismos harnesses en cada fila: GPQA-Diamond x4, LiveCodeBench v6-hard x2, BFCL v4 (sin búsqueda web, pesos oficiales) y LongBench v2. KL es la KL directa frente a FP8 sobre tokens generados de 128 filas reservadas.

| Modelo | GB | GPQA | LCB | BFCL | LB2 | KL |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B FP8 | ~35 | 85,73 | 46,55 | 71,92 | 60,64 | 0 |
| **kbmd (este)** | 7,996 | 81,06 | 41,63 | 70,66 | 59,64 | 0,0916 |
| Cuantización 8 GB anterior (e8_d4s025) | 7,997 | 78,54 | 37,44 | 71,47 | 59,64 | 0,1088 |

Comparación emparejada frente al modelo de 8 GB anterior: GPQA +2,5 [+0,0, +5,1], LCB +4,2 [-1,0, +9,4], BFCL empate, LB2 0,0 [-3,2, +3,0].

## Requisitos de hardware

- Almacenamiento del checkpoint: ~8 GB en disco/almacenamiento de modelo.
- VRAM: no se publica un cálculo explícito. El presupuesto de bytes es de 7,996 GB, pero el serving simulado decodifica los expertos y los reempaqueta a FP8, por lo que la VRAM real puede superar los 8 GB; conviene contar con margen (orientativamente 12-16 GB para una GPU de consumo con activaciones y caché KV habituales, no confirmado por el autor).
- GPUs recomendadas: no disponible en la card; por el tamaño, GPUs de consumo tipo RTX 4070 Ti/4080/4090 serían las candidatas razonables; tarjetas A100/H100 solo si se buscan pruebas con mucho margen de memoria.
- Cabe en GPU de consumo: sí, con las reservas anteriores, dado el presupuesto de 8 GB.
- Opciones de despliegue: se documenta únicamente sglang con un build cuyo loader envuelve el iterador de pesos FP8 con `tcqdec.SimLoader`, activando `Q4_TCQ_SIM=<ders de expertos>` y `Q4_TCQ_SIM_DENSE=<dense.pt>`. No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Licencia | Notas |
|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B-FP8 (base) | ~35B totales, ~3B activos | ~35 GB | apache-2.0 | GPQA 85,73 · LCB 46,55 · BFCL 71,92 · LB2 60,64 |
| **Qwen4-35B-A3B-TCQ-8GB-kbmd (este)** | ~35B totales, ~3B activos | 7,996 GB | apache-2.0 | GPQA 81,06 · LCB 41,63 · BFCL 70,66 · LB2 59,64 |
| Cuantización 8 GB anterior (e8_d4s025) | ~35B totales, ~3B activos | 7,997 GB | apache-2.0 | GPQA 78,54 · LCB 37,44 · BFCL 71,47 · LB2 59,64 |

No hay datos de otros modelos comparables (mismo tamaño o misma tarea) en la información disponible.

## Limitaciones y advertencias

- Formato no estándar: no se ofrece safetensors ni GGUF, solo `.pt` con decodificador TCQ; requiere el build específico de sglang con `SimLoader` para servirse.
- Modo simulado: el serving decodifica y reempaqueta a FP8; la memoria real y el rendimiento pueden diferir del presupuesto de bytes del checkpoint.
- Pérdida medible frente al FP8: KL de 0,0916 sobre tokens generados, con caídas de ~4,7 puntos en GPQA y ~5 puntos en LiveCodeBench.
- 1.046 expertos eliminados por poda, lo que reduce capacidad en dominios poco representados en la calibración.
- Riesgo de alucinación: al ser una cuantización extrema y no estar documentados sesgos ni evaluaciones de seguridad, deben aplicarse filtros y evaluación propia antes de usarlo en producción.
- Idiomas soportados no declarados: la calibración es multidominio pero no multilingüe explícita.
- Restricciones de licencia: Apache-2.0 heredada del modelo base; cumple los términos de atribución y no prohíbe uso comercial, pero hay que verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B-FP8.
- Sin datos de benchmarks independientes ni de latencia; los números proceden únicamente de la model card del autor.
- No hay soporte documentado en llama.cpp/Ollama/TGI, lo que limita portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ZMC2019/Qwen4-35B-A3B-TCQ-8GB-kbmd
- Modelo base: Qwen/Qwen4-35B-A3B-FP8 (referenciado como `base_model` en el repositorio; no se ha encontrado URL directa en la información disponible)
- Reproducción: sin paper ni blog citados en la información disponible; el propio repositorio incluye `tcqdec.py`, `plan.pt` y `SHA256SUMS` para reproducir la decodificación y verificar la integridad.
