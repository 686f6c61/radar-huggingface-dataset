# Remek/basal-omni-2.0-mini

## Resumen

basal-omni-2.0-mini es un modelo de toma de decisiones tipadas desarrollado por Remek, construido sobre google/gemma-4-E4B-it mediante fine-tuning. En lugar de generar texto libre, el modelo lee un estado (un mensaje, un documento, pasajes recuperados, una traza de agente o una pagina web en JSON) y responde a una pregunta tipada sobre el, devolviendo una probabilidad calibrada para cada respuesta permitida en un unico forward pass. La respuesta nunca cae fuera de las opciones proporcionadas y la probabilidad indica el grado de certeza del modelo.

El modelo sustituye a basal-omni-2.0-mini-preview y forma parte de la familia basal-omni 2.0, que incluye variantes nano (Gemma 4 E2B) y max (Gemma 4 12B). Con 7.941.100.874 parametros totales segun los pesos safetensors y un tamano de repositorio de 15,9 GB, esta disenado especificamente para tareas de clasificacion, enrutamiento, juicio y decision con calibracion explicita, no para generacion conversacional abierta.

Su relevancia actual radica en que ofrece un mecanismo de decision con umbrales de cobertura certificados: el modelo puede decidir automaticamente un porcentaje de casos con una tasa de error controlada y derivar el resto a revision humana. Esta pensado para flujos de produccion donde se necesita trazabilidad y control del riesgo, con soporte para polaco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, fine-tuning) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4, y se ha sometido a un fine-tuning orientado a decisiones tipadas. La innovacion principal no reside en la arquitectura base sino en la interfaz: el modelo no genera texto, sino que produce una distribucion de probabilidad sobre un conjunto cerrado de opciones permitidas en un unico forward pass. Los tipos de pregunta soportados son `choice`, el binario `noul` (si/no), `score`, y en el motor basal tambien `multi`, `act` y `tool`.

El modelo se sirve mediante el motor de inferencia basal (version 3.0.2, build 1bd1bba2), que aplica un fichero `CALIBRATION.json` con umbrales por tipo de pregunta para convertir las probabilidades en decisiones automaticas con tasas de error controladas. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realizo en bf16 sobre una NVIDIA H100 en modo `--mode fast` y sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q para el benchmark Werdykt.

## Capacidades

- Decision tipada con probabilidades calibradas: responde preguntas de opcion multiple (`choice`), si/no (`noul`), puntuacion (`score`), multiples opciones (`multi`), accion (`act`) y herramienta (`tool`).
- Clasificacion y enrutamiento: categoriza documentos, mensajes y trazas en un conjunto cerrado de etiquetas.
- Evaluacion de recuperacion (retrieval): juzga la relevancia de pasajes recuperados para una consulta.
- Juicio de calidad: evalua respuestas y documentos con una puntuacion o decision binaria.
- Deteccion de abstenccion: decide cuando no hay informacion suficiente para responder.
- Lectura de documentos largos y contratos: responde preguntas sobre documentos extensos y clausulas contractuales.
- Soporte de tool calling y decisiones de accion en agentes, a traves de los tipos `act` y `tool` del motor basal.
- Capacidades multilingues limitadas a polaco e ingles.
- Lectura bidireccional: el mismo par de preguntas y la misma API que las versiones preview y basal-omni-1.0.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante en una categoria cerrada y devuelve una probabilidad; con el umbral de calibracion, los casos por encima del umbral se asignan automaticamente y el resto se deriva a un agente humano, con una tasa de error controlada (por ejemplo, 95,1% de cobertura en preguntas `choice` al 3,9% de error).
- Filtrado de recuperacion en RAG: dado un pasaje recuperado y una consulta, el modelo decide si el pasaje es relevante (tipo `noul`), lo que permite descartar contexto irrelevante antes de la generacion y reducir alucinaciones.
- Moderacion y juicio de contenido: evaluacion binaria o por puntuacion de respuestas generadas por otros modelos, util para paneles de evaluacion automatizada con umbrales de confianza explicitos.
- Verificacion de contratos: respuesta a preguntas sobre clausulas contractuales (tipo `choice`), con derivacion a revision legal cuando la probabilidad no supera el umbral certificado.
- Decisiones de agente multi-paso: el tipo `act` permite seleccionar la siguiente accion de un agente entre un conjunto cerrado, y `tool` selecciona la herramienta a invocar, con probabilidad asociada para decidir si se ejecuta o se escala.
- Atencion al cliente en polaco e ingles: clasificacion de intenciones y sentimiento (por ejemplo, FinancialPhraseBank) en conversaciones multi-turno, con la ventaja de que la respuesta siempre pertenece al conjunto de etiquetas definido.
- Deteccion de abstenccion en pipelines de QA: el modelo decide si la evidencia disponible basta para responder, lo que permite activar una busqueda adicional o una respuesta de "no lo se" controlada.

## Benchmarks y rendimiento

Resultados publicados por el autor. Werdykt 2.0 es un benchmark oculto de decisiones en polaco e ingles (10 categorias x 2 idiomas, 5.000 items), servido con basal 3.0.2 en bf16.

