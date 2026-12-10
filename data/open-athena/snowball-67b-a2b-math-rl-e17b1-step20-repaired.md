# open-athena/Snowball-67B-A2B-Math-RL-E17b1-Step20-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E17b1-Step20-Repaired es un checkpoint de investigacion publicado por open-athena dentro de la campana "Snowball" del ecosistema Marin. Se trata de un modelo de mezcla de expertos (MoE) de 67.078.876.160 parametros totales, con un brazo de entrenamiento etiquetado como `E17b1` y el paso 20 de un proceso de aprendizaje por refuerzo orientado a matematicas (RLVR sobre problemas de competicion). El identificador "A2B" sugiere 2 mil millones de parametros activos por token, aunque la model card no lo confirma de forma explicita.

El modelo es relevante no por su rendimiento absoluto, sino por su caracter de artefacto reproducible: la model card documenta la ruta exacta del artefacto de origen en S3, la issue de experimento en GitHub y un archivo de evidencias con las evaluaciones. Ademas, incluye una reparacion del sesgo del router (router-bias repair) verificada, un detalle critico porque otros repositorios de nombre similar de la misma campana contienen exportaciones con router mutable que colapsan en inferencia.

Se distribuye con licencia "other" y etiqueta `research-artifact`, lo que en la practica lo situa fuera del uso en produccion. Su utilidad esta acotada a la investigacion sobre entrenamiento por refuerzo en matematicas, la reproducibilidad de experimentos MoE y el estudio del comportamiento del router en modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, tag `grug_moe` |
| Parametros totales | 67.078.876.160 (67,08 mil millones) |
| Parametros activos | A2B segun nomenclatura del nombre; no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (research-artifact) |
| Formato de pesos | safetensors con `model.safetensors.index.json` |
| Tamano del repositorio | 134,2 GB |
| Paso de entrenamiento | 20 |
| Brazo de experimento | E17b1 |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos identificada con los tags `grug_moe` y `marin`, lo que la vincula al stack de entrenamiento Marin. El nombre "A2B" apunta a un regimen de activacion de aproximadamente 2 mil millones de parametros por token sobre un total de 67 mil millones, un ratio de activacion tipico de los MoE dispersos de ultima generacion. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la dimension oculta.

El entrenamiento combina una fase supervisada (SFT) con un proceso de aprendizaje por refuerzo con recompensas verificables sobre matematicas (RLVR math), ejecutado durante 20 pasos en el brazo E17b1. La innovacion documentada no es arquitectonica sino de integridad del artefacto: el estado del router se ha reparado respecto al sesgo SFT y se ha verificado ("VERIFY OK"). El autor advierte explicitamente que exportaciones antiguas de nombre parecido pueden contener routers mutables sin reparar que colapsan bajo inferencia, por lo que este checkpoint debe usarse preservando `config.json`, el tokenizer y todos los shards referenciados por el indice safetensors.

## Capacidades

- Razonamiento matematico de competicion: es la capacidad objetivo del entrenamiento RL, evaluada sobre AIME24, MATH-500 y OlympiadBench.
- Generacion de texto y resolucion de problemas paso a paso en dominios cientificos y cuantitativos.
- Razonamiento multi-paso orientado a problemas con respuesta verificable.
- Enrutamiento MoE disperso con estado de router reparado y congelado, lo que garantiza estabilidad en inferencia.
- Capacidades multilingues: no documentadas en la model card.
- Tool calling y function calling: no documentados.
- Vision o audio: no disponibles.
- Modo de pensamiento explicito (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Investigacion en RL para matematicas: replicar o auditar el experimento E17b1 paso 20 usando el checkpoint exacto y el archivo de evidencias, comparando la curva de aprendizaje frente a otros brazos de la campana.
- Estudio del colapso del router en MoE: comparar este checkpoint reparado con las exportaciones antiguas `laion/rl-snowball-*` para caracterizar el fallo de inferencia y validar tecnicas de reparacion del sesgo del router.
- Evaluacion comparativa de razonamiento matematico: ejecutar AIME24, MATH-500 y OlympiadBench con el mismo arnes para contrastar los valores reportados (20,33 / 73,40 / 17,33) y verificar la reproducibilidad.
- Generacion de soluciones matematicas con verificacion automatica: usar el modelo como generador de candidatos en un pipeline de RLVR, donde un verificador simbolico filtra las respuestas correctas para generar datos de entrenamiento.
- Analisis de dispersión de expertos: instrumentar el router para medir la distribucion de activaciones por token y detectar sesgos hacia expertos concretos tras el entrenamiento por refuerzo.
- Docencia e investigacion academica: servir el modelo en un cluster interno para estudiar como el RL sobre recompensas verificables altera el comportamiento de modelos de gran escala en dominios formales.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 20,33 |
| MATH-500 | 73,40 |
| OlympiadBench | 17,33 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos. Las cifras anteriores corresponden al checkpoint reparado E17b1 en el paso 20 y sus caveats de evaluacion estan recogidos en `MATH_EVALS.md` del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 134 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un nodo con 8x H100 80 GB o 4x H200 141 GB.
- En cuantizacion de 8 bits: en torno a 67 GB de pesos, viable en 8x A100 40 GB o 4x A100 80 GB.
- En cuantizacion de 4 bits: en torno a 34 GB de pesos, posible en 2x RTX 4090 24 GB o una unica A100 80 GB, aunque la model card no publica recetas de cuantizacion para este checkpoint.
- No cabe en una GPU de consumo individual en precision completa; en 4 bits podria intentarse en una RTX 4090 con offload parcial, con latencia alta.
- Opciones de despliegue: vLLM o TGI para serving con soporte MoE; llama.cpp u Ollama solo si se generan conversiones GGUF, no disponibles en el repo.
- Latencia y throughput: no disponibles. El ratio de activacion A2B sugiere un coste por token muy inferior al de un denso de 67B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria, y las alternativas MoE de tamano comparable no aparecen referenciadas en la model card ni en el archivo de evidencias.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no una release de produccion; el propio autor lo declara asi.
- Riesgo de sustitucion: repositorios de nombre parecido de la campana Snowball pueden contener routers mutables sin reparar que colapsan en inferencia; solo este checkpoint tiene la reparacion verificada.
- Integridad del artefacto: deben conservarse juntos `config.json`, el tokenizer y todos los shards del indice safetensors; mezclar shards rompe el modelo.
- Licencia "other" sin terminos explicitos de uso comercial; se debe consultar la licencia completa antes de cualquier despliegue.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue equilibrado.
- Riesgo de alucinacion en razonamiento matematico: los resultados de OlympiadBench (17,33) indican un rendimiento bajo en problemas de dificultad alta, por lo que las respuestas requieren verificacion externa.
- Sesgos conocidos: no documentados, pero el sesgo del router fue un problema real en esta campana y su reparacion es la unica mitigacion reportada.
- Contexto maximo no disponible, lo que impide planificar cargas con ventanas largas sin pruebas previas.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17b1-Step20-Repaired
- Archivo de evidencias y evaluaciones: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
