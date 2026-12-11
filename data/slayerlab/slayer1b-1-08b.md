# SlayerLab/Slayer1B-1.08b

## Resumen

Slayer1B 1.08b es un experimento de preentrenamiento continuado (continued pretraining) llevado a cabo por SlayerLab (Fabryka AI), el laboratorio de Arkadiusz Słota. Se trata de una ablación de dos brazos paralelos que parte del checkpoint final de Slayer1B 1.07 (paso 22327) y entrena 746 pasos adicionales por brazo sobre un total de 782 237 696 tokens por brazo. El objetivo del experimento es aislar el efecto de inyectar datos de razonamiento paso a paso (matemáticas, código, lógica) frente a un control que solo recibe replay de datos en polaco.

El modelo es un transformer denso de aproximadamente 1.070 millones de parámetros (1,07B), con 20 capas, dimensión 2048, 16 cabezas de atención, RoPE, SwiGLU, QK-Norm y value residual. Mantiene la ventana de contexto de 4096 tokens y el tokenizador Slayer v6 de 32 768 entradas empleado en las versiones 1.00 a 1.07. Está orientado a los idiomas polaco e inglés.

Es relevante ahora por su valor metodológico: la model card documenta explícitamente que las mediciones históricas de razonamiento no establecieron una ganancia frente al control de replay, y que el panel en inglés registró puntuaciones inferiores a 1.07 en ambos brazos. Además, los pesos no se publican en el repositorio, por lo que la ficha describe un experimento documentado, no un checkpoint descargable. No debe confundirse con el modelo posterior Slayer1B 1.08, que es un checkpoint distinto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (20 capas, dim 2048, 16 cabezas, RoPE, SwiGLU, QK-Norm, value residual) |
| Parámetros totales | ~1,07B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (los pesos no se publican en este repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de tipo decoder con 20 capas, dimensión de modelo 2048 y 16 cabezas de atención. Incorpora RoPE para el codificado posicional, SwiGLU como función de activación en el bloque feed-forward, QK-Norm para estabilizar la atención y una conexión de value residual. El tokenizador es Slayer v6, con un vocabulario de 32 768 entradas, idéntico al usado en las versiones 1.00 a 1.07. El optimizador combina Muon y AdamW.

El entrenamiento parte del checkpoint final de Slayer1B 1.07 (paso 22327) y ejecuta 746 pasos por brazo con un batch global de 256 secuencias de 4096 tokens (1 048 576 tokens por paso), lo que suma 782 237 696 tokens por brazo. La tasa de aprendizaje es constante a 6e-4, sin decaimiento, igual que en 1.07, de modo que los dos brazos difieren únicamente en los datos. El brazo 1.08b (p00) recibe datos de razonamiento paso a paso (matemáticas, código, lógica) más replay en polaco; el brazo de control (p00c) recibe solo replay en polaco. El entrenamiento se ejecutó el 7 de noviembre de 2026 sobre 8 GPU NVIDIA RTX 5090, con cuatro GPU por brazo y ambos brazos en paralelo. El procesamiento de datos (descontaminación, enmascarado de datos personales, escaneo de solapamiento con conjuntos reservados) se documenta en la data card SlayerLab/slayer-1.08b-pretrain.

## Capacidades

- Generación de texto base en polaco e inglés, sin ajuste de instrucciones.
- Preentrenamiento orientado a razonamiento paso a paso mediante datos de matemáticas, código y lógica en el brazo experimental.
- Capacidad de continuación de texto y modelado de lenguaje general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; el experimento no establece habilidad general de razonamiento.
- Capacidades multilingües limitadas a polaco e inglés.
- Modo thinking, visión o audio: no disponible.
- No es un modelo instruction-tuned; las respuestas pueden ser inconsistentes.

## Casos de uso

- Investigación sobre continued pretraining: el modelo sirve como referencia metodológica para estudiar el efecto de inyectar datos de razonamiento frente a un control de replay, con curvas de entrenamiento públicas y una comparación de brazos de igual longitud.
- Reproducción de ablaciones controladas: la configuración documentada (misma tasa de aprendizaje, mismo número de pasos, misma cantidad de tokens, un solo seed) permite replicar el diseño experimental en otros dominios o idiomas.
- Estudio de mezcla de datos en polaco: el brazo de control aísla el efecto del replay en polaco, útil para analizar olvido catastrófico y retención lingüística.
- Análisis de evaluación y sensibilidad de benchmarks: la model card documenta que el conjunto inicial de razonamiento no discriminaba entre modelos y que el recalibrado tenía baja sensibilidad, lo que lo convierte en un caso de estudio sobre diseño de evaluaciones.
- Base para experimentos de tokenización: al compartir el tokenizador Slayer v6 con las versiones 1.00 a 1.07, permite comparar el impacto del tokenizador en la estabilidad del entrenamiento continuado.
- Referencia para planificación de hardware: el registro de 8 RTX 5090 con cuatro GPU por brazo y ambos en paralelo ofrece un punto de partida para estimar requisitos de cómputo en ablaciones de ~1B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones históricas de razonamiento no establecieron una ganancia frente al control de replay, que el conjunto inicial no discriminaba entre modelos y que el conjunto recalibrado tenía baja sensibilidad. Asimismo, señala que el panel en inglés registró puntuaciones inferiores a 1.07 en ambos brazos, sin aislar la causa. No se deben atribuir a este experimento los resultados de nueve tareas de Slayer1B 1.08 ni de la continuación 1.09.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo denso de ~1,07B, las estimaciones habituales rondarían 2-3 GB en cuantización de 4 bits y 4-5 GB en fp16, pero estos valores no están confirmados por el autor.
- GPU recomendadas: el entrenamiento se realizó sobre 8 NVIDIA RTX 5090 (cuatro por brazo); no se documentan recomendaciones de inferencia.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de ~1,07B, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible; los pesos no se publican en este repositorio, por lo que no se puede desplegar desde esta fuente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Slayer1B 1.08b | ~1,07B | 4096 | pl, en | Apache 2.0 | No publicados en este repositorio |
| Slayer1B 1.07 | ~1,07B (no confirmado) | 4096 | pl, en | Apache 2.0 | No disponible en la información proporcionada |
| Slayer1B 1.08 | No disponible | No disponible | pl, en | Apache 2.0 | No disponible en la información proporcionada |

La comparación con modelos de otros laboratorios del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo base, no ajustado a instrucciones; las respuestas pueden ser inconsistentes.
- Carácter experimental: tasa de aprendizaje constante, una sola ejecución por brazo y un solo seed; la comparación histórica de razonamiento tuvo baja sensibilidad.
- Los experimentos no establecen habilidad general de razonamiento, fiabilidad en el seguimiento de instrucciones ni idoneidad profesional.
- El panel en inglés registró puntuaciones inferiores a 1.07 en ambos brazos, sin que el experimento aislara la causa.
- Los pesos no se publican en este repositorio, por lo que no es posible su uso directo ni su evaluación independiente desde esta fuente.
- No debe confundirse con Slayer1B 1.08 ni atribuirle los resultados de nueve tareas de ese modelo o de la continuación 1.09.
- Riesgo de alucinación: no cuantificado en la información proporcionada; en un modelo base sin ajuste, es esperable un comportamiento generativo no verificado.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias de los datos se detallan en la data card y deben revisarse por separado.
- Idiomas limitados a polaco e inglés; no se documenta soporte para castellano.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.08b
- Modelo predecesor Slayer1B 1.07: https://huggingface.co/SlayerLab/Slayer1B-1.07
- Modelo posterior Slayer1B 1.08: https://huggingface.co/SlayerLab/Slayer1B-1.08
- Continuación Slayer1B 1.09: https://huggingface.co/SlayerLab/Slayer1B-1.09
- Data card: https://huggingface.co/datasets/SlayerLab/slayer-1.08b-pretrain
- Curva de entrenamiento del brazo 1.08b: https://track.fabryka.ai/run/751dff2d-d5a2-5f51-b458-0afffb35abe0
- Curva de entrenamiento del brazo de control: https://track.fabryka.ai/run/fa2a3d80-5bfc-5732-8294-0c78cd442c88
- Registro de evaluación versionado: https://huggingface.co/SlayerLab/Slayer1B-1.08b/blob/ed1ccd12f13965fc5265fdda105bb3033b5e779c/README.md
