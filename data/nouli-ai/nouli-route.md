# nouli-ai/nouli-route

## Resumen

Nouli Route es un modelo de clasificación de intenciones (intent classification) para el dominio bancario en inglés, desarrollado por Nouli AI. Se trata de un fine-tuning del encoder Ettin-1B (jhu-clsp/ettin-encoder-1b) sobre el conjunto de datos BANKING77, que clasifica consultas de soporte bancario en una de las 77 intenciones predefinidas y devuelve la intención seleccionada junto con una distribución de probabilidad calibrada.

El modelo resuelve el problema del enrutamiento automático de consultas de atención al cliente hacia el flujo o departamento correcto, un paso previo habitual en sistemas de soporte bancario. Con 1.029 mil millones de parámetros y una ventana de entrada de 128 tokens, está diseñado para inferencia local (CPU ARM64 o CUDA) mediante la CLI propietaria Nouli, sin necesidad de API alojada ni clave externa.

Su relevancia radica en que combina un encoder de tamaño medio con un pipeline de decisión empaquetado (workflow JSON) y una licencia Apache-2.0 permisiva, lo que facilita su evaluación e integración en infraestructura propia. No obstante, el modelo es reciente y cuenta con escasa tracción pública (0 descargas y 0 likes en el momento de la consulta), y su model card reconoce que el rendimiento en producción y el rechazo de consultas fuera de alcance no han sido probados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de jhu-clsp/ettin-encoder-1b) |
| Parametros totales | 1.029 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (con avisos upstream y atribución del dataset) |
| Formato de pesos | no disponible (repo de 4.1 GB; el quickstart descarga pesos vía HF CLI y los carga con un servidor Python propio) |

## Arquitectura y entrenamiento

Nouli Route parte de Ettin-1B, un encoder de la familia Ettin desarrollada por JHU-CLSP, y lo fine-tunea como clasificador sobre las 77 etiquetas de intención de BANKING77. La model card indica que, además de las etiquetas de intención, se derivan etiquetas auxiliares de "familia de intención" a partir de la misma ontología, lo que sugiere un entrenamiento multiobjetivo o multitarea orientado a mejorar la representación de intenciones relacionadas.

Los datos de entrenamiento proceden de PolyAI/banking77, con 6.473 consultas de entrenamiento según la model card. Se reservó un conjunto de desarrollo y se eliminaron solapamientos de "familia de test" detectados durante la preparación de los datos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un encoder de clasificación). La innovación destacable no está en la arquitectura, sino en el empaquetado: el modelo se distribuye junto con un servidor de inferencia y una workflow de decisión ejecutable con la CLI Nouli 0.4.2.

## Capacidades

- Clasificación de texto en 77 intenciones bancarias del conjunto BANKING77 (por ejemplo, "card arrival", "pending cash withdrawal", "declined cash withdrawal").
- Salida estructurada en JSON con la intención seleccionada y la distribución de probabilidades completa.
- Probabilidades calibradas, según la comparación publicada frente al baseline Jev few-shot calibrado.
- Etiquetado auxiliar de familia de intención derivado de la ontología BANKING77.
- Inferencia local en CPU (macOS ARM64, Linux ARM64) y CUDA.
- Integración con la CLI Nouli mediante workflows declarativos en JSON y un almacén local (`.nouli-store`).
- No soporta tool calling ni function calling, ni razonamiento multi-paso, ni generación de texto libre: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el modelo clasifica cada consulta entrante en una de las 77 intenciones y permite dirigirla al equipo o flujo adecuado (tarjetas, transferencias, retiradas de efectivo, etc.) sin intervención humana.
- Triaje en chats de atención al cliente: al devolver una distribución de probabilidad, el sistema puede actuar con umbral de confianza y derivar a un agente humano cuando la probabilidad máxima sea baja.
- Preetiquetado de datos para anotación: las predicciones del modelo pueden servir como etiquetas iniciales en pipelines de anotación de consultas bancarias, acelerando la revisión manual.
- Análisis de motivos de contacto: agregando las intenciones predichas sobre un lote de consultas se obtienen métricas de volumen por tipo de incidencia, útiles para priorizar mejoras de producto o autoservicio.
- Detección de consultas mal clasificadas en sistemas existentes: como clasificador independiente, puede compararse con el enrutador actual para identificar discrepancias y casos límite.
- Despliegue en infraestructura propia con requisitos de privacidad: al ejecutarse localmente (CPU o CUDA) sin API alojada, es adecuado para entornos donde los datos de clientes no pueden salir de la infraestructura de la entidad.
- Prototipado rápido de asistentes bancarios: la workflow de ejemplo y la CLI permiten levantar un servicio de clasificación en pocos pasos para validar una prueba de concepto.

## Benchmarks y rendimiento

La model card incluye una comparación registrada con Jev 1.14.0 (31 de octubre de 2026) sobre un único ejemplo ilustrativo, seleccionado tras el scoring y no representativo:

| Ejemplo | Etiqueta de referencia | Nouli Route | Jev few-shot calibrado |
|---|---|---|---|
| Consulta de ejemplo (comparación publicada) | Pending cash withdrawal | Pending cash withdrawal (correcto) | Declined cash withdrawal (incorrecto) |

No se han publicado resultados agregados de benchmarks (exactitud, F1, MMLU, etc.) en la información disponible. Los ficheros de evaluación referenciados (`eval/results.json`, `eval/protocol.json`) no se han podido consultar en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.029 mil millones de parámetros, en FP16 rondaría los 2 GB de pesos, y en FP32 unos 4 GB (el repo ocupa 4.1 GB), cifras orientativas no confirmadas por el autor.
- GPU recomendadas: no especificadas; el autor declara probado Linux ARM64 con CUDA, sin detallar modelo de GPU.
- CPU: probado en macOS ARM64 y Linux ARM64; el quickstart usa `--device cpu` por defecto.
- ¿Cabe en GPU de consumo? No confirmado, pero por tamaño (≈1B parámetros) es plausible en GPUs de consumo con suficiente VRAM, aunque el autor no lo valida.
- Opciones de despliegue: servidor Python propio (`serve.py`) incluido en el repo, cargado con la CLI Nouli 0.4.2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nouli Route | 1.029 B | 128 tokens | Clasificación de 77 intenciones bancarias | Apache-2.0 | Hugging Face, inferencia local vía CLI Nouli |
| Jev 1.14.0 (baseline citado) | no disponible | no disponible | Clasificación de intenciones (few-shot calibrado y baseline de grafo) | no disponible | no disponible |
| jhu-clsp/ettin-encoder-1b (modelo base) | ≈1 B | no disponible | Encoder general (fine-tuneable) | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento agregado que permitan una comparación cuantitativa con alternativas de la misma categoría. La única comparación publicada es el ejemplo ilustrativo frente a Jev descrito en la sección de benchmarks.

## Limitaciones y advertencias

- Solo cubre las 77 intenciones de BANKING77; las consultas fuera de ese conjunto no tienen una clase de rechazo validada, y el autor indica que el rechazo de consultas fuera de alcance no ha sido probado.
- El rendimiento de enrutamiento en producción no está validado; la model card lo declara explícitamente como no probado.
- El conjunto de desarrollo se reservó y se eliminaron solapamientos de familia de test, pero los setups de leaderboard publicados pueden diferir, lo que dificulta comparar cifras con la literatura.
- Ventana de entrada de solo 128 tokens: consultas largas o conversaciones multi-turno deben truncarse o resumirse antes de clasificar.
- Solo inglés; no apto para consultas en castellano u otros idiomas sin un paso de traducción previo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza; conviene usar umbrales sobre la distribución de probabilidad.
- Sesgos: no documentados en la información disponible; al entrenar sobre BANKING77, hereda los sesgos y la distribución de ese corpus.
- Licencia Apache-2.0 permisiva para uso comercial, pero con obligación de mantener avisos upstream y atribución del dataset; conviene revisar `provenance.json`.
- Dependencia de la CLI Nouli 0.4.2 y de un flujo de trabajo propio (`nouli.toml`, `example-workflow.json`), lo que añade acoplamiento a una herramienta concreta y a Python 3.12.
- Tracción pública nula en el momento de la consulta (0 descargas, 0 likes): no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nouli-ai/nouli-route
- Sitio de Nouli AI: https://nouli.ai
- Modelo base Ettin-1B: https://huggingface.co/jhu-clsp/ettin-encoder-1b/tree/befd76be43d08b89ff9957012f3ff29d0842780b
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77/tree/1846984189f2bc0ac51c6fc3a600fa9e1714e0c6
- CLI Nouli 0.4.2: https://github.com/standing-desks/nouli/releases/tag/v0.4.2
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Modelos relacionados: https://huggingface.co/nouli-ai/nouli-guard · https://huggingface.co/nouli-ai/nouli-clause · https://huggingface.co/nouli-ai/nouli-push · https://huggingface.co/nouli-ai/nouli-doom
