# Remek/basal-omni-2.0-mini

## Resumen

basal-omni-2.0-mini es un modelo de decisiones tipadas desarrollado por Remek, construido como fine-tuning de google/gemma-4-E4B-it. En lugar de generar texto libre, el modelo lee un estado (un mensaje, un documento, pasajes recuperados, una traza de agente o una pagina web en JSON) y responde a una pregunta tipada sobre el: eleccion multiple (`choice`), si/no (`noul`), puntuacion (`score`) y, en el motor basal, `multi`, `act` y `tool`. La salida es una probabilidad calibrada por cada respuesta permitida, obtenida en un unico forward pass sin generacion de texto.

El modelo forma parte de la familia basal-omni 2.0, junto a basal-omni-2.0-nano (Gemma 4 E2B) y basal-omni-2.0-max (Gemma 4 12B), y sustituye a basal-omni-2.0-mini-preview. Su relevancia radica en que la respuesta nunca cae fuera de las opciones proporcionadas y la probabilidad indica el grado de confianza, lo que permite umbrales de cobertura para automatizar decisiones con una tasa de error controlada.

Los metadatos del Hub indican 7.941.100.874 parametros de pesos completos y un tamano de repositorio de 15,9 GB. El modelo esta orientado a tareas de decision, clasificacion y calibracion en polaco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de google/gemma-4-E4B-it) |
| Parametros totales | 7.941.100.874 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor reporta evaluaciones en bf16) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 de Google, y se presenta como un fine-tuning orientado a decisiones tipadas. La innovacion principal no reside en la arquitectura base sino en la interfaz de inferencia: el modelo no genera texto, sino que produce una distribucion de probabilidad calibrada sobre un conjunto cerrado de opciones en un solo forward pass. Esto elimina el riesgo de respuestas fuera del espacio permitido y permite interpretar la salida como una medida de confianza.

El autor reporta el uso de un fichero `CALIBRATION.json` con umbrales por tipo de pregunta (`choice`, `noul`, `score`) que el servidor aplica para decidir automaticamente o derivar a una persona. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se sirve con el motor basal 3.0.2 (build 1bd1bba2), con modo `fast` por defecto en Hopper y modo `eager` en versiones anteriores.

## Capacidades

- Decision tipada con probabilidades calibradas: `choice` (eleccion multiple), `noul` (si/no), `score` (puntuacion) y, en el motor basal, `multi`, `act` y `tool`.
- Clasificacion y enrutamiento de documentos, mensajes y trazas de agente.
- Recuperacion y evaluacion de pasajes (retrieval) con respuestas restringidas a las opciones dadas.
- Evaluacion de contratos y reglas sobre documentos.
- Capacidad de abstenerse (`abstain`) cuando la confianza es insuficiente.
- Soporte de lectura en dos direcciones ("two-way reading") con la misma API que basal-omni-1.0 y el preview.
- Capacidades multilingues limitadas a polaco e ingles.
- Interfaz compatible con endpoints de Hugging Face (`endpoints_compatible`).
- El pipeline declarado en el Hub es `text-generation`, aunque la operacion descrita es de decision tipada.

## Casos de uso

- Enrutamiento de solicitudes en atencion al cliente: el modelo recibe el mensaje del usuario y un conjunto cerrado de categorias (`choice`) y devuelve la probabilidad de cada una, permitiendo derivar automaticamente las consultas con confianza alta y escalar las dudosas. El autor reporta 0,986 en la categoria routing de Werdykt 2.0.
- Filtrado de recuperacion en pipelines RAG: dado un pasaje recuperado y una pregunta, el modelo decide si el pasaje es relevante (`noul`) con probabilidad calibrada; el autor reporta 0,972 en retrieval.
- Evaluacion de contratos y clausulas: comparar clausulas de un contrato contra reglas o plantillas y emitir una decision tipada; el autor reporta 0,748 en contract y 0,777 en ContractNLI.
- Control de calidad de respuestas de agentes: evaluar trazas de agente o respuestas generadas con preguntas de tipo judge; el autor reporta 0,878 en judge y 0,607 en JudgeBench.
- Automatizacion con umbral de error controlado: usar la calibracion para decidir automaticamente solo cuando la probabilidad supera el umbral; el autor reporta 41,7% de cobertura al 1% de error (0,36% observado) y 88,5% al 5% (3,8% observado).
- Analisis de sentimiento financiero: clasificar frases financieras en categorias predefinidas; el autor reporta 0,953 en FinancialPhraseBank.
- Verificacion de afirmaciones contra tablas: decidir si una afirmacion esta respaldada por una tabla; el autor reporta 0,843 en TabFact.
- Deteccion de alucinaciones en RAG: evaluar si una respuesta generada esta respaldada por el contexto; el autor reporta 0,817 en RAGTruth.

