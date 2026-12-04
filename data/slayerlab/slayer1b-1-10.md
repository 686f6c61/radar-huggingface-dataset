# SlayerLab/Slayer1B-1.10

## Resumen

Slayer1B 1.10 es un modelo de lenguaje base de tipo decoder-only desarrollado por SlayerLab, orientado especificamente al polaco y al ingles. Se trata de la continuacion del entrenamiento de Slayer1B 1.09 (actualizacion 95.000) mediante un proceso de preentrenamiento continuado dividido en dos fases sobre un unico eje de actualizaciones, completado el 29 de noviembre de 2026 en la actualizacion 21.450. El modelo cuenta con 1.073.912.851 parametros (aproximadamente 1,07 mil millones) y una ventana de contexto de 4.096 tokens.

El modelo resuelve el problema de disponer de un modelo base compacto con competencia real en polaco, un idioma con menos recursos que el ingles en el ecosistema de modelos abiertos. La primera fase (actualizaciones 1-9.530) consumio unos 10.000 millones de tokens de texto general, articulos cientificos, codigo, matematicas, comprension lectora, llamadas a herramientas y logica. La segunda fase (actualizaciones 9.531-21.450) entreno 12.500 millones de posiciones, con un 70% de ingles y un 30% de polaco, con un peso importante de matematicas y texto cientifico.

Es relevante ahora porque demuestra mejoras sustanciales en tareas de codigo y matematicas respecto a su punto de partida (HumanEval pasa de 0 a 18 tareas resueltas de 164; GSM8K de 8 a 35 de 1.319), aunque con retrocesos en algunos benchmarks de comprension. Se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial, y es un modelo base sin ajuste de instrucciones ni plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 20 capas, anchura 2.048, 16 cabezas; SwiGLU, RMSNorm, RoPE, normalizacion QK, residuales de valor |
| Parametros totales | 1.073.912.851 (1,07B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en float32) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), con config.json, tokenizer.json, load_slayer.py y SHA256SUMS por carpeta de paso |
| Vocabulario | 32.768 tokens (tokenizer v6, identico al de Slayer1B 1.08 y 1.09); el id 0 es end-of-text |

## Arquitectura y entrenamiento

Slayer1B 1.10 es un transformer decoder-only denso de 20 capas con anchura de 2.048 y 16 cabezas de atencion. Incorpora SwiGLU en las capas feed-forward, RMSNorm, embeddings posicionales rotatorios (RoPE), normalizacion QK y residuales de valor. El vocabulario se mantiene en 32.768 tokens con el tokenizer v6, sin cambios respecto a las versiones 1.08 y 1.09, lo que preserva la compatibilidad de tokenizacion entre generaciones.

El entrenamiento parte de los pesos finales de Slayer1B 1.09 (actualizacion 95.000) y se organiza en dos partes sobre un unico eje de actualizaciones. La parte 1 (actualizaciones 1-9.530, 27-28 de noviembre) cubre unos 10.000 millones de tokens de texto general y articulos cientificos, ademas de codigo, matematicas, comprension lectora, llamadas a herramientas y logica. En esta fase se eliminaron cinco fuentes de la mezcla anterior Slayer1B 1.10b-NC con terminos no comerciales, solo de investigacion, derivados o no documentados. La parte 2 (actualizaciones 9.531-21.450, 28-29 de noviembre) entrena 12.500 millones de posiciones con un 70% de ingles y un 30% de polaco, con una proporcion elevada de matematicas y texto cientifico, partiendo de los pesos de la actualizacion 9.530. No se menciona el uso de RLHF ni DPO; se trata de preentrenamiento continuado puro. Las fuentes y la evidencia de licencias de la parte 2 se publicaran en el dataset Slayer1B-Dataset.

## Capacidades

- Generacion de texto autoregresiva en polaco e ingles como modelo base.
- Razonamiento basico y resolucion de problemas de matematicas (GSM8K 5-shot con coincidencia estricta de respuesta).
- Generacion de codigo: resuelve tareas de HumanEval y MBPP evaluadas ejecutando los tests en un sandbox aislado.
- Comprension lectora y respuesta a preguntas (BoolQ, Belebele-PL, ARC, OpenBookQA).
- Razonamiento de sentido comun y eleccion multiple (HellaSwag, PIQA, WinoGrande).
- Conocimiento linguistico del polaco (MultiBLiMP-PL con precision del 98,26%).
- Capacidad limitada de llamadas a herramientas: la parte 2 no incluye bloques dedicados de entrenamiento de tool calling, aunque la parte 1 si incorporo datos de llamadas a herramientas.
- No dispone de plantilla de chat ni de ajuste de instrucciones; no es un asistente conversacional.
- No dispone de capacidades de vision ni de audio.

