# Wxy1304/Metror-R1

## Resumen

Metror-R1 es una adaptación de investigación independiente y no comercial de chiranko/PKU-KCL-Meteor-v1.5-9B, publicada por el usuario Wxy1304 en Hugging Face. No es un modelo generativo en el sentido habitual: es un modelo de decisión de texto que puntúa simultáneamente todas las opciones de una pregunta en un único forward pass y devuelve respuestas tipadas junto con probabilidades a través de la interfaz System One.

La adaptación añade adaptadores IA3 sobre las proyecciones FFN down del backbone, que permanecen congelados, y una recurrencia que repite el bloque de capas 8 a 11 inclusive dos veces, lo que da lugar a 36 evaluaciones de capa en el decodificador. El registro del modelo es `f1-v4-2k-R1` y, según el autor, obtuvo una puntuación de 70,83 en el suite público Decision Index 0.3 sobre 140.178 peticiones puntuables con cobertura completa.

El modelo tiene 8.392.695.024 parámetros y un repositorio de 16,8 GB, con backbone en BF16 y readout en FP32. Su relevancia es metodológica: propone una alternativa a la generación autoregresiva para tareas de decisión estructurada, con código personalizado incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + atención lineal) con bloque recurrente compartido y adaptadores IA3; variante `qwen3_5` según tags |
| Parametros totales | 8.392.695.024 (≈8,39 B) |
| Parametros activos | no disponible (no es MoE; 393.216 parámetros de adaptador IA3 aprendibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (backbone BF16, readout FP32 en el checkpoint publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que es una adaptación de investigación no comercial) |
| Formato de pesos | safetensors (siete shards del backbone, más readout, tokenizador y adaptador); requiere código personalizado (`meteor.Meteor`, `custom-code`) |

## Arquitectura y entrenamiento

El backbone se basa en el checkpoint chiranko/PKU-KCL-Meteor-v1.5-9B, que permanece congelado junto con el readout. La adaptación añade, sobre cada una de las 32 proyecciones FFN down, 12.288 escalas de entrada aprendidas en FP32, lo que suma 393.216 parámetros de adaptador IA3. Las escalas se aplican antes de la proyección BF16 y no se fusionan con los pesos. Además, las capas 8 a 11 (índice cero) se ejecutan como un bloque compartido dos veces, mezclando entrada y salida a partes iguales en cada pasada; el decodificador realiza 36 evaluaciones de capa en total.

La inferencia usa backbone en BF16, readout en FP32, atención SDPA y matmul TF32 desactivado. La atención completa ve el prompt completo y la atención lineal mantiene causalidad. La temperatura fija es 0,9413040822088228, ajustada con la recurrencia activa. No hay generación, caché, filtrado de opciones ni decodificación en tiempo de test según el método descrito. No se dispone de datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni otros detalles del proceso de ajuste.

## Capacidades

- Puntuación simultánea de todas las opciones de una pregunta en un único forward pass.
- Devolución de respuestas tipadas y probabilidades mediante la interfaz System One (`POST /v1/systemone`).
- Soporte de criterios y tipos de respuesta declarados en la petición (por ejemplo, `choice` con criterios de color).
- Ejecución mediante implementación incluida (`meteor.Meteor`), motor `decision_index_engine:MeteorEngine` y servidor HTTP local.
- Verificación de identidad del adaptador, temperatura, orden de las 36 llamadas de capa y esquema de respuesta mediante `review_check.py` sobre una petición sintética.
- Evaluación reproducible sobre el suite público Decision Index 0.3 mediante `reproduce.py`.
- No se describe soporte de generación de texto libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación cerrada de opciones en pipelines de evaluación: el modelo puntúa todas las alternativas en una sola pasada, lo que permite obtener probabilidades calibradas sin decodificación autoregresiva.
- Verificación de color, categoría o atributo a partir de un enunciado: el ejemplo incluido (`The card is blue.` con criterios `red`/`blue`) ilustra la extracción estructurada de respuestas tipadas.
- Replicación de benchmarks de decisión: el autor publica 140.178 peticiones puntuables y el procedimiento de réplica con ocho réplicas en A100, útil para validar entornos y versiones de kernels.
- Integración vía HTTP en servicios internos: el servidor expone `/health`, `/v1/models` y `/v1/systemone`, lo que permite conectar la decisión a un orquestador que consuma probabilidades.
- Auditoría de adaptadores IA3: la comprobación sintética verifica el orden exacto de las 36 evaluaciones de capa y el esquema, sirviendo como test de integridad en despliegues revisados.
- Investigación metodológica sobre alternativas a la generación autoregresiva: el código incluido permite revisar cómo se combinan atención completa, atención lineal, recurrencia de bloque y adaptadores congelados.

## Benchmarks y rendimiento

| Suite | Puntuación | Puntuación bruta | Peticiones puntuables | Cobertura |
|---|---|---|---|---|
| Decision Index 0.3 (`f1-v4-2k-R1`) | 70,83 | 78,21 | 140.178 | completa (442 exclusiones del suite) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la información disponible. La ejecución registrada se realizó con ocho réplicas NVIDIA A100-SXM4-40GB, un proceso por GPU; no se especifican latencia ni throughput por petición.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 8,39 B parámetros en BF16 y readout FP32, el tamaño del repositorio es de 16,8 GB, por lo que la carga completa requiere aproximadamente esa memoria más el overhead de activaciones.
- GPU de referencia en la ejecución registrada: ocho NVIDIA A100-SXM4-40GB, una réplica por GPU; el autor indica que una sola réplica basta para revisión.
- No se indica compatibilidad con GPU de consumo (RTX 4090 u otras).
- Entorno: Python 3.12, CUDA 12.9, PyTorch 2.8.0+cu129, Transformers 5.17.0, `fla` 0.5.2, `causal-conv1d` 1.7.0 y `flash-linear-attention` 0.5.2 (depende de `fla-core` 0.5.2). El método exacto de instalación del servidor no se conoce; los kernels de referencia pueden ser sustancialmente más lentos.
- Despliegue: servidor HTTP local (`server.py --port 8000`) y motor `decision_index_engine:MeteorEngine`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: el modelo usa estado recurrente por petición; debe ejecutarse una petición a la vez por instancia de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metror-R1 (Wxy1304) | 8,39 B | no disponible | Modelo de decisión con IA3 y recurrencia | no disponible (investigación no comercial) | Hugging Face, código personalizado |
| PKU-KCL-Meteor-v1.5-9B (chiranko) | no disponible (denominación 9B) | no disponible | Checkpoint base congelado | no disponible | Hugging Face, revisión `a841bb3d…` |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación independiente y no comercial; no cuenta con el respaldo de los autores del modelo base y el uso comercial no está autorizado de forma explícita.
- La licencia no está declarada en los metadatos, lo que impide verificar condiciones de uso.
- Requiere carga con el código personalizado incluido: cargar únicamente con Transformers genéricos omite el readout de decisión, el adaptador y la recurrencia.
- No genera texto ni mantiene conversaciones; solo puntúa opciones bajo el esquema System One.
- Usa estado recurrente por petición: un modelo por instancia y una petición simultánea; no está pensado para alta concurrencia sin replicar procesos.
- Los kernels GPU pueden introducir pequeñas diferencias numéricas entre entornos.
- No hay datos publicados sobre sesgos, idiomas soportados, riesgo de alucinación ni longitud de contexto; no puede recomendarse su uso en producción sin validación propia.
- `reproduce.py` está restringido al suite público; para evaluación privada se debe usar el motor o la interfaz HTTP.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Wxy1304/Metror-R1
- Dataset de resultados de evaluación pública: https://huggingface.co/datasets/Wxy1304/Metror-R1-results/tree/main/runs/f1-v4-2k-R1
- Modelo base: https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-9B/tree/a841bb3d314daee807b435219d39fe6a262df1b8
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Commit fijado de Decision Index: https://github.com/apolinario/decision-index.git@25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
