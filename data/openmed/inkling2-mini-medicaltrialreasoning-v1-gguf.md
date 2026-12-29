# OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1-GGUF

## Resumen
Inkling2-Mini-MedicalTrialReasoning-v1-GGUF es la version cuantizada en formato GGUF del modelo OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1, un ajuste fino sobre Inkling 2 Mini de Thinking Machines Lab (licencia Apache-2.0). Lo desarrolla OpenMed, organizacion que mantiene mas de 2.300 modelos abiertos orientados a texto clinico y biomedico en Hugging Face. El modelo resuelve una tarea muy concreta: comparar las tasas de eventos observadas en dos grupos de un ensayo clinico a partir de sus recuentos de afectados y en riesgo, mostrando la aritmetica en una unica linea verificable.

Se trata de un transformer de mezcla de expertos (MoE) con 26.070.385.152 parametros en estos ficheros, 128 expertos con 8 activos por token y capas 6 a 17 (de 24) ejecutadas tres veces por token. La salida tiene un formato fijo, por ejemplo `A=6/80=7.5%; B=8/160=5.0%; answer=A`, lo que facilita su integracion en pipelines automatizados de extraccion y verificacion de evidencia.

Su relevancia actual reside en que ofrece un modelo medico de 26.000 millones de parametros cuantizado en GGUF (Q4_K_M, Q3_K_M y Q8_0) ejecutable en hardware propio con llama.cpp y API compatible con OpenAI. Es una herramienta para investigacion, resumenes de evidencia y docencia, explicitamente no para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con bucle: 128 expertos, 8 activos por token; capas 6 a 17 de 24 se ejecutan 3 veces por token |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada en la model card; el ejemplo de ejecucion usa 16.384 tokens |
| Tipos de cuantizacion | Q3_K_M (13,7 GB), Q4_K_M (17,5 GB), Q8_0 (27,8 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1 (cuantizado); original: Inkling 2 Mini de Thinking Machines Lab |
| Tarea | comparar tasas de eventos observadas entre dos grupos de ensayo a partir de recuentos |
| Entrada | prompt en ingles con resultado (evento), recuentos de afectados y en riesgo de dos grupos y pregunta (tasa mayor o menor) |
| Salida | una linea con ambas fracciones, porcentajes redondeados a un decimal y grupo A, B o empate |
| Presupuesto de evaluacion | hasta 56 tokens nuevos, decodificacion codiciosa (temp 0) |
| Tamano del repositorio | 59,0 GB |
| Descargas | 803 |
| Likes | 1 |

## Arquitectura y entrenamiento
El modelo base Inkling 2 Mini es un modelo de lenguaje con arquitectura de mezcla de expertos con bucle: de sus 24 capas, las capas 6 a 17 se aplican tres veces por token, y solo 8 de los 128 expertos se activan en cada token. Esta estructura reduce el coste de inferencia respecto a un modelo denso de tamano equivalente. Los ficheros GGUF contienen unicamente el modelo de texto: aunque Inkling 2 Mini tambien lee imagenes, este ajuste fino se entreno y evaluo sobre texto, por lo que no incluye proyector de vision (mmproj).

El ajuste fino de OpenMed especializa el modelo en una tarea de razonamiento cuantitativo muy acotada: calcular y comunicar la comparacion de tasas observadas en dos grupos de un ensayo clinico. La model card no proporciona detalles sobre el numero de tokens empleados en el entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. Sobre cuantizacion, el autor indica que las proyectores de bajada de los expertos tienen 1.152 columnas, no divisible por los bloques K-quant de 256, por lo que en Q4_K_M se mantienen 24 tensores en Q5_0 o Q8_0 (y en Q5_0 o Q5_1 en Q3_K_M), razon por la que Q4_K_M no es mas pequeno.

## Capacidades
- Razonamiento cuantitativo sobre tasas: divisiones afectados/en riesgo, porcentajes a un decimal y comparacion de tasas sin redondear.
- Respuesta en un formato estricto y verificable (`A=...; B=...; answer=...`), con determinacion de grupo A, B o empate.
- Distincion de resultados predefinidos en los ejemplos: eventos adversos graves y fallecimientos.
- Generacion de texto conversacional de un unico turno en ingles.
- Ejecucion local con llama.cpp y servidores compatibles con su API de OpenAI (`endpoints_compatible`).
- No dispone de capacidades de vision en este artefacto, a pesar de que el modelo base las tiene.
- No se documenta soporte de tool calling, agentes, modo thinking ni audio.

## Casos de uso
- Revision automatizada de resultados de ensayos: se introducen los conteos de eventos adversos graves de dos brazos y el modelo devuelve la comparacion con la aritmetica visible, lo que permite auditar cada respuesta.
- Extraccion de evidencia para informes sistematicos: el formato de salida fijo permite parsear automaticamente tasas y grupos en tablas comparativas sin postprocesado complejo.
- Composicion de paneles de seguridad de farmacos: comparar ratios de mortalidad o eventos graves entre brazos en un lote de estudios y marcar discrepancias.
- Herramienta docente para metodos clinicos: generar comparaciones explicativas de tasas para practicas de lectura de resultados de ensayos, con el calculo expuesto.
- Verificacion de calculos en pipelines de datos clinicos: funcionar como comprobador de aritmetica de tasas dentro de una plataforma interna de validacion de estudios.
- Prototipos locales en entornos hospitalarios aislados: desplegar con llama-server en una maquina sin conexion a internet, dado que la inferencia no requiere servicios externos.
- Investigacion sobre razonamiento cuantitativo en modelos pequenos: servir como caso de estudio de un MoE con bucle ajustado a una tarea de calculo verificable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta un ejemplo de evaluacion: ante `Group A: 6 affected of 80 at risk` y `Group B: 8 affected of 160 at risk`, el modelo responde `A=6/80=7.5%; B=8/160=5.0%; answer=A`, que coincide con el calculo exacto (6/80 = 7,5 % y 8/160 = 5,0 %).

## Requisitos de hardware
- VRAM estimada para inferencia (pesos): 13,7 GB con Q3_K_M, 17,5 GB con Q4_K_M y 27,8 GB con Q8_0; hay que sumar memoria para la KV cache y el contexto (el ejemplo usa 16.384 tokens, muy por encima de lo que necesita la tarea, que se resuelve en 56 tokens de salida).
- GPU recomendadas: no disponible en la documentacion; por tamano de fichero, Q3_K_M y Q4_K_M caben en GPUs de 24 GB como RTX 3090, RTX 4090 o A10G, mientras que Q8_0 necesita al menos 32 GB, por ejemplo A6000, A100 40/80 GB o H100.
- Cabe en GPU de consumo: Q3_K_M y Q4_K_M si se dispone de 24 GB de VRAM; con 16 GB solo cabria Q3_K_M recortando el contexto.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y el resto de aplicaciones construidas sobre llama.cpp; el servidor expone una API compatible con OpenAI.
- Latencia y throughput: no disponible. La decodificacion de referencia es codiciosa (`--temp 0`) con un limite de 56 tokens nuevos y arranque recomendado con `-c 16384 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-Mini-MedicalTrialReasoning-v1 (original, safetensors) | 26,1 B (MoE) | no disponible | Comparacion de tasas en ensayos | Apache-2.0 | Hugging Face (OpenMed) |
| Inkling2-Mini-MedicalTrialReasoning-v1-GGUF (este) | 26,1 B (MoE), 3 cuantizaciones | no disponible | Comparacion de tasas en ensayos | Apache-2.0 | Hugging Face; ejecutable en llama.cpp |
| Inkling 2 Mini (Thinking Machines Lab) | no disponible | no disponible | Modelo generalista multimodal (texto e imagen) | Apache-2.0 | Hugging Face |
| Otras alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Uso previsto exclusivamente de investigacion, resumen de evidencia y docencia; el propio autor indica que no es apto para decisiones clinicas.
- Modelo muy especializado: no es un asistente medico general y solo se ha documentado para comparar tasas de dos grupos a partir de recuentos.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- No incluye capacidades de vision aunque el modelo base las tenga; se pierde multimodalidad en esta cuantizacion.
- Riesgo de alucinacion en prompts fuera de distribucion, ya que el formato de salida es fijo y no existe documentacion sobre su validacion fuera de la tarea de evaluacion.
- Sesgos conocidos: no disponible; al operar sobre texto clinico, hereda los posibles sesgos de los datos de origen y del ajuste fino, no documentados.
- El modelo devuelve porcentajes redondeados a un decimal pero compara con tasas sin redondear, lo que puede resultar contraintuitivo si el usuario solo lee los porcentajes.
- La cuantizacion K-quant no puede aplicarse de forma uniforme a 24 tensores de los expertos (anchos de 1.152 columnas), de modo que Q4_K_M y Q3_K_M mezclan precisiones; esto influye en calidad y en tamano.
- El contexto maximo no esta documentado; el ejemplo recomienda 16.384 tokens, de los que la tarea consume una fraccion minima.
- Restricciones de licencia: Apache-2.0 permite uso comercial con obligaciones de atribucion y conservacion de avisos; aun asi, el uso clinico real queda fuera del proposito declarado por el autor.

## Enlaces
- Modelo GGUF: https://huggingface.co/OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1-GGUF
- Modelo base: https://huggingface.co/OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1
- Inkling 2 Mini (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- X de OpenMed: https://x.com/OpenMed_AI
