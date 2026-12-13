# SlayerLab/Slayer1B-1.04-checkpoints

## Resumen

Slayer1B 1.04 es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por SlayerLab, especializado en polaco y entrenado mediante pre-entrenamiento continuado sobre la base de Slayer1B 1.03. Este repositorio concreto no contiene el modelo final empaquetado para inferencia, sino los checkpoints completos del entrenador (pesos mas estado del optimizador) de la fase de pre-entrenamiento continuado que dio lugar a la version 1.04, y que prosiguio sin interrupcion hasta las versiones 1.05 y 1.06.

El interes de este repositorio es fundamentalmente de investigacion y reproducibilidad: permite auditar la evolucion del entrenamiento paso a paso, reanudar el entrenamiento desde cualquier punto intermedio con el estado del optimizador intacto, y analizar la dinamica de aprendizaje con una tasa de aprendizaje constante de 6e-4 sin decaimiento. No es un artefacto pensado para despliegue en produccion, sino el material bruto de un run de entrenamiento.

La relevancia actual radica en que SlayerLab publica de forma abierta toda la cadena de checkpoints de un modelo polaco de escala 1B, algo poco habitual en modelos de esta categoria y menos aun con el estado del optimizador incluido. El entrenamiento se realizo sobre 4 GPU NVIDIA L40S de 48 GB con DDP, procesando 1.048.576 tokens por paso (256 secuencias de 4096 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definicion en `train_gpt_ref_r23.py`, no publicada en la informacion) |
| Parametros totales | aproximadamente 1.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (deducido del tamano de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento) |
| Idiomas soportados | polaco (tag `polish`); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, checkpoint de entrenador con pesos y estado del optimizador) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; solo indica que la definicion esta en `train_gpt_ref_r23.py` y que se mantuvo sin cambios respecto a la version 1.03. Por el tamano (1B) y el esquema de entrenamiento (1.048.576 tokens por paso, secuencias de 4096), se trata de un transformer decoder-only de escala 1B, pero no hay confirmacion explicita en la informacion disponible.

El entrenamiento consiste en pre-entrenamiento continuado desde el checkpoint final de Slayer1B 1.03 (`ckpt_7150.pt`, paso 7150), con tasa de aprendizaje constante de 6e-4 y sin decaimiento. Los datos provienen del dataset `SlayerLab/slayer-pl-8x3b` (revision `d50df04a`), con una unica pasada sobre el corpus: cola del pack-03 (pasos 7151-7192), pack-04 desde el paso 7193 y pack-05 desde el paso 8991. A partir del pack-04 se excluyeron 5133 documentos con solapamiento de n-gramas con items de test de BoolQ, MMLU y ARC (lista con sha256 `84caed78`), mientras que los pasos hasta 7192 usaron datos sin filtrar. Se guardaron checkpoints cada 50 pasos desde el 7200, todos con la tasa de aprendizaje constante. El entrenamiento se pauso por presupuesto en el paso 8300 y se reanudo desde `ckpt_8300.pt`. El trainer fue `train_gpt_ref` r24.1 (sha256 `881cb055`) sobre 4 x L40S; los pasos 10011-13848 usaron r24.2 sobre 8 x L40S.

## Capacidades

- Generacion de texto en polaco, heredada del pre-entrenamiento continuado sobre corpus polaco.
- Razonamiento y conocimiento general evaluado con BoolQ, MMLU y ARC (mencionados en el filtrado de fuga de datos).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo se confirma el polaco; el resto no disponible.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Al ser checkpoints de entrenamiento con estado del optimizador, permiten reanudar entrenamiento y analisis de dinamica de aprendizaje.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: los 58 checkpoints de la fase 1.04 (pasos 7200-10010) permiten trazar la evolucion de la perdida y de las representaciones internas paso a paso con tasa de aprendizaje constante.
- Reanudacion de entrenamiento: al incluir el estado del optimizador, se puede retomar el run desde cualquier checkpoint sin perder la trayectoria de momentos del optimizador, util para experimentos de ablacion.
- Analisis de fuga de datos: la exclusion documentada de 5133 documentos con solapamiento con BoolQ/MMLU/ARC permite estudiar el impacto del filtrado en las evaluaciones comparando pasos anteriores y posteriores al 7193.
- Reproducibilidad de un modelo polaco 1B: sirve como base para replicar el entrenamiento de Slayer1B 1.04 y validar los hashes sha256 publicados de cada checkpoint.
- Estudio de estabilidad con learning rate constante: la ausencia de decaimiento a 6e-4 durante mas de 2800 pasos ofrece un caso de estudio sobre divergencia y estabilidad en modelos 1B.
- Base para fine-tuning posterior: el checkpoint final (paso 10010) puede usarse como punto de partida para ajuste supervisado en tareas polacas, aunque para ello es mas directo usar el repositorio del modelo final Slayer1B 1.04.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona BoolQ, MMLU y ARC como conjuntos usados para el escaneo de fuga de datos, sin reportar puntuaciones. La curva de entrenamiento y evaluaciones esta enlazada en `track.fabryka.ai` pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; para un modelo de 1B en fp16 se situaria en torno a 2 GB de pesos, pero no se confirma el formato de inferencia.
- GPU de entrenamiento documentadas: 4 x NVIDIA L40S (48 GB) con DDP para los pasos 7151-10010; 8 x L40S para los pasos 10011-13848.
- Encaje en GPU de consumo: probable para inferencia en cuantizacion de 4-8 bits dado el tamano de 1B, pero no confirmado en la informacion.
- Opciones de despliegue: no documentadas; los archivos son checkpoints `.pt` de entrenador, no pesos listos para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa 1205 GB, ya que cada checkpoint incluye pesos y estado del optimizador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (1B, polaco) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Este repositorio contiene checkpoints de entrenador con estado del optimizador, no pesos empaquetados para inferencia; su uso directo en produccion requiere extraer los pesos del modelo.
- El tamano del repositorio (1205 GB) lo hace poco practico para descarga completa; conviene descargar solo los checkpoints necesarios.
- El modelo esta especializado en polaco; su rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion, pero esperables en un modelo 1B de pre-entrenamiento sin ajuste por RLHF/DPO documentado.
- Los pasos hasta 7192 usaron datos sin filtrar de fuga con BoolQ/MMLU/ARC; las evaluaciones sobre esos conjuntos en checkpoints tempranos pueden estar contaminadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos subyacentes deben verificarse por separado.
- No se documentan limitaciones de contexto mas alla de los 4096 tokens de entrenamiento.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/SlayerLab/Slayer1B-1.04-checkpoints
- Modelo final 1.04: https://huggingface.co/SlayerLab/Slayer1B-1.04
- Modelo 1.03: https://huggingface.co/SlayerLab/Slayer1B-1.03
- Checkpoints 1.03: https://huggingface.co/SlayerLab/Slayer1B-1.03-checkpoints
- Modelo 1.05: https://huggingface.co/SlayerLab/Slayer1B-1.05
- Checkpoints 1.05: https://huggingface.co/SlayerLab/Slayer1B-1.05-checkpoints
- Modelo 1.06: https://huggingface.co/SlayerLab/Slayer1B-1.06
- Checkpoints 1.06: https://huggingface.co/SlayerLab/Slayer1B-1.06-checkpoints
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/slayer-pl-8x3b
- Curva de entrenamiento y evaluaciones: https://track.fabryka.ai/run/f056bb5c-f1da-56d5-9776-cc33063f10a5
