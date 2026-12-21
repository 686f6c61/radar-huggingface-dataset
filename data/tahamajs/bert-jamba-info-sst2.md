# tahamajs/bert-jamba-info-sst2

## Resumen

`tahamajs/bert-jamba-info-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `jamba_info` de la libreria NeuralOps. El modelo se ha destilado especificamente para la tarea de clasificacion binaria de sentimiento SST-2 del benchmark GLUE, en ingles, y se distribuye bajo licencia MIT.

Su interes practico es doble: por un lado, sirve como banco de pruebas reproducible de atencion subcuadratica ($O(N)$ o $O(N \log N)$) frente a la atencion cuadratica estandar; por otro, demuestra un protocolo de destilacion con cache offline de representaciones que evita reservar VRAM para el modelo profesor. El repositorio almacena solo los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y el codigo remoto reconstruye la base congelada de BERT al vuelo.

Se trata, por tanto, de un modelo de investigacion y validacion, no de un clasificador de sentimiento de proposito general: su accuracy en SST-2 es de 76,83 %, muy por debajo del 91,63 % del profesor BERT-base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `jamba_info` subcuadratica en las 12 capas |
| Parametros totales | 110 millones (base `bert-base-uncased`); se distribuyen solo los pesos de atencion y la cabeza (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; hereda la de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) + codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye la atencion multi-cabeza estandar por el mecanismo `jamba_info`, que reduce la complejidad operativa efectiva de $O(N^2)$ a $O(N)$ o $O(N \log N)$. El resto de la pila (embeddings, capas feed-forward, normalizacion) se mantiene congelada y se inicializa desde el checkpoint original de BERT en tiempo de carga, de modo que el repositorio solo contiene los parametros entrenados de atencion y la cabeza de clasificacion.

El entrenamiento sigue el Protocolo de Destilacion con Representaciones en Cache de NeuralOps, con alineamiento offline de representaciones del profesor (sin asignar VRAM al profesor) y dos etapas: alineamiento de subespacio oculto (Stage 1) y ajuste con KL sobre logits mas entropia cruzada de la tarea (Stage 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, durante 51,9 segundos, con 130 pasos de optimizacion, un throughput efectivo de 20.511,1 tokens/s y un pico de VRAM de 14.796 MB. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, salida mediante `AutoModelForSequenceClassification` con dos logits.
- Atencion subcuadratica `jamba_info` en todas las capas, pensada para evaluar eficiencia asintotica frente a atencion cuadratica.
- Carga modular: reconstruccion de la base BERT congelada y aplicacion de los pesos de atencion destilados mediante codigo remoto (`trust_remote_code=True`) o la API `neuralops.hub`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador de secuencias.
- Capacidad multilingue: no disponible; solo ingles.
- No se documentan etiquetas think ni modos de pensamiento.

## Casos de uso

- Analisis de sentimiento sobre resenas de producto o comentarios en ingles: el modelo devuelve una etiqueta binaria por secuencia, adecuado para pipelines de etiquetado por lotes donde la precision de 76,83 % en SST-2 sea aceptable.
- Banco de pruebas de atencion subcuadratica: permite comparar empiricamente `jamba_info` frente a atencion softmax cuadratica en una tarea estandar de GLUE con un coste de descarga de 55 MB.
- Validacion de protocolos de destilacion sin VRAM del profesor: sirve como referencia reproducible del protocolo de cache offline de NeuralOps sobre una GPU de consumo (RTX 3090).
- Filtrado previo de datos en investigacion: clasificacion rapida de pares frase-etiqueta para depurar conjuntos de sentimiento antes de entrenar modelos mayores.
- Docencia y experimentacion en eficiencia de transformers: ejemplo minimo de sustitucion de bloques de atencion en un encoder conocido y ampliamente documentado.
- Integracion en pipelines de evaluacion de la libreria NeuralOps: carga mediante `load_surgeried_model` o `load_pretrained_bert` para pruebas de regresion del zoo de atenciones.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`jamba_info`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,38 % | 76,83 % | +25,46 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,5337 | Convergido |

El modelo destilado recupera 25,46 puntos sobre el estudiante sin destilar, pero sigue 14,80 puntos por debajo del profesor BERT-base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio descarga unos 55 MB en FP16, pero al reconstruir la base `bert-base-uncased` (110 M de parametros) el consumo en FP16 ronda 0,4-0,5 GB, mas activaciones; es holgadamente ejecutable en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 14.796 MB, aunque ese pico corresponde al proceso de destilacion, no a la inferencia.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` (`load_surgeried_model`, `load_pretrained_bert`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de rendimiento es el throughput de entrenamiento de 20.511,1 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-jamba-info-sst2` | 110 M (base) | 512 (heredado) | 76,83 % | MIT | Hugging Face, 59 descargas |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (en esta evaluacion) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned en SST-2 | 125 M | 512 | No disponible en la informacion | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia porque no hay datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada: 76,83 % en SST-2 frente al 91,63 % de BERT-base; no es apto para produccion donde se exija alta exactitud en clasificacion de sentimiento.
- Dominio restringido: entrenado y evaluado solo en SST-2 (ingles); el comportamiento fuera de ese dominio no esta documentado.
- Solo ingles: no hay soporte multilingue.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo remoto del autor y anadir una dependencia no estandar.
- Pesos modulares: el repositorio no contiene la base completa; la carga depende de descargar `bert-base-uncased` por separado, con el riesgo de versionado asociado.
- Sesgos: no se documentan analisis de sesgo; al heredar la base de BERT y entrenarse en SST-2, es previsible que arrastre los sesgos del corpus original y del dataset de resenas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir etiquetas erroneas con alta confianza en entradas ambiguas o fuera de distribucion.
- Licencia MIT: permite uso comercial, pero el codigo remoto y la base BERT tienen sus propias condiciones (la base es Apache 2.0).
- Modelo de investigacion con pocas descargas (59) y sin validacion independiente; no se recomienda su uso en sistemas criticos.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-jamba-info-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Cita alternativa referenciada en la model card: https://huggingface.co/Hooshaai/bert-jamba-info-sst2
