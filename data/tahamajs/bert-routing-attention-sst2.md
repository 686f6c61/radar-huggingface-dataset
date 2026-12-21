# tahamajs/bert-routing-attention-sst2

## Resumen

`tahamajs/bert-routing-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `routing_attention` de la libreria NeuralOps. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion de representaciones en cache, sin asignacion de VRAM para el modelo profesor. Lo publica el autor Taha Majlesi (asociado a Hoosha AI) bajo licencia MIT.

Su relevancia es fundamentalmente metodologica: demuestra que es posible sustituir la atencion cuadratica estandar por una atencion subcuadratica (complejidad efectiva O(N) u O(N log N)) en un BERT-Base de 110 millones de parametros y recuperar parte del rendimiento perdido mediante destilacion. El checkpoint almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (aproximadamente 55 MB), reconstruyendo los pesos base congelados de `bert-base-uncased` en tiempo de carga mediante codigo remoto.

El resultado final es modesto: 76,15 % de exactitud en la particion de validacion de SST-2, frente al 91,63 % del profesor `bert-base-uncased` original, lo que supone una brecha de 15,48 puntos porcentuales. Es, por tanto, una pieza de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `routing_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 millones (base `bert-base-uncased`); el checkpoint almacena solo pesos de atencion y cabeza de clasificacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) con codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza la atencion multi-cabeza softmax cuadratica por `routing_attention`, un mecanismo de atencion subcuadratica con complejidad operativa efectiva O(N) u O(N log N). Los pesos base de BERT permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan de forma modular en un unico archivo safetensors de unos 55 MB.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation: alineacion de subespacio oculto en una primera etapa y ajuste con divergencia KL frente a los logits del profesor mas entropia cruzada de la tarea en la segunda. El profesor es el propio `bert-base-uncased` ajustado a SST-2, con sus representaciones cacheadas de forma offline para evitar reservar VRAM adicional. La ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 (24 GB, Ampere) durante 55,0 segundos, con 83 pasos de optimizacion, un rendimiento efectivo de 12.352,9 tokens por segundo y un pico de VRAM de 8.657 MB.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Clasificacion de secuencias de texto en general mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a traves de la API `load_pretrained_bert` del zoo de NeuralOps, que reconstruye la atencion sobre el BERT base.
- Inferencia con pesos de atencion subcuadraticos, pensados para reducir el coste asintotico en secuencias largas.
- Soporte de tool calling, agentes, generacion de texto, vision o audio: no disponible (el modelo es exclusivamente de clasificacion).
- Capacidades multilingues: no disponibles; el modelo esta entrenado y evaluado solo en ingles.

## Casos de uso

- Analisis de sentimiento en resenas y comentarios en ingles: el modelo devuelve una probabilidad binaria de sentimiento util para agregar opiniones de producto o redes sociales en pipelines de analitica, siempre que se acepte su exactitud del 76,15 %.
- Filtrado rapido de contenido en un pipeline de moderacion: como primera etapa de triaje sobre textos cortos en ingles, con un modelo ligero (55 MB descargados) que se puede desplegar en CPU o GPU de gama baja.
- Investigacion sobre atencion subcuadratica: sirve como referencia reproducible para estudiar el impacto de `routing_attention` frente a MHA cuadratica en tareas GLUE, con todos los hiperparametros de destilacion documentados.
- Prototipado de destilacion de representaciones: el protocolo de cache offline permite reproducir el ajuste con profesor sin asignar VRAM adicional, util en entornos con una sola GPU de 24 GB.
- Clasificacion de secuencias cortas en entornos con memoria limitada: al cargar solo 55 MB de pesos de atencion y reutilizar el BERT base congelado, encaja en despliegues donde no se quiere duplicar el almacenamiento del modelo completo.
- Evaluacion comparativa de mecanismos de atencion: el checkpoint puede integrarse en el zoo de NeuralOps junto a otras variantes de atencion para comparar exactitud y coste computacional en SST-2.
- Docencia y formacion: ejemplo autocontenido de sustitucion de atencion y destilacion con codigo de inferencia en una sola llamada desde Hugging Face Hub.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`routing_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 50,92 % | 76,15 % | +25,23 pp |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,5551 | Convergido |

Telemetria de entrenamiento: RTX 3090 24 GB, 55,0 s, 83 pasos, 12.352,9 tokens/s, pico de 8.657 MB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descarga 55 MB en FP16, pero al reconstruir el BERT base congelado se necesita cargar el modelo completo de 110 M de parametros (aproximadamente 450 MB en FP32 o 220 MB en FP16).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una RTX 3090 de 24 GB, pero la inferencia cabe en GPUs de 4-8 GB sin problema.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican mediciones de inferencia; el unico dato de throughput es el de entrenamiento (12.352,9 tokens/s en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-routing-attention-sst2` | 110 M (base) + atencion modular | No disponible | 76,15 % | MIT | Hugging Face Hub |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face Hub |
| Variantes de atencion subcuadratica en el zoo NeuralOps | No disponible | No disponible | No disponible | MIT (repositorio) | GitHub NeuralOps |

No hay datos publicados en la informacion disponible para comparar con otros modelos de atencion subcuadratica (por ejemplo, variantes de Linformer, Performer o BigBird) en SST-2.

## Limitaciones y advertencias

- Brecha de rendimiento notable: 76,15 % frente al 91,63 % del profesor, lo que lo hace inadecuado para aplicaciones de produccion que exijan precision alta.
- El estudiante pre-destilacion tenia un 50,92 % de exactitud, practicamente azar; conviene validar el checkpoint destilado antes de cualquier uso.
- Solo ingles y solo clasificacion binaria de sentimiento; no es un modelo generativo ni soporta otras tareas.
- Requiere `trust_remote_code=True` y la libreria NeuralOps, lo que introduce dependencia de codigo remoto y riesgo de seguridad en entornos no controlados.
- El checkpoint no incluye los pesos base completos; la reconstruccion depende de descargar `bert-base-uncased` y de que el shim remoto siga disponible.
- Sesgos: no se documentan analisis de sesgo; al heredar el BERT base en ingles, arrastra los sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede producir clasificaciones erroneas con alta confianza en dominios fuera de SST-2.
- Restricciones de licencia: MIT permite uso comercial, pero la dependencia de `bert-base-uncased` (Apache 2.0) y del codigo NeuralOps debe verificarse por separado.
- El modelo se publica con fecha de creacion en 2026 y sin descargas ni likes significativos; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-routing-attention-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
