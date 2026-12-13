# tjarvis91/Q-DocCite-50M-Sovereign

## Resumen

Q-DocCite-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros desarrollado por Thomas D. Jarvis (JE Horizon LLC) como parte de la familia de especialistas Qovaryx. Está afinado a partir del modelo base `tjarvis91/qovaryx-50m-scratch-base` y su tarea prevista es redactar respuestas con referencias a páginas o secciones a partir de texto documental suministrado. El nombre del repositorio es un identificador histórico y el checkpoint está declarado como artefacto de investigación archivado: no se ejecuta dentro de ningún instalador de escritorio en producción.

El modelo emplea una arquitectura decoder-only personalizada de 12 capas, anchura 512 y vocabulario de 32.000 tokens. No es un release estándar de Transformers: requiere importar las clases `FinanceDecoder` y `DecoderConfig` del paquete fuente `bleeding_edge.model.decoder`, que no se incluye en el repositorio, por lo que la reproducibilidad está comprometida. Su relevancia es limitada y fundamentalmente documental: ilustra un caso de especialización en citación documental a muy pequeña escala, con una evaluación interna de solo 60 filas.

La evaluación publicada registra 60/60 (media 1.000) sobre un fixture interno de retención con métrica de citación, con un intervalo de confianza binomial de Clopper-Pearson al 95% de [0.940, 1.000]. El propio autor advierte que esa muestra no establece rendimiento en entradas arbitrarias ni en flujos desplegados, y que las salidas de clasificación no constituyen señales de trading ni recomendaciones de inversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only personalizada (`FinanceDecoder`), 12 capas, anchura 512 |
| Parámetros totales | ~50M (según identificador; no se detalla recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint PyTorch `pytorch_model.pt`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`); no es `AutoModel` de Transformers |

## Arquitectura y entrenamiento

El modelo es un decoder-only de 12 capas con anchura 512 y vocabulario de 32.000 tokens, definido mediante una configuración personalizada (`DecoderConfig`) que también recoge metadatos de evaluación históricos. Se trata de un afinado (finetune) sobre el checkpoint base `qovaryx-50m-scratch-base`. El autor advierte explícitamente que el base público inicializado aleatoriamente con nombre similar es un artefacto distinto y que su vocabulario y pesos no son intercambiables con este release, por lo que debe usarse la configuración y el tokenizer de este checkpoint de forma conjunta.

No se proporciona información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El cargador histórico importa clases de un paquete fuente (`bleeding_edge.model.decoder`) que no está incluido en el repositorio, y el runtime compilado de Q-Office-Suite no sustituye a una instalación del paquete fuente.

## Capacidades

- Generación de texto orientada a redactar respuestas con referencias a páginas o secciones a partir de texto documental suministrado.
- Citación documental: asociación de afirmaciones con anclajes (página o sección) del documento fuente.
- Salidas de clasificación o texto estructurado estrecho (según la model card), sin implicación de señal de trading.
- Idioma: únicamente inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Borrador de respuestas con citas sobre documentación interna: dado un texto documental de entrada, el modelo redacta una respuesta anotando página o sección; adecuado por su especialización declarada en citación, siempre con verificación humana de cada ancla.
- Prototipado de asistentes de consulta documental en inglés: sirve como banco de pruebas de bajo coste (50M de parámetros) para validar pipelines de citación antes de escalar a modelos mayores.
- Investigación sobre atribución y anclaje de afirmaciones: útil para estudiar cómo un modelo pequeño asigna referencias a fragmentos de texto en entornos controlados.
- Generación de borradores de resúmenes con referencia de sección: en flujos internos donde el revisor humano comprueba cada cita contra el documento original.
- Experimentación académica con arquitecturas decoder-only personalizadas: como referencia de configuración (12 capas, 512 de anchura) para comparativas de eficiencia en CPU o GPU modesta.
- Evaluación de metodologías de métricas de citación: el release incluye un ejemplo documentado de evaluación con intervalo de confianza binomial, útil como caso de estudio metodológico.
- No es adecuado para producción, atención al cliente real, generación de código, matemáticas ni tareas multilingües, dado que no se documentan esas capacidades y el checkpoint está archivado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto | Notas |
|---|---|---|---|
| Citación (métrica `citation`) | 60/60 (media 1.000) | Fixture interno de retención, n = 60 | IC 95% Clopper-Pearson: [0.940, 1.000]; el `ci_lower` de 1.0 del release es un bootstrap degenerado de varianza cero y no debe citarse como cota de confianza |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamaño (~50M de parámetros), en fp32 ocuparía del orden de 0,2 GB de pesos, y menos en fp16, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible; por tamaño cabría en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior), si bien el modelo no es un `AutoModel` estándar y requiere el paquete fuente `bleeding_edge.model.decoder`.
- Cabe en GPU consumer: previsiblemente sí por tamaño, pero la falta del paquete fuente y de soporte estándar de Transformers impide confirmar un despliegue directo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el cargador histórico es propio y depende de un paquete fuente no incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (especialistas de citación documental de ~50M de parámetros) con datos de rendimiento verificables. El propio autor menciona el checkpoint base `qovaryx-50m-scratch-base` como artefacto relacionado, pero advierte que no es intercambiable con este release.

## Limitaciones y advertencias

- Checkpoint archivado: es un artefacto de investigación exploratoria y no se ejecuta en ningún instalador en producción.
- Evaluación insuficiente: la métrica de 60/60 procede de un fixture interno de 60 filas; no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos ni flujos desplegados.
- El `ci_lower` de 1.0 del release es un bootstrap degenerado de varianza cero; la cota correcta es el IC 95% Clopper-Pearson [0.940, 1.000].
- Una cita generada no es evidencia de que la respuesta sea correcta: hay que verificar cada afirmación y ancla contra el documento fuente.
- Reproducibilidad comprometida: el paquete fuente `bleeding_edge.model.decoder` no está incluido y el runtime compilado no lo sustituye; no es un release estándar de Transformers.
- Solo inglés; no se documentan capacidades multilingües.
- No se documentan tool calling, agentes, visión ni audio.
- Riesgo de alucinación: no cuantificado en la información disponible; la propia model card insiste en la verificación de anclas.
- Sesgos conocidos: no documentados.
- Licencia Apache-2.0 según los metadatos existentes, pero el autor no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia downstream.
- Las salidas de clasificación o texto estructurado no constituyen señal de trading ni recomendación de inversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign
- Revisión archivada: https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign/tree/accde92c8479215d318469e4f63478c0c2b49497
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Papers de investigación JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Colección en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- App Qovaryx (rebalanceador ETF determinista): https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Información de la compañía: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
