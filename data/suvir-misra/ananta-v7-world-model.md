# Suvir-Misra/ANANTA-V7-World-Model

## Resumen

ANANTA-V7 es un sistema neuro-simbólico de razonamiento verificado que combina un LLM congelado con un ejecutivo simbólico basado en ontologías, lógica de primer orden de tres valores (Z3) y MaxSAT. Lo desarrolla Suvir Misra (GnosticAI Labs) y se publica bajo licencia CC-BY-4.0 en el repositorio `Suvir-Misra/ANANTA-V7-World-Model`. El problema que aborda es la pérdida de consistencia lógica de los LLM en cadenas relacionales largas, la tendencia a responder cuando una afirmación es indecidible y la contaminación de las premisas explícitas por parte de los priors de preentrenamiento.

La propuesta de V7 es "training-free": el LLM solo se usa como traductor a estados de mundo tipados con enlaces a la fuente, y un ejecutivo simbólico con soporte ontológico los valida, repara y completa antes de que los motores de inferencia calculen la respuesta. No hay red neuronal entrenada como tal; el repositorio contiene priors estadísticos estimados en splits de entrenamiento, políticas ajustadas en desarrollo y checkpoints de la versión previa V4 (14,03 M de parámetros `float32` por checkpoint).

Su relevancia actual reside en que demuestra mejoras consistentes sobre chain-of-thought en nueve benchmarks públicos (945 pares de test): +29,9 pp con `llama3.1:8b` (81,6% frente a 51,6%) y +13,8 pp con `qwen3.5:9b` (87,9% frente a 74,2%), sin caer por debajo de CoT en ninguno de los nueve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: LLM congelado como traductor + ejecutivo ontologico sobre Z3 (FOL de tres valores) y MaxSAT |
| Parametros totales | No disponible para V7 (sin red neuronal propia); 14.030.701 parametros en checkpoints V4 (`float32`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`checkpoint.pt` con `weights_only=True`, `pytorch_model.bin`, `*.pt`), JSON (`config.json`, tablas de priors) y PDF/DOCX del paper |

## Arquitectura y entrenamiento

ANANTA-V7 no entrena el LLM subyacente: lo congela y lo emplea exclusivamente como componente de traduccion de lenguaje natural a un estado de mundo tipado y con enlaces a la fuente. Sobre ese estado actua un ejecutivo con soporte ontologico que incorpora un motor Z3 de primer orden de tres valores con reparacion mediante unsat-core, seleccion MaxSAT de hechos mutuamente consistentes con verificacion si/no de los hechos en disputa, comprobaciones de direccion y priors aprendidos solo en splits de entrenamiento. Además incluye motores exactos para razonamiento espacial y contrafactual, y una politica de respuesta ajustada en datos de desarrollo y congelada antes del test.

Los componentes "aprendidos" son estadisticos y estan exportados como tablas: un prior espacial de StepGame (422 plantillas de frase y Naive Bayes multinomial sobre 1.028 caracteristicas n-grama, con 99,98% de acierto en held-out a confianza >= 0,9), un lexico nombre-genero de CLUTRR (112 nombres) y una tabla de composicion de parentesco (62 reglas), y un clasificador Naive Bayes multinomial de tipo de consulta causal de CLadder (10 clases, 2.348 caracteristicas). Los datos de evaluacion provienen de nueve conjuntos publicos: ProofWriter, CLUTRR v1, CLadder, ProverQA, FOLIO, ProntoQA, BBH (LogicaDeduction), StepGame y CounterBench.

En la version anterior, ANANTA-V4, si existia una red neuronal diferenciable de 14,03 M de parametros con modulos `WorldSimulationNetwork`, `Box2ELSpace`, `UniversalOntologicalNetwork`, `CoreIntelligenceNetwork`, `ParametricKnowledgeNetwork` y `NeuralAgentFormationNetwork`; esos checkpoints se distribuyen convertidos pero no forman parte del pipeline V7.

## Capacidades

