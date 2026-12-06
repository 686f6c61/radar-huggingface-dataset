# RMDWLLC/Jah-9.0

## Resumen

Jah 9.0 es un modelo de lenguaje de pesos abiertos desarrollado por RMDW LLC (Richard Echols), orientado especificamente a ciberseguridad defensiva, ingenieria de software y flujos agenticos multiturno. Emplea una arquitectura de mezcla de expertos (MoE) dispersa con 26.388.641.280 parametros totales y 3.400 millones de parametros activos por token, sobre una ventana de contexto de 128K tokens. El modelo esta pensado para despliegue local privado con retencion cero de datos en una unica estacion de trabajo o GPU.

El repositorio principal contiene los pesos maestros en BF16 (aproximadamente 50 GB), destinados a servicio en precision completa, ajuste fino y cuantizacion personalizada. La familia se completa con una variante MLX para Apple Silicon y una variante NVFP4/MXFP8 para GPU Blackwell de 24 GB o mas. El modelo declara compatibilidad con los flujos de API estandar `/v1/chat/completions` y `/v1/messages`, con streaming y llamada a herramientas estructurada.

La relevancia actual de Jah 9.0 reside en su enfoque vertical: no compite como modelo generalista, sino como especialista en remediacion de vulnerabilidades, triaje de seguridad, forense de SIEM sobre SQL, parcheo de seguridad web full-stack y correccion de seguridad de memoria en C. Su licencia Apache 2.0 y su tamano activo reducido lo hacen adecuado para entornos con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, transformer |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | BF16 (maestro); MLX 8-bit, MLX 4-bit y DFlash MTP; NVFP4 + MXFP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes MLX y NVFP4 en repositorios separados |

## Arquitectura y entrenamiento

Jah 9.0 es un transformer con mezcla de expertos dispersa: de los 26,4B parametros totales solo se activan 3,4B por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento. Tampoco se especifica el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

Entre las innovaciones declaradas destaca el uso de un drafter DFlash MTP (multi-token prediction) en la variante MLX, empleado para decodificacion especulativa en Apple Silicon. La model card menciona tambien el uso de modelopt en el etiquetado del repositorio, lo que sugiere un pipeline de optimizacion y cuantizacion de NVIDIA, aunque no se aportan detalles tecnicos adicionales sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto y redaccion tecnica y de negocio, con una prueba especifica de estilo que penaliza el uso de guiones largos y la fuga de prompt.
- Razonamiento aplicado a ciberseguridad defensiva: analisis de extremo a extremo de vulnerabilidades y generacion de parches de codigo verificados.
- Triaje de vulnerabilidades y clasificacion de hallazgos de seguridad.
- Forense de SIEM mediante consultas SQL.
- Parcheo de seguridad web full-stack, incluyendo aplicaciones Node.
- Correccion de seguridad de memoria en C (analisis con AddressSanitizer).
- Endurecimiento de IAM y redes en entornos cloud.
- Llamada a herramientas estructurada y soporte de flujos agenticos multiturno.
- Compatibilidad con endpoints `/v1/chat/completions` y `/v1/messages`, con streaming.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Remediacion automatizada de vulnerabilidades: el modelo recibe un fragmento de codigo vulnerable y devuelve un analisis y un parche verificado; su entrenamiento especifico en seguridad defensiva y su ventana de 128K permiten procesar modulos completos con contexto suficiente.
- Triaje de hallazgos en pipelines de seguridad: integrado como paso de clasificacion y priorizacion de alertas antes de la revision humana, reduciendo el volumen de casos que llegan al analista.
- Forense de SIEM sobre SQL: traduccion de preguntas en lenguaje natural a consultas SQL sobre un SIEM y analisis de los resultados, aprovechando su entrenamiento especifico en este dominio.
- Parcheo de seguridad en aplicaciones web: revision y correccion de codigo Node full-stack en flujos de integracion continua, con soporte de tool calling para aplicar cambios en el repositorio.
- Correccion de seguridad de memoria en C: deteccion de desbordamientos y errores de gestion de memoria con apoyo de AddressSanitizer, adecuado para bases de codigo heredadas.
- Endurecimiento de infraestructura cloud: generacion y revision de politicas de IAM y configuracion de red, orientada a reducir superficie de ataque.
- Asistente agentico local con retencion cero de datos: despliegue en una estacion de trabajo aislada para equipos que no pueden enviar codigo ni datos a servicios en la nube, gracias a sus 3,4B parametros activos y su licencia Apache 2.0.
- Redaccion tecnica y de negocio: generacion de documentacion e informes con control de estilo y sin fuga de contenido del prompt.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre conjuntos de prueba no vistos y sin solapamiento con entrenamiento:

