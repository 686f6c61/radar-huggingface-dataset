# Xylolabs/Ling-3.0-tiny-MLX-8bit

## Resumen

Ling-3.0-tiny-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (MLX) del modelo inclusionAI/Ling-3.0-tiny, desarrollada por Xylolabs. El modelo base pertenece a la familia Ling 3.0 de InclusionAI y emplea una arquitectura hibrida denominada `bailing_hybrid`, con aproximadamente 7.893 millones de parametros totales (7,89 mil millones). Esta version concreta no es un modelo nuevo, sino una conversion de pesos a formato MLX con cuantizacion afina de 8 bits y grupo de 64, manteniendo normas, escalas y sesgos en BF16.

El interes de esta ficha radica en que permite ejecutar un modelo de casi 8 mil millones de parametros en hardware Apple Silicon con memoria unificada de 16 GB o superior, algo que con el checkpoint original en BF16 seria inviable en equipos de gama consumer. La cuantizacion reportada por el autor conserva una divergencia KL media de 0,009448 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 95,81%, lo que la situa como una opcion de alta fidelidad frente a la variante de 4 bits del mismo autor.

La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial. El repositorio ocupa 8,9 GB y se publico el 3 de diciembre de 2026. No se han publicado datos sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (`bailing_hybrid`) |
| Parametros totales | 7.893.355.648 (7,89 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens (segun hardware); 8K en equipos de 16 GB |
| Tipos de cuantizacion | 8 bits afina (grupo 64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizado en 8 bits |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida etiquetada como `bailing_hybrid`, segun los tags del repositorio. No se dispone en la informacion proporcionada de detalles sobre la composicion exacta de esa hibridacion (atencion, capas recurrentes o combinacion de ambas), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

La aportacion tecnica de esta ficha es la cuantizacion. Xylolabs aplica cuantizacion afina de 8 bits con grupo de 64 sobre los pesos, manteniendo normas, escalas y sesgos en BF16 para preservar estabilidad numerica. El autor menciona ademas una calibracion Hessian OBS para la variante de 4 bits, aunque la variante de 8 bits aqui descrita se evalua directamente contra la referencia BF16. La evaluacion de fidelidad se realizo midiendo divergencia KL media y concordancia top-1 sobre WikiText-2 y prosa reservada (held-out).

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 7,89 mil millones de parametros, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas en la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Ejecucion local en Apple Silicon mediante MLX, con contexto de hasta 32K tokens en equipos con 24 GB o mas de memoria unificada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en un MacBook con 16 GB de memoria unificada, usando la variante de 8 bits con contexto de 8K, lo que permite prototipar asistentes sin depender de la nube.
- Generacion de texto y redaccion asistida en escritorio: con 32K de contexto en equipos de 24 GB o mas, se puede procesar documentacion larga (informes, articulos) y generar resumenes o reescrituras manteniendo el hilo del documento.
- Desarrollo y pruebas de pipelines de inferencia en MLX: sirve como checkpoint de referencia cuantizado para validar integraciones con `mlx_lm` y comparar fidelidad frente a BF16 antes de desplegar en produccion.
- Prototipado de aplicaciones de IA en entornos sin GPU dedicada: al ejecutarse en Apple Silicon, permite iterar sobre prompts y flujos conversacionales en portatiles de desarrollo sin acceso a clusters.
- Evaluacion comparativa de cuantizaciones: el par 4 bits / 8 bits del mismo autor permite medir el impacto de la cuantizacion en calidad (KL y top-1) sobre una misma base, util para decidir el compromiso tamano/fidelidad.
- Fine-tuning ligero o adaptacion posterior: al estar en safetensors y licencia MIT, puede servir de punto de partida para adaptaciones en MLX o conversiones a otros formatos, siempre que el tooling lo soporte.
- Educacion e investigacion: modelo de tamano contenido para estudiar el comportamiento de arquitecturas hibridas cuantizadas en hardware consumer.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afina g=64, BF16 norms/scales/biases) | 8,87 GB | 0,009448 | 95,81% | 0,006069 | 96,27% |
| MLX 4-bit OBS (mixta 4/6/8 bits, afina g=64) | 5,52 GB | 0,054502 | 90,10% | 0,032411 | 91,90% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 8,9 GB; la variante de 8 bits ocupa 8,87 GB segun el autor.
- MacBook Air / Mac mini con 16 GB: cabe la variante de 8 bits con contexto de 8K.
- MacBook Pro / Mac mini con 24 GB, 36 GB o 48 GB: variante de 8 bits con contexto de 32K.
- MacBook Pro / Mac Studio con 64 GB y Mac Studio con 128 GB o 256 GB: variante de 8 bits con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte; el formato es MLX y esta pensado para Apple Silicon.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Ling-3.0-tiny-MLX-8bit (esta ficha) | 7,89 mil millones | hasta 32K | 8 bits MLX | MIT | Hugging Face, MLX |
| Ling-3.0-tiny-MLX-4bit (mismo autor) | 7,89 mil millones | hasta 32K | 4 bits mixta MLX | MIT | Hugging Face, MLX |
| inclusionAI/Ling-3.0-tiny (base) | 7,89 mil millones | no disponible | BF16 | MIT | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar rendimiento con modelos de otras familias de tamano similar; esa comparacion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: incluso en 8 bits, la divergencia KL media es de 0,009448 en WikiText-2 y la concordancia top-1 es del 95,81%, no del 100%.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de veracidad.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas sin evaluacion previa.
- Contexto limitado a 8K en equipos de 16 GB; el maximo documentado es 32K, no superior.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero conviene verificar los terminos del checkpoint original inclusionAI/Ling-3.0-tiny antes de desplegar en produccion.
- Dependencia del ecosistema MLX y Apple Silicon: no hay soporte documentado para CUDA, vLLM o llama.cpp, lo que limita el despliegue en servidores tradicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de las metricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de tooling del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
