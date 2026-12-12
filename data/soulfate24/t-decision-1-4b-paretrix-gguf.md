# Soulfate24/T-Decision-1-4B-Paretrix-GGUF

## Resumen

T-Decision-1-4B-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo t-tech/T-Decision-1-4B, un modelo de decisión multimodal de 4.841.450.496 parámetros (aproximadamente 4,8 mil millones) desarrollado por t-tech y cuantizado por Soulfate24 mediante su suite Paretrix. El modelo no es un generador de texto generalista: está especializado en decisiones tipadas (typed decisions), clasificación, reranking y tareas de verificación sí/no sobre texto e imágenes, con una arquitectura que el autor describe como "system-one" y con atención bidireccional completa.

El repositorio publica un conjunto de cuantizaciones híbridas planificadas empíricamente (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) junto con las cuantizaciones estándar de llama.cpp (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx). La propuesta central es el compromiso entre tamaño, fidelidad respecto al BF16 y latencia: el autor reporta que Precision-42pc ocupa 3.906 MiB (2,4 veces menos que el BF16 de 9.247 MiB) manteniendo el 98,3% de respuestas idénticas al BF16 y una precisión de 86,1 en JevBench.

El modelo base declara una longitud de contexto de 262.144 tokens, licencia Apache 2.0 y soporte de ruso e inglés. Es relevante para desarrolladores que necesitan un componente de decisión ligero y calibrado (con salidas probabilísticas utilizables en umbrales) desplegable en GPU de consumo, especialmente en pipelines de agentes donde se requiere verificar, clasificar o rerankear con baja latencia (mediana de 92-111 ms en una RTX 4060 de 8 GB para las variantes recomendadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional completa (modelo de decisión "system-one"); proyector de visión incluido |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (según la model card del autor de la cuantización) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y Paretrix híbridas: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio también compatible con transformers); BF16 de referencia de 9.247 MiB |

## Arquitectura y entrenamiento

La información disponible describe el modelo base como un modelo de decisión multimodal con atención bidireccional completa ("bidirectional full attention") y un proyector de visión. La cuantización convierte el modelo a través de las etiquetas de decisión de la suite (perfil `new256-profile.json`), con 254 etiquetas leídas en el siguiente token y con el orden "false antes que true". El autor clasifica el modelo como "system-one", lo que sugiere un modo de decisión rápida (no de razonamiento extendido con cadenas de pensamiento largas), coherente con las latencias reportadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias. La model card de la cuantización tampoco detalla la innovación arquitectónica interna del modelo base más allá de la atención bidireccional y el proyector de visión. La aportación técnica destacable del repositorio es el método de cuantización Paretrix: un enfoque de cuantización empírico y consciente de las activaciones que, partiendo de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo, mide contra los logits del BF16, y planifica cada nivel mediante una mochila exacta (knapsack) y un duelo en el régimen de veredicto (contexto 4096, 8 muestras) para decidir si el plan reemplaza al campeón.

## Capacidades

- Decisiones tipadas: el modelo emite decisiones estructuradas sobre 254 etiquetas leídas en el siguiente token, con orden de preferencia "false antes que true".
- Clasificación y reranking: evaluación de opciones y ordenación de candidatos con distribuciones de probabilidad calibradas (se reportan métricas de Brier, AUROC y KL entre distribuciones de opciones).
- Verificación multimodal sí/no: tareas de imagen-texto a texto, evaluadas en JevOCRBench con 300 filas de preguntas de sí/no sobre imágenes.
- Razonamiento de un solo paso (system-one): adecuado para decisiones rápidas dentro de flujos de agentes, no para cadenas de razonamiento largas.
- Soporte multilingüe limitado a ruso e inglés.
- Integración con llama.cpp y gguf-py, lo que habilita despliegue local y en servidores con endpoints compatibles.
- Calibración de salidas: la suite reporta KL medio entre la distribución de opciones del BF16 y la del archivo cuantizado, lo que permite usar umbrales de decisión con garantías cuantificadas.

## Casos de uso