| Suite | Puntuacion | Precision | Desglose |
|---|---|---|---|
| Cyber-40 (remediacion de seguridad) | 37 / 40 | 92,5% | Analisis de vulnerabilidades y parches verificados |
| Hard Adversarial Security-38 | 32 / 38 | 84,2% | 14/16 AppSec, 10/12 C-ASan, 8/10 seguridad cloud |
| Enterprise Multi-Turn Tool-Use-30 | 27 / 30 | 90,0% | 10/10 forense SIEM SQL, 15/15 seguridad Node full-stack, 2/5 MCP |
| Business and Coding Silence-8 | 8 / 8 | 100,0% | Sin fuga de prompt, sin guiones largos ni medios |
| Faith and Grounding-24 | 16 / 24 | 66,7% | Precision factual anclada a fuentes |

Rendimiento medido en vivo sobre Mac Studio (M5 Ultra, 512 GiB de memoria unificada) con la variante MLX de 8 bits y drafter DFlash MTP:

| Metrica | Valor |
|---|---|
| Generacion monousuario | 86,8 tok/s (512 tokens en 5,90 s) |
| Throughput con 4 usuarios concurrentes | 91,3 tok/s agregados (37,3 a 45,8 tok/s por usuario) |
| Huella de memoria | 27,6 GiB RSS (5,4% de 512 GiB) |

No se han publicado resultados en benchmarks estandar de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos maestros BF16: aproximadamente 50 GB, requieren multiples GPU o una GPU con memoria suficiente para precision completa; el repositorio ocupa 409,6 GB en total.
- Variante NVFP4 + MXFP8: 19,53 GB, cabe en una unica GPU Blackwell de 24 GB o mas.
- Variante MLX 8-bit: 26 GB, para Apple Silicon (Mac Studio, MacBook Pro); la variante MLX 4-bit ocupa 14 GB y el drafter DFlash MTP 397 MB.
- Cabe en GPU de consumo: si, mediante la variante NVFP4 en GPUs Blackwell de 24 GB o mas; en Apple Silicon, con las variantes MLX.
- Despliegue: vLLM o SGLang en GPU (`vllm serve RMDWLLC/Jah-9.0 --dtype bfloat16 --served-model-name jah-9.0`); MLX en Apple Silicon.
- Latencia y throughput: 86,8 tok/s monousuario y 91,3 tok/s agregados con 4 usuarios en Mac Studio M5 Ultra con MLX 8-bit; no se han publicado cifras para GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones directas con modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. A modo orientativo de categoria, se situa entre los modelos MoE de tamano medio con enfoque vertical en seguridad y codigo, pero no se aportan cifras de terceros que permitan una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Jah 9.0 | 26,4B totales / 3,4B activos | 128K | Apache 2.0 | Seguridad defensiva, codigo, agentico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles, el rendimiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: la suite Faith and Grounding-24 obtiene 16/24 (66,7%), lo que indica que la precision factual anclada a fuentes es el punto mas debil declarado; conviene verificar afirmaciones factuales en produccion.
- Rendimiento agentico desigual: en la suite Enterprise Multi-Turn Tool-Use-30 solo supera 2 de 5 pruebas de MCP, frente a 10/10 en forense SQL y 15/15 en seguridad Node, por lo que la integracion via MCP requiere validacion adicional.
- Cobertura de idiomas limitada al ingles; no se declaran capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y las atribuciones correspondientes.
- Los benchmarks son declarados por el autor sobre suites propias (Cyber-40, Security-38, Tool-Use-30, Silence-8, Faith-24), no sobre estandares de la industria, lo que limita la comparabilidad externa.
- El repositorio principal contiene pesos BF16 de gran tamano (409,6 GB en total); para despliegue en una sola GPU o en Apple Silicon es necesario usar las variantes cuantizadas.
- No se detallan en la model card los datos de entrenamiento, el numero de expertos ni las fases de alineamiento, lo que dificulta auditar el comportamiento del modelo.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/RMDWLLC/Jah-9.0
- Variante MLX (8-bit, 4-bit, DFlash MTP): https://huggingface.co/RMDWLLC/Jah-9.0-MLX
- Variante NVFP4 + MXFP8: https://huggingface.co/RMDWLLC/Jah-9.0-NVFP4
