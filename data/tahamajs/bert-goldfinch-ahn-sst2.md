# tahamajs/bert-goldfinch-ahn-sst2

## Resumen

`tahamajs/bert-goldfinch-ahn-sst2` es un checkpoint experimental de clasificación de sentimiento binario (tarea SST-2 de GLUE) construido sobre `bert-base-uncased` (110 millones de parámetros, encoder transformer de 12 capas). Su particularidad es que sustituye los bloques de atención softmax cuadrática por el mecanismo `goldfinch_ahn` de la librería NeuralOps, que declara una complejidad operativa subcuadrática de tipo O(N) u O(N log N) frente al O(N²) de la multi-head attention estándar.

El modelo se distribuye en un formato poco habitual: solo se serializan los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos congelados del BERT base se inicializan al vuelo desde `bert-base-uncased` mediante código remoto (`trust_remote_code=True`). El entrenamiento se realizó con un protocolo de destilación por representaciones cacheadas en una única RTX 3090 de 24 GB, en 268 pasos y 48,2 segundos.

Es relevante como pieza de evaluación de mecanismos de atención eficiente, no como modelo listo para producción: el propio autor reporta una precisión de 49,08 % en SST-2 frente al 91,63 % del profesor BERT-base, es decir, un rendimiento prácticamente al nivel del azar en una tarea binaria, con delta de destilación de +0,00 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer, 12 capas) con atención `goldfinch_ahn` subcuadrática |
| Parametros totales | 110 M (heredados de `bert-base-uncased`; el repo solo almacena ~55 MB de pesos de atención y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la arquitectura base BERT-base admite hasta 512 tokens, pero la model card no lo especifica para este checkpoint) |
| Tipos de cuantizacion | FP16 (formato de serializacion `attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`); requiere código remoto `modeling_neuralops_bert.py` |
| Libreria | `neuralops` (compatible con `transformers` vía `trust_remote_code=True`) |
| Tarea / pipeline | `text-classification` (SST-2, binaria: 0 = negativo, 1 = positivo) |
| Tamano del repositorio | 0,5 GB |
| Descargas / likes | 57 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las 12 capas del encoder la atención softmax cuadrática por el mecanismo `goldfinch_ahn`, que el autor describe como de complejidad efectiva O(N) u O(N log N). Los pesos base permanecen congelados; solo se entrenan y publican los parámetros de atención y la cabeza de clasificación, siguiendo la especificación de serialización modular de NeuralOps. El código remoto reconstruye el modelo completo descargando el BERT base y aplicando encima los pesos destilados.

