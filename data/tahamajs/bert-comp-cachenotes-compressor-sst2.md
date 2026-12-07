# tahamajs/bert-comp-cachenotes-compressor-sst2

## Resumen

`bert-comp-cachenotes-compressor-sst2` es un checkpoint comprimido y posteriormente "curado" con LoRA de `google-bert/bert-base-uncased`, ajustado para clasificación de sentimiento en GLUE SST-2. Lo publica el autor `tahamajs` dentro del proyecto NeuralOps, una librería de compresión de modelos que agrupa distintos operadores bajo el nombre de "compressor zoo". El modelo aplica el motor `CacheNotesCompressor`, un operador de compresión de pesos estáticos y de caché clave-valor, a un rango seleccionado de `k=64`, lo que reduce el número de parámetros de 109,48 M a 35,17 M (un 67,88 % menos, ratio físico de 3,113x).

El interés del checkpoint no reside en su calidad absoluta —la precisión en SST-2 validation cae al 71,56 % frente al 91,63 % del profesor original—, sino en su valor como artefacto reproducible de investigación sobre compresión agresiva de transformers con recuperación mediante LoRA. El repositorio incluye telemetría completa de la evaluación Pareto multi-rango (`k=256, 128, 64, 32`) y un resumen legible por máquina (`compression_summary.json`), lo que lo convierte en un banco de pruebas útil para quienes estudian el equilibrio entre ratio de compresión y degradación de tarea.

Arquitectónicamente es un BERT-base estándar (12 capas, dimensión oculta 768, 109,48 M de parámetros) con topología interna reconfigurada por el compresor. El contexto máximo es el nativo de BERT-base (512 tokens) y los idiomas soportados se limitan al inglés, dado el vocabulario `bert-base-uncased` y el dataset de ajuste. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768) con topología comprimida por `CacheNotesCompressor` |
| Parametros totales | 35.170.562 (checkpoint comprimido empaquetado, k=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no confirmada explícitamente en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin` en precisión completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados) |
| Parametros del modelo base | 109.483.778 |
| Ratio de compresion | 3,113x (reduccion del 67,88 %) |
| Rango de compresion (`k`) | 64 (checkpoint empaquetado) |
| Libreria | `neuralops` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas con 109,48 M de parámetros y dimensión oculta 768. Sobre esa topología, el motor `CacheNotesCompressor` aplica compresión de pesos estáticos junto con un mecanismo de compresión de caché clave-valor y un generador continuo de tokens de planificación de compresión (CPT, *Compression-Planning-Token*). El resultado es una topología física distinta, con factores de bajo rango y buffers asociados, que se serializa en un único state dict. Para cargarlo es necesario reconstruir primero la topología con `neuralops.core.compression_pipeline.compress_model` y después inyectar el state dict con `strict=False`.

El ajuste de tarea se realizó sobre GLUE SST-2. La model card documenta una fase de "LoRA healing": cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica adaptadores LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En el rango empaquetado (`k=64`) el healing eleva la precisión del 51,49 % zero-shot al 71,56 % final, una recuperación de 20,07 puntos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de SST-2, ni si hubo RLHF o DPO (poco probable en una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con dos etiquetas de salida.
- Codificación contextual bidireccional de secuencias de hasta 512 tokens.
- Recuperación parcial de capacidad tras compresión agresiva gracias a los adaptadores LoRA integrados.
- Evaluación reproducible de compresión: el repositorio incluye telemetría de cuatro rangos (`k=256, 128, 64, 32`) con precisión zero-shot y healed.
- No soporta tool calling ni function calling (es un modelo encoder de clasificación, no un modelo generativo con API de herramientas).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- **Investigación en compresión de transformers**: usar el checkpoint como referencia reproducible para comparar el operador `CacheNotesCompressor` frente a otras técnicas (poda, cuantización, destilación) sobre una tarea estándar como SST-2, con métricas ya publicadas en cuatro rangos.
- **Análisis de sentimiento en inglés de bajo coste**: desplegar el modelo en entornos con restricciones de memoria (35,17 M de parámetros frente a 109,48 M del base) para clasificar reseñas o comentarios, aceptando la pérdida de precisión frente al profesor.
- **Banco de pruebas de LoRA healing**: estudiar cómo un ajuste LoRA de solo 50 pasos y `r=8` recupera 20 puntos de precisión en un modelo comprimido al 67,9 %, como caso de estudio para pipelines de recuperación post-compresión.
- **Validación de pipelines NeuralOps**: servir como ejemplo canónico de carga con `compress_model` + `load_state_dict(strict=False)` para equipos que integren la librería NeuralOps en sus flujos de compresión.
- **Prototipado rápido en CPU**: con 35 M de parámetros y pesos en FP32, el modelo cabe holgadamente en memoria de CPU y permite iterar en local sin GPU, útil para demos y tests de integración.
- **Docencia y divulgación**: ilustrar de forma práctica el compromiso entre ratio de compresión y precisión en una tarea de clasificación conocida, con tablas Pareto ya preparadas.
- **Filtrado previo en pipelines de datos**: usar el clasificador como etapa de bajo coste para descartar o etiquetar grandes volúmenes de texto en inglés antes de pasarlos a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en GLUE SST-2 validation (872 muestras), evaluados en una NVIDIA GeForce RTX 3090 de 24 GB:

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,75 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 50,92 % (LoRA) | -40,71 % |
| **64** (empaquetado) | **3,11x** | **35.170.562 (-67,9 %)** | **51,49 %** | **71,56 % (LoRA)** | **-20,07 %** |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 50,46 % | 67,32 % (LoRA) | -24,31 % |

El profesor (`bert-base-uncased` sin comprimir) alcanza 91,63 % en el mismo split. El resultado empaquetado (`k=64`, 71,56 %) es el mejor de los cuatro rangos tras el healing, aunque sigue 20,07 puntos por debajo del profesor.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 1 GB en FP32 (35,17 M de parámetros × 4 bytes ≈ 141 MB de pesos, más activaciones y overhead de PyTorch). Cabe en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM; el autor reporta evaluación en RTX 3090 (24 GB), pero el modelo es sobredimensionado para ese hardware.
- **Consumer GPU**: sí; cabe en GTX 1650, RTX 3050, RTX 4060 y superiores, e incluso en CPU para inferencia por lotes pequeños.
- **Opciones de despliegue**: PyTorch + `transformers` con reconstrucción previa vía `neuralops.core.compression_pipeline.compress_model`; también la API `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la topología comprimida probablemente no sea compatible directamente con esos motores sin conversión.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `bert-comp-cachenotes-compressor-sst2` (k=64) | 35,17 M | 512 | 71,56 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor, fine-tuned SST-2) | 109,48 M | 512 | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | No disponible en esta informacion | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | No disponible en esta informacion | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparación directa de precisión solo es posible con el profesor, cuyo 91,63 % figura en la model card. Para el resto de alternativas no se dispone de cifras en la información proporcionada, por lo que no se incluyen valores inventados. La ventaja principal del modelo comprimido es el tamaño (3,11x menor que el base) y la licencia MIT; la desventaja es la pérdida de 20 puntos de precisión y la dependencia de la librería `neuralops` para cargarlo.

