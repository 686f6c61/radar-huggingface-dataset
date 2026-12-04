# Xylolabs/Phi-4-reasoning-plus-MLX-4bit

## Resumen

Phi-4-reasoning-plus-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs para su ejecucion en hardware Apple Silicon. El modelo base es un transformer denso de aproximadamente 14.660 millones de parametros, especializado en razonamiento de cadena larga y orientado a tareas que requieren pasos intermedios de pensamiento antes de la respuesta final. Esta version cuantizada reduce el peso del repositorio a 8,6 GB, lo que permite ejecutarlo en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de razonamiento de ~14B en portatiles y equipos de sobremesa Mac, sin GPU dedicada. Xylolabs aplica una cuantizacion mixta OBS (Optimal Brain Surgeon) con precision variable de 4, 6 y 8 bits, manteniendo normas, escalas y sesgos en BF16, y publica metricas de divergencia KL frente a la referencia BF16, lo que permite evaluar la perdida de calidad de forma objetiva.

El modelo se distribuye bajo licencia MIT y esta pensado para generacion de texto y conversacion. No se dispone de informacion sobre idiomas soportados en la model card, por lo que se asume el comportamiento multilingue del modelo base, aunque sin garantia documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4), segun tag `phi3` |
| Parametros totales | 14.659.507.200 (~14,66B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32K tokens segun memoria unificada (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 4 bits mixta OBS (4/6/8 bits, affine group size 64, normas/escalas/sesgos en BF16); existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 8,6 GB |
| Modelo base | microsoft/Phi-4-reasoning-plus (commit `69baf852`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4, con aproximadamente 14,66 mil millones de parametros. Esta especializado en razonamiento: genera cadenas de pensamiento extensas antes de emitir la respuesta final, lo que lo hace adecuado para problemas de matematicas, logica y codigo que requieren varios pasos. La model card de esta version cuantizada no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base original de Microsoft, no incluida en la informacion disponible.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Xylolabs aplica calibracion Hessian OBS con precision mixta: la mayoria de pesos a 4 bits, con capas seleccionadas elevadas a 6 u 8 bits, y normas, escalas y sesgos conservados en BF16. El resultado se evalua con divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que documenta de forma cuantitativa la degradacion introducida.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento multi-paso con cadenas de pensamiento extensas (etiquetas think en el modelo base).
- Resolucion de problemas matematicos y logicos.
- Generacion y analisis de codigo.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta cuantizacion).
- Capacidad multilingue presumible por herencia del modelo base, aunque no documentada en esta ficha.
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de CUDA.

## Casos de uso

- Asistente de razonamiento en portatil Mac: ejecutar el modelo en un MacBook con 16-24 GB de memoria unificada para resolver problemas de logica y matematicas paso a paso, aprovechando la cuantizacion de 4 bits que reduce el peso a 8,6 GB.
- Generacion de codigo en local: usar el modelo como asistente de programacion en un equipo Apple Silicon, con contexto de hasta 32K tokens en configuraciones de 24 GB o mas para incluir archivos completos y documentacion.
- Prototipado de agentes con tool calling: integrar el modelo en un bucle de agente que invoque funciones externas, usando MLX como backend de inferencia en desarrollo antes de migrar a produccion.
- Analisis de documentos largos: procesar contratos, articulos o informes de hasta 32K tokens en equipos de 24 GB o mas, pidiendo resumenes y extraccion de conclusiones con razonamiento explicito.
- Educacion y tutoria: desplegar el modelo como tutor local que explica el razonamiento de cada respuesta, sin enviar datos a servicios en la nube, lo que resulta util por privacidad.
- Evaluacion de cuantizaciones: usar esta version como referencia practica para comparar la calidad 4 bits frente a la variante 8 bits del mismo autor en tareas reales, gracias a las metricas KL publicadas.
- Investigacion sobre cuantizacion: estudiar el impacto de la precision mixta OBS en un modelo de razonamiento, comparando el acuerdo top-1 (93,26% en WikiText-2) con el de la version 8 bits (98,35%).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K no estan disponibles en la informacion proporcionada).

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8 bits (affine g=64, BF16) | 15,58 GB | 0,000669 | 98,35% | 0,000452 | 98,73% |
| MLX 4 bits OBS (mixta 4/6/8, BF16) | 8,57 GB | 0,019656 | 93,26% | 0,011268 | 95,00% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para la version 4 bits con contexto de 8K.
- 24 GB o mas: contexto de hasta 32K tokens.
- Equipos compatibles segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- No requiere GPU dedicada; se ejecuta en Apple Silicon mediante MLX.
- Despliegue con `mlx_lm.generate` (libreria MLX-LM); no se documentan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Existe una variante de 8 bits (15,58 GB) para equipos con 32 GB o mas de memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Phi-4-reasoning-plus-MLX-4bit (este) | 14,66B | hasta 32K | 4 bits mixta MLX | MIT | Hugging Face, MLX |
| Phi-4-reasoning-plus-MLX-8bit (mismo autor) | 14,66B | hasta 32K | 8 bits MLX | MIT | Hugging Face, MLX |
| microsoft/Phi-4-reasoning-plus (base) | 14,66B | no disponible en esta ficha | BF16 | MIT | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros autores; la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion medible: KL de 0,019656 en WikiText-2 y acuerdo top-1 del 93,26%, frente al 98,35% de la version 8 bits.
- El contexto maximo depende de la memoria unificada: en equipos de 16 GB se limita a 8K tokens, no a los 32K del modelo base.
- No se documentan los idiomas soportados ni el comportamiento multilingue de esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de razonamiento con cadenas de pensamiento largas; no se han publicado evaluaciones especificas.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- Solo compatible con el ecosistema MLX (Apple Silicon); no utilizable en GPUs NVIDIA o AMD sin conversion previa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base de Microsoft antes de un uso comercial a gran escala.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
