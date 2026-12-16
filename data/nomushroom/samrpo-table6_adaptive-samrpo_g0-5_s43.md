# noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s43

## Resumen

samrpo-table6_adaptive-samrpo_g0.5_s43 es un checkpoint experimental de ajuste fino mediante aprendizaje por refuerzo sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. Forma parte de los experimentos SA-MRPO (una variante de optimizacion de politicas con multiples recompensas) y corresponde a la configuracion de razonamiento adaptativo con recompensa de longitud cuadratica y un intervalo objetivo de 1024 a 2048 tokens.

El modelo resuelve un problema concreto de investigacion: controlar la longitud de las cadenas de razonamiento en modelos de tipo R1 sin degradar la precision en tareas matematicas. Para ello se entrena con una recompensa mixta (correccion mas penalizacion o bonificacion por longitud) durante una epoca sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens de respuesta.

Es relevante porque publica resultados de evaluacion externa reproducibles en cuatro benchmarks matematicos (AIME24, AMC23, MATH500 y Minerva) y porque el checkpoint se distribuye con licencia MIT, lo que facilita su inspeccion y reutilizacion en investigacion sobre eficiencia de razonamiento. El repositorio ocupa 30,5 GB y los pesos se almacenan en float32, con 7.615.616.512 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun la etiqueta del Hub) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento y la evaluacion usan un limite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible (los pesos del repositorio estan en float32; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base DeepSeek-R1-Distill-Qwen-7B, es decir, un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros. El checkpoint no introduce cambios estructurales: es un ajuste de los pesos del modelo base mediante aprendizaje por refuerzo.

El entrenamiento utiliza SA-MRPO con gamma = 0,5 y semilla 43, en el escenario de razonamiento adaptativo con dos componentes de recompensa: correccion de la respuesta y una recompensa de longitud cuadratica con intervalo objetivo (L_min, L_max) = (1024, 2048) tokens. Se entreno durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. El checkpoint publicado es la politica final en float32. No se detalla en la informacion disponible si hubo fases previas de SFT, DPO u otras tecnicas de alineamiento adicionales.

## Capacidades

- Generacion de texto y razonamiento matemático de varios pasos, heredado del modelo base destilado de DeepSeek-R1.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva), con cadenas de razonamiento de longitud variable y controlada por la recompensa de longitud.
- Razonamiento adaptativo: el entrenamiento busca respuestas mas cortas cuando el problema lo permite, dentro del intervalo de 1024 a 2048 tokens.
- Generacion de codigo y tareas generales de lenguaje: no disponible de forma explicita en la model card; se asume la herencia del modelo base, pero no hay evaluacion publicada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo produce cadenas de razonamiento, pero no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: no disponible.
- Modo de pensamiento: la model card no menciona etiquetas think de forma explicita; el modelo base destilado de R1 las utiliza, pero no se confirma su comportamiento en este checkpoint.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre eficiencia de razonamiento: el checkpoint sirve como referencia reproducible para medir el efecto de recompensas de longitud en la precision matematica, comparando su media de 729 tokens de respuesta frente a otros checkpoints de la misma tabla.
- Evaluacion comparativa de metodos de RL: al estar asociado a la tabla 6 y a la figura 2 (izquierda) del articulo, permite replicar experimentos con el script `scripts/eval_math.py` y el fichero de configuracion `samrpo/configs/table6_adaptive.yaml`.
- Generacion de soluciones matematicas con presupuesto de tokens: en escenarios donde el coste por respuesta importa, el modelo produce respuestas de unos 523 a 1059 tokens segun el benchmark, lo que facilita estimar coste y latencia.
- Base para ajuste fino posterior: al estar bajo licencia MIT y en formato transformers, puede usarse como punto de partida para SFT o RL adicional en dominios especificos.
- Banco de pruebas de decodificacion: con decodificacion greedy y limite de 4096 tokens se obtienen resultados deterministas, utiles para validar pipelines de evaluacion.
- Docencia y formacion en RL para LLM: el checkpoint y su configuracion asociada permiten ilustrar como una recompensa compuesta modifica el comportamiento de un modelo destilado de 7B.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Media de tokens de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 1059 |
| AMC23 | 83 | 56,63 | 755 |
| MATH500 | 500 | 72,80 | 578 |
| Minerva | 272 | 25,74 | 523 |
| Media | | 44,62 | 729 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros checkpoints de la misma serie ni frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.615.616.512 parametros en float32, los pesos ocupan aproximadamente 30,5 GB, por lo que se necesita al menos una GPU de 40 GB (A100 40GB) o repartir el modelo entre varias GPU. En bfloat16 el peso seria de unos 15,2 GB; en cuantizacion de 8 bits, unos 7,6 GB; en 4 bits, unos 3,8 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40GB o 80GB, H100, o configuraciones multi-GPU. La model card indica que el script de evaluacion usa `--tp` con 4 GPU por defecto.
- GPU de consumo: en float32 no cabe en tarjetas de consumo de 24 GB; con cuantizacion a 8 o 4 bits podria caber en RTX 4090 o RTX 3090, pero requeriria convertir los pesos, algo no documentado en la informacion disponible.
- Opciones de despliegue: transformers con `device_map="auto"` (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.5_s43 | 7.615.616.512 | no disponible (limite de respuesta 4096) | Media 44,62 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (21 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7.615.616.512 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | MIT (segun la model card) | Hugging Face |
| Otros checkpoints de la serie SA-MRPO | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la propia serie experimental, ya que la informacion proporcionada no incluye datos de modelos alternativos de 7B con los que contrastar.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion: la model card lo describe como parte de los experimentos SA-MRPO y no como un modelo listo para produccion.
- Precision moderada: la media de 44,62 % en los cuatro benchmarks matematicos indica un rendimiento limitado en problemas de competicion, especialmente en AIME24 (23,33 %) y Minerva (25,74 %).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo base destilado de R1 puede generar cadenas de razonamiento plausibles pero incorrectas.
- Contexto: no se especifica la longitud de contexto nativa; el entrenamiento y la evaluacion usan un limite de 4096 tokens de respuesta, lo que restringe problemas que requieran razonamientos mas largos.
- Idiomas: no se publica la lista de idiomas soportados; la evaluacion se centra en matematicas en ingles.
- Licencia: MIT, permisiva para uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datos de entrenamiento (DeepScaleR-Preview) no detalladas en la informacion disponible.
- Tamanio del repositorio: 30,5 GB en float32, lo que supone un coste de almacenamiento y descarga considerable frente a variantes en bfloat16.
- Reproducibilidad: la semilla 43 y la configuracion estan documentadas, pero no se incluye el codigo completo en el repositorio; se remite a un "code release" externo no enlazado en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la informacion proporcionada enlaces a paper, blog, repositorio de codigo ni demo adicionales.