## Benchmarks y rendimiento

Resultados reportados por el autor con el motor basal 3.0.2, bf16, en una NVIDIA H100 (`--mode fast`) y en una NVIDIA RTX PRO 6000 Blackwell Max-Q para Werdykt 2.0:

| Benchmark | basal-omni-2.0-mini | 2.0-mini-preview |
|---|---|---|
| Werdykt 2.0, macro (PL + EN, 5.000 items) | 0,822 (IC 95%: 0,812-0,831) | 0,811 |
| Werdykt 2.0, polaco / ingles | 0,819 / 0,825 | 0,807 / 0,814 |
| PL decisions (test held-out, 7.081 items) | 0,961 | 0,951 |
| PL general (conocimiento, examenes, lectura; 3.079 items) | 0,753 | 0,767 |
| PL-Real (300 documentos reales en polaco) | 0,970 | 0,960 |
| EN external panel (10 tareas, 3.842 items) | 0,819 | 0,811 |
| EN corpus test (1.479 items) | 0,720 | 0,692 |
| Cobertura al 1% de error | 41,7% a 0,36% de error observado | 58,3% a 0,58% |
| Cobertura al 5% de error | 88,5% a 3,8% de error observado | 87,8% a 4,0% |

Werdykt 2.0 por categoria (500 items cada una, 250 PL y 250 EN):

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
| Belebele (ingles) | 300 | 0,947 | 0,940 |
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

- VRAM estimada para inferencia: no disponible de forma explicita; con 7.941.100.874 parametros en bf16 se requiere aproximadamente 16 GB solo para pesos, mas overhead de activaciones y contexto.
- GPU utilizadas en las evaluaciones del autor: NVIDIA H100 y NVIDIA RTX PRO 6000 Blackwell Max-Q.
- No se indica si cabe en GPU de consumo; por tamano de pesos en bf16, una RTX 4090 (24 GB) podria alojar los pesos pero el margen para contexto y activaciones es limitado. No hay datos confirmados por el autor.
- Opciones de despliegue: el autor emplea el motor basal 3.0.2 (repositorio GitHub rkinas/basal) con modos `fast` y `eager`. El Hub declara `transformers` como libreria y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor compara el modelo con otros modelos de decision tipada de 4B sobre los mismos 5.000 items ocultos de Werdykt 2.0:

| Modelo | Werdykt 2.0 [IC 95%] | Polaco / Ingles | Ventaja de basal-omni-2.0-mini |
|---|---|---|---|
| basal-omni-2.0-mini | 0,822 [0,812-0,831] | 0,819 / 0,825 | - |
| basal-omni-2.0-mini-preview | 0,811 [0,801-0,821] | 0,807 / 0,814 | no disponible en el extracto |

No se dispone en la informacion proporcionada de resultados frente a otros modelos de decision tipada de 4B distintos de la propia familia basal-omni.

## Limitaciones y advertencias

- El rendimiento en la categoria `rules` de Werdykt 2.0 es bajo (0,406), lo que sugiere dificultades con tareas basadas en reglas.
- El rendimiento en documentos largos es limitado (0,698 en long documents).
- En tareas de juicio externo el rendimiento es modesto: 0,607 en JudgeBench y 0,647 en TruthfulQA binario.
- El rendimiento en conocimiento general en polaco empeora respecto al preview (0,753 frente a 0,767).
- La cobertura al 1% de error es de solo 41,7% y solo las preguntas de tipo `choice` tienen umbral certificado a ese nivel; las de tipo si/no y `score` se derivan a una persona.
- El modelo solo soporta polaco e ingles; no hay soporte declarado para castellano.
- El modelo no genera texto: no es adecuado para tareas de generacion libre, resumen o conversacion abierta.
- La calibracion depende del fichero `CALIBRATION.json` y del motor basal; cambiar de motor o de umbrales invalida las garantias de cobertura reportadas.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base google/gemma-4-E4B-it tiene su propia licencia que debe verificarse.
- No se dispone de informacion sobre sesgos conocidos ni sobre datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-mini
- Modelo preview: https://huggingface.co/Remek/basal-omni-2.0-mini-preview
- Modelo nano: https://huggingface.co/Remek/basal-omni-2.0-nano
- Modelo max: https://huggingface.co/Remek/basal-omni-2.0-max
- Modelo base: google/gemma-4-E4B-it
- Motor de inferencia (GitHub): https://github.com/rkinas/basal
- Web del proyecto: https://basal.si5.pl/
