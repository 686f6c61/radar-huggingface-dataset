# xkiwilabs/decisivelm-26b-a4b-general

## Resumen

DecisiveLM 26B A4B general head 0.1 (preview) es un cabezal de decisión (decision head) desarrollado por xkiwilabs sobre el modelo base google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos (MoE) que activa aproximadamente 4.000 millones de sus 26.000 millones de parámetros por token. El cabezal añade unos 12 millones de parámetros entrenados (adaptadores LoRA, embeddings para tres tokens reservados y una red scorer) sobre el modelo base, cuyos pesos restantes no se reentrenan. Resuelve un problema concreto: dada una situación (texto, JSON o una foto con texto) y un conjunto de preguntas tipadas, devuelve una distribución de probabilidad sobre las opciones en un único forward pass, sin generar texto.

El modelo se enmarca en la librería decisivelm y se distribuye bajo licencia Apache-2.0, con soporte únicamente para inglés. Es relevante porque aborda la clasificación y la calibración de decisiones como tarea de primera clase, con tipos de pregunta definidos (Choice, Score, Noul), independencia entre preguntas y opciones, y una reproducibilidad exacta declarada. Se presenta como una alternativa de mayor precisión que el cabezal E4B del mismo autor, a costa de un mayor coste computacional: aproximadamente 0,47 s por petición frente a 0,10 s.

Se trata de una versión preview que no supera cinco criterios de publicación declarados por el autor, y que rinde peor que el modelo base sin cabezal (P0) en cuatro de siete benchmarks públicos y en dos tareas de valoración. La documentación recomienda calibrar antes de fijar umbrales de revisión y, si se dispone de una GPU de 24 GB o se necesita velocidad, usar el cabezal E4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B A4B) con cabezal de decisión (LoRA, embeddings de tokens reservados y red scorer) |
| Parametros totales | 26B en el modelo base; cabezal de ~12M parámetros entrenados |
| Parametros activos | ~4B por token (modelo base MoE) |
| Longitud de contexto | 8.192 tokens de entrada (estados más largos se recortan por cabeza y cola) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repo figura con 0.0 GB; se requiere el modelo base en la revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |

## Arquitectura y entrenamiento

El modelo combina el backbone Gemma 4 26B A4B, un transformer de mezcla de expertos que activa unos 4B de parámetros por token, con un cabezal de decisión de aproximadamente 12M parámetros entrenados. El cabezal está compuesto por adaptadores LoRA, embeddings para tres tokens reservados y una red scorer. Los pesos del modelo base no se reentrenan; el cabezal se usa junto a ellos. La computación se realiza siempre en bf16 para los pesos y float32 para el cálculo.

El entrenamiento del cabezal se hizo sobre los mismos datos que el cabezal E4B (las mismas filas de General v5c) y se evaluó sobre los mismos ítems de test, lo que permite una comparación ítem por ítem entre ambos. Parte de los datos de entrenamiento fueron etiquetados por el propio Gemma 4 26B A4B sin cabezal (P0). No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo RLHF o DPO. La innovación destacable es el diseño de independencia: cada pregunta y cada opción se puntúa por separado, de modo que añadir o quitar preguntas o reordenar opciones no altera las demás respuestas (en el cabezal publicado, estos cambios no mueven ninguna probabilidad más de 0,011) y una petición idéntica se reproduce exactamente.

## Capacidades

- Clasificación y decisión tipada: responde preguntas de tipo Choice (2–255 opciones no ordenadas), Score (2–10 niveles ordenados) y Noul (probabilidad de que una afirmación sea cierta).
- Salida probabilística: devuelve una probabilidad por opción o nivel, la opción elegida o el nivel esperado, y una confianza; para Noul, una única probabilidad.
- Procesamiento de estados multimodales: acepta texto o JSON de hasta 8.192 tokens y, opcionalmente, una foto con texto. No admite audio, ya que el backbone 26B A4B no tiene entrada de audio.
- Respuesta en un único forward pass: no genera texto, lo que reduce la latencia frente a esquemas de prompting generativo.
- Independencia entre preguntas y opciones: el diseño garantiza que añadir, quitar o reordenar preguntas y opciones no cambia las demás respuestas.
- Reproducibilidad exacta: una petición idéntica produce el mismo resultado.
- Calibración configurable: incluye factores de temperatura para Choice y Score que pueden ajustarse con datos etiquetados de la tarea.
- No dispone de tool calling, function calling, capacidades de agente, modo thinking, visión general (solo foto con texto) ni audio.