## Casos de uso

- Generacion de texto en polaco para medios y publicaciones: el modelo produce texto coherente en polaco gracias a su entrenamiento bilingue y a su vocabulario de 32.768 tokens; seria adecuado como base para tareas de redaccion o completado que despues se afinan.
- Punto de partida para fine-tuning supervisado en tareas de clasificacion o extraccion en polaco: al ser un modelo base Apache-2.0 de 1,07B, se puede ajustar con recursos moderados y adaptar a dominios concretos como legal o sanitario.
- Generacion asistida de codigo en entornos controlados: con 18 de 164 tareas de HumanEval y 47 de 257 de MBPP resueltas, sirve como base para experimentos de generacion de codigo o para fine-tuning especifico, aunque su rendimiento absoluto es bajo para produccion directa.
- Investigacion en preentrenamiento continuado: su historial documentado de actualizaciones, checkpoints intermedios y comparaciones pareadas con tests de McNemar lo convierte en un caso de estudio util para analizar el olvido catastrofico y la transferencia entre fases.
- Evaluacion comparativa de modelos pequenos bilingues: sirve como referencia en paneles de evaluacion de modelos de menos de 2B parametros en polaco e ingles, con metricas publicadas y significancia estadistica.
- Experimentos de razonamiento matematico de pocos pasos: con 35 de 1.319 problemas de GSM8K resueltos en 5-shot, es util para estudiar la evolucion de capacidades aritmeticas en modelos pequenos y para comparar estrategias de prompting.
- Procesamiento de texto cientifico y articulos: la parte 1 incluyo articulos cientificos, por lo que el modelo puede emplearse como base para tareas de resumen o extraccion en dominios academicos tras un ajuste.

## Benchmarks y rendimiento

Comparacion pareada sobre las mismas preguntas: checkpoint final (actualizacion 21.450) frente al punto de partida Slayer1B 1.09 (actualizacion 95.000) y frente al final de la parte 1 (actualizacion 9.530). Eleccion multiple zero-shot en porcentaje; GSM8K en 5-shot con coincidencia estricta; el codigo se puntua ejecutando los tests en un sandbox aislado. Significancia: test de McNemar sobre respuestas pareadas con correccion de Holm sobre las 29 filas metricas del panel.

| Benchmark | Metrica | n | 1.09 (95.000) | 1.10 (9.530) | 1.10 final (21.450) | Final vs 1.09 | Final vs 9.530 |
|---|---|---:|---:|---:|---:|:---:|:---:|
| HumanEval | tareas resueltas | 164 | 0 | 14 | 18 | ↑ | – |
| MBPP | tareas resueltas | 257 | 0 | 31 | 47 | ↑ | – |
| GSM8K | problemas resueltos | 1319 | 8 | 31 | 35 | ↑ | – |
| BoolQ | acc | 3270 | 62,51 | 68,53 | 64,68 | – | ↓ |
| HellaSwag | acc_norm | 10042 | 56,13 | 55,64 | 54,34 | ↓ | ↓ |
| MMLU-PL | acc (letra de respuesta) | 14042 | 25,00 | 26,99 | 25,25 | – | ↓ |
| Belebele-PL | acc, letra permutada | 900 | 24,78 | 26,81 | 24,78 | – | ↓ |
| ARC-Challenge | acc_norm | 1172 | 35,84 | 39,08 | 36,26 | – | – |
| ARC-Challenge | acc | 1172 | 33,70 | 35,24 | 31,31 | – | ↓ |
| MMLU-PL | completado de respuesta | 14042 | 26,99 | 28,15 | 27,55 | – | – |
| HellaSwag-PL | acc_norm | 10042 | 49,42 | 49,75 | 49,16 | – | – |
| ARC-Easy-PL | acc | 2376 | 50,21 | 52,06 | 50,76 | – | – |
| WinoGrande | acc | 1267 | 57,46 | 58,09 | 55,96 | – | – |
| PIQA | acc_norm | 1838 | 72,96 | 71,44 | 71,00 | – | – |
| OpenBookQA | acc_norm | 500 | 37,60 | 35,00 | 36,60 | – | – |
| MultiBLiMP-PL | acc | 3272 | 98,38 | 97,80 | 98,26 | – | – |

