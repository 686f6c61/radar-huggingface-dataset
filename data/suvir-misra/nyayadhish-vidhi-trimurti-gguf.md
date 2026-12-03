# Suvir-Misra/Nyayadhish-vidhi-trimurti-GGUF

## Resumen

Nyayadhish-vidhi-trimurti es un modelo de lenguaje especializado en derecho indio, publicado por el autor Suvir-Misra en Hugging Face bajo licencia Apache 2.0. Se presenta como un ajuste fino de la arquitectura Arcee Trinity AFMoE (128 expertos) orientado a la adjudicación judicial multiagente y a la generación de sentencias estructuradas en siete partes, cubriendo 21 dominios del ordenamiento jurídico indio (BNS, BNSS, CPC, IBC, CGST, PMLA, arbitraje, propiedad intelectual, derecho laboral, entre otros).

El modelo se distribuye en formato GGUF con cuantización Q8_0 y cuenta con 6.120.003.328 parámetros totales según los metadatos de safetensors, con un repositorio de 6,5 GB. Su propuesta diferencial es operar como un "tribunal" de cuatro subagentes (auditor de hechos y alegaciones, formulador de cuestiones, analista de estatutos y precedentes, y adjudicador final) que producen una resolución auditable con hechos, alegaciones de ambas partes, cuestiones, marco normativo, análisis y orden operativa.

Es relevante ahora por el interés creciente en modelos verticales de dominio legal y en flujos de razonamiento multiagente, aunque la información disponible es limitada: la model card no detalla el dataset de entrenamiento, los hiperparámetros ni comparaciones con modelos de referencia. Solo se declara un "scorecard" interno de 42/42 casos superados, sin metodología externa verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre Arcee Trinity AFMoE, 128 expertos |
| Parametros totales | 6.120.003.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se describe como un ajuste fino de la arquitectura Arcee Trinity AFMoE con 128 expertos, un diseño de mezcla de expertos que activa un subconjunto de parámetros por token. La model card no especifica el número de parámetros activos, la longitud de contexto nativa, la composición del dataset de entrenamiento ni el número de tokens utilizados. Tampoco se documenta si hubo etapas de RLHF, DPO o ajuste por preferencias; únicamente se indica que el ajuste se realizó "across 21 distinct Indian legal domains".

La innovación declarada no es arquitectónica sino de flujo: el modelo se presenta como un sistema de cuatro subagentes especializados que colaboran de forma secuencial (FactAndPleadingsAuditor, IssueFramer, StatutoryPrecedentAnalyst y JudicialBenchAdjudicator) para producir una sentencia con estructura fija de siete partes. No se detalla cómo se implementa este flujo a nivel de inferencia (¿prompts encadenados, herramientas, tokens especiales?) ni si el modelo fue entrenado específicamente para emitir las salidas de cada subagente. La información sobre datos de entrenamiento, tokens vistos y metodología de evaluación es insuficiente para reproducir o auditar el ajuste.

## Capacidades

