# Tamkimd/tamev-nano-tinybert

## Resumen

TAMEV-Nano-TinyBERT es un modelo de decisión de tipo "System One" desarrollado por Tamkimd. No genera texto: recibe un estado (contexto) y una lista de opciones candidatas, y devuelve probabilidades calibradas sobre esas opciones en una sola pasada hacia delante. Está diseñado como router de LLM, motor de selección de intenciones, control de tool calling y guardarraíl de seguridad. Deriva del backbone TinyBERT de Huawei (huawei-noah/TinyBERT_General_4L_312D) mediante fine-tuning.

Con 14.390.185 parámetros publicados y licencia Apache 2.0, el modelo se posiciona como una alternativa ligera a routers basados en LLM: se ejecuta en CPU con una latencia mediana de 14,41 ms por llamada en un único hilo, y es invariante a la permutación de opciones (drift bit-exacto de 0,0). Soporta tres tipos de pregunta tipada sobre la misma llamada: `choice` (elegir una entre K), `noul` (sí/no) y `score` (rúbrica ordinal).

Su relevancia actual reside en la combinación de calibración muy ajustada (ECE 0,0041, Brier 0,2576) con un coste de inferencia mínimo, lo que permite desplegarlo en entornos de borde, dispositivos Apple Silicon y servidores sin GPU como capa de enrutamiento previa a un modelo generativo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (TinyBERT, 4 capas, dimensión oculta 312) con cabeza de puntero para selección de opciones |
| Parametros totales | 14.390.185 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8, safetensors, MLX, TorchScript |
| Idiomas soportados | Inglés (en); etiquetado como multilingüe en metadatos, sin detalle de cobertura |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, ONNX INT8, MLX, TorchScript |

## Arquitectura y entrenamiento

El modelo parte de TinyBERT_General_4L_312D, un transformer encoder de 4 capas y 312 dimensiones ocultas, y le añade una cabeza de puntero que puntúa cada opción candidata de forma independiente del orden en que se presenten. La lista de opciones es un argumento de la llamada, no una lista de clases fija embebida en los pesos, lo que permite usar el mismo modelo con catálogos de opciones arbitrarios. La inferencia se realiza en una sola pasada hacia delante y devuelve una distribución de probabilidad calibrada que suma 1.