El entrenamiento empleó el "NeuralOps Cached Representation Distillation Protocol", que cachea offline las representaciones del profesor para evitar reservar VRAM del docente durante la destilación. Según la model card, se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif), con 48,2 segundos de duración, 268 pasos de optimización en dos etapas (alineamiento de subespacio oculto y luego KL de logits más entropía cruzada de tarea), throughput efectivo de 45 517,8 tokens/s y pico de VRAM de 23 021 MB. No se documentan el número de tokens de entrenamiento, la composición del dataset más allá de GLUE/SST-2, ni el uso de RLHF o DPO (no aplica a una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): salida de logits con dos clases (0 = negativo, 1 = positivo).
- Encoder de representaciones de texto en inglés, reutilizable como extractor de características si se accede a los estados ocultos.
- Atención subcuadrática declarada (O(N) u O(N log N)) como objeto de estudio de eficiencia frente a MHA estándar.
- Carga modular: solo los pesos de atención y la cabeza se descargan del Hub; el resto se inicializa desde `bert-base-uncased`.
- API de carga de alto nivel vía `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think): es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible; únicamente inglés.

## Casos de uso

- Investigación en mecanismos de atención eficiente: el checkpoint sirve como referencia reproducible para medir el coste de sustituir MHA por `goldfinch_ahn` en un encoder BERT, comparando precisión y consumo de memoria frente al BERT-base original.
- Reproducción de experimentos de destilación con representaciones cacheadas: el protocolo descrito (sin VRAM del profesor) permite replicar el pipeline en una única GPU de 24 GB, útil para validar técnicas de destilación de bajo coste.
- Banco de pruebas de serialización modular de pesos: el formato `attention_only_fp16` de ~55 MB permite estudiar flujos de distribución de checkpoints donde los pesos base no se re-publican, relevante para pipelines de MLOps con almacenamiento limitado.
- Evaluación de código remoto en Hugging Face: el modelo depende de `trust_remote_code=True` y de un shim (`modeling_neuralops_bert.py`), por lo que es un caso práctico para auditar riesgos de seguridad y reproducibilidad en la carga de modelos con código personalizado.
- Docencia y demostración de límites de la destilación: con una precisión de 49,08 % en una tarea binaria, sirve como ejemplo didáctico de qué ocurre cuando la destilación no converge o el estudiante subcuadrático no iguala al profesor.
- Integración como línea base negativa en benchmarks GLUE: útil para comparar frente a clasificadores SST-2 bien ajustados y cuantificar la brecha de rendimiento (42,55 puntos porcentuales respecto al profesor en la model card).
- No se recomienda su uso en atención al cliente, moderación de contenido ni análisis de sentimiento en producción: el rendimiento reportado está al nivel del azar.

## Benchmarks y rendimiento

Datos reportados en la model card sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`goldfinch_ahn`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 49,08 % | 49,08 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | `nan` | Convergido (segun el autor) |

Telemetria de entrenamiento declarada: 48,2 s, 268 pasos, 45 517,8 tokens/s, pico de 23 021 MB de VRAM en RTX 3090. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB en FP16, pero al cargarse se instancia el BERT-base completo (110 M de parámetros, ~440 MB en FP32 o ~220 MB en FP16), por lo que el consumo real ronda 0,5-1 GB en FP32 incluyendo activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más es suficiente (RTX 3060, RTX 4090, etc.); el autor entrenó en una RTX 3090 de 24 GB, pero el entrenamiento completo consumió 23 021 MB de pico, por lo que reproducir el pipeline de destilación requiere ~24 GB.
- Cabe en GPU consumer: sí, con holgura para inferencia; para entrenamiento se necesita una GPU de 24 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía principal documentada); API `neuralops.hub.load_surgeried_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador BERT con código remoto personalizado su integración en esos servidores no está garantizada.
- Latencia y throughput estimados: no se publican cifras de inferencia; el único dato de throughput es el de entrenamiento (45 517,8 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-goldfinch-ahn-sst2` | 110 M (solo ~55 MB publicados) | No disponible (base BERT: 512) | 49,08 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` (referencia de la comunidad) | 110 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, salvo el 91,63 % del profesor BERT-base citado por el propio autor.

## Limitaciones y advertencias

- Rendimiento prácticamente aleatorio: 49,08 % de precisión en una clasificación binaria (el azar es 50 %), con delta de destilación de +0,00 puntos. No es apto para uso en producción.
- Pérdida de calibración: la model card reporta entropía cruzada de validación `nan` en el modelo destilado, lo que invalida el uso de los logits como probabilidades.
- Dependencia de código remoto: la carga exige `trust_remote_code=True` y ejecuta `modeling_neuralops_bert.py`; implica riesgos de seguridad y de reproducibilidad si el repositorio cambia.
- Pesos incompletos: solo se publican atención y cabeza; sin acceso a `bert-base-uncased` en el Hub el modelo no se puede reconstruir.
- Idioma: únicamente inglés; sin soporte multilingüe.
- Contexto: la model card no documenta la longitud de contexto efectiva del mecanismo `goldfinch_ahn`; la base BERT admite 512 tokens.
- Sesgos: al heredar los pesos de `bert-base-uncased` y entrenarse solo en SST-2 (reseñas de cine), arrastra los sesgos del corpus base y del dominio de la tarea; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de predicciones sin sentido por el bajo rendimiento.
- Licencia MIT: permite uso comercial sin restricciones, pero el uso comercial de un clasificador con precisión del 49 % no tiene sentido práctico.
- Documentación inconsistente: la model card mezcla dos citas y dos organizaciones (tahamajs y Hoosha AI) y enlaza un repositorio de GitHub distinto al de la librería citada; conviene verificar la procedencia antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-goldfinch-ahn-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps (citado en la model card): https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
