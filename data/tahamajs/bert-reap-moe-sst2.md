# tahamajs/bert-reap-moe-sst2

## Resumen

`tahamajs/bert-reap-moe-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `reap_moe` de la libreria NeuralOps. El modelo esta especializado en clasificacion binaria de sentimiento (tarea SST-2 del benchmark GLUE) y se distribuye como un conjunto modular de pesos de atencion y cabeza de clasificacion en FP16 (~55 MB), que se combinan en tiempo de carga con los pesos congelados del BERT base.

El autor, Taha Majlesi (Hoosha AI), lo presenta como una demostracion de atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la MHA estandar) destilada sobre el profesor `bert-base-uncased` mediante un protocolo de destilacion con cache offline de representaciones, ejecutado en una unica NVIDIA GeForce RTX 3090 de 24 GB en 49,5 segundos y 240 pasos de optimizacion.

Su relevancia es fundamentalmente metodologica: muestra que es posible reemplazar la atencion cuadratica de un transformer preentrenado por un mecanismo alternativo y recuperar (o superar ligeramente) la precision del profesor en una tarea concreta, con un coste de almacenamiento muy reducido. No es un modelo de proposito general ni un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas) con atencion `reap_moe` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (heredados de `bert-base-uncased`; el repo solo almacena los pesos de atencion y la cabeza de clasificacion) |
| Parametros activos | No disponible (la model card no detalla la configuracion de expertos de `reap_moe`) |
| Longitud de contexto | No disponible (la model card no especifica la ventana; el BERT base original admite 512 tokens) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) con codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye las 12 capas de atencion multi-cabeza estandar por el mecanismo `reap_moe` implementado en NeuralOps. La model card describe una complejidad operativa efectiva subcuadratica (O(N) u O(N log N)) frente a la O(N^2) de la MHA convencional, lo que en teoria permite escalar la longitud de secuencia con un coste menor. No se detalla en la informacion disponible el numero de expertos, el mecanismo de enrutamiento ni la formulacion exacta de `reap_moe`.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una destilacion en dos etapas (alineamiento de subespacio oculto en la etapa 1, y KL sobre logits mas entropia cruzada de la tarea en la etapa 2) con las representaciones del profesor cacheadas de forma offline, de modo que el profesor no ocupa VRAM durante el ajuste. Se ejecuto sobre una RTX 3090 de 24 GB en 49,5 segundos, con 240 pasos de optimizacion, un throughput efectivo de 39.720,3 tokens/s y un pico de VRAM de 8.365 MB. El conjunto de evaluacion es la particion de validacion de SST-2 (872 ejemplos de clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (salida de 2 clases: 0 = negativo, 1 = positivo).
- Razonamiento de lenguaje natural limitado a la tarea de clasificacion para la que fue ajustado; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- No dispone de modo de pensamiento, vision ni audio.
- Carga mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`, o a traves de la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve directamente una etiqueta binaria positiva/negativa, adecuado para pipelines de moderacion o monitorizacion de opinion a gran escala.
- Clasificacion de tickets de soporte por tono: integrar el modelo en un flujo que etiquete quejas como negativas para priorizarlas o enrutarlas a un equipo humano.
- Filtrado previo en pipelines de datos: descartar o marcar documentos con polaridad negativa antes de un analisis mas costoso, aprovechando el bajo coste de inferencia de un encoder de 110 M.
- Investigacion sobre atencion subcuadratica: servir como referencia reproducible para comparar `reap_moe` frente a MHA estandar en una tarea GLUE concreta, con pesos de solo ~55 MB.
- Evaluacion de tecnicas de destilacion con cache offline: el checkpoint documenta el protocolo y las metricas (240 pasos, 49,5 s en RTX 3090), util como linea base para experimentos de destilacion.
- Prototipado rapido en entornos con VRAM limitada: al cargar solo los pesos de atencion y la cabeza sobre el BERT base congelado, el modelo cabe en GPUs de consumo y permite iterar sin aprovisionar hardware de datacenter.
- Benchmark interno de latencia y throughput en clasificacion de secuencias cortas: util para validar integraciones con `transformers` y con la API de NeuralOps.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 ejemplos):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`reap_moe`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 91,63 % | 91,74 % | +0,11 % |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2696 | Convergido |

Telemetria de entrenamiento (RTX 3090 24 GB): 49,5 s, 240 pasos, 39.720,3 tokens/s, pico de VRAM 8.365 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo (BERT base de 110 M en FP16) ocupa del orden de 220 MB de pesos, mas activaciones; el repo descarga solo ~55 MB de pesos de atencion y cabeza. La model card no publica una cifra de VRAM de inferencia.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre es suficiente para inferencia en FP16; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 8.365 MB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato modular con codigo remoto complica su uso en servidores de inferencia estandar.
- Latencia y throughput estimados: no disponible para inferencia; el unico dato publicado es el throughput de entrenamiento (39.720,3 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-reap-moe-sst2` | 110 M (BERT base) | No disponible | 91,74 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, `transformers` nativo |
| BERT base ajustado en SST-2 (referencia habitual en GLUE) | 110 M | 512 tokens | En torno al 92-93 % en la literatura GLUE | Apache 2.0 | Multiples checkpoints en Hugging Face |

La comparativa se limita a variantes de BERT base porque la model card no ofrece datos frente a otros mecanismos de atencion subcuadratica (por ejemplo, variantes lineales o basadas en SSM). No se dispone de cifras publicadas en la informacion proporcionada para esos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; al derivar de `bert-base-uncased` y entrenarse solo en SST-2 (resenas de cine), hereda los sesgos del corpus y del profesor.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erroneas con alta confianza en dominios distintos al de entrenamiento (por ejemplo, texto tecnico o dominios especializados).
- Limitaciones de contexto e idioma: solo ingles y una unica tarea (clasificacion binaria de sentimiento); no se especifica la longitud maxima de secuencia soportada por `reap_moe`.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; sin embargo, el modelo base `bert-base-uncased` tiene licencia Apache 2.0 y el codigo remoto de NeuralOps debe revisarse antes de desplegarlo en produccion.
- Caveats para produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; el repo almacena solo pesos de atencion y cabeza, por lo que la carga depende de descargar `bert-base-uncased` por separado; el modelo tiene 58 descargas y 0 likes, sin validacion externa conocida; la model card mezcla dos bloques de citacion con organizaciones distintas (tahamajs y Hooshaai), lo que conviene verificar antes de citarlo.
- La model card incluye emojis y afirmaciones de rendimiento no verificadas de forma independiente; los numeros de benchmark proceden unicamente del autor.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-reap-moe-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Checkpoint relacionado citado en la model card: https://huggingface.co/Hooshaai/bert-reap-moe-sst2
