# Remek/basal-omni-2.0-mini

## Resumen

basal-omni-2.0-mini es un modelo de decisión tipada desarrollado por Remek, construido como ajuste fino de google/gemma-4-E4B-it. A diferencia de un modelo generativo convencional, no redacta respuestas: lee un estado (un mensaje, un documento, pasajes recuperados, una traza de agente o una página web en JSON) y responde a una pregunta tipada (`choice`, sí/no `noul`, `score`, y en el motor basal también `multi`, `act` y `tool`) devolviendo una probabilidad calibrada por cada opción permitida en un único forward pass, sin generar texto.

El modelo cuenta con 7.941.100.874 parámetros según los metadatos del Hub y un tamaño de repositorio de 15,9 GB. Está orientado a polaco e inglés y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que sustituye a basal-omni-2.0-mini-preview con mejoras medidas en su benchmark interno Werdykt 2.0 (0,822 frente a 0,811, con intervalo del 95 % de +0,4 a +1,8 puntos sobre los mismos 5.000 ítems emparejados) y ofrece cobertura certificada a distintos umbrales de error, lo que permite automatizar decisiones con garantías estadísticas explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E4B-it); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los resultados publicados se midieron en bf16) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se presenta como un ajuste fino orientado a decisión tipada en lugar de generación libre. La model card no detalla la arquitectura interna más allá de la familia Gemma 4, ni el número de tokens de entrenamiento, la composición del dataset o el uso de RLHF/DPO; estos datos figuran como no disponibles.

La innovación técnica destacable es el paradigma de salida: en lugar de generar texto, el modelo produce una distribución de probabilidad calibrada sobre un conjunto cerrado de opciones en un solo forward pass. Esto garantiza que la respuesta nunca caiga fuera de las opciones proporcionadas y que la probabilidad asociada indique el grado de confianza. El modelo se sirve con el motor basal 3.0.2 (build 1bd1bba2), que aplica umbrales por tipo de pregunta desde un fichero `CALIBRATION.json` incluido en la release, y admite lectura en dos direcciones ("two-way reading") con la misma API que basal-omni-1.0 y la versión preview. El modo de servicio por defecto en Hopper es `--mode fast`, frente al `--mode eager` empleado en la release del preview.

## Capacidades

- Decisión tipada con probabilidad calibrada por opción: preguntas `choice`, sí/no (`noul`) y `score`; en el motor basal también `multi`, `act` y `tool`.
- Clasificación y enrutamiento (routing) sobre estados estructurados o texto.
- Evaluación tipo juez (judge) y abstención explícita (abstain) cuando la confianza no alcanza el umbral.
- Procesamiento de documentos reales, documentos largos, contratos y reglas.
- Recuperación y verificación sobre pasajes recuperados (retrieval, RAGTruth, TabFact).
- Soporte de trazas de agente y páginas web en formato JSON como entrada de estado.
- Capacidades multilingües limitadas a polaco e inglés.
- Salida determinista respecto al conjunto de opciones: la respuesta nunca queda fuera de las opciones dadas.
- Calibración por tipo de pregunta mediante umbrales certificados en `CALIBRATION.json`.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario como estado y devuelve la probabilidad de cada departamento o cola permitida; con el umbral al 5 % de error, la categoría routing alcanza 0,986 en Werdykt 2.0, lo que permite automatizar la mayoría de derivaciones.
- Verificación de respuestas en pipelines RAG: dado un pasaje recuperado y una afirmación, el modelo responde sí/no con probabilidad calibrada; en RAGTruth obtiene 0,817 frente a 0,780 del preview, adecuado para filtrar alucinaciones antes de mostrar la respuesta.
- Filtrado automático de documentos contractuales: con ContractNLI obtiene 0,777, útil para clasificar cláusulas y decidir qué casos requieren revisión humana según el umbral de confianza.
- Evaluación automática de salidas de otros modelos (judge): en JudgeBench obtiene 0,607 y en la categoría judge de Werdykt 0,878, lo que permite usarlo como juez binario o de elección en pipelines de evaluación continua.
- Análisis de sentimiento financiero en inglés: FinancialPhraseBank alcanza 0,953, adecuado para clasificar titulares y comunicados en sistemas de monitorización de mercado.
- Control de agentes multi-paso: el tipo de pregunta `act` y `tool` permite seleccionar la siguiente acción o herramienta con probabilidad calibrada; la categoría action obtiene 0,886 en Werdykt 2.0.
- Abstención controlada en producción: con cobertura del 88,5 % al 5 % de error observado (3,8 %) y del 41,7 % al 1 % (0,36 % de error), el modelo puede decidir automáticamente solo los casos de alta confianza y escalar el resto a una persona.
- Puntuación y ranking de candidatos: el tipo `score` (0,814 en Werdykt) sirve para ordenar opciones en tareas de selección o priorización.

