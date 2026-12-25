# tahamajs/bert-gdn2-attention-sst2

## Resumen

`tahamajs/bert-gdn2-attention-sst2` es un checkpoint experimental de `bert-base-uncased` (110 millones de parametros, arquitectura transformer de 12 capas) en el que se han sustituido los bloques de atencion softmax cuadraticos por el mecanismo `gdn2_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) o O(N log N)). Lo publica el autor tahamajs (Mohammad Taha Majlesi, asociado a Hoosha AI) y esta orientado a clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE.

El modelo se ha obtenido mediante un protocolo de destilacion de representaciones en cache (sin asignacion de VRAM para el modelo profesor), ejecutado en una unica NVIDIA GeForce RTX 3090 de 24 GB durante 65,3 segundos y 8 pasos de optimizacion. El repositorio almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y reconstruye el resto de los pesos congelados de BERT desde el modelo base mediante codigo remoto.

Es relevante como pieza de investigacion sobre atencion subcuadratica aplicada a BERT, pero sus resultados empiricos son muy debiles: 49,08 % de exactitud en SST-2 frente al 91,63 % del BERT base profesor, es decir, un rendimiento cercano al azar en una tarea binaria. Debe tratarse como una sonda exploratoria, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atencion `gdn2_attention` subcuadratica en lugar de atencion softmax cuadratica |
| Parametros totales | 110 M (arquitectura base BERT-base); ~55 MB en pesos de atencion y cabeza en FP16 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (arquitectura base BERT-base, tipicamente 512 tokens) |
| Tipos de cuantizacion | FP16 (pesos serializados en `attention_weights.safetensors`); no se documentan otras |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (solo atencion y cabeza de clasificacion, FP16); reconstruccion del base desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza los bloques de atencion multi-cabeza estandar (O(N²)) en las 12 capas por el mecanismo `gdn2_attention`, que segun la model card ofrece una complejidad operativa efectiva O(N) o O(N log N). Los pesos congelados del modelo base no se re-suben: el repositorio contiene solo los parametros de atencion y la cabeza de clasificacion en FP16, y un modulo de codigo remoto (`modeling_neuralops_bert.py`) inicializa el BERT base y aplica los pesos destilados en tiempo de carga. Requiere `trust_remote_code=True` o la API de carga de la libreria NeuralOps.

El entrenamiento sigue el protocolo de destilacion de representaciones en cache de NeuralOps, en dos fases: una primera etapa de alineacion de subespacios ocultos y una segunda etapa de KL sobre logits mas entropia cruzada de la tarea. Se ejecuto en una RTX 3090 (24 GB) con 8 pasos de optimizacion, 65,3 segundos de duracion, throughput efectivo de 1004,2 tokens/s y un pico de VRAM de 23021 MB. La evaluacion se realizo sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre la tarea SST-2 (salida: 0 = negativo, 1 = positivo).
- Inferencia de secuencia de texto con tokenizer de `bert-base-uncased`.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) o via `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de pensamiento.
- Soporte multilingue no disponible: solo ingles.
- Capacidad de entender contextos largos no verificada (sin datos experimentales mas alla de SST-2).

## Casos de uso