| Benchmark | basal-omni-2.0-mini | 2.0-mini-preview |
|---|---|---|
| Werdykt 2.0, macro | 0,822 (IC 95%: 0,812-0,831) | 0,811 |
| Werdykt 2.0, polaco / ingles | 0,819 / 0,825 | 0,807 / 0,814 |
| PL decisions (test held-out, 7.081 items) | 0,961 | 0,951 |
| PL general (conocimiento, examenes, lectura; 3.079 items) | 0,753 | 0,767 |
| PL-Real (300 documentos polacos reales) | 0,970 | 0,960 |
| EN external panel (10 tareas, 3.842 items) | 0,819 | 0,811 |
| EN corpus test (1.479 items) | 0,720 | 0,692 |
| Cobertura al 1% de error | 41,7% con 0,36% de error observado | 58,3% con 0,58% |
| Cobertura al 5% de error | 88,5% con 3,8% de error observado | 87,8% con 4,0% |

Werdykt 2.0 por categoria (500 items por categoria, 250 polaco y 250 ingles):

| Categoria | basal-omni-2.0-mini | 2.0-mini-preview |
|---|---|---|
| retrieval | 0,972 | 0,982 |
| real documents | 0,980 | 0,978 |
| routing | 0,986 | 0,966 |
| action | 0,886 | 0,878 |
| judge | 0,878 | 0,860 |
| abstain | 0,854 | 0,834 |
| score | 0,814 | 0,808 |
| contract | 0,748 | 0,726 |
| long documents | 0,698 | 0,694 |
| rules | 0,406 | 0,382 |

Panel externo en ingles por tarea:

| Tarea | Items | basal-omni-2.0-mini | 2.0-mini-preview |
|---|---|---|---|
| FinancialPhraseBank | 300 | 0,953 | 0,957 |
| Belebele (English) | 300 | 0,947 | 0,940 |
| WinoGrande | 300 | 0,907 | 0,907 |
| BIG-Bench Hard | 540 | 0,852 | 0,811 |
| TabFact | 300 | 0,843 | 0,830 |
| Circa | 300 | 0,843 | 0,837 |
| RAGTruth | 300 | 0,817 | 0,780 |
| ContractNLI | 300 | 0,777 | 0,777 |
| TruthfulQA (binario) | 902 | 0,647 | 0,649 |
| JudgeBench | 300 | 0,607 | 0,627 |
| Media de las diez tareas | 3.842 | 0,819 | 0,811 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- GPU recomendadas: NVIDIA H100 (usada por el autor en modo `--mode fast`), NVIDIA RTX PRO 6000 Blackwell Max-Q (usada para Werdykt), A100 40/80 GB.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16, siempre que el contexto no sea muy largo; con cuantizacion a 8 bits cabria en 16 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: el motor propietario basal (repositorio rkinas/basal) es el soportado oficialmente por el autor; al ser un modelo transformers con safetensors, tambien puede servirse con vLLM o TGI, aunque la calibracion y los umbrales de cobertura dependen del fichero `CALIBRATION.json` del motor basal.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Werdykt 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-mini | 7,94 B | no disponible | 0,822 | apache-2.0 | Hugging Face |
| basal-omni-2.0-mini-preview | no disponible | no disponible | 0,811 | apache-2.0 | Hugging Face |
| basal-omni-2.0-nano (Gemma 4 E2B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| basal-omni-2.0-max (Gemma 4 12B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card incluye una comparativa contra otros modelos de decision tipada de 4B, pero los datos de esa tabla no estan completos en la informacion disponible.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde dentro del conjunto de opciones proporcionado, por lo que no sirve para generacion conversacional abierta.
- Rendimiento bajo en la categoria `rules` (0,406) y limitado en `long documents` (0,698) y `contract` (0,748); no es adecuado para razonamiento sobre reglas complejas sin supervision.
- PL general (conocimiento, examenes, lectura) empeora respecto al preview: 0,753 frente a 0,767, lo que sugiere una especializacion que penaliza el conocimiento general.
- TruthfulQA binario (0,647) y JudgeBench (0,607) son los puntos mas debiles del panel ingles; riesgo de error en juicios de veracidad y de calidad.
- Solo soporta polaco e ingles; no hay soporte documentado de castellano ni de otros idiomas.
- La calibracion y los umbrales de cobertura estan ligados al motor basal y al fichero `CALIBRATION.json`; servir el modelo con otro motor invalida las garantias de error publicadas.
- Al 1% de error solo las preguntas `choice` tienen umbral certificado; las de si/no y `score` se derivan a revision humana.
- Riesgo de sesgo y alucinacion no cuantificado en la informacion disponible; al ser un modelo de decision, el riesgo se traslada a decisiones erroneas con alta confianza.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a terminos adicionales de Google que deben verificarse.
- El modelo tiene muy poca traccion (27 descargas, 1 like) y fue creado en noviembre de 2026; no hay validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-mini
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version preview: https://huggingface.co/Remek/basal-omni-2.0-mini-preview
- Version nano: https://huggingface.co/Remek/basal-omni-2.0-nano
- Version max: https://huggingface.co/Remek/basal-omni-2.0-max
- Motor de inferencia basal: https://github.com/rkinas/basal
- Sitio web: https://basal.si5.pl/
