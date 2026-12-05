# PKU-DS-LAB/iFairy-1.3B

## Resumen

iFairy-1.3B (Fairy±i) es un modelo de lenguaje de 1.300 millones de parametros (2.678.230.976 tensores en safetensors) desarrollado por PKU-DS-LAB que se presenta como el primer modelo de lenguaje de gran escala con pesos de 2 bits de valor complejo. Su innovacion central consiste en restringir todos los pesos a un codebook de cuatro valores en el plano complejo, {±1, ±i}, lo que equivale a 2 bits por peso. Frente a los esquemas ternarios como BitNet b1.58, el autor sostiene que esta representacion compleja eleva el techo de precision del modelo cuantizado en lugar de limitarse a reducir el error de cuantizacion sobre un modelo real de referencia.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors y requiere `custom_code` (la arquitectura `complexnet`), lo que implica cargar el repositorio con `trust_remote_code=True`. Esta entrenado con quantisation-aware training (QAT), no como un post-training quantization sobre un LLaMA existente, y la model card reporta resultados en perplejidad y en once benchmarks zero-shot que lo situan por encima de BitNet b1.58 reproducido y proximo a un LLaMA BF16 del mismo tamano.

La relevancia actual del modelo es de investigacion: explora una via poco transitada (aritmetica compleja en lugar de real) para el entrenamiento de modelos de muy baja precision, con el objetivo de reducir el footprint de memoria y el coste computacional en despliegue. El repositorio tiene un tamano de 5,4 GB y un volumen de descargas muy bajo (2 descargas, 0 likes en el momento de la consulta), por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | complexnet (transformer con pesos de valor complejo), codigo personalizado |
| Parametros totales | 2.678.230.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion usa secuencias de 2048 tokens) |
| Tipos de cuantizacion | pesos de 2 bits restringidos a {±1, ±i} (QAT); variante de precision completa iFairy° en complejo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura, etiquetada como `complexnet` en el repositorio, sustituye los pesos reales por pesos en el plano complejo y los restringe a cuatro valores: +1, -1, +i y -i. Cada peso ocupa por tanto 2 bits, y la multiplicacion por estos valores se reduce a cambios de signo y permutaciones entre parte real e imaginaria, lo que en teoria permite implementaciones de bajo coste. El autor describe el enfoque como QAT, con la cuantizacion integrada en el bucle de entrenamiento en lugar de aplicada a posteriori, y defiende que trabajar en el dominio complejo permite superar el techo impuesto por la precision completa del modelo de referencia real.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa del modelo; el protocolo de evaluacion de perplejidad usa longitud de secuencia 2048 con `add_bos_token=true`, empaquetado voraz de documentos, descarte de documentos de mas de 2048 tokens y normalizacion por el numero de objetivos de prediccion. La evaluacion zero-shot se realizo con lm-evaluation-harness v0.4.9, metrica `acc`, media no ponderada sobre once tareas.

## Capacidades

- Generacion de texto y modelado de lenguaje: la model card reporta perplejidad en WikiText2 y C4, lo que confirma capacidad de modelado autoregresivo estandar.
- Razonamiento y conocimiento factual: evaluado en ARC easy, ARC challenge, HellaSwag, BoolQ, OpenBookQA, PIQA, WinoGrande, LAMBADA, SciQ, RACE y LogiQA.
- Comprension lectora: resultados reportados en RACE y SciQ.
- Razonamiento logico: resultados reportados en LogiQA.
- Capacidades multilingues: no disponible; la model card no documenta idiomas soportados.
- Tool calling / function calling: no disponible; no se menciona en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se menciona.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el modelo es exclusivamente de texto segun la informacion disponible.

## Casos de uso

- Investigacion en cuantizacion extrema: servir como linea base reproducible para comparar esquemas de 2 bits reales (INT2 simetrico, BitNet b1.58) frente a esquemas complejos, usando los protocolos de perplejidad y lm-evaluation-harness documentados.
- Experimentos de eficiencia de memoria: al almacenar cada peso en 2 bits, el modelo permite estudiar el ahorro de memoria en inferencia y el coste de las operaciones complejas en comparacion con un transformer BF16 de tamano equivalente.
- Prototipado de bajo coste en entornos academicos: con 1.300 millones de parametros y pesos de 2 bits, es viable ejecutar experimentos de generacion de texto en hardware modesto, siempre que se implemente el kernel `complexnet` requerido.
- Evaluacion de tecnicas QAT: el modelo documenta explicitamente el protocolo de entrenamiento con cuantizacion en el bucle, lo que lo hace util como referencia para validar nuevas recetas de QAT en modelos pequenos antes de escalarlas.
- Analisis de robustez de benchmarks: sus resultados en once tareas zero-shot permiten estudiar como se degrada la precision en tareas de sentido comun, lectura y logica cuando se baja a 2 bits.
- Docencia y divulgacion: ilustra de forma concreta la diferencia entre PTQ y QAT y el concepto de codebook de cuantizacion en el plano complejo, con numeros publicados comparables.

