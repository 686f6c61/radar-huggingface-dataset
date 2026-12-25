# tahamajs/bert-comp-direct-svd-sst2

## Resumen

`bert-comp-direct-svd-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) mediante compresión física con el motor `DirectSVDCompressor` de la librería NeuralOps y un posterior ajuste con LoRA. El modelo reduce el número de parámetros un 72,73 % (de 109.483.778 a 29.859.842) aplicando una factorización SVD truncada de rango k=32 sobre las capas lineales, lo que supone una ratio de compresión física de 3,67x y un tamaño de pesos de 57,1 MB.

El problema que aborda es la reducción de huella de modelos BERT ya ajustados para tareas concretas (aquí GLUE SST-2) sin reentrenar desde cero. Es relevante como pieza de una zoo de compresión reproducible: el repositorio documenta una evaluación Pareto multi-rango (k=256, 128, 64 y 32) sobre la partición de validación de SST-2 (872 muestras) y publica la telemetría completa en `compression_summary.json`.

La advertencia principal es de rendimiento: el modelo declara una accuracy de 50,92 % en SST-2 frente al 91,63 % del profesor sin comprimir, una caída de 40,71 puntos que lo sitúa cerca del azar en una tarea binaria. Se trata, por tanto, de un artefacto de investigación sobre compresión, no de un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, D=768, con capas lineales factorizadas por SVD truncada (rango k=32) y adaptadores LoRA de curación |
| Parametros totales | 29.859.842 (checkpoint comprimido); 109.483.778 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT acepta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32 por defecto de PyTorch) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); requiere reconstruir la topología comprimida con NeuralOps antes de cargar |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimensión 768, ajustado previamente en GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint se aplica `DirectSVDCompressor`, un operador de compresión que sustituye capas lineales por sus factores de baja dimensión obtenidos mediante SVD truncada. En el rango de exhibición (k=32) la reducción de parámetros es del 72,73 % y la ratio de compresión física de 3,667x.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2. La política de NeuralOps aplica una curación LoRA dirigida (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. En los cuatro rangos evaluados (k=256, 128, 64 y 32) la curación LoRA se aplicó y el resultado final quedó en torno al 50,7-50,9 %, es decir, el ajuste no recuperó la precisión del profesor. El paquete incluye `config.json` con `compression_method: "direct_svd"` y `compression_rank: 32`, `compression_summary.json` con la telemetría de los cuatro rangos y los activos estándar del tokenizador `bert-base-uncased`.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto de una sola frase o párrafo corto.
- Extracción de características contextuales mediante el encoder BERT subyacente, reutilizable para otras tareas de clasificación si se reajusta la cabeza.
- Inferencia por lotes en CPU y GPU con PyTorch y `transformers`, siempre que se reconstruya antes la topología comprimida con NeuralOps.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni modo de pensamiento: es un modelo discriminativo, no generativo.
- No dispone de capacidades de visión, audio ni multilingües más allá del inglés.
- El tamaño reducido (57,1 MB de pesos) permite cargas rápidas y despliegues en entornos con memoria muy limitada.

## Casos de uso

- Investigación en compresión de modelos: sirve como punto de referencia reproducible para comparar `direct_svd` frente a otras técnicas (poda, cuantización, destilación) sobre un mismo profesor y un mismo conjunto de evaluación, gracias a la telemetría multi-rango publicada.
- Validación de pipelines de compresión en CI: el repositorio incluye un script de reconstrucción y carga que permite comprobar en integración continua que el checkpoint se reconstruye y ejecuta sin errores tras cambios en la librería NeuralOps.
- Docencia y demostración de SVD truncada: el modelo ilustra de forma tangible el compromiso entre ratio de compresión (3,67x) y degradación de accuracy (-40,71 puntos), útil en materiales sobre eficiencia de modelos.
- Pruebas de despliegue en dispositivos con restricciones severas de memoria: con 57,1 MB de pesos, es viable cargarlo en entornos embebidos o contenedores pequeños para validar el flujo de inferencia antes de sustituirlo por un modelo con precisión útil.
- Base para experimentos de recuperación: al estar documentada la receta LoRA (r=8, 50 pasos, lr=2e-4), puede utilizarse como punto de partida para investigar estrategias de curación más agresivas que recuperen la precisión del profesor.
- Generación de conjuntos de datos sintéticos de evaluación de robustez: su comportamiento cercano al azar lo convierte en un caso de control útil para calibrar métricas y detectar fugas de datos en pipelines de evaluación de sentimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint k=32) | 50,92 % |
| GLUE SST-2, validacion, accuracy zero-shot (k=32) | 52,06 % |
| Profesor `bert-base-uncased` ajustado en SST-2 (referencia del autor) | 91,63 % |
| Diferencia frente al profesor (parity delta) | -40,71 puntos |

Evaluación Pareto multi-rango publicada en la model card (872 muestras de validación, RTX 3090):

| Rango (k) | Ratio fisica | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada (LoRA) | Parity vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 57,00 % | 50,92 % | -40,71 |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 53,67 % | 50,69 % | -40,94 |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 50,92 % | 50,92 % | -40,71 |
| 32 (checkpoint publicado) | 3,67x | 29.859.842 (-72,7 %) | 52,06 % | 50,92 % | -40,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (29,86 M de parámetros, unos 120 MB de pesos más activaciones); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GTX 1650, RTX 3060 o incluso en CPU.
- Cabe en GPU de consumo sin ninguna restricción práctica por memoria; el cuello de botella es la reconstrucción de la topología comprimida, no la VRAM.
- Opciones de despliegue: PyTorch con `transformers` (clase `BertForSequenceClassification`) más la librería `neuralops` para reconstruir la topología; la model card menciona también una API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` no es directamente convertible a GGUF sin un paso de exportación adicional.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato temporal es el presupuesto de 45 s para la curación LoRA durante la evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-direct-svd-sst2` (k=32) | 29,86 M | No disponible (base: 512) | 50,92 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` ajustado en SST-2 (profesor) | 109,48 M | 512 | 91,63 % (dato del autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `tahamajs/bert-comp-direct-svd-sst2` en k=256 | 67,03 M | No disponible (base: 512) | 50,92 % (curado) | MIT | No publicado como checkpoint independiente |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La accuracy de 50,92 % en una tarea binaria equivale prácticamente a clasificación aleatoria; el modelo no es apto para uso en producción como clasificador de sentimiento.
- La curación LoRA aplicada en todos los rangos no recupera la precisión del profesor: la caída se mantiene en torno a 40,7-40,9 puntos en los cuatro rangos evaluados.
- La carga no es directa con `from_pretrained`: es obligatorio reconstruir la topología con `compress_model` de NeuralOps y cargar el state dict con `strict=False`, lo que introduce dependencia de una librería concreta y riesgo de desajustes silenciosos si cambia la implementación.
- Sesgos conocidos: no se documentan análisis de sesgo; al derivar de `bert-base-uncased`, hereda los sesgos del corpus inglés no caseado de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de predicciones erróneas sistemáticas por la degradación severa del clasificador.
- Limitación de idioma: solo inglés; no se ha validado en otros idiomas.
- Restricción de licencia: MIT, permite uso comercial, pero el uso comercial del checkpoint tal cual no es recomendable por su precisión.
- Caveat de reproducibilidad: los resultados del model-index están marcados como no verificados y la evaluación se hizo sobre 872 muestras, sin intervalos de confianza publicados.
- El repositorio tiene 38 descargas y 0 likes, sin evidencia de validación por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-direct-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/direct_svd.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