- Verificación de respuestas en pipelines de agentes: el modelo puede actuar como verificador sí/no sobre las salidas de otro modelo (por ejemplo, comprobar si una respuesta satisface una condición), con latencias de 92-111 ms por petición en una RTX 4060 y una ventana de contexto de 262.144 tokens para incluir historial largo.
- Clasificación de documentos e imágenes en producción: con 254 etiquetas tipadas y salidas calibradas, se puede integrar como clasificador de tickets, correos o capturas con umbrales ajustados por la métrica de Brier reportada.
- Reranking de candidatos en sistemas RAG: el modelo puntúa pares consulta-documento y ordena resultados; su naturaleza de decisión y su calibración lo hacen adecuado como segunda etapa de ranking tras un recuperador léxico o vectorial.
- Enrutamiento de consultas en sistemas multiagente: decidir a qué agente o herramienta derivar una petición según el tipo de tarea, usando las etiquetas tipadas y el contexto largo para incluir la conversación completa.
- Moderación y control de calidad multimodal: preguntas sí/no sobre imágenes (estilo JevOCRBench) para validar capturas, comprobar presencia de elementos o detectar contenido no deseado en flujos de revisión.
- Despliegue en el borde o en GPU de consumo: las variantes Mini-30pc (2.857 MiB) y Precision-42pc (3.906 MiB) caben en GPUs de 8 GB y permiten ejecutar el modelo junto con otros componentes en la misma máquina, con la opción de elegir el nivel de fidelidad según el presupuesto de memoria.
- Evaluación de decisiones con garantías: al publicarse la fidelidad respecto al BF16 (porcentaje de respuestas idénticas, KL de opciones, Brier y AUROC), el equipo puede seleccionar la cuantización que cumpla un contrato de calidad medido empíricamente.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (JevBench: 231 decisiones tipadas; typed-decisions: primeras 1.000 preguntas de cuatro flujos de agentes; JevOCRBench: 300 filas de pregunta visual sí/no). La columna "same" indica el porcentaje de respuestas idénticas al BF16.

| Modelo | MiB | JevBench acc · same | typed acc · same | JevOCRBench acc · AUROC · same | p50 ms |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 9247 | 86,6 · ref | 76,1 · ref | 64,7 · 0,862 · ref | 1546 |
| Q8_0 (stock) | 4919 | 86,6 · 100,0 | 76,0 · 99,1 | 65,0 · 0,862 · 99,0 | 256 |
| Fidelity-48pc | 4447 | 86,6 · 100,0 | 76,0 · 98,9 | 64,7 · 0,862 · 99,3 | 104 |
| Precision-42pc | 3906 | 86,1 · 98,3 | 75,8 · 99,1 | 64,3 · 0,861 · 99,0 | 111 |
| Q6_K-imx (stock) | 3801 | 86,6 · 99,1 | 75,4 · 98,7 | 64,7 · 0,863 · 98,7 | 124 |
| Quality-36pc | 3378 | 85,3 · 98,7 | 76,2 · 98,1 | 64,0 · 0,858 · 97,3 | 97 |
| Q5_K_M-imx (stock) | 3365 | 85,7 · 99,1 | 76,3 · 97,4 | 64,7 · 0,861 · 98,0 | 93 |
| Compact-33pc | 3119 | 85,7 · 99,1 | 76,4 · 98,1 | 65,0 · 0,860 · 98,3 | 95 |
| Mini-30pc | 2857 | 86,1 · 99,6 | 76,3 · 96,9 | 65,0 · 0,855 · 98,3 | 92 |
| IQ4_XS-imx (stock) | 2757 | 86,6 · 96,1 | 75,5 · 96,7 | 64,3 · 0,863 · 97,7 | 85 |
| Nano-27pc | 2593 | 85,7 · 97,4 | 76,0 · 96,1 | 66,0 · 0,854 · 97,3 | 90 |
| IQ3_M-imx (stock) | 2355 | 85,7 · 96,1 | 75,4 · 90,8 | 65,0 · 0,865 · 93,7 | 98 |
| Pico-24pc | 2329 | 84,4 · 95,7 | 74,5 · 95,0 | 62,7 · 0,867 · 95,3 | 88 |
| Femto-21pc | 2062 | 86,6 · 94,8 | 74,0 · 93,9 | 64,0 · 0,844 · 95,3 | 90 |

