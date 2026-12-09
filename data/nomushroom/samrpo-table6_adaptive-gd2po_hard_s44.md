# noMushroom/samrpo-table6_adaptive-gd2po_hard_s44

## Resumen

samrpo-table6_adaptive-gd2po_hard_s44 es un checkpoint de investigacion derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom como parte de los experimentos SA-MRPO (un marco de aprendizaje por refuerzo con multiples recompensas). El modelo parte de la arquitectura Qwen2 del destilado de DeepSeek-R1 (7.615.616.512 parametros) y se afina mediante GD²PO con mascara dura, una variante de optimizacion de politica orientada a tareas de razonamiento matematico.

El objetivo del entrenamiento es el control adaptativo de la longitud de razonamiento: se combina una recompensa de correccion con una recompensa cuadratica de longitud acotada entre 1024 y 2048 tokens (L_min, L_max). El resultado es una politica que tiende a producir cadenas de razonamiento mas cortas que el modelo base, con una media de 485 tokens de respuesta en la evaluacion externa reportada por el autor.

Es relevante ahora como artefacto reproducible de investigacion: el autor publica la configuracion exacta (`samrpo/configs/table6_adaptive.yaml`), la semilla (44), el numero de pasos (149) y los resultados en cuatro benchmarks de matematicas, lo que permite replicar o comparar el efecto del esquema de recompensas. No obstante, es un checkpoint de laboratorio con cero descargas y sin model card extendida mas alla de los datos de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (base: DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base soporta hasta 131.072 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Metodo de entrenamiento | GD²PO con mascara dura (SA-MRPO), semilla 44 |
| Limite de respuesta en entrenamiento | 4096 tokens |
| Limite de respuesta en evaluacion | 4096 tokens, decodificacion greedy |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del destilado DeepSeek-R1 de 7B: transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin componentes MoE ni SSM. El checkpoint final conserva los pesos en float32, lo que explica el tamano de 30,5 GB del repositorio frente a los aproximadamente 15 GB que ocuparia en bfloat16.

El ajuste se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de respuesta de 4096 tokens. La innovacion tecnica es el esquema de recompensa: GD²PO con mascara dura combina una recompensa de correccion (la respuesta final debe ser correcta) con una recompensa cuadratica de longitud que penaliza desviarse del intervalo (L_min, L_max) = (1024, 2048) tokens. Este diseno busca que el modelo razone de forma mas eficiente, sin cadenas excesivamente largas ni respuestas truncadas prematuramente. No se documentan en la informacion disponible fases de RLHF adicionales ni datos de preentrenamiento propios; todo el conocimiento proviene del modelo base.

## Capacidades

- Generacion de texto y razonamiento paso a paso en estilo cadena de pensamiento, heredado del destilado de DeepSeek-R1 (etiquetas think).
- Resolucion de problemas matematicos de competicion (AIME, AMC, MATH, Minerva), que es el dominio objetivo del entrenamiento.
- Razonamiento adaptativo con control implicito de longitud: el modelo tiende a producir respuestas de unos 400-600 tokens en lugar de cadenas muy largas.
- Generacion de codigo basica, heredada del modelo base, aunque no es el foco del ajuste y no se evalua en la model card.
- Soporte de conversacion multi-turno mediante la plantilla de chat del tokenizer del modelo base.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base no lo documenta de forma nativa).
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en problemas matematicos, presumiblemente en ingles.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con multiples recompensas: sirve como checkpoint de referencia para reproducir los resultados de la Tabla 6 del trabajo SA-MRPO y comparar el efecto del control de longitud frente a otras variantes del mismo marco.
- Evaluacion de eficiencia de razonamiento: util para medir la relacion entre precision y numero de tokens generados en benchmarks de matematicas, gracias a que el autor reporta la media de tokens por benchmark (411-602).
- Baselines en experimentos academicos: al estar publicado con licencia MIT y configuracion exacta, puede usarse como linea base en estudios sobre destilacion de razonamiento o penalizaciones de longitud.
- Generacion de soluciones matematicas en entornos educativos controlados: el modelo produce soluciones paso a paso con cadenas relativamente cortas, adecuadas para mostrar el razonamiento a un estudiante.
- Prototipado de asistentes de resolucion de problemas: con 7B parametros cabe en una GPU consumer y permite iterar rapidamente en demos de razonamiento matematico.
- Analisis de sesgos de longitud en modelos de razonamiento: permite estudiar si acortar las cadenas degrada la precision en problemas de competicion (AIME24 al 10 % frente a MATH500 al 69 %).

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Media de tokens de respuesta |
|---|---|---|---|
| AIME24 | 30 | 10,00 | 602 |
| AMC23 | 83 | 53,01 | 526 |
| MATH500 | 500 | 69,00 | 411 |
| Minerva | 272 | 23,90 | 402 |
| Media | | 38,98 | 485 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base ni frente a otras variantes SA-MRPO, por lo que no es posible atribuir las diferencias de precision al esquema de recompensa sin datos adicionales.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 30,5 GB solo para los pesos, mas overhead de activaciones; requiere GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100).
- VRAM estimada en bfloat16 (si se convierte): unos 15,3 GB; cabe en RTX 4090 (24 GB), L40S (48 GB) o A10G (24 GB).
- VRAM estimada en cuantizacion de 8 bits: unos 8 GB; viable en RTX 4070 Ti, RTX 3080 o superiores.
- VRAM estimada en cuantizacion de 4 bits (si se genera GGUF/AWQ): unos 4-5 GB; cabe en GPUs consumer de gama media.
- Despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama tras conversion a GGUF (no se proporcionan ficheros GGUF en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repositorio no incluye versiones cuantizadas; habria que generarlas a partir de los pesos float32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gd2po_hard_s44 | 7,6B | no disponible | RL con recompensa de correccion + longitud adaptativa | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 131.072 tokens | Destilado de razonamiento de DeepSeek-R1 | MIT | Hugging Face (ampliamente usado) |
| Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | Instruccion generalista | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8B | 131.072 tokens | Destilado de razonamiento sobre Llama 3 | MIT | Hugging Face |

La comparacion directa de rendimiento no es posible porque la model card no incluye resultados del modelo base ni de las alternativas en los mismos benchmarks. El checkpoint destaca por su esquema de entrenamiento reproducible mas que por superar a los modelos citados.

## Limitaciones y advertencias

- Precision baja en problemas de competicion dificiles: 10 % en AIME24 y 23,9 % en Minerva, lo que limita su uso en produccion para matematicas avanzadas.
- Riesgo de alucinacion y de razonamiento plausible pero incorrecto, inherente a los modelos destilados de R1; la recompensa de longitud puede ademas incentivar atajos que degraden la verificacion.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar del modelo base, hereda los sesgos de este.
- Idiomas: no se especifican; el entrenamiento con DeepScaleR-Preview sugiere un sesgo hacia el ingles en matematicas.
- Contexto: no se confirma la ventana efectiva del checkpoint; el entrenamiento limita las respuestas a 4096 tokens, por lo que cadenas mas largas pueden degradarse.
- Es un checkpoint de investigacion con cero descargas y sin validacion externa independiente; no hay garantias de robustez en dominios fuera de las matematicas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base y del dataset DeepScaleR-Preview antes de un despliegue comercial.
- Pesos en float32: el repositorio de 30,5 GB encarece el almacenamiento y la carga; es necesario convertirlos o cuantizarlos para inferencia eficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gd2po_hard_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (repositorio de codigo SA-MRPO, no enlazado en la model card)
- Dataset de entrenamiento: DeepScaleR-Preview (no enlazado en la model card)
- Paper, blog o demo del trabajo SA-MRPO: no disponibles en la informacion proporcionada