## Benchmarks y rendimiento

Resultados medidos con el motor basal 3.0.2 (build 1bd1bba2), bf16, `--mode fast` en una NVIDIA H100 (Werdykt 2.0 medido en una NVIDIA RTX PRO 6000 Blackwell Max-Q), una ordenación de opciones y el `CALIBRATION.json` de la release. La columna preview corresponde a la release del preview con basal 2.8.0 y `--mode eager`.

| Benchmark | basal-omni-2.0-mini | 2.0-mini-preview |
|---|---|---|
| Werdykt 2.0, macro (PL + EN, 10 categorías × 2 idiomas, 5.000 ítems) | 0,822 (IC 95 %: 0,812–0,831) | 0,811 |
| Werdykt 2.0, polaco / inglés | 0,819 / 0,825 | 0,807 / 0,814 |
| Decisiones PL (test retenido, 7.081 ítems) | 0,961 | 0,951 |
| PL general (conocimiento, exámenes, lectura; 3.079 ítems) | 0,753 | 0,767 |
| PL-Real (300 documentos polacos reales) | 0,970 | 0,960 |
| Panel externo EN (10 tareas públicas, 3.842 ítems) | 0,819 | 0,811 |
| Test de corpus EN (1.479 ítems) | 0,720 | 0,692 |
| Cobertura al 1 % de error | 41,7 % con 0,36 % de error observado | 58,3 % con 0,58 % |
| Cobertura al 5 % de error | 88,5 % con 3,8 % de error observado | 87,8 % con 4,0 % |

Werdykt 2.0 por categoría (500 ítems cada una, 250 PL y 250 EN; una diferencia de 2 puntos en una categoría está dentro del ruido):

| Categoría | basal-omni-2.0-mini | 2.0-mini-preview |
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

Panel externo en inglés por tarea:

| Tarea | Ítems | basal-omni-2.0-mini | 2.0-mini-preview |
|---|---|---|---|
| FinancialPhraseBank | 300 | 0,953 | 0,957 |
| Belebele (inglés) | 300 | 0,947 | 0,940 |
| WinoGrande | 300 | 0,907 | 0,907 |
| BIG-Bench Hard | 540 | 0,852 | 0,811 |
| TabFact | 300 | 0,843 | 0,830 |
| Circa | 300 | 0,843 | 0,837 |
| RAGTruth | 300 | 0,817 | 0,780 |
| ContractNLI | 300 | 0,777 | 0,777 |
| TruthfulQA (binario) | 902 | 0,647 | 0,649 |
| JudgeBench | 300 | 0,607 | 0,627 |
| Media de las diez tareas | 3.842 | 0,819 | 0,811 |

Cobertura por tipo de pregunta (8.560 decisiones retenidas de PL y EN, con los umbrales del `CALIBRATION.json` de la release): al 1 % de error solo las preguntas `choice` tienen umbral certificado (77,0 % decididas con 0,36 % de error), mientras que sí/no y `score` se derivan a una persona; al 5 %, `choice` 95,1 % con 3,9 %, sí/no 91,2 % con 4,0 % y `score` 40,0 % con 0,3 %.