## Casos de uso

- Moderación de contenido con umbral de revisión: el modelo puntúa cada elemento con una probabilidad y una confianza, lo que permite priorizar la revisión humana de los casos menos seguros; requiere calibrar el factor de nueva tarea con unos 100 ítems etiquetados antes de fijar el umbral.
- Encuestas y valoraciones subjetivas: con preguntas de tipo Score (2–10 niveles) puede asignar niveles esperados y distribuciones de probabilidad, útil para agregar respuestas de anotadores o estimar el consenso de una valoración.
- Clasificación de intenciones en asistentes conversacionales: dado un estado en texto o JSON, responde preguntas de tipo Choice sobre la intención del usuario; adecuado cuando se necesita una decisión rápida y reproducible en un solo paso, aunque limitado al inglés y con menor precisión en idiomas no entrenados.
- Extracción de decisiones sobre documentos estructurados: al aceptar JSON de hasta 8.192 tokens, puede responder preguntas tipadas sobre contratos o formularios (por ejemplo, en el estilo de CUAD) sin generar texto libre.
- Verificación de afirmaciones: la pregunta de tipo Noul devuelve la probabilidad de que una afirmación sea cierta, aplicable a pipelines de fact-checking o de control de calidad de datos.
- Enrutamiento y triaje en pipelines: al ser determinista y reproducible, puede usarse como clasificador de decisiones en un paso intermedio de un pipeline, con la ventaja de que reordenar opciones no altera el resto de respuestas.
- Análisis de imágenes con texto: si se dispone de una foto con texto, el modelo puede incorporarla al estado para responder preguntas de clasificación, aunque sin capacidades generales de visión.

## Benchmarks y rendimiento

Los datos disponibles comparan el cabezal con el modelo base sin cabezal (P0) y con el cabezal E4B. No se detallan resultados de MMLU, HumanEval o GSM8K.

| Tarea / medida | DecisiveLM 26B A4B | Referencia | Nota |
|---|---|---|---|
| MASSIVE (intenciones en idiomas no entrenados) | 68,0% | P0: 73,1% | Peor que P0 |
| CUAD | 0,961 | E4B: 0,947 | Diferencia dentro de la variabilidad entre ejecuciones |
| MASSIVE (frente a E4B) | 0,680 | E4B: 0,672 | Diferencia dentro de la variabilidad entre ejecuciones |
| Encuesta de discurso de odio (ρ de Spearman con acuerdo entre anotadores) | 0,177 | P0: 0,162; E4B: 0,078 | Mejor guía de ordenación |
| Revisión del 20% menos confiado (detección de errores) | 23,4% | P0: 26,7% | Peor que P0 |
| Peor grupo de HelpSteer3 (ρ) | −0,038 | P0: −0,011 | Ambos cerca del azar |
| Brier tras calibrar con 100 ítems (encuesta de odio) | 0,6403 | Antes: 0,6399 | Ligeramente peor |
| Latencia por petición | ~0,47 s | E4B: ~0,10 s | GPU con ~72 GiB libres |