Criterios de selección publicados: dos estrellas (authentic) exige conservar el 98,5% de las respuestas del BF16 y el 99,5% de las decisivas, con KL medio de opciones ≤ 0,003 (p95 ≤ 0,015), KLD en dev ≤ 0,015 y Brier/AUROC dentro de 0,005. Una estrella (robust) exige el 97% de las respuestas y el 99% de las decisivas, precisión dentro de 1,5 puntos y Brier dentro de 0,015, AUROC dentro de 0,015, KL p95 ≤ 0,045 y KLD en dev ≤ 0,05. Las latencias p50 se midieron en una RTX 4060 de 8 GB con una petición de JevBench de una pregunta y dos slots.

## Requisitos de hardware

- VRAM estimada: desde 2.062 MiB (Femto-21pc) hasta 9.247 MiB (BF16). Las variantes recomendadas Precision-42pc (3.906 MiB) y Mini-30pc (2.857 MiB) dejan margen en GPUs de 8 GB.
- GPU de consumo: RTX 4060 de 8 GB es la referencia de medida del autor; caben todas las variantes hasta Q8_0 (4.919 MiB) y Fidelity-48pc (4.447 MiB). Una RTX 3060 de 12 GB o una RTX 4070 de 12 GB alojan el BF16 completo.
- GPU de centro de datos: A100, H100 y L40S para despliegues con concurrencia alta o para ejecutar el BF16 sin cuantizar; no se publican cifras de throughput para estas GPU.
- Opciones de despliegue: llama.cpp (build 12420 citado por el autor) y gguf-py; el repositorio declara endpoints compatibles y la librería transformers. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia: p50 de 92 ms (Mini-30pc), 111 ms (Precision-42pc) y 1.546 ms (BF16) en RTX 4060 con una petición de una pregunta y dos slots. No se publica throughput agregado ni latencia bajo concurrencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión tipada multimodales de ~4-5B) en la documentación proporcionada. La comparación más directa disponible es interna al repositorio, entre cuantizaciones del mismo modelo:

| Variante | MiB | Respuestas idénticas al BF16 (JevBench) | Precisión JevBench | Licencia |
|---|---:|---:|---:|---|
| BF16 | 9247 | referencia | 86,6 | Apache 2.0 |
| Q8_0 (stock) | 4919 | 100,0% | 86,6 | Apache 2.0 |
| Precision-42pc | 3906 | 98,3% | 86,1 | Apache 2.0 |
| Mini-30pc | 2857 | 99,6% | 86,1 | Apache 2.0 |
| IQ3_M-imx (stock) | 2355 | 96,1% | 85,7 | Apache 2.0 |

## Limitaciones y advertencias

- El modelo es un decisor, no un generador de texto general: no debe esperarse calidad de chat abierto ni de generación creativa.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se han publicado datos sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.
- Riesgo de alucinación inherente a modelos neuronales; en tareas de verificación sí/no el riesgo se traduce en falsos positivos, mitigable con umbrales calibrados y las métricas de Brier/AUROC publicadas.
- Las cifras de fidelidad y precisión provienen del autor de la cuantización y se midieron en conjuntos propios (JevBench, typed-decisions, JevOCRBench); no hay validación independiente en la información disponible.
- La latencia p50 se midió en una única RTX 4060 de 8 GB con una petición de una pregunta y dos slots; no representa cargas concurrentes.
- El contexto declarado de 262.144 tokens corresponde al modelo base; el autor indica que las medidas se hicieron en régimen de veredicto con contexto 4096, por lo que el comportamiento a contextos muy largos no está validado en las cuantizaciones.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base t-tech/T-Decision-1-4B antes de desplegar en producción.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (2026-12-08), lo que indica una publicación reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/T-Decision-1-4B-Paretrix-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