## Requisitos de hardware

- Los resultados publicados se midieron en bf16 sobre una NVIDIA H100 y, para Werdykt 2.0, sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q.
- El repositorio ocupa 15,9 GB y los pesos completos suman 7.941.100.874 parámetros; en bf16 el peso ronda los 15,9 GB, por lo que la inferencia requiere una GPU con al menos esa capacidad de memoria más el margen de activaciones y contexto. No se publican cifras de VRAM específicas para otras cuantizaciones.
- No se dispone de datos sobre ejecución en GPU de consumo (RTX 4090, etc.) en la información proporcionada.
- El despliegue previsto es mediante el motor basal (versión 3.0.2, build 1bd1bba2), que aplica `CALIBRATION.json` y los umbrales por tipo de pregunta; no se documentan opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa sobre los mismos 5.000 ítems ocultos de Werdykt 2.0 (PL y EN), con el mismo cliente y la misma puntuación, sirviendo cada modelo con el servidor de su fabricante. La columna de ventaja es la diferencia emparejada de basal-omni-2.0-mini sobre los mismos ítems, en puntos, con intervalo bootstrap del 95 %.

| Modelo | Werdykt 2.0 [IC 95 %] | Polaco / Inglés | Ventaja de basal-omni-2.0-mini |
|---|---|---|---|
| basal-omni-2.0-mini | 0,822 [0,812–0,831] | 0,819 / 0,825 | – |
| basal-omni-2.0-mini-preview | 0,811 [0,801–0,821] | 0,807 / 0,814 | +1,1 puntos (IC 95 %: +0,4 a +1,8) |

La información disponible se interrumpe en esa fila y no incluye el resto de modelos de la comparativa (presumiblemente otros modelos de decisión tipada de 4B). La model card menciona como hermanos de la familia basal-omni-2.0-nano (Gemma 4 E2B) y basal-omni-2.0-max (Gemma 4 12B), pero no se aportan sus resultados en la información disponible.

## Limitaciones y advertencias

- El modelo no es generativo: solo responde a preguntas tipadas sobre un estado y devuelve probabilidades sobre opciones cerradas; no sirve para redacción libre ni conversación abierta.
- Rendimiento bajo en la categoría rules de Werdykt 2.0 (0,406) y en long documents (0,698), lo que desaconseja su uso sin supervisión en tareas de razonamiento normativo o documentos muy extensos.
- TruthfulQA binario (0,647) y JudgeBench (0,607) son los puntos más débiles del panel externo en inglés; el juicio automático de calidad debe tratarse con cautela.
- PL general (conocimiento, exámenes, lectura) empeora respecto al preview: 0,753 frente a 0,767.
- La cobertura al 1 % de error es del 41,7 % (frente al 58,3 % del preview), por lo que un umbral estricto deriva una proporción mayor de decisiones a revisión humana.
- Solo se soportan polaco e inglés; no hay datos sobre otros idiomas.
- La calibración depende de servir el modelo con el motor basal y el `CALIBRATION.json` de la release; otros entornos de inferencia pueden invalidar las garantías de cobertura y error.
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero el modelo base google/gemma-4-E4B-it debe verificarse por separado para usos concretos.
- Riesgo de alucinación: al emitir probabilidades sobre opciones cerradas, el riesgo se traslada a una sobreconfianza en opciones incorrectas; los umbrales de cobertura están diseñados precisamente para mitigarlo.
- Sesgos conocidos: no se documentan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-mini
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión preview: https://huggingface.co/Remek/basal-omni-2.0-mini-preview
- Hermano nano (Gemma 4 E2B): https://huggingface.co/Remek/basal-omni-2.0-nano
- Hermano max (Gemma 4 12B): https://huggingface.co/Remek/basal-omni-2.0-max
- Motor de inferencia basal en GitHub: https://github.com/rkinas/basal
- Sitio web del proyecto: https://basal.si5.pl/