- Generación de texto especializada en razonamiento jurídico del ordenamiento indio.
- Adjudicación multiagente simulada: auditoría de hechos y alegaciones, formulación de cuestiones, análisis de estatutos y precedentes, y adjudicación final.
- Generación de sentencias con estructura de siete partes (hechos, alegaciones de demandante, alegaciones de demandado, cuestiones, marco normativo, discusión razonada y orden operativa).
- Cobertura declarada de 21 dominios: arbitraje, SARFAESI/DRT, derecho civil, CPC, IBC, BNS/BNSS, aduanas, medio ambiente, factories, familia, GST, fiscalidad directa, arbitraje internacional, propiedad intelectual, laboral, NDPS, PMLA, RBI/NBFC, SEBI/SAT, torts y accidentes de tráfico, y compensación laboral.
- Cita de secciones estatutarias y precedentes del Tribunal Supremo indio según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: sí, mediante el flujo de cuatro subagentes descrito.
- Capacidades multilingües: solo inglés declarado; no se menciona hindi ni otras lenguas indias a pesar del título en sánscrito.
- Capacidades especiales: modo de "tribunal" multiagente y estructura de sentencia fija; no se mencionan visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistencia a despachos de abogados en India: el modelo puede generar borradores de sentencia o de escrito judicial con estructura de siete partes para revisión por un profesional, aprovechando su cobertura de 21 dominios y su formato de salida predecible.
- Análisis de viabilidad de recursos: dado un laudo arbitral o una orden de evaluación fiscal, el modelo puede estructurar las cuestiones de derecho y mapear secciones aplicables (por ejemplo, sección 34 de la Ley de Arbitraje o sección 148 de la Ley del Impuesto sobre la Renta) para orientar la estrategia procesal.
- Formación jurídica y simulación de audiencias: universidades y academias pueden usar el flujo de cuatro subagentes para simular un tribunal que audita hechos, formula cuestiones y emite una orden razonada, con fines docentes.
- Triaje de litigios en departamentos legales internos: clasificación y encuadre de disputas entrantes (laborales, GST, propiedad intelectual) en las categorías de las 21 materias cubiertas, con extracción de hechos no controvertidos y alegaciones rivales.
- Generación de resúmenes estructurados de expedientes: el subagente auditor puede producir una cronología procesal y un resumen de alegaciones a partir de documentos aportados, útil para revisión por abogados sénior.
- Investigación académica en NLP jurídico: como punto de partida para estudiar la calidad de la generación de sentencias estructuradas y la coherencia de flujos multiagente en dominio legal, dado su formato de salida fijo y su licencia permisiva.
- Automatización de borradores de órdenes interlocutorias: en juzgados con revisión humana obligatoria, el modelo podría proponer órdenes operativas para casos de mantenimiento (sección 144 BNSS) o de compensación por accidentes (sección 166 de la Ley de Vehículos de Motor), siempre con validación por un juez.

## Benchmarks y rendimiento

La model card declara un "scorecard" interno de 42 casos de disputa en los 21 dominios, con 42/42 sentencias de siete partes verificadas y 42/42 consensos del tribunal multiagente. No se aporta la metodología de evaluación, los criterios de verificación, el conjunto de datos ni comparaciones con otros modelos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica declarada | Resultado | Metodologia |
|---|---|---|
| Casos de disputa evaluados | 42 | No detallada |
| Sentencias de 7 partes verificadas | 42/42 (100,0 %) | No detallada |
| Consenso del tribunal multiagente | 42/42 (100,0 %) | No detallada |

## Requisitos de hardware

- VRAM estimada para inferencia: con 6,12 mil millones de parámetros en Q8_0 (aproximadamente 8 bits por peso), el archivo GGUF ronda los 6,5 GB; se necesitan al menos 7-8 GB de VRAM para cargar los pesos, más espacio para la caché KV.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4, A100 o H100 para mayor throughput; una RTX 3060 de 12 GB o una RTX 4070 de 12 GB deberían ser suficientes para Q8_0 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más de VRAM, siempre que la longitud de contexto no sea muy elevada.
- Opciones de despliegue: llama.cpp (el formato es GGUF), Ollama, LM Studio; para vLLM o TGI sería necesario convertir a safetensors o disponer de una versión no cuantizada, no disponible en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Nyayadhish-vidhi-trimurti | 6,12 mil millones | no disponible | Derecho indio, 21 dominios | Apache 2.0 | GGUF Q8_0 |
| Modelos legales generalistas en inglés (por ejemplo, adaptaciones de Llama o Mistral) | Variable | Variable | Derecho general | Variable | safetensors, GGUF |
| Modelos MoE de propósito general de tamaño similar | Variable | Variable | Generalista | Variable | safetensors, GGUF |

No se dispone de datos de benchmarks comparables publicados para este modelo, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; un modelo entrenado exclusivamente con derecho indio puede reflejar sesgos del corpus jurídico de ese país y no ser aplicable a otras jurisdicciones.
- Riesgo de alucinación: alto en un dominio donde las citas de secciones y precedentes deben ser exactas; la model card no describe mecanismos de verificación de citas ni de recuperación aumentada.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto, lo que impide evaluar su idoneidad para expedientes largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la salida del modelo no constituye asesoramiento jurídico y su uso en producción legal requiere supervisión profesional y cumplimiento de la normativa india sobre ejercicio de la abogacía.
- Caveats para producción: el "100 % de acierto" declarado corresponde a una evaluación interna sin metodología publicada; no debe interpretarse como garantía de calidad. El repositorio tiene 640 descargas y 0 "likes", lo que sugiere escasa validación comunitaria. No se documentan parámetros activos, contexto, dataset ni proceso de alineación, lo que dificulta la auditoría técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Nyayadhish-vidhi-trimurti-GGUF
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
