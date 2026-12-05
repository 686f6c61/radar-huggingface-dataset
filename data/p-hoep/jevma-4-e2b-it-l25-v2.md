# p-hoep/jevma-4-E2B-it-L25-v2

## Resumen

`jevma-4-E2B-it-L25-v2` es un modelo de decisión System 1 de paso único desarrollado por el usuario `p-hoep`, construido sobre una arquitectura Gemma 4 E2B de 25 capas y afinado a partir del checkpoint `p-hoep/jevma-4-E2B-it-L25` con el corpus de destilación `SargeDev/jev-distill-corpus-v3`. A diferencia de un LLM generativo convencional, este modelo no genera texto libre: selecciona una opción entre un número ilimitado de alternativas dadas un contexto, con una cabeza de decisión `EquivariantOptionHead` en `float32`, 6 tokens de pausa latentes y temperatura aprendida por prompt.

Su valor principal radica en la latencia y la calibración: sobre una RTX 5090 responde en torno a 17 ms (p50) con una validez de esquema estricta del 100 % y valores de ECE bajos en las particiones fáciles y originales del benchmark JevBench. Esto lo hace relevante para escenarios de enrutado, clasificación de opciones y decisiones operativas en tiempo real donde un LLM generativo completo sería innecesariamente costoso.

La variante aquí descrita es la build "Flagship" en CUDA `bf16` (6,28 GB en disco, 7,1 GB el repositorio). El autor publica además variantes cuantizadas en 4, 6 y 8 bits para NVIDIA (PyTorch/ONNX) y Apple Silicon (MLX). El modelo se distribuye bajo licencia Apache 2.0 y solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B, 25 capas, modelo de decisión System 1 de paso único con `EquivariantOptionHead` (float32), 6 tokens de pausa latentes y temperatura aprendida por prompt |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no se declara si es MoE) |
| Longitud de contexto | Contextos con truncado intermedio, 2048+ tokens |
| Tipos de cuantizacion | bf16 (esta variante); la familia incluye 4bit, 8bit (CUDA), ONNX-Q4 y MLX 4/6/8 bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B (arquitectura transformer de texto) reducida a 25 capas y se reconfigura como clasificador de opciones System 1: dado un contexto y un conjunto de opciones, realiza un único pase hacia adelante y emite una distribución sobre las opciones disponibles, sin generación autorregresiva. La `EquivariantOptionHead` se mantiene en `float32` para preservar la precisión de la cabeza de decisión, y el diseño incorpora 6 tokens de pausa latentes (que actúan como espacio de cómputo interno adicional en el pase único) y una temperatura aprendida por prompt para calibrar la confianza de la salida.

El afinado se realizó sobre el dataset `SargeDev/jev-distill-corpus-v3`, un corpus de destilación específico del proyecto Jevma. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF/DPO. Las etiquetas "calibration" y "equivariant" indican que el entrenamiento incluye objetivos de calibración de incertidumbre, algo corroborado por los valores de ECE y Brier publicados en JevBench.

## Capacidades

- Selección de opciones (decision making System 1): dado un contexto y N opciones arbitrarias, devuelve la opción elegida con una puntuación calibrada; admite un número ilimitado de opciones.
- Salida con esquema estricto: 100 % de validez de esquema en las 231 tareas públicas de JevBench, útil para integraciones programáticas.
- Calibración de incertidumbre: valores de ECE y Brier publicados, lo que permite umbralizar la confianza en producción.
- Contextos de 2048+ tokens con truncado intermedio (conserva inicio y fin del contexto).
- API específica `model.decide(context, choices)` vía la librería `jevmma` y endpoint `/v1/systemone`.
- No es un modelo generativo: no produce texto libre, no soporta chat conversacional ni, según la información disponible, tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutado de intenciones en chatbots: clasificar el mensaje del usuario entre N intenciones en ~17 ms en GPU, mucho más rápido que pedir a un LLM generativo que clasifique.
- Decisiones operativas automatizadas (AIOps): por ejemplo, ante el contexto "réplica de base de datos al 100 % de CPU y pool de conexiones agotado", elegir entre "activar failover", "reiniciar el daemon" o "silenciar alertas", tal como muestra el quickstart oficial.
- Moderación y triaje de contenido: seleccionar entre categorías de acción (aprobar, revisar, rechazar) con puntuaciones calibradas para umbralizar.
- Selección de herramientas en pipelines de agentes: dado el estado de una tarea, decidir qué herramienta invocar de un catálogo, actuando como "router" barato delante de un LLM mayor.
- Clasificación de tickets de soporte: asignar tickets a colas o equipos entre un conjunto arbitrario y ampliable de opciones.
- Sistemas de recomendación de acciones en tiempo real: elegir la siguiente mejor acción en flujos de trabajo automatizados donde la latencia p95 debe mantenerse por debajo de decenas de milisegundos.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (`fstandhartinger/jevbench`), 231 tareas públicas evaluadas vía `/v1/systemone` sobre RTX 5090, con 100,0 % de validez estricta de esquema:

| Split | Accuracy | ECE (↓) | Brier (↓) | Paraphrase | p50 Latencia | p95 Latencia |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| easy | 100,00 % | 0,0168 | 0,0047 | — | 17,1 ms | 19,3 ms |
| original | 84,72 % | 0,0682 | 0,2343 | 86,1 % | 17,1 ms | 17,5 ms |
| hard | 45,95 % | 0,2120 | 0,7316 | — | 21,6 ms | 60,1 ms |