El entrenamiento se realizó sobre un conjunto de datos propio de decisiones tipadas con particiones de entrenamiento, validación y calibración, y con comprobaciones de fuga por coincidencia exacta a cero frente a esas particiones. El autor cita como datasets de referencia para la construcción del corpus legacy-datasets/banking77, google/boolq, fancyzhx/ag_news, nyu-mll/multi_nli, SetFit/sst5, Yelp/yelp_review_full, CogComp/trec, fancyzhx/dbpedia_14, SetFit/amazon_reviews_multi_en y stanfordnlp/imdb. Se aplicó temperature scaling para la calibración de probabilidades. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Selección tipada de opciones (`choice`): elige una entre K opciones con probabilidades calibradas.
- Preguntas de sí/no (`noul`): responde a cuestiones binarias con probabilidad calibrada.
- Puntuación ordinal (`score`): asigna un valor en una rúbrica ordinal (por ejemplo, rutina, elevado, crítico).
- Enrutamiento de intenciones y selección de cola o servicio en pipelines de atención al cliente.
- Control de tool calling y function calling: decide si invocar una herramienta y cuál.
- Enrutamiento de agentes y gating de pasos en razonamiento multi-paso.
- Guardarraíles de seguridad y clasificación de riesgo.
- Invariante a la permutación de opciones: el resultado no depende del orden de la lista.
- Inferencia en CPU, Apple Silicon (MPS/Metal) y dispositivos de borde vía ONNX.
- No genera texto libre; su salida es una distribución de probabilidad sobre opciones.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: dado el texto de una incidencia y una lista de colas o playbooks, el modelo devuelve la cola más probable con confianza calibrada, lo que permite derivar automáticamente casos a verificación de viaje, disputa de fraude o cita en sucursal con 14,41 ms de latencia por decisión.
- Control de tool calling en agentes: antes de invocar una herramienta, el modelo evalúa si la consulta corresponde a una herramienta disponible y con qué probabilidad, evitando llamadas innecesarias o erróneas en pipelines de agentes.
- Clasificación de intenciones en asistentes conversacionales: con un catálogo de intenciones variable por sesión, el modelo selecciona la intención sin necesidad de reentrenar la cabeza de clasificación.
- Moderación y guardarraíles: evaluación binaria (`noul`) de si una petición es urgente, peligrosa o requiere escalado, con probabilidades calibradas que permiten fijar umbrales operativos.
- Puntuación de urgencia y priorización: uso de `score` para asignar niveles ordinales de urgencia a incidencias en colas de soporte, con la ventaja de que la salida es una distribución calibrada sobre los niveles de la rúbrica.
- Despliegue en borde y dispositivos sin GPU: al ejecutarse en CPU y en Apple Silicon vía ONNX o MLX, permite incorporar decisiones de enrutamiento en aplicaciones móviles o entornos offline.
- Pre-filtro de un LLM mayor: usar el modelo como primera etapa para decidir si una consulta requiere un LLM generativo, reduciendo coste y latencia en sistemas con alto volumen de peticiones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de retención TAMEV (n=19.999 elementos balanceados de decisión tipada, con comprobaciones de fuga por coincidencia exacta a cero):

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 0,8093 (IC 95%: 0,8040-0,8145) |
| Top-3 accuracy | 0,9807 |
| Expected Calibration Error (ECE) | 0,0041 (IC 95%: 0,0034-0,0101) |
| Brier score | 0,2576 |
| NLL | 0,4755 |
| Latencia mediana de inferencia | 14,41 ms (un solo hilo de CPU) |
| Latencia p95 | 61,93 ms |
| Throughput | 44 llamadas/s |
| Deriva por permutación de opciones | 0,0 (bit-exacta, 159.992 pares, 0 cambios) |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo cabe en memoria de CPU (aproximadamente 55 MB en FP32 para 14,39 M de parámetros, y menos en ONNX INT8).
- GPU recomendadas: no necesarias; puede ejecutarse en cualquier GPU moderna si se desea, pero el diseño está orientado a CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en dispositivos de borde.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime, ONNX INT8, MLX/MPS en Apple Silicon, TorchScript y el paquete `tamev` (instalable desde el repositorio, no disponible en PyPI).
- Latencia y throughput: 14,41 ms p50 y 61,93 ms p95 en un único hilo de CPU, con 44 llamadas por segundo.
- Requisitos de software: `torch>=2.4`, `transformers>=4.40`, Python >= 3.10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 / ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAMEV-Nano-TinyBERT | 14,39 M | No disponible | 0,8093 / 0,0041 | Apache 2.0 | Hugging Face |
| TinyBERT_General_4L_312D (base) | ~14,5 M | No disponible | No aplica (modelo base) | Apache 2.0 | Hugging Face |
| Routers basados en LLM (p. ej. clasificación con un LLM pequeño) | Miles de millones | Variable | No disponible | Variable | Variable |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables en la misma tarea de decisión tipada, por lo que la comparación cuantitativa con otros routers no está disponible.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; el etiquetado como multilingüe en metadatos no está respaldado por resultados publicados.
- No genera texto libre: no puede usarse para tareas de generación, resumen o diálogo.
- La accuracy top-1 del 80,93% implica que aproximadamente una de cada cinco decisiones es incorrecta; en producción conviene usar top-3 (98,07%) o umbrales de confianza calibrados.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La lista de opciones debe proporcionarse en cada llamada; el rendimiento puede degradarse si las opciones son muy numerosas o muy similares entre sí.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del autor.
- El paquete `tamev` no está publicado en PyPI, lo que complica el despliegue en entornos con políticas estrictas de dependencias.
- Riesgo de sesgo heredado de los datasets de referencia utilizados en la construcción del corpus (resenas, noticias, consultas bancarias), no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan garantías ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamkimd/tamev-nano-tinybert
- Modelo base TinyBERT: https://huggingface.co/huawei-noah/TinyBERT_General_4L_312D
- Licencia: https://huggingface.co/Tamkimd/tamev-nano-tinybert/resolve/main/LICENSE
- Banner: https://huggingface.co/Tamkimd/tamev-nano-tinybert/resolve/main/banner.png