Lectura de los resultados segun el autor: frente al punto de partida 1.09, el checkpoint final resuelve tareas de codigo que 1.09 no resolvia (HumanEval 18 de 164, MBPP 47 de 257) y mas problemas de GSM8K (35 frente a 8 de 1.319); HellaSwag es inferior. Frente al final de la parte 1, BoolQ, HellaSwag, MMLU-PL por letra de respuesta, Belebele-PL con letra permutada y ARC-Challenge en precision simple son inferiores, y ninguna puntuacion es significativamente superior: MBPP 47 es el valor mas alto de la serie pero no significativo frente a la actualizacion 9.530 (Holm ajustado 0,27). Fuera de la tabla, la precision normalizada por longitud de BoolQ es inferior frente a ambos puntos de referencia y la precision simple de HellaSwag-PL frente al inicio 1.09. La parte 2 no muestra ninguna ganancia confirmada en estos benchmarks sobre la parte 1, y el autor no ha investigado la causa.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,07B parametros, los pesos en float32 ocupan aproximadamente 4,3 GB; en float16 unos 2,1 GB; en cuantizacion de 8 bits unos 1,1 GB; en 4 bits unos 0,6 GB. A esto hay que sumar la memoria del contexto (4.096 tokens) y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna sirve para el modelo completo. Una RTX 3060 de 12 GB o superior (RTX 4060 Ti, RTX 4070, RTX 4090) puede alojar los pesos en float16 o float32 sin problema. En el ambito profesional, A100 o H100 no son necesarias por capacidad, pero ofrecen mayor throughput en lotes grandes.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 6 GB o mas de VRAM, incluso en cuantizacion de 4 bits en GPUs integradas o de gama baja.
- Opciones de despliegue: el repositorio incluye codigo de carga propio (load_slayer.py) sobre PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; dado que los pesos se publican en float32 y con codigo propio, la conversion a GGUF u otros formatos requeriria trabajo adicional no documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con modelos de la misma categoria mas alla de las versiones anteriores de la propia familia (Slayer1B 1.09 y el checkpoint intermedio 1.10 de la actualizacion 9.530). La tabla de benchmarks de la seccion anterior recoge esa comparacion interna. Para modelos externos de tamano similar (por ejemplo, en el rango de 1B parametros) no hay datos comparativos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slayer1B 1.10 | 1,07B | 4.096 | pl, en | Apache-2.0 | Pesos en repo de checkpoints |
| Slayer1B 1.09 | no disponible | no disponible | pl, en | no disponible | Referencia como base |
| Slayer1B 1.10b-NC | no disponible | no disponible | pl, en | no comercial (segun descripcion) | Mezcla anterior |
| Modelos externos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no tiene plantilla de chat ni ajuste de instrucciones, por lo que no debe esperarse un comportamiento conversacional sin fine-tuning previo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto; sus resultados en MMLU-PL (25,25% por letra de respuesta) y ARC-Challenge (36,26% acc_norm) indican un conocimiento factual limitado.
- Rendimiento bajo en codigo y matematicas en terminos absolutos: 18 de 164 en HumanEval y 35 de 1.319 en GSM8K lo hacen inadecuado para produccion directa en esas tareas sin ajuste adicional.
- Retrocesos documentados: la parte 2 no muestra ganancias confirmadas sobre la parte 1 y presenta descensos significativos en BoolQ, HellaSwag, MMLU-PL por letra, Belebele-PL con letra permutada y ARC-Challenge en precision simple; el autor no ha investigado la causa.
- Cobertura limitada de idiomas: solo polaco e ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Ventana de contexto corta: 4.096 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Tool calling limitado: la parte 2 no incluye bloques dedicados de entrenamiento de llamadas a herramientas, por lo que la capacidad en ese terreno es incierta.
- Licencia Apache-2.0: permite uso comercial, pero la evidencia de licencias de las fuentes de datos de la parte 2 aun no se ha publicado en Slayer1B-Dataset, lo que conviene verificar antes de un despliegue comercial.
- El repositorio principal no contiene pesos: hay que cargar el modelo desde el repositorio de checkpoints (carpeta step-21450) y verificar la integridad con SHA256SUMS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.10
- Repositorio de checkpoints: https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints
- Carpeta del checkpoint final (step-21450): https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints/tree/0d58660fa0e0e3498ad1f615f7a60f632cdd3698/step-21450
- Modelo base Slayer1B 1.09: https://huggingface.co/SlayerLab/Slayer1B-1.09
- Mezcla anterior Slayer1B 1.10b-NC: https://huggingface.co/SlayerLab/Slayer1B-1.10b-NC
- Dataset Slayer1B-Dataset: https://huggingface.co/datasets/SlayerLab/Slayer1B-Dataset
