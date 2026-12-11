# Zesearch/Zevo-Law-L2

## Resumen

Zevo-Law-L2 es un adaptador LoRA (PEFT) para el modelo base meta-llama/Llama-3.1-8B-Instruct, especializado en tareas de derecho y publicado por Zesearch. Forma parte de un programa de "evolución autónoma de modelos" en el que el propio sistema Zevo selecciona los datos de entrenamiento y los detalles de ejecución, mientras que el método de entrenamiento (SFT) y el modelo base los especifica el usuario. El checkpoint liberado es el seleccionado por validación dentro de la iteración 10 de la ejecución, no necesariamente el último entrenado.

El modelo no es un modelo completo, sino un delta de pesos que debe cargarse sobre los pesos exactos de Llama-3.1-8B-Instruct. Su relevancia actual radica en dos frentes: por un lado, demuestra un flujo de ajuste fino automático orientado a un dominio vertical (legal) con evaluación independiente en validación y test; por otro, ofrece un punto de partida de bajo coste para experimentar con adaptadores legales sobre una base de 8B parámetros con 128 000 tokens de contexto. El repositorio ocupa 0,7 GB y contiene únicamente el adaptador, la configuración del tokenizador y metadatos de evaluación.

La licencia heredada es llama3.1, lo que condiciona el uso comercial a los términos de Meta para el modelo base. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (Llama-3.1-8B-Instruct) |
| Parametros totales | no disponible (adaptador; el modelo base tiene 8 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha del adaptador (heredada del base: 128 000 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización depende del base y del runtime) |
| Idiomas soportados | en |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT (supervised fine-tuning) sobre meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only con atención por grupos (GQA) y ventana de contexto de 128 000 tokens. Al tratarse de un adaptador PEFT, los pesos del modelo base permanecen congelados y solo se actualizan las matrices de bajo rango inyectadas en las capas del transformer; el repositorio no incluye los pesos completos. La ejecución corresponde al nivel de autonomía L2 del sistema Zevo, en el que el sistema elige datos y detalles de ejecución bajo restricciones fijadas por el usuario (método SFT y modelo base).

El checkpoint publicado es el seleccionado por validación dentro de la iteración 10 de la ejecución `a691a4f9-3a17-4a74-9519-b56da9ff1f03`. Según la model card, los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset legal ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto y respuesta conversacional multi-turno sobre el modelo base Llama-3.1-8B-Instruct.
- Razonamiento jurídico aplicado a preguntas de opción múltiple: identificación del principio legal aplicable, aplicación breve a los hechos y selección de la opción correcta con formato "Final Answer: X".
- Especialización en tareas de derecho anglosajón y evaluación tipo MMLU-Law, MMLU-Pro-Law y CaseHOLD.
- Soporte de plantilla de chat y rol de sistema para definir instrucciones de comportamiento.
- Herencia de las capacidades del base: generación de código, matemáticas y tool calling, aunque el adaptador no las refuerza específicamente.
- Capacidades multilingües limitadas al inglés declarado.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Asistente de estudio para oposiciones y exámenes jurídicos: el adaptador está ajustado para responder preguntas de opción múltiple con justificación breve, lo que encaja en plataformas de práctica tipo MMLU-Law o CaseHOLD.
- Clasificación y recuperación de jurisprudencia: con la ventana de 128 000 tokens del base, puede procesar sentencias o expedientes largos y extraer la ratio decidendi o el holding relevante para un caso.
- Preanálisis de contratos: cargar el adaptador sobre el base y pedir resúmenes de cláusulas, detección de ambigüedades y comparación con plantillas internas, siempre con revisión humana.
- Generación de borradores de memorandos internos: el modelo puede estructurar hechos, principios y conclusión a partir de documentación aportada, reduciendo el trabajo inicial del equipo legal.
- Enriquecimiento de bases de conocimiento legales: extracción de entidades y relaciones (normas, partes, fechas, tribunales) para pipelines de datos jurídicos.
- Investigación sobre evolución autónoma de modelos: el adaptador y su run público sirven como caso de estudio reproducible para analizar cómo el sistema Zevo selecciona datos y checkpoints en dominios verticales.
- Evaluación comparativa de adaptadores legales: al ser un LoRA de bajo coste, permite montar experimentos A/B frente a otros adaptadores sobre el mismo base sin duplicar pesos.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes sobre suites de evaluación propias del run. Validación y test usan conjuntos distintos y no son intercambiables.

| Benchmark | Validación (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 58,24 | 61,35 |
| MMLU-Pro-Law | 31,15 | 31,50 |
| CaseHOLD | 87,84 | 87,93 |
| Media de la suite | 59,08 | 60,26 |

| Comparación | Test (%) |
|---|---:|
| Baseline inicial (comparación del paper) | 51,27 |
| Human Ref. (checkpoint de referencia humana, comparación del paper) | 48,63 |

La model card advierte que las comparaciones con baseline y Human Ref. siguen las tablas de un paper, promedian baselines de modelos iniciales compartidos y pueden implicar modelos base distintos; Human Ref. designa un checkpoint diseñado por humanos, no la precisión humana.

## Requisitos de hardware

- VRAM estimada: el adaptador añade un sobrecoste mínimo sobre el base. En fp16, Llama-3.1-8B-Instruct requiere aproximadamente 16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. El adaptador LoRA en sí ocupa una fracción de los 0,7 GB del repositorio.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 con contexto moderado.
- GPU de consumo: cabe en tarjetas de 16 GB o más en cuantización de 8 bits, y en tarjetas de 8 GB en 4 bits, siempre que el runtime soporte la fusión del adaptador sobre el base cuantizado.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Law-L2 | Adaptador sobre 8B | Heredado del base (128 000) | Adaptador legal vía SFT autónomo | llama3.1 | Hugging Face (24 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128 000 | Modelo generalista instruct | llama3.1 | Hugging Face |
| Adaptadores legales de la comunidad sobre Llama-3.1-8B | Adaptador sobre 8B | Heredado del base | Ajuste fino legal | Variable (llama3.1 en la mayoría) | Hugging Face |

No se dispone de datos de benchmarks de adaptadores legales comparables en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El adaptador no sustituye el juicio legal profesional; la propia model card lo declara explícitamente.
- Riesgo de alucinación: los resultados describen una suite de evaluación concreta y no garantizan fiabilidad en entradas arbitrarias.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el modelo hereda los del base Llama-3.1-8B-Instruct.
- Idioma: solo se declara inglés; el rendimiento en castellano no está evaluado.
- Licencia: uso sujeto a los términos de llama3.1 del modelo base; el acceso al base requiere aceptar las condiciones upstream en Hugging Face.
- Dependencia del base: es obligatorio cargar los pesos exactos de meta-llama/Llama-3.1-8B-Instruct; el repositorio no incluye pesos completos.
- Selección de checkpoint: el checkpoint publicado es el elegido por validación, no el último entrenado, y los resultados de test no se usaron para seleccionarlo.
- Madurez: 24 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Uso previsto: investigación sobre evolución autónoma de modelos; no se documenta validación para despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zesearch/Zevo-Law-L2
- Run público de la ejecución: https://console.zevoai.dev/runs/a691a4f9-3a17-4a74-9519-b56da9ff1f03?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