Comparativa dentro de la familia L25-v2 (misma variante lógica, distintos formatos):

| Variante | Hardware | Disco (GB) | easy Acc | original Acc | hard Acc | orig p50/p95 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| v2 (bf16, este modelo) | RTX 5090 | 6,28 | 100,00 % | 84,72 % | 45,95 % | 17,1 / 17,5 ms |
| v2-8bit | RTX 5090 | 5,06 | 100,00 % | 83,33 % | 45,05 % | 74,9 / 76,0 ms |
| v2-4bit | RTX 5090 | 4,51 | 100,00 % | 75,00 % | 40,54 % | 27,8 / 28,4 ms |
| v2-ONNX-Q4 | RTX 5090 (ORT CPU) | 2,02 | 100,00 % | 81,94 % | 47,75 % | 353,8 / 444,1 ms |
| v2-MLX-4bit | Apple Silicon | 1,78 | 100,00 % | 80,56 % | 46,85 % | 395,2 / 4035,6 ms |
| v2-MLX-8bit | Apple Silicon | 3,32 | 100,00 % | 83,33 % | 44,14 % | 340,4 / 2866,1 ms |

No hay comparativas publicadas frente a modelos externos (MMLU, HumanEval, GSM8K u otros benchmarks estándar no aplican ni se han publicado para este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7 GB en bf16 (el disco ocupa 6,28 GB); la variante 8bit requiere ~5 GB y la 4bit ~4,5 GB.
- GPU de referencia: RTX 5090 (hardware usado en los benchmarks oficiales). Dado el tamaño (~3,3 B de parámetros), cualquier GPU moderna con 8 GB o más de VRAM debería ser suficiente en bf16.
- Cabe en GPUs de consumo: sí, cómodamente en RTX 4090, RTX 5090 o incluso tarjetas de 8 GB si se usa la cuantización a 4 bits.
- Opciones de despliegue: PyTorch/CUDA mediante la librería `jevmma` (quickstart oficial); variantes ONNX (ORT CPU) y MLX para Apple Silicon. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX 5090 con bf16, p50 de 17,1 ms y p95 de 17,5–60,1 ms según el split; la variante 4bit baja a ~27,8 ms p50; en CPU (ONNX-Q4) ronda los 354 ms p50.

## Comparativa con modelos similares

No existen alternativas externas directamente comparables publicadas en la información disponible. Dentro de la propia familia Jevma, la elección de variante depende del entorno:

| Variante | Formato | Disco | original Acc | p50 | Adecuada para |
| :--- | :--- | :---: | :---: | :---: | :--- |
| jevma-4-E2B-it-L25-v2 (bf16) | CUDA bf16 | 6,28 GB | 84,72 % | 17,1 ms | Máxima precisión y latencia en GPU NVIDIA |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | ONNX 4-bit | 2,02 GB | 81,94 % | 353,8 ms | Despliegue en CPU sin GPU |
| jevma-4-E2B-it-L25-v2-MLX-6bit | MLX 6-bit | 2,55 GB | 86,11 % | 380,4 ms | Apple Silicon con mejor precisión |

Frente a LLM generativos generales de tamaño similar (por ejemplo Gemma de ~2–4 B), la comparación no es directa: Jevma está especializado en selección de opciones con latencias de milisegundos y salidas estructuradas, mientras que un LLM general ofrece generación de texto libre a costa de una latencia muy superior. No hay números de benchmark que permitan comparar precisión entre ambos enfoques en la información disponible.

## Limitaciones y advertencias

- Rendimiento limitado en tareas difíciles: solo 45,95 % de accuracy en el split `hard` de JevBench, con ECE de 0,2120 y Brier de 0,7316, lo que indica sobreconfianza degradada en los casos complejos; conviene umbralizar la confianza y derivar a un modelo mayor cuando sea baja.
- No es generativo: no sirve para chat, redacción de texto, código ni razonamiento multi-paso; su salida se limita a elegir entre opciones proporcionadas.
- Solo inglés: el modelo declara soporte exclusivo del idioma inglés; el uso en castellano no está documentado y su comportamiento es desconocido.
- Contexto con truncado intermedio: el contenido central de contextos largos se descarta, lo que puede afectar a tareas donde la información clave esté en medio del documento.
- El benchmark JevBench procede del ecosistema del propio autor; los resultados, aunque detallados, no han sido verificados por terceros independientes según la información disponible.
- Riesgo de alucinación: al ser un clasificador de opciones, el riesgo tradicional de alucinación textual no aplica, pero puede seleccionar opciones incorrectas con confianza mal calibrada, especialmente en el split `hard`.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución sin restricciones relevantes más allá de la atribución.
- Proyecto de autor individual con muy baja tracción pública (53 descargas, 0 likes en el momento de la ficha): conviene evaluar madurez, mantenimiento y soporte antes de uso en producción.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Repositorio de código, ablations y exportadores: https://github.com/P-Hoep/Jevma-2b
- Benchmark JevBench: https://huggingface.co/fstandhartinger/jevbench
- Variantes de la familia: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit, https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-8bit, https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4, https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit, https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit, https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit
