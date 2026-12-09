# olaverse/PurpleMIST-Flash-1.0

## Resumen

PurpleMIST-Flash-1.0 es un modelo de decisión ("System One") desarrollado por olaverse. No genera texto: recibe un estado no estructurado (un mensaje, ticket, registro o transcripción) junto con una o varias preguntas tipadas sobre ese estado y devuelve, en un único forward pass, una distribución de probabilidad calibrada para cada respuesta. Está construido sobre el backbone de texto de Qwen/Qwen3.5-9B-Base, sin la torre de visión ni la cabeza de modelado de lenguaje, y con una cabeza pointer específica para puntuar opciones.

El modelo se presenta con una orientación clara hacia el multilingüismo africano: cubre inglés, yoruba, hausa, igbo, nigeriano pidgin, suajili, amárico, somalí y zulú. Según la model card, alcanza una precisión de 0,668 en el dataset African Typed Decisions, prácticamente idéntica a la de DeepSeek-V4-Pro (0,669) con unas 200 veces menos parámetros, y con distribuciones unas 5 veces más cercanas a la referencia (KL 0,214 frente a 1,125).

Su relevancia actual radica en la combinación de tres factores: un formato de decisión tipada con probabilidades calibradas (ECE 0,049 en lenguas africanas y 0,056 en inglés), un contexto de hasta 65.536 tokens por pasada y un tamaño de 7,9B parámetros que cabe en una GPU de 24 GB en bf16. Está publicado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (24 capas Gated DeltaNet de atención lineal y 8 capas de atención completa) con cabeza pointer |
| Parametros totales | 7.936.684.544 (aprox. 7,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 65.536 tokens por pasada; 2.048 por defecto en `Decider` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en, yo, ha, ig, pcm, sw, am, so, zu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 15,9 GB); adaptador LoRA sin fusionar en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Qwen3.5-9B-Base, al que se le eliminan la torre de visión y la cabeza de modelado de lenguaje. Conserva 32 capas (24 de atención lineal Gated DeltaNet y 8 de atención completa), un tamaño oculto de 4096 y unos 7,9B parámetros. Sobre ese backbone se añade una cabeza pointer de 8,4M parámetros: el logit de cada opción es un producto escalar escalado entre proyecciones (4096 → 1024) de la posición de respuesta y la línea de texto de la propia opción. Esto permite puntuar cualquier número de opciones sin fijarlas de antemano.

El ajuste se realizó con LoRA de rango 32 en todas las capas lineales, fusionado posteriormente en los pesos (el adaptador sin fusionar se distribuye en `adapter/`). Se entrenó sobre los datasets olaverse/african-typed-decisions y LocalLLaMA/typed-decisions. La calibración se aborda por tipo de pregunta: cada tipo tiene su propia temperatura, ajustada sobre estados de validación procedentes de todas las fuentes de entrenamiento. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación probabilística tipada con tres tipos de pregunta: `choice` (opciones nombradas con criterios), `noul` (afirmación sí/no) y `score` (niveles ordenados de menor a mayor).
- Salida calibrada: distribuciones de probabilidad por opción, con ECE de 0,049 en lenguas africanas y 0,056 en inglés.
- Procesamiento de múltiples preguntas sobre un mismo estado en una sola pasada, compartiendo secuencia.
- Soporte de cualquier número de opciones, definidas en tiempo de inferencia y no fijadas de antemano.
- Capacidad multilingüe en inglés y ocho lenguas africanas (yoruba, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí y zulú).
- Manejo de entradas largas de hasta 65.536 tokens, con división automática de preguntas en varias pasadas cuando no caben junto al estado.
- No genera texto libre: es un modelo de decisión, no un modelo generativo.
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Enrutado de tickets de soporte: dado un mensaje de cliente, el tipo `choice` permite asignar el equipo adecuado (facturación, entrega, técnico) con probabilidades que permiten umbrales de derivación a revisión humana.
- Detección de fraude y estafas: con preguntas `noul` sobre SMS bancarios falsos o transferencias de dinero móvil sospechosas, el modelo devuelve la probabilidad de que el mensaje sea fraudulento, útil en filtros previos a la atención al cliente.
- Atención al cliente en lenguas africanas: clasificación de solicitudes en yoruba, hausa, suajili o amárico con la misma interfaz que en inglés, lo que permite desplegar un único modelo para varios mercados.
- Triaje de urgencia: el tipo `score` con niveles ordenados ("puede esperar", "cola normal", "hoy", "inmediatamente") permite priorizar colas de soporte o incidencias operativas.
- Verificación de facturas y registros: comparar un estado (factura, pedido, transcripción) con afirmaciones `noul` para detectar discrepancias antes de procesar un pago o una devolución.
- Moderación y clasificación de contenido: puntuar mensajes o transcripciones contra criterios tipados, con probabilidades calibradas que facilitan la revisión humana de casos límite.
- Procesamiento de documentos largos: con 65.536 tokens de contexto, puede decidir sobre contratos, expedientes o transcripciones extensas sin truncar, dividiendo automáticamente las preguntas si es necesario.
- Automatización de decisiones en pipelines: al ser un modelo de una sola pasada por estado y con salida estructurada, encaja en flujos batch o en servicios de inferencia con latencia predecible.