En cuatro de cinco conjuntos de desarrollo retenidos es mejor guía que P0, y sus errores de valoración son menores en las dos tareas de valoración del suite. Es menos preciso que P0 en cuatro de siete benchmarks públicos y en dos conjuntos de valoración (toxicidad de Wikipedia y Humicroedit). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 26B parámetros, por lo que en bf16 requeriría del orden de 52 GB solo para los pesos, más el cabezal y el estado de activaciones.
- GPU recomendadas: el autor reporta mediciones en una GPU con aproximadamente 72 GiB libres; para el modelo base de 26B en bf16 se necesitan GPUs de gama alta (A100 80 GB, H100 80 GB o similares).
- GPU de consumo: el autor recomienda usar el cabezal E4B si se dispone de una GPU de 24 GB; el 26B A4B no cabe en GPUs de consumo de 24 GB en bf16.
- Opciones de despliegue: no se detallan en la información disponible; el modelo se distribuye a través de la librería decisivelm y requiere el modelo base en la revisión indicada.
- Latencia y throughput: aproximadamente 0,47 s por petición en una GPU con ~72 GiB libres, frente a 0,10 s del cabezal E4B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DecisiveLM 26B A4B general head 0.1 | 26B (MoE, ~4B activos) + ~12M de cabezal | 8.192 tokens | Apache-2.0 | Hugging Face (preview) | Más preciso que E4B en la medida principal de cada tarea del suite; más lento (~0,47 s) |
| DecisiveLM E4B head | no disponible | no disponible | no disponible | Repositorio del autor | Más rápido (~0,10 s) y apto para GPU de 24 GB; peor en la medida principal de cada tarea |
| Gemma 4 26B A4B sin cabezal (P0) | 26B (MoE, ~4B activos) | no disponible | no disponible en la información | Hugging Face | Mejor en cuatro de siete benchmarks públicos y en dos tareas de valoración; peor calibración en la encuesta de odio |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una versión preview que falla cinco criterios de publicación declarados por el autor, publicada con esos fallos explicitados.
- Menor precisión que P0 en intenciones de diez idiomas no entrenados (68,0% frente a 73,1%), en cuatro de siete benchmarks públicos y en dos conjuntos de valoración (toxicidad de Wikipedia y Humicroedit).
- En la encuesta de discurso de odio, su confianza ordena mejor las respuestas por acuerdo entre anotadores, pero la revisión del 20% menos confiado detecta menos errores (23,4% frente a 26,7%); en el peor de 44 grupos, la confianza va en contra del acuerdo entre anotadores (ρ −0,205 frente a −0,175).
- En Humicroedit valora los titulares editados como más graciosos de lo que los humanos consideran, y es peor que P0 en precisión y en preparación para revisión.
- La calibración con 100 ítems de la encuesta de odio deja el Brier ligeramente peor (0,6403 frente a 0,6399); es necesario calibrar antes de fijar umbrales de revisión, y con unos 100 ítems etiquetados el error de calibración esperado baja a 0,04 o menos en cada tarea del suite.
- Solo soporta inglés; no admite audio; la visión se limita a fotos con texto.
- El contexto de entrada está limitado a 8.192 tokens, con recorte por cabeza y cola en estados más largos.
- Requiere el modelo base en una revisión concreta y no cabe en GPUs de consumo de 24 GB; es más lento y grande que el cabezal E4B.
- Riesgo de alucinación: no se documenta explícitamente en la información disponible, aunque al no generar texto el riesgo se concentra en la asignación de probabilidades.
- Sesgos conocidos: no se documentan explícitamente en la información disponible.

## Enlaces

- [Hugging Face: xkiwilabs/decisivelm-26b-a4b-general](https://huggingface.co/xkiwilabs/decisivelm-26b-a4b-general)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Repositorio del proyecto: github.com/xkiwilabs/decisive-lm](https://github.com/xkiwilabs/decisive-lm)
- [Guía de documentación](https://github.com/xkiwilabs/decisive-lm/tree/main/docs/guide)
- [Quickstart](https://github.com/xkiwilabs/decisive-lm/blob/main/docs/guide/03-quickstart.md)
- [Guía de calibración (§10.6)](https://github.com/xkiwilabs/decisive-lm/blob/main/docs/guide/10-calibration.md)
- [Criterios de publicación](https://github.com/xkiwilabs/decisive-lm/blob/main/docs/RELEASE.md)
- [Model card del cabezal E4B](https://github.com/xkiwilabs/decisive-lm/blob/main/docs/model-card.md)
