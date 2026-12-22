# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version en formato GGUF (BF16) del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.116.202.816 parametros disenado para razonamiento general con una huella de memoria reducida. Su rasgo diferencial es una arquitectura hibrida de "gated delta product" (GDP) con atencion y recurrencia latente elastica: un bloque compartido de capas se aplica repetidamente (entre 1 y 4 veces, "loops") durante la inferencia, de modo que un unico checkpoint puede servir distintos presupuestos de computo sin reentrenar ni cambiar de modelo.

El modelo esta pensado para ejecutarse en llama.cpp, con una longitud de contexto de hasta 256K tokens y soporte unicamente de ingles. La posibilidad de ajustar el numero de loops por peticion permite equilibrar precision y coste computacional, y las evaluaciones publicadas por el autor muestran mejoras sustanciales al pasar de 1 a 4 loops (por ejemplo, AIME25 de 74,8 a 94,6 y SWE-bench Verified de 47,1 a 65,5). Se distribuye bajo la licencia OpenMDW 1.1 y esta declarado como apto para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: gated delta product (GDP) + atencion, con bloque recurrente compartido (looped) |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF en BF16 (el modelo original se ofrece tambien en BF16 y NVFP4) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida de gated delta product (GDP) combinada con atencion, organizada en tres tramos: un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k de 1 a 4, elegido por peticion) y un bloque de salida de 14 capas, seguido de la cabeza de lenguaje. Cada loop reinyecta la salida del bloque de entrada (h^in) y recibe una condicion de loop (c_i) que codifica su posicion y el presupuesto de loops. El entrenamiento utiliza "Elastic Latent Recurrence", que permite que el mismo conjunto de pesos opere con distintos numeros de loops.

El modelo se entreno con los datasets nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas concretas de RLHF o DPO. Como innovaciones tecnicas destacables, la model card cita el cacheado de KV solo en el ultimo loop (que mantiene la memoria de atencion en la huella de un solo loop independientemente de k), la decodificacion autoespeculativa (el mismo checkpoint genera borradores con 1 loop y los verifica con mas loops) y el ahorro de tokens generados al realizar parte del razonamiento en espacio latente.

## Capacidades

- Generacion de texto en ingles con razonamiento de proposito general.
- Razonamiento matematico y de competicion (evaluado en AIME25, AIME26, IMO-AnswerBench).
- Razonamiento de codigo y resolucion de tareas de ingenieria de software (SWE-bench Verified).
- Tareas agente y de conocimiento profesional (GDPval, tau3-Banking, AA-LCR).
- Ajuste del computo de inferencia por peticion mediante el numero de loops (1 a 4), sin cambiar de checkpoint.
- Decodificacion autoespeculativa para acelerar la generacion.
- Cacheado de KV eficiente en memoria (solo ultimo loop).
- Conversacional (tag conversational en el Hub).
- No se indica soporte explicito de tool calling, vision, audio ni modo de pensamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion (AIME, IMO-AnswerBench) ajustando el numero de loops segun la dificultad de cada consulta, usando 1 loop para preguntas sencillas y 4 para problemas complejos.
- Automatizacion de tareas de ingenieria de software: con SWE-bench Verified entre 47,1 (1 loop) y 65,5 (4 loops), es adecuado para agentes que resuelven issues en repositorios, ajustando el presupuesto de computo por tarea.
- Agentes de banca y servicios financieros: su rendimiento en tau3-Banking lo hace apto para flujos conversacionales con herramientas y multiples pasos, siempre que se opere en ingles.
- Atencion al cliente en ingles con contexto largo: la ventana de hasta 256K tokens permite gestionar conversaciones multi-turno e historiales extensos sin truncar.
- Procesamiento de documentos largos: tareas de comprension y recuperacion sobre textos extensos (evaluado en AA-LCR) con un modelo de solo 4B parametros.
- Despliegue en entornos con recursos limitados: al ser GGUF y ejecutable en llama.cpp, puede integrarse en portatiles o servidores sin GPU de gran memoria, usando 1 o 2 loops para reducir latencia.
- Inferencia con presupuesto variable en produccion: un unico checkpoint sirve para distintos niveles de calidad/coste, evitando mantener varios modelos desplegados.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados (parcialmente truncada en la informacion disponible) que compara Dory2.0-4B en K=1 a K=4 loops con Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. Los datos numericos disponibles en el texto de la model card son:

| Benchmark | Dory2.0-4B K=1 | Dory2.0-4B K=4 | Notas |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Dato citado en Highlights |
| SWE-bench Verified | 47,1 | 65,5 | Dato citado en Highlights |

El autor afirma que, con cuatro loops, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos de muchos mas parametros. No se dispone en la informacion proporcionada de los valores completos del resto de benchmarks ni de las cifras de los modelos de comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 4.116.202.816 parametros en BF16 el peso del modelo ronda los 8,2 GB, y el repo GGUF ocupa 16,5 GB (probablemente por incluir varias variantes o ficheros).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano (4B en BF16) seria plausible en GPUs de consumo con suficiente VRAM, pero el dato no esta publicado en la fuente.
- Opciones de despliegue: llama.cpp (formato GGUF); el modelo original tambien esta en BF16 y NVFP4.
- Latencia y throughput estimados: no disponible. La model card menciona que el coste por tarea resuelta a 2 loops es menor que a 1 loop en la mayoria de benchmarks, pero no aporta cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Formato |
|---|---|---|---|---|---|
| Dory2.0-4B (este) | 4B | Hasta 256K | AIME25 94,6 y SWE-bench Verified 65,5 a 4 loops | OpenMDW 1.1 | GGUF, BF16, NVFP4 |
| Qwen3.5 4B | no disponible | no disponible | Comparado en la tabla del autor | no disponible | no disponible |
| Qwen3.5 9B | no disponible | no disponible | Comparado en la tabla del autor | no disponible | no disponible |
| Gemma4 12B | no disponible | no disponible | Comparado en la tabla del autor | no disponible | no disponible |
| Gemma4 26B-A4B | no disponible | no disponible | Comparado en la tabla del autor | no disponible | no disponible |
| Qwen3.6 35B-A3B | no disponible | no disponible | Comparado en la tabla del autor | no disponible | no disponible |

Los modelos de comparacion aparecen en la tabla de benchmarks de la model card, pero la informacion proporcionada no incluye sus cifras detalladas ni sus especificaciones completas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- La model card no detalla sesgos conocidos ni la composicion del dataset de entrenamiento (fechas de corte marcadas como TODO en el README).
- Riesgo de alucinacion: no se documenta en la informacion disponible.
- El rendimiento depende fuertemente del numero de loops: con 1 loop las cifras caen notablemente respecto a 4 loops (AIME25 74,8 frente a 94,6), por lo que el presupuesto de computo debe elegirse con cuidado.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar el texto completo de la licencia antes de desplegar.
- El modelo esta pensado para llama.cpp en esta variante GGUF; funcionalidades como NVFP4 o el cacheado especifico pueden no estar disponibles en todos los backends.
- No se documentan capacidades de vision, audio ni tool calling explicito.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Hugging Face (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