- Deduccion logica de primer orden con motores exactos (Z3) y deteccion de indecidibilidad en tres valores.
- Razonamiento relacional de cadenas largas (CLUTRR, k = 2-10) y razonamiento de parentesco por composicion de reglas.
- Razonamiento causal: clasificacion del tipo de consulta causal y motores contrafactuales exactos.
- Razonamiento espacial de trayectorias (StepGame, k = 1-10) con prior de frases espaciales.
- Reparacion de estados inconsistentes mediante unsat-core y seleccion MaxSAT de subconjuntos de hechos consistentes.
- Verificacion si/no de hechos en disputa y politica de respuesta calibrada que evita responder cuando el resultado es indecidible.
- Razonamiento multi-paso con simulacion de mundo y auditoria de los estados intermedios.
- Soporte de tool calling / function calling: no disponible (el LLM se usa solo como traductor, no como agente con herramientas).
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Auditar razonamientos de LLM en produccion: insertar el ejecutivo entre el LLM y la respuesta final para rechazar conclusiones no derivables de las premisas, gracias a la comprobacion Z3 y al estado de tres valores.
- Sistemas expertos de dominio regulado (legal, seguros, finanzas): traducir la consulta a hechos tipados con enlaces a la fuente y exigir una derivacion formal antes de emitir una decision.
- Razonamiento causal en analisis de datos: usar el clasificador de tipo de consulta de CLadder para distinguir preguntas asociacionales, interventionales y contrafactuales antes de aplicar el motor correspondiente.
- Razonamiento espacial en robotica y logistica: el prior de StepGame y los motores espaciales permiten resolver relaciones direccionales a partir de descripciones textuales de trayectorias.
- Extraccion de relaciones de parentesco o grafo social: la tabla de composicion de parentesco permite resolver consultas de parentesco transitivo sobre textos narrativos.
- Generacion de pruebas formales y verificacion de acuerdo con una ontologia: los checkpoints V4 con OWL Verdict Accuracy del 99,22% y 100,00% sirven para validar axiomas ontologicos.
- Evaluacion comparativa de LLM: usar ANANTA-V7 como capa de post-proceso para medir cuanto del error de un modelo se debe a la logica frente a la traduccion del lenguaje.

## Benchmarks y rendimiento

Evaluacion emparejada sobre 945 items de test, con llama3.1:8b y qwen3.5:9b como LLM congelados:

| Benchmark | n | llama3.1:8b CoT | llama3.1:8b V7 | Δ pp | qwen3.5:9b CoT | qwen3.5:9b V7 | Δ pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| ProofWriter (prof. 5) | 180 | 49,4% | 98,3% | +48,9 | 85,6% | 100,0% | +14,4 |
| CLUTRR (k = 2–10) | 135 | 37,8% | 67,4% | +29,6 | 57,0% | 74,1% | +17,0 |
| CLadder | 150 | 60,0% | 90,0% | +30,0 | 78,0% | 90,7% | +12,7 |
| ProverQA (hard) | 80 | 41,2% | 48,8% | +7,5 | 57,5% | 60,0% | +2,5 |
| FOLIO | 80 | 55,0% | 58,8% | +3,8 | 81,2% | 81,2% | 0,0 |
| ProntoQA | 80 | 91,2% | 100,0% | +8,8 | 100,0% | 100,0% | 0,0 |
| LogicalDeduction (5/7 obj.) | 80 | 52,5% | 68,8% | +16,2 | 92,5% | 92,5% | 0,0 |
| StepGame (k = 1–10) | 80 | 22,5% | 93,8% | +71,2 | no disponible | no disponible | no disponible |

Global con llama3.1:8b: 81,6% frente a 51,6% (+29,9 pp, IC 95% [+26,3, +33,4], p < 0,001). Global con qwen3.5:9b: 87,9% frente a 74,2% (+13,8 pp, IC 95% [+11,0, +16,6], p < 0,001). Los resultados de las filas de StepGame para qwen3.5:9b y la fila final de las nueve pruebas no estan completos en la informacion disponible.

Checkpoints V4 (14,03 M de parametros):

