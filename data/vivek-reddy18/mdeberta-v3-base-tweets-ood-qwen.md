# Vivek-Reddy18/mdeberta-v3-base-tweets-ood-qwen

## Resumen

mdeberta-v3-base-tweets-ood-qwen es un clasificador de texto afinado a partir de microsoft/mdeberta-v3-base (278 millones de parametros) por Vivekananda Reddy Tippireddy (Vivek-Reddy18). Su tarea es la deteccion binaria de texto generado por modelos de lenguaje en tuits cortos, con un enfasis explicito en la generalizacion fuera de dominio: el modelo se entrena solo con texto humano y generaciones de las familias Llama3 y Mistral-7B, y se evalua en zero-shot sobre generaciones de Qwen3, una familia que nunca vio durante el entrenamiento.

El modelo aborda un problema practico de la deteccion de texto sintetico: los clasificadores entrenados contra un generador concreto degradan cuando aparece un generador nuevo. Aqui se mide esa transferencia con un protocolo leave-one-family-out sobre textos de aproximadamente 23 palabras, donde la senal estilistica es escasa. Forma parte de un estudio empirico mas amplio sobre atribucion de autoria de LLM y deteccion de texto maquina, que compara arquitecturas transformer afinadas contra detectores estadisticos zero-shot en varios benchmarks (Tweets, Ghostbuster, MGTBench y el corpus portugues de Oliveira).

Es un checkpoint de investigacion, no un producto: licencia MIT, 0 descargas y 0 likes en el momento de la consulta, y publicado con fecha de creacion de diciembre de 2026. Su interes esta en el protocolo de evaluacion y en los numeros de transferencia cross-family, no en un uso listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, variante multilingue mDeBERTa-v3-base) |
| Parametros totales | 278.125.063 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncacion activada en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (repo en safetensors FP32; no se documentan variantes GGUF, ONNX ni INT8) |
| Idiomas soportados | en (ingles); el backbone es multilingue pero el afinado y la evaluacion son solo en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento

El backbone es mDeBERTa-v3-base, un encoder DeBERTa-v2 con atencion desacoplada y embeddings de posicion relativos, adaptado al multilingue. Sobre el se anade una cabeza de clasificacion de etiquetas finas: las clases vistas son `human`, Llama3 (1B, 3B y 8B) y Mistral-7B (v1, v2 y v3). En evaluacion, cualquier etiqueta distinta de `human` se mapea a `ai` para obtener la decision binaria humano/maquina.

El protocolo es leave-one-family-out: el conjunto de entrenamiento tiene 23.199 ejemplos y el de validacion 2.585, ambos formados por texto humano y generaciones de Llama3 y Mistral. Qwen3 (4B, 8B, 14B) se reserva integramente para test, con 2.562 ejemplos (650 humanos y 1.912 de Qwen3). El entrenamiento usa Adafactor con `scale_parameter=True`, `relative_step=True` y `warmup_init=True`, batch efectivo de 64 (16 x 4 de acumulacion de gradientes), longitud maxima de 512 tokens con truncacion, hasta 10 epocas con early stopping de paciencia 5, seleccion del mejor checkpoint por Macro F1 de validacion, weight decay 0,01, precision FP32 con gradient checkpointing y semilla 42. No se documenta RLHF, DPO ni aumento de datos.

## Capacidades

- Clasificacion binaria de texto humano frente a texto generado por LLM en tuits cortos (ingles).
- Clasificacion de etiqueta fina sobre las clases vistas (`human`, Llama3 1B/3B/8B, Mistral-7B v1/v2/v3); el mapeo a binario lo hace el usuario.
- Generalizacion zero-shot a generadores no vistos de la familia Qwen3, segun el protocolo declarado.
- Devuelve una puntuacion de confianza por prediccion, util para umbralizar decisiones.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada en la practica: el backbone es multilingue, pero el afinado solo cubre ingles.

## Casos de uso