- Investigacion sobre atencion subcuadratica: banco de pruebas para comparar el impacto de sustituir atencion cuadratica por `gdn2_attention` en un transformer estandar de 110 M de parametros, reutilizando el harness de NeuralOps.
- Experimentos de destilacion con representaciones en cache: el checkpoint sirve para validar el protocolo NeuralOps de destilacion sin asignacion de VRAM del profesor, comparando coste y convergencia frente a metodos clasicos.
- Reproduccion de resultados academicos: permite reproducir la tabla de evaluacion de la model card (profesor BERT base, estudiante pre-KD y estudiante post-KD) en un entorno con una sola GPU consumer.
- Estudio de serializacion modular de pesos: util paravalidar el enfoque de subir solo `attention_weights.safetensors` (~55 MB) y reconstruir el base en tiempo de carga.
- Docencia y formacion: ejemplo practico de como se integra un mecanismo de atencion alternativo en Hugging Face con `trust_remote_code=True`.
- Linea base negativa en benchmarks: al obtener ~49 % de exactitud en una tarea binaria, sirve como referencia de que un mecanismo de atencion mal calibrado o insuficientemente entrenado no supera el azar.
- No es adecuado para analisis de sentimiento en produccion ni para clasificacion de textos reales por su baja precision.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor `bert-base-uncased` | Estudiante pre-KD (`gdn2_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Exactitud GLUE SST-2 | 91,63 % | 50,92 % | 49,08 % | -1,83 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,6984 | - |

Telemetria de entrenamiento en NVIDIA GeForce RTX 3090 24 GB: 65,3 s, 8 pasos de optimizacion, 1004,2 tokens/s, pico de VRAM de 23021 MB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de atencion son unos 55 MB en FP16, pero hay que cargar tambien el BERT base congelado (110 M de parametros, aproximadamente 440 MB en FP16 o 110 MB en int8), por lo que se recomienda contar con al menos 2-4 GB de VRAM para inferencia por lotes moderados.
- GPU recomendadas: RTX 3090 (fue la GPU usada en el entrenamiento), RTX 4090, A100, H100. Ningun requisito de hardware superior al de un BERT-base estandar.
- Si cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4070, etc.) y en CPU.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`), o exportacion a ONNX/TorchScript no documentada. vLLM, llama.cpp, Ollama y TGI no estan soportados de forma documentada.
- Latencia y throughput: 1004,2 tokens/s durante el entrenamiento en RTX 3090; no se reportan metricas de inferencia ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-gdn2-attention-sst2` | 110 M (BERT-base) | no disponible | 49,08 % | MIT | Hugging Face, codigo remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens (estandar) | 91,63 % | Apache 2.0 | Hugging Face |
| Modelos de sentimiento BERT-base fine-tuned en SST-2 (clase estandar) | 110 M | 512 tokens | en torno a 92-94 % (referencia de la tarea) | Apache 2.0 / MIT segun checkpoint | Hugging Face |

El modelo no es comparable en rendimiento con BERT-base fine-tuned estandar: pierde mas de 42 puntos de exactitud frente a su propio profesor. Su interes es exclusivamente experimental en el ambito de atencion subcuadratica y destilacion modular.

## Limitaciones y advertencias

- Exactitud de 49,08 % en SST-2, equivalente a un clasificador aleatorio en una tarea binaria; no debe usarse en aplicaciones reales.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero si un riesgo muy alto de predicciones incorrectas y no calibradas.
- Solo soporta ingles; no hay datos de comportamiento en otros idiomas.
- Requiere `trust_remote_code=True` para cargar los pesos, lo que implica ejecutar codigo remoto del repositorio y revisar su seguridad antes de usarlo en produccion.
- La arquitectura `gdn2_attention` no es estandar en transformers; el soporte depende de la libreria NeuralOps y de codigo propio del autor, con lo que la portabilidad a otros runtimes (vLLM, TGI, ONNX) no esta garantizada.
- La licencia MIT permite uso comercial del checkpoint, pero conviene verificar la licencia y los pesos del modelo base `bert-base-uncased` (Apache 2.0) al redistribuir.
- Los pesos subidos son solo de atencion y cabeza (~55 MB); sin acceso al BERT base original el modelo no es funcional.
- El entrenamiento fue muy corto (8 pasos, 65,3 s) y con una unica GPU; no hay validacion sobre otros splits ni sobre otras tareas de GLUE.
- No se reportan estudios de sesgo, robustez frente a adversariales ni evaluacion de calibracion mas alla de la entropia cruzada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-gdn2-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Referencia alternativa citada en la model card: https://huggingface.co/Hooshaai/bert-gdn2-attention-sst2
