# tahamajs/bert-kda-attention-sst2

## Resumen

`tahamajs/bert-kda-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que las doce capas de atencion softmax cuadratica del transformer original han sido sustituidas por el mecanismo `kda_attention` de la libreria NeuralOps, desarrollada por Taha Majlesi. El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles), y su proposito es servir como referencia empirica de que un mecanismo de atencion subcuadratico puede recuperar buena parte del rendimiento de la atencion cuadratica clasica mediante destilacion de representaciones.

La relevancia del checkpoint es mas metodologica que de producto: demuestra el protocolo de destilacion con cache offline de representaciones del profesor (sin asignar VRAM al teacher durante el entrenamiento) y una serializacion modular que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo la base BERT congelada en tiempo de carga. El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 en 50,1 segundos y 138 pasos de optimizacion.

Se trata de un modelo pequeno (base BERT de 110 M de parametros, contexto estandar de 512 tokens), especializado exclusivamente en clasificacion de sentimiento binaria en ingles y con licencia MIT. No es un modelo generativo ni un asistente conversacional: es una pieza de investigacion reproducible para evaluar mecanismos de atencion eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `kda_attention` subcuadratica (O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110 M (base BERT-base-uncased) + cabeza de clasificacion; pesos publicados: solo atencion y cabeza (~55 MB FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita en la model card; heredada de BERT-base (512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos publicados (`attention_weights.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (atencion y cabeza en FP16, ~55 MB); la base BERT se descarga por separado desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las doce capas el bloque de multi-head attention cuadratico por `kda_attention`, un mecanismo de la familia de atencion subcuadratica de la NeuralOps Attention Zoo. La model card declara complejidad efectiva O(N) u O(N log N) frente a O(N^2) del MHA estandar, aunque no se detalla la formulacion matematica concreta del mecanismo ni se aportan mediciones de latencia o memoria frente a la atencion original.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation: primero una fase de alineamiento de subespacio oculto (Stage 1) y despues una fase de KL sobre logits mas entropia cruzada de la tarea (Stage 2). El profesor es el propio `bert-base-uncased` afinado en SST-2, cuyas representaciones se cachean offline para no ocupar VRAM durante el entrenamiento. Se ejecuto en una RTX 3090 de 24 GB con 138 pasos totales, 50,1 segundos de duracion, throughput de 22.582,4 tokens/s y un pico de 14.485 MB de VRAM. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, con salida de logits de dos clases.
- Razonamiento linguistico limitado al encoder BERT-base subyacente; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No dispone de modo thinking, vision ni audio.
- Capacidad especial: mecanismo de atencion subcuadratico intercambiable, pensado para estudiar eficiencia computacional en tareas de clasificacion.

## Casos de uso

- Investigacion sobre atencion eficiente: usar el checkpoint como linea base para comparar `kda_attention` con softmax cuadratico en SST-2, midiendo la perdida de exactitud frente al profesor (91,63 % frente a 78,56 %).
- Reproduccion de experimentos de destilacion: validar el protocolo Cached Representation Distillation de NeuralOps con un coste de computo minimo (50 segundos en una RTX 3090).
- Analisis de sentimiento en ingles a pequena escala: clasificar resenas o comentarios binarios cuando la precision exigida no sea critica y se priorice un modelo ligero.
- Benchmark de mecanismos de atencion: integrar el checkpoint en un pipeline de evaluacion comparativa de la Attention Zoo de NeuralOps sobre GLUE.
- Docencia y formacion: ejemplo practico de sustitucion modular de bloques de atencion y serializacion de pesos parciales en FP16.
- Pruebas de integracion de la libreria `neuralops`: verificar la API `load_pretrained_bert` y `load_surgeried_model` en entornos de desarrollo antes de escalar a otros modelos del zoo.
- Prototipado de clasificadores de texto con `trust_remote_code=True` en Hugging Face Transformers, siempre que se acepte el coste de cargar la base BERT congelada ademas de los pesos de atencion.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`kda_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 52,98 % | 78,56 % | +25,57 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,6813 | convergido |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados ocupan ~55 MB en FP16, pero la carga completa requiere inicializar la base `bert-base-uncased` (110 M de parametros, ~450 MB en FP32 o ~220 MB en FP16). En la practica, menos de 1 GB de VRAM para inferencia en FP16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento documentado se realizo en una RTX 3090 (24 GB) con un pico de 14.485 MB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (requiere el shim `modeling_neuralops_bert.py`), API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican mediciones de inferencia; solo se documenta el throughput de entrenamiento (22.582,4 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-kda-attention-sst2` | 110 M (base) + atencion kda | no disponible (heredado de BERT: 512) | 78,56 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | no disponible en la informacion proporcionada | MIT | Hugging Face |

## Limitaciones y advertencias

- Exactitud notablemente inferior al profesor: 78,56 % frente a 91,63 % en SST-2, una diferencia de 13,07 puntos que lo hace inadecuado para produccion con requisitos de precision altos.
- Solo clasificacion binaria de sentimiento en ingles; no admite otras tareas sin reentrenamiento.
- No es un modelo generativo: no puede emplearse para resumen, traduccion, codigo ni dialogos.
- Riesgo de sesgos heredados de `bert-base-uncased` y de la composicion de SST-2 (resenas de cine en ingles), sin analisis de sesgo publicado.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas en dominios alejados del entrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en entornos sensibles.
- Dependencia de la libreria `neuralops` y de la descarga de `bert-base-uncased` desde el Hub en tiempo de carga; no es un checkpoint autocontenido.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0 y debe respetarse por separado.
- Sin datos publicados sobre latencia, memoria en inferencia ni comportamiento con secuencias largas, a pesar de la promesa de complejidad subcuadratica.
- Modelo con 91 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-kda-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