- Investigacion en deteccion de texto sintetico: sirve como linea base afinada para comparar contra detectores estadisticos zero-shot y contra clasificadores entrenados con el generador objetivo.
- Evaluacion de robustez cross-family: permite medir cuanto degrada un detector cuando el generador de test no aparece en entrenamiento, usando el protocolo leave-one-family-out replicable del autor.
- Moderacion de contenido en redes sociales como senal auxiliar: clasificar respuestas y tuits sospechosos de ser generados masivamente, siempre con revision humana y umbral de confianza alto.
- Filtrado de datasets: descartar muestras de texto corto potencialmente sinteticas antes de construir corpus de entrenamiento o de analisis.
- Analisis de campanas de desinformacion en X/Twitter: agregar predicciones por cuenta o hilo para detectar patrones de generacion automatizada en textos de 20-30 palabras.
- Docencia y divulgacion: ejemplo practico de afinado de un encoder con Adafactor, gradient checkpointing y evaluacion OOD para cursos de NLP.
- Auditoria de pipelines de datos: comprobar si un lote de tuits recolectado contiene generaciones de modelos recientes no contemplados en el entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluacion zero-shot sobre tuits de Qwen3 no vistos, n = 2.562 (650 humanos + 1.912 Qwen3):

| Metrica | Valor |
|---|---|
| Macro F1 binario | 0,6371 |
| Accuracy | 0,6831 |
| F1 ponderado | 0,7007 |
| Precision ponderada | 0,7422 |
| Recall ponderado | 0,6831 |
| F1 clase IA / F1 clase humano | 0,77 / 0,51 |

Comparaciones citadas en la model card para el mismo protocolo: mBERT 0,594 de Macro F1 y ELECTRA-large 0,635, frente a 0,6371 de este checkpoint.

## Requisitos de hardware

- VRAM estimada: unos 1,1 GB en FP32 para los 278 millones de parametros, mas el overhead de activaciones en batches grandes; en FP16 baja a unos 0,6 GB.
- Cabe con holgura en cualquier GPU consumer: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, e incluso en GPU integradas con suficiente memoria compartida.
- GPU de datacenter (A100, H100) solo justificables para evaluacion a gran escala en batch; no son necesarias para inferencia interactiva.
- Despliegue: pipeline de transformers, Text Embeddings Inference (el repo esta marcado como compatible con endpoints), ONNX Runtime o TorchScript; no se publican pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder de 278 millones con contexto de 512 tokens, se espera un throughput alto en batch, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 OOD (Qwen3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdeberta-v3-base-tweets-ood-qwen | 278 M | 512 | 0,6371 | MIT | Hugging Face |
| mBERT (citado por el autor) | ~178 M | 512 | 0,594 | Apache 2.0 | Hugging Face |
| ELECTRA-large (citado por el autor) | ~335 M | 512 | 0,635 | Apache 2.0 | Hugging Face |
| Detectores estadisticos zero-shot (estudio del autor) | no aplica | variable | no disponible en la ficha | no disponible | no disponible |

La comparacion se limita a los datos que el autor cita en la model card; no hay resultados publicados para otros detectores de texto sintetico en este mismo benchmark.

## Limitaciones y advertencias

- Sesgos: el entrenamiento usa solo texto humano y generaciones de Llama3 y Mistral-7B en ingles; el modelo puede aprender sesgos estilisticos de esos generadores y del dominio Twitter.
- Alucinacion: no aplica en sentido generativo, pero si hay riesgo de falsos positivos y negativos; el F1 de la clase humano (0,51) es bajo frente al de la clase IA (0,77), lo que indica sesgo hacia predecir `ai`.
- Textos cortos: los tuits de 20-30 palabras aportan poca senal estilistica; el propio autor advierte que la precision mejora en pasajes largos.
- Idioma: afinado solo en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Uso disciplinario: el autor prohibe explicitamente usar el detector como evidencia unica en decisiones de integridad academica, moderacion o disciplinarias.
- Licencia MIT: permite uso comercial, pero el modelo es un checkpoint de investigacion con 0 descargas y sin validacion externa; no hay garantias de robustez en produccion.
- Fecha de publicacion inusual (diciembre de 2026) y ausencia de verificacion de los benchmarks (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vivek-Reddy18/mdeberta-v3-base-tweets-ood-qwen
- Perfil del autor: https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