## Limitaciones y advertencias

- **Precisión muy degradada**: 71,56 % en SST-2 frente al 91,63 % del profesor; una caída de 20,07 puntos que lo hace inadecuado para producción con requisitos de calidad estrictos.
- **Dependencia de `neuralops`**: la carga requiere reconstruir la topología comprimida con la librería del autor; no es un checkpoint compatible con `transformers` de forma directa.
- **Solo inglés**: vocabulario `bert-base-uncased` y ajuste únicamente en SST-2; no se ha validado en otros idiomas.
- **Tarea única**: clasificación binaria de sentimiento; no es un modelo generativo ni soporta instrucciones, tool calling o agentes.
- **Riesgo de alucinación**: bajo en sentido estricto (es un clasificador), pero puede producir etiquetas erróneas con alta confianza en dominios alejados de SST-2 (reseñas de películas).
- **Sesgos**: no documentados en la model card; al heredar de `bert-base-uncased` y SST-2, es probable que arrastre sesgos de dominio y de anotación del dataset, pero no se cuantifican.
- **Resultados no verificados**: la métrica tiene `verified: false`; el autor no aporta semillas, scripts de evaluación ni artefactos de reproducibilidad más allá de `compression_summary.json`.
- **Restricciones de licencia**: MIT permite uso comercial, pero la licencia del modelo base (Apache 2.0) y las condiciones de NeuralOps deben respetarse por separado.
- **Contexto limitado**: 512 tokens, insuficiente para documentos largos sin truncado o segmentación previa.
- **Madurez**: repositorio con 68 descargas, 0 likes y creado en noviembre de 2026; no hay evidencia de mantenimiento ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-cachenotes-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/cachenotes_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
