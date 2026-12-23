# tahamajs/bert-linformer-attention-sst2

## Resumen

`tahamajs/bert-linformer-attention-sst2` es un checkpoint de `bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `linformer_attention` de la libreria NeuralOps. El modelo esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE y se distribuye como pesos modulares de solo atencion mas cabeza de clasificacion, en lugar del modelo completo.

El interes practico esta en la reduccion de complejidad: Linformer aproxima la atencion con proyecciones lineales de las claves y los valores a una dimension baja, pasando de coste O(N^2) a O(N) en la longitud de secuencia. El autor reporta un 84,29 % de accuracy en la particion de validacion de SST-2 (872 muestras) tras un proceso de destilacion de representaciones en dos etapas ejecutado en una RTX 3090, frente al 91,63 % del profesor `bert-base-uncased` original.

Es un experimento de investigacion pequeno (39 descargas, 0 likes, creado en noviembre de 2026) orientado a validar el protocolo de destilacion de NeuralOps y a servir como pieza del "attention zoo" del proyecto, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atencion Linformer en lugar de softmax cuadratica |
| Parametros totales | 110 M (base BERT); los pesos publicados en el repo son solo de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; hereda la posicion maxima de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos de atencion; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); requiere cargar los pesos congelados de `bert-base-uncased` en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `linformer_attention`, que proyecta las matrices de claves y valores a una dimension reducida (proyeccion lineal de rango bajo), logrando una complejidad efectiva O(N) o O(N log N) frente a O(N^2). Los pesos base de BERT permanecen congelados y se inicializan desde el checkpoint original; el repositorio solo almacena los parametros de atencion destilados y la cabeza de clasificacion, que el shim de codigo remoto (`modeling_neuralops_bert.py`) aplica sobre la base.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", en dos etapas: primero alineacion de estados ocultos en subespacios y despues una combinacion de KL sobre logits y entropia cruzada de la tarea. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 232 pasos de optimizacion, 52,9 segundos de duracion, un throughput efectivo de 35.901 tokens/s y un pico de VRAM de 7.652 MB. El autor indica que el protocolo evita reservar VRAM para el profesor mediante cache offline de representaciones. No se detallan el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, salida de 2 clases.
- Clasificacion de secuencias cortas y medias propio de la tarea SST-2.
- Inferencia con coste de atencion lineal respecto a la longitud de secuencia, ventajoso en secuencias largas.
- Carga modular: reconstruccion de los pesos de atencion sobre la base BERT congelada.
- Integracion con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y con `AutoModelForSequenceClassification` mediante `trust_remote_code=True`.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Analisis de sentimiento de resenas y comentarios en ingles: el modelo devuelve una etiqueta binaria por secuencia, adecuado para pipelines de moderacion o analitica de opinion con volumen alto.
- Clasificacion de tickets de soporte por polaridad: util como filtro previo para enrutar quejas frente a mensajes neutros o positivos en un sistema de atencion al cliente.
- Monitorizacion de redes sociales: procesar lotes de publicaciones cortas con un coste de atencion lineal, lo que reduce el coste por documento frente a BERT estandar en secuencias largas.
- Base para experimentos de eficiencia: sirve como referencia para comparar mecanismos de atencion subcuadratica dentro del attention zoo de NeuralOps en tareas GLUE.
- Destilacion y ajuste fino ligero: al publicar solo los pesos de atencion (~55 MB), es adecuado para prototipar tecnicas de destilacion con huella de VRAM reducida.
- Clasificacion en entornos con GPU de gama media: el checkpoint cabe con holgura en tarjetas consumer y puede servir para demostraciones o pruebas de integracion de la libreria NeuralOps.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilacion | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 84,29 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4582 |
| Delta de accuracy | — | — | +33,37 % |

El autor clasifica el resultado como "Strong (>=80%)". No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB de pesos; en FP16 alrededor de 220 MB. Con los pesos de atencion en FP16 (~55 MB) mas la base BERT congelada, el pico de memoria en inferencia es inferior a 1 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor uso una RTX 3090 de 24 GB para el entrenamiento (pico de 7.652 MB).
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3060, RTX 4090 o superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 35.901 tokens/s durante el entrenamiento en RTX 3090; no se publican cifras de latencia en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-linformer-attention-sst2` | 110 M | 512 (heredado) | 84,29 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, ampliamente soportado |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo de Linformer sacrifica unos 7 puntos de accuracy frente al profesor a cambio de una atencion de complejidad lineal y un repositorio de pesos mucho mas ligero. Los modelos de referencia de la misma tarea ofrecen mayor precision y soporte de ecosistema, pero con atencion cuadratica estandar.

## Limitaciones y advertencias

- La accuracy de 84,29 % es notablemente inferior al profesor (91,63 %) y a otros modelos de sentimiento en SST-2; no es recomendable como sustituto directo en produccion.
- Solo soporta ingles y una unica tarea (clasificacion binaria de sentimiento); no es un modelo generalista.
- Requiere `trust_remote_code=True` y la libreria NeuralOps, lo que implica ejecutar codigo remoto y una dependencia adicional poco extendida.
- Los pesos publicados no son autocontenidos: dependen de descargar `bert-base-uncased` en tiempo de ejecucion, por lo que el tamano real en disco es mayor que los ~55 MB del repo.
- El modelo es un experimento con muy poca adopcion (39 descargas, 0 likes) y sin validacion independiente; los datos de benchmark provienen unicamente del autor.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios distintos de SST-2 (resenas de peliculas) por falta de generalizacion.
- La licencia MIT permite uso comercial, pero la base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- No se documentan sesgos especificos ni evaluaciones de robustez; al heredar los sesgos de BERT-base, es esperable un comportamiento desigual en variedades dialectales o dominios no representados en SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-linformer-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com
- Cita alternativa del autor: https://huggingface.co/Hooshaai/bert-linformer-attention-sst2
