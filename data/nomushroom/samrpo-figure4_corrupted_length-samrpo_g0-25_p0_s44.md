# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de un experimento de ajuste fino con aprendizaje por refuerzo sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo nuevo entrenado desde cero, sino de una politica final obtenida tras un epoch de entrenamiento con el metodo SA-MRPO (aparentemente una variante de optimizacion de politica con multiples recompensas, multi-reward), configurado con gamma = 0.25 y semilla 44. El objetivo del experimento es estudiar el efecto de una recompensa de longitud cuadratica combinada con una recompensa de correccion en tareas de matematicas.

El checkpoint forma parte de la Figura 4 de un articulo o release de codigo (config `samrpo/configs/figure4_corrupted_length.yaml`), descrito como la ejecucion de referencia "no corrompida". Se entreno sobre el dataset DeepScaleR-Preview durante 149 pasos, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de 4096 tokens por respuesta. Los pesos se distribuyen en float32, lo que explica el tamano del repositorio (13,6 GB) para un modelo de 3.397.103.616 parametros.

Su relevancia es acotada y fundamentalmente academica: sirve para reproducir resultados de investigacion sobre recompensas de longitud y para comparar variantes del mismo experimento. No es un modelo pensado para uso en produccion ni para despliegue general, y su model card no documenta capacidades, idiomas ni evaluaciones de calidad del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento limito las respuestas a 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32); al ser arquitectura Qwen2 es compatible con cuantizaciones habituales (GGUF, AWQ, GPTQ), aunque no se documentan en el repo |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License, heredada del modelo base) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion por causalidad, sin mezcla de expertos. El checkpoint no modifica la arquitectura, solo los pesos de la politica tras el ajuste con RL. El entrenamiento se realizo con SA-MRPO, un metodo de optimizacion de politica con multiples recompensas que combina una senal de correccion con una recompensa de longitud cuadratica definida sobre el intervalo (L_min, L_max) = (1000, 4000) tokens. Esta recompensa de longitud penaliza desviaciones respecto al rango objetivo, lo que permite estudiar como el modelo aprende a controlar la extension de sus respuestas sin perder precision.

Los datos de entrenamiento son DeepScaleR-Preview, un dataset orientado a razonamiento matematico. Se realizo un unico epoch de 149 pasos con 256 prompts por paso y 4 respuestas por prompt, lo que equivale a unas 152.576 muestras de respuesta generadas durante el entrenamiento. El learning rate fue de 1e-6 y el limite de generacion de 4096 tokens. No se documenta en la informacion disponible si hubo fases de SFT previas adicionales, DPO, RLHF con preferencias humanas ni detalles sobre la composicion exacta del dataset mas alla de su nombre. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento matematico, reforzado especificamente durante el entrenamiento con recompensa de correccion sobre DeepScaleR-Preview.
- Control de longitud de respuesta, inducido por la recompensa cuadratica de longitud en el rango 1000-4000 tokens.
- Soporte de conversaciones multi-turno, por herencia del modelo base Instruct.
- Tool calling y function calling: no documentado en la model card; probable por herencia del base, pero no verificado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reproducir la curva de la Figura 4 del release de codigo SA-MRPO ejecutando `python -m samrpo.evaluate` sobre el modelo, con la configuracion exacta del experimento.
- Estudio de recompensas de longitud: util para analizar como una recompensa cuadratica sobre el rango 1000-4000 tokens afecta a la extension y precision de las respuestas matematicas, comparando con otras variantes del mismo autor.
- Analisis de estabilidad del entrenamiento RL: al fijar semilla 44 y gamma 0.25, sirve como punto de referencia para medir varianza entre ejecuciones del mismo metodo.
- Generacion de soluciones matematicas paso a paso: el ajuste sobre DeepScaleR-Preview lo hace adecuado para producir razonamientos matematicos extensos, aunque sin garantias de calidad fuera del entorno de investigacion.
- Baseline en comparativas academicas: puede usarse como referencia "no corrompida" frente a variantes con recompensas alteradas del mismo estudio.
- Prototipado de pipelines de evaluacion RL: util para validar infraestructura de evaluacion (vLLM, TGI, transformers) antes de escalar a modelos mayores, dado su tamano manejable de 3.400 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, MATH ni ninguna otra evaluacion del checkpoint final.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para inferencia comoda a contexto completo.
- VRAM estimada en bfloat16: unos 6,8 GB para pesos; cabe en GPUs consumer de 12-16 GB con margen.
- VRAM estimada en cuantizacion 8 bits: unos 3,4 GB; en 4 bits, unos 1,7-2 GB, aunque estas cuantizaciones no se distribuyen en el repo y habria que generarlas.
- GPUs recomendadas: A100 40/80 GB, H100 para evaluacion a gran escala; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia local en bf16 o cuantizado.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas en bf16, y en 8 GB o menos con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44 | 3,40 B | no disponible | RL con SA-MRPO sobre DeepScaleR-Preview | qwen-research | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun documentacion del base) | SFT + preferencias | qwen-research | Hugging Face |
| Otras variantes SA-MRPO del mismo autor | no disponible | no disponible | RL con SA-MRPO, distintas semillas y gamma | qwen-research | Hugging Face |

La comparacion con el modelo base es la mas relevante: comparten licencia y arquitectura, pero el checkpoint aqui descrito ha pasado por un epoch de RL especifico para matematicas y control de longitud, lo que puede degradar capacidades generales no relacionadas con esa tarea. No se dispone de datos de rendimiento para cuantificar esa diferencia.

## Limitaciones y advertencias

- Checkpoint de investigacion sin evaluacion publicada: no hay benchmarks que respalden su calidad final, por lo que no deberia asumirse que supera al modelo base.
- Riesgo de degradacion de capacidades generales: el ajuste RL de un solo epoch sobre un dataset matematico puede reducir el rendimiento en tareas conversacionales, de codigo o de conocimiento general.
- Riesgo de alucinacion: inherente a los modelos de 3.000 millones de parametros, especialmente fuera del dominio matematico.
- Sesgos: no documentados; se heredan los del modelo base Qwen2.5-3B-Instruct, no evaluados en este checkpoint.
- Idiomas: no se especifican; el entrenamiento con DeepScaleR-Preview es predominantemente en ingles, lo que puede degradar el rendimiento en castellano.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos de la Qwen Research License antes de cualquier despliegue productivo.
- Pesos en float32: el repositorio ocupa 13,6 GB, lo que complica su distribucion y almacenamiento en comparacion con versiones bf16.
- Contexto de entrenamiento limitado a 4096 tokens por respuesta: respuestas mas largas no estan cubiertas por el entrenamiento.
- Sin garantias de soporte ni mantenimiento: el autor no documenta actualizaciones, issues ni hoja de ruta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuracion del experimento en el release de codigo: `samrpo/configs/figure4_corrupted_length.yaml` (referenciada en la model card; no se proporciona URL directa)