| Checkpoint | Parametros | Overall Acc | Abstract Acc | World-Sim Acc | OWL Verdict Acc |
|---|---:|---:|---:|---:|---:|
| ananta_v4_specialized | 14.030.701 | 90,36% | 85,55% | 96,09% | 63,28% |
| ananta_v4_onto | 14.030.701 | 89,71% | 84,57% | 95,31% | 99,22% |
| ananta_v4_base | 14.030.701 | 86,98% | 81,05% | 94,53% | 100,00% |

## Requisitos de hardware

- Tarjeta grafica: no aplica para V7. El unico coste de inferencia neuronal es el del LLM congelado que se le pase como traductor (llama3.1:8b o qwen3.5:9b en los experimentos publicados).
- VRAM estimada: no disponible en la informacion del repositorio; depende del LLM subyacente. Un modelo de 8-9B en precision completa ronda las 16-18 GB, y en cuantizacion de 4 bits puede operar en tarjetas consumer de 8-12 GB (estimacion basada en el tamano del LLM de referencia, no en datos del autor).
- Componentes simbolicos (Z3, MaxSAT, tablas de priors): ejecutables en CPU; el repositorio ocupa 0,2 GB.
- Checkpoints V4 (14 M de parametros, `float32`): aproximadamente 56 MB por checkpoint, cargables en CPU.
- Opciones de despliegue: no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; los checkpoint se cargan con `torch.load(..., map_location="cpu", weights_only=True)`. El repositorio distribuye solo pesos, checkpoints, priors y el paper, sin codigo fuente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANANTA-V7 | Sin red propia; 14,03 M en checkpoints V4 | No disponible | 81,6% (llama3.1:8b) y 87,9% (qwen3.5:9b) en 9 benchmarks | CC-BY-4.0 | Hugging Face (pesos y paper) |
| Chain of thought con llama3.1:8b | 8B | No disponible | 51,6% | Licencia del modelo base | Publico |
| Chain of thought con qwen3.5:9b (thinking) | 9B | No disponible | 74,2% | Licencia del modelo base | Publico |

No se dispone de otras alternativas neuro-simbolicas comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no distribuye codigo fuente, solo pesos, tablas de priors, resumenes de evaluacion y el paper; sin codigo, integrar el ejecutivo V7 en produccion exige reimplementarlo a partir del documento.
- ANANTA-V7 no tiene red neuronal entrenada propia: los "aprendidos" son priors estadisticos estimados en splits de entrenamiento, por lo que la calidad depende del dominio de esas tablas (StepGame, CLUTRR y CLadder).
- Solo funciona en ingles y esta evaluado exclusivamente en nueve benchmarks de logica y razonamiento; no hay evidencia publicada en tareas generativas, vision, codigo o dialogos abiertos.
- Uso comercial permitido por CC-BY-4.0, pero con atribucion obligatoria al autor; no hay aviso de patentes ni de restricciones adicionales en la informacion disponible.
- Los resultados dependen del LLM traductor: con qwen3.5:9b la mejora media es de +13,8 pp frente a +29,9 pp con llama3.1:8b, y en tres benchmarks (FOLIO, ProntoQA, LogicalDeduction) el delta es nulo o casi nulo.
- Riesgo de alucinacion en la fase de traduccion: si el LLM convierte una premisa erroneamente, el ejecutivo puede producir una derivacion formalmente valida sobre hechos falsos; el autor mitiga con estados tipados con enlaces a la fuente, pero no se reportan metricas de traductibilidad.
- Los resultados de pares en StepGame para qwen3.5:9b y el resumen completo no estan en la informacion disponible.
- La busqueda web no devolvio resultados relacionados con el modelo; solo aparecio un producto de iluminacion LED ajeno al tema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Suvir-Misra/ANANTA-V7-World-Model
- Paper (en el repositorio): `paper/ANANTA_V7_Research_Paper.pdf`, `paper/ANANTA_V7_arxiv_main.pdf`
- No se han encontrado enlaces adicionales (repo de codigo, demo, blog o pagina arXiv independiente) en la busqueda web realizada.