## Benchmarks y rendimiento

Perplejidad en WikiText2 y C4 (menor es mejor), segun la model card:

| Tamano | Modelo | WikiText2 | C4 | Media |
|---|---|---|---|---|
| 700M | BF16 LLaMA | 10,65 | 11,53 | 11,09 |
| 700M | Symmetric INT2 | 11,22 | 12,68 | 11,95 |
| 700M | BitNet b1.58 (reproducido) | 10,94 | 12,30 | 11,62 |
| 700M | iFairy | 10,57 | 11,93 | 11,25 |
| 1.3B | BF16 LLaMA | 9,82 | 10,82 | 10,32 |
| 1.3B | BitNet b1.58 (reproducido) | 9,74 | 11,13 | 10,44 |
| 1.3B | iFairy | 9,59 | 11,03 | 10,31 |

Precision zero-shot media en once benchmarks (mayor es mejor), segun la model card:

| Tamano | Modelo | Media |
|---|---|---|
| 700M | BF16 LLaMA | 45,06 |
| 700M | BitNet b1.58 (reproducido) | 44,74 |
| 700M | iFairy | 45,60 |
| 1.3B | BF16 LLaMA | 46,80 |
| 1.3B | BitNet b1.58 (reproducido) | 46,80 |
| 1.3B | iFairy | 47,36 |

En el detalle por tarea del modelo de 1.3B, iFairy obtiene 56,57 en ARC easy, 24,40 en ARC challenge, 38,39 en HellaSwag, 60,12 en BoolQ, 23,20 en OpenBookQA, 69,64 en PIQA, 53,75 en WinoGrande, 54,32 en LAMBADA, 86,50 en SciQ, 32,92 en RACE y 21,20 en LogiQA. La model card tambien reporta una variante de precision completa en complejo (iFairy°), con mejores resultados que la version de 2 bits, lo que sirve como cota superior del esquema.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 2 bits, los 2.678.230.976 parametros ocupan teoricamente unos 0,67 GB, mas overhead de activaciones, KV cache y el codigo `complexnet`; el repositorio completo pesa 5,4 GB, por lo que el almacenamiento en disco es mayor que el peso efectivo del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada; no se documentan requisitos oficiales.
- Cabe en GPU consumer: previsiblemente si por tamano de pesos, pero requiere una implementacion compatible con pesos complejos de 2 bits; no se confirma en la model card.
- Opciones de despliegue: no disponible; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI, y el uso de `custom_code` con arquitectura `complexnet` condiciona cualquier integracion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Precision de pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iFairy-1.3B | 2.678.230.976 (1,3B nominal) | 2 bits complejo {±1, ±i} | no disponible | Apache 2.0 | Hugging Face, custom_code |
| BitNet b1.58 (1.3B, reproducido) | ~1,3B | 1,58 bits ternario | no disponible | no disponible | referencia en la model card |
| BF16 LLaMA (1.3B) | ~1,3B | 16 bits | no disponible | no disponible | referencia en la model card |
| Symmetric INT2 (700M) | ~700M | 2 bits real {-2,-1,0,+1} | no disponible | no disponible | solo evaluado en perplejidad |

En la comparativa publicada, iFairy de 1.3B supera a BitNet b1.58 reproducido en perplejidad media (10,31 frente a 10,44) y en precision media zero-shot (47,36 frente a 46,80), y queda proximo al LLaMA BF16 (10,32 de perplejidad y 46,80 de precision media). No se dispone de datos de contexto, licencia ni disponibilidad de los modelos de referencia mas alla de lo indicado en la model card.

## Limitaciones y advertencias

- Modelo de investigacion con adopcion practicamente nula: 2 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face.
- Requiere `custom_code`: la arquitectura `complexnet` no es estandar, por lo que no funciona con runtimes convencionales sin adaptacion.
- La model card no documenta idiomas soportados, longitud de contexto nativa, composicion del dataset de entrenamiento ni etapas de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos y de calidad conversacional.
- Riesgo de alucinacion: inherente a un modelo de 1,3B de parametros; no se han publicado evaluaciones de factualidad ni de tasa de alucinacion.
- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos.
- El rendimiento reportado se basa en el protocolo propio del autor (lm-evaluation-harness v0.4.9, media no ponderada de once tareas); la comparacion con BitNet b1.58 se hace contra una reproduccion propia, no contra los numeros originales del paper.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que no puede estimarse su idoneidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PKU-DS-LAB/iFairy-1.3B
- Paper referenciado en los tags: https://arxiv.org/abs/2508.05571
- lm-evaluation-harness (protocolo de evaluacion): https://github.com/EleutherAI/lm-evaluation-harness