## Benchmarks y rendimiento

| Benchmark | Metrica | PurpleMIST-Flash-1.0 | Referencia |
|---|---|---|---|
| African Typed Decisions (8 idiomas) | Accuracy | 0,668 | DeepSeek-V4-Pro: 0,669 |
| African Typed Decisions (8 idiomas) | KL | 0,214 | DeepSeek-V4-Pro: 1,125 |
| African Typed Decisions (8 idiomas) | Brier | 0,115 | DeepSeek-V4-Pro: 0,199 |
| African Typed Decisions (8 idiomas) | ECE | 0,049 | no disponible |
| LocalLLaMA/typed-decisions (zero-shot, inglés) | Accuracy | 0,720 | no disponible |
| LocalLLaMA/typed-decisions (zero-shot, inglés) | KL | 0,189 | no disponible |
| LocalLLaMA/typed-decisions (zero-shot, inglés) | Brier | 0,098 | no disponible |
| LocalLLaMA/typed-decisions (zero-shot, inglés) | ECE | 0,056 | no disponible |

Según la model card, en LocalLLaMA/typed-decisions ocupa el cuarto puesto en accuracy y el segundo en KL y Brier entre los modelos zero-shot listados. La caída de accuracy del inglés a las ocho lenguas africanas es de 0,053, frente a 0,171 en OpenDecider-small. No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Pesos en bf16 de 15,9 GB; una GPU de 24 GB es suficiente para inferencia según la model card.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, encaja en A100, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo con 24 GB de VRAM en bf16; para GPUs con menos memoria no se documentan opciones de cuantización.
- Despliegue mediante la librería `transformers` (>=5.19) y la clase `Decider` incluida en el repositorio (`purplemist.py`).
- Kernels opcionales para las capas de atención lineal: `flash-linear-attention` y `causal-conv1d`.
- Latencia y throughput: no disponibles. La model card destaca que se procesa una sola pasada por estado y que en el Jev Decision Index respondió las 140.620 peticiones sin truncamiento, pero no ofrece cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (African Typed Decisions) | KL | Licencia |
|---|---|---|---|---|---|
| PurpleMIST-Flash-1.0 | 7,9B | 65.536 | 0,668 | 0,214 | apache-2.0 |
| DeepSeek-V4-Pro | 1,6T (aprox.) | no disponible | 0,669 | 1,125 | no disponible |
| OpenDecider-small | no disponible | no disponible | caída de 0,171 respecto al inglés | no disponible | no disponible |
| PurpleMIST-Mini-1.0 | 1,9B | no disponible | no disponible (solo inglés) | no disponible | no disponible |

La comparación con DeepSeek-V4-Pro es la más relevante: misma accuracy con un modelo unas 200 veces menor y distribuciones mucho mejor calibradas. PurpleMIST-Mini-1.0 comparte interfaz y está pensado para cargas en inglés. No se dispone de más datos de OpenDecider-small en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo puntúa opciones y responde preguntas tipadas.
- El rendimiento en lenguas africanas cae 0,053 puntos de accuracy respecto al inglés; sigue siendo una caída menor que la de alternativas, pero existe.
- Solo cubre nueve idiomas (inglés y ocho lenguas africanas); no se documenta soporte para castellano ni otras lenguas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades pueden ser incorrectas en estados ambiguos o fuera de distribución; la calibración se ajustó sobre las fuentes de entrenamiento y puede degradarse en dominios nuevos.
- No se documentan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B-Base y de los datasets de entrenamiento.
- El contexto por defecto de `Decider` es de 2.048 tokens; para entradas largas hay que pasar `max_len=65536` explícitamente.
- No hay datos publicados sobre cuantización, latencia ni throughput, lo que dificulta planificar despliegues en producción con requisitos estrictos.
- El adaptador LoRA sin fusionar se distribuye aparte; el uso estándar requiere los pesos fusionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo hermano: https://huggingface.co/olaverse/PurpleMIST-Mini-1.0
- Dataset African Typed Decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Vídeo de demostración en inglés: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0/resolve/main/assets/purplemist_english_game.mp4
- Vídeo de demostración en lenguas africanas: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0/resolve/main/assets/purplemist_african.mp4
