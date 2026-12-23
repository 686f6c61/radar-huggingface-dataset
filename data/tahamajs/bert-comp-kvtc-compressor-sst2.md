# tahamajs/bert-comp-kvtc-compressor-sst2

## Resumen

`bert-comp-kvtc-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, comprimido físicamente mediante el motor `kvtc_compressor` (`KVTCCompressor`) de la librería NeuralOps y posteriormente recuperado con LoRA. El autor, `tahamajs`, lo publica como pieza del "Compressed & LoRA-Healed Model Zoo" dentro del repositorio NeuralOps. El modelo resuelve la tarea GLUE SST-2 (clasificación binaria de sentimiento) con un modelo BERT-Base reducido de 109,5 M a 24,5 M de parámetros, lo que supone una reducción del 77,58 % y una ratio de compresión física de 4,46x.

La relevancia práctica está en la metodología: la compresión se aplica a las proyecciones lineales mediante PCA estático (decorrelación de pesos), recorte por percentil, cuantización entera uniforme y estimación de codificación entrópica, con un rango `k=32` seleccionado como punto de Pareto. Sobre el checkpoint comprimido se aplica un ajuste LoRA de recuperación (`r=8`, 50 pasos, `lr=2e-4`) que eleva la precisión de 80,73 % (zero-shot) a 89,22 %, frente al 91,63 % del modelo docente sin comprimir.

El paquete ocupa 0,1 GB en el Hub y se distribuye bajo licencia MIT. Es un modelo de investigación orientado a evaluar técnicas de compresión de pesos, no un clasificador de producción con garantías de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimensión oculta 768) |
| Parametros totales | 24.549.122 (checkpoint comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`) |
| Tipos de cuantizacion | Cuantización entera uniforme con recorte por percentil y estimación de codificación entrópica (parte del pipeline `kvtc_compressor`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch), más `config.json`, `compression_summary.json` y activos de tokenizador BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros. Sobre él se aplica el compresor `KVTCCompressor` (familia `kv_cache`, registro `kvtc_compressor`), que comprime las matrices de proyección lineal mediante PCA estático para decorrelacionar los pesos, recorte por percentil, cuantización entera uniforme y estimación de codificación entrópica. El resultado es un checkpoint de 24.549.122 parámetros, una reducción del 77,58 % y una ratio de compresión física de 4,46x.

El ajuste se realizó sobre GLUE SST-2. El autor evalúa cuatro rangos de compresión (`k=256, 128, 64, 32`) en una NVIDIA GeForce RTX 3090 de 24 GB sobre el split de validación de SST-2 (872 muestras). La regla de recuperación es aplicar LoRA dirigido (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. El rango `k=32` es el serializado en el repositorio. Los rangos `256`, `128` y `32` reportan los mismos valores físicos (24.549.122 parámetros, ratio 4,46x) y la misma precisión; el rango `64` figura como `FAIL_CRASH` en la tabla del autor.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de hasta 512 tokens.
- Inferencia estándar de BERT-Base para sequence classification con `num_labels=2`.
- No dispone de generación de texto, razonamiento multi-paso, código ni matemáticas: es un clasificador, no un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés, heredada de `bert-base-uncased`.
- No incluye visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo asigna polaridad positiva o negativa a reseñas de hasta 512 tokens, adecuado para lotes offline donde el ahorro de memoria (24,5 M de parámetros frente a 109,5 M) permite desplegar más instancias por GPU.
- Moderación de comentarios en foros y redes: filtrado preliminar de mensajes con carga negativa antes de escalar a revisión humana, aprovechando la baja huella de memoria del checkpoint comprimido.
- Análisis de sentimiento en encuestas abiertas: procesamiento por lotes de respuestas cortas en inglés para agregar métricas de satisfacción, con la ventaja de que el modelo cabe en CPU o en GPU de gama baja.
- Investigación en compresión de modelos: referencia reproducible para comparar técnicas de compresión de pesos (PCA + cuantización + LoRA healing) frente al docente original, con telemetría completa en `compression_summary.json`.
- Benchmarking de pipelines de despliegue: modelo pequeño y determinista para validar integraciones con `transformers`, servidores de inferencia o entornos con restricciones de VRAM antes de pasar a modelos mayores.
- Clasificación de tickets de soporte en inglés: etiquetado rápido de quejas frente a comentarios neutros o positivos en un primer nivel de triaje, con latencia baja por el reducido número de parámetros.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, split validation, accuracy | 89,22 % |

Tabla de evaluación multi-rango publicada por el autor (RTX 3090, 872 muestras de validación de SST-2):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs docente (91,63 %) |
|---|---|---|---|---|---|
| 256 | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |
| 128 | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |
| 64 | no disponible | no disponible | `FAIL_CRASH` | no disponible | no disponible |
| 32 (serializado) | 4,46x | 24.549.122 (-77,6 %) | 80,73 % | 89,22 % (LoRA) | -2,41 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 127,9 MB en disco; en FP32 la inferencia requiere del orden de 0,1 GB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor evaluó la compresión en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo final no necesita esa capacidad.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: la carga requiere reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model` antes de `load_state_dict`; también existe la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es un state dict de PyTorch con topología comprimida propia de NeuralOps.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-kvtc-compressor-sst2` | 24,5 M (comprimido) | 512 | 89,22 % (autor, no verificado) | MIT | Hugging Face, requiere NeuralOps para reconstruir |
| `google-bert/bert-base-uncased` (docente) | 109,5 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa con `distilbert-base-uncased-finetuned-sst-2-english` se incluye por categoría (clasificador SST-2 en inglés), pero no se dispone de su precisión en la información proporcionada; no se han inventado cifras.

## Limitaciones y advertencias

- El resultado de 89,22 % está marcado como no verificado (`verified: false`) en el `model-index`; procede de la evaluación del propio autor.
- La carga no es directa con `transformers`: exige reconstruir la topología comprimida con NeuralOps y usar `strict=False` en `load_state_dict`, lo que puede enmascarar claves faltantes o inesperadas.
- El rango `k=64` falla con `FAIL_CRASH` según la tabla del autor; la reproducibilidad de los rangos restantes no está garantizada fuera de su entorno.
- Solo inglés: cualquier texto en otro idioma degradará la precisión sin aviso.
- Ventana de contexto de 512 tokens: textos más largos se truncan.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de películas), como sarcasmo, negaciones complejas o jerga.
- Sesgos heredados de `bert-base-uncased` y de los datos de entrenamiento de SST-2 (reseñas de películas en inglés).
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0; conviene revisar ambas condiciones.
- El modelo está pensado como demostración de compresión, no como clasificador de producción validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-kvtc-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/kvtc_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
