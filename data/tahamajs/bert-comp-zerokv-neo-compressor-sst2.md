# tahamajs/bert-comp-zerokv-neo-compressor-sst2

## Resumen

`bert-comp-zerokv-neo-compressor-sst2` es un checkpoint experimental de clasificación de sentimiento en inglés, derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) y ajustado sobre GLUE SST-2. Lo publica el autor `tahamajs` dentro del proyecto NeuralOps, una librería de compresión de modelos que incluye un "compressor zoo" con técnicas de poda y recuperación mediante LoRA.

El interés del repositorio no es su rendimiento, sino su valor como resultado negativo documentado. El compresor `zerokv_neo_compressor` (familia `kv_cache`) aplica poda no estructurada por norma L2 preservando "attention sinks" y "heavy hitters", pero en este caso el ratio de compresión físico es 1,00x (0,0 % de reducción de parámetros) y la precisión en la validación de GLUE SST-2 cae del 91,63 % del modelo profesor al 49,08 %, prácticamente el azar en una tarea binaria. El autor lo conserva explícitamente como checkpoint de diagnóstico.

Es relevante ahora porque documenta un fallo reproducible de una técnica de compresión aplicada a un transformer encoder pequeño, con telemetría completa por rango (`k=256, 128, 64, 32`) y artefactos de configuración, lo que permite a investigadores en eficiencia de modelos auditar el comportamiento del compresor antes de adoptarlo en pipelines reales. No debe usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768) con compresor `zerokv_neo_compressor` |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el repositorio distribuye pesos en `pytorch_model.bin` sin cuantización declarada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets del tokenizador de `bert-base-uncased` |
| Tamano del repo | 0,5 GB |
| Libreria | `neuralops` |
| Pipeline | `text-classification` |
| Rank de compresion (`k`) | 32 (checkpoint serializado) |
| Ratio de compresion fisico | 1,00x (0,0 % de reducción) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultación con 109.483.778 parámetros, ajustado para clasificación de secuencias con dos etiquetas (sentimiento negativo/positivo) sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `zerokv_neo_compressor`, registrado en `COMPRESSOR_REGISTRY` y perteneciente a la familia `kv_cache` de NeuralOps, cuya descripción declarada es "poda de pesos por norma L2 preservando attention sinks y heavy hitters".

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras), con cuatro rangos (`k=256, 128, 64, 32`). Según la model card, cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En este checkpoint el healing no se aplicó (`LoRA Recovery Applied: False`) y los cuatro rangos producen el mismo resultado: 109.483.778 parámetros y 49,08 % de precisión. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en una tarea de clasificación de sentimiento no sería esperable).

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) en inglés, con la interfaz estándar de `BertForSequenceClassification`.
- Codificación de secuencias mediante el tokenizador `bert-base-uncased` (vocabulario estándar de BERT en minúsculas).
- No dispone de generación de texto, razonamiento multi-paso, matemáticas ni código: es un encoder de clasificación, no un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No tiene modo "thinking", visión ni audio.
- Su utilidad real es de diagnóstico: sirve como referencia de fallo de compresión, no como clasificador funcional.

## Casos de uso

- Auditoría de técnicas de compresión: usar este checkpoint como caso de control negativo para verificar que un pipeline de compresión detecta y reporta correctamente una caída de precisión de 42,55 puntos frente al profesor (91,63 % → 49,08 %).
- Validación de infraestructura NeuralOps: comprobar que `compress_model` con `zerokv_neo_compressor` y `rank=32` reconstruye la topología y carga el `state_dict` con `strict=False` sin errores, antes de aplicar el compresor a modelos mayores.
- Reproducción de experimentos: el archivo `compression_summary.json` contiene telemetría legible por máquina de los rangos `[256, 128, 64, 32]`, útil para replicar la tabla Pareto en una RTX 3090 y comparar con otras técnicas del compressor zoo.
- Desarrollo de mecanismos de "LoRA healing": servir de base para probar si un LoRA de recuperación con `r=8`, 50 pasos y `lr=2e-4` consigue restaurar parte de los 42,55 puntos perdidos, ya que en este checkpoint el healing no se aplicó.
- Estudio de la poda L2 con preservación de attention sinks: analizar por qué el compresor no reduce parámetros (ratio 1,00x) y por qué la poda no estructurada colapsa la precisión en un encoder de 109 M de parámetros.
- Docencia y divulgación sobre eficiencia de modelos: ilustrar con un ejemplo concreto y reproducible que un ratio de compresión nominal no garantiza preservación de capacidad, y que la evaluación zero-shot debe acompañarse de métricas de paridad frente al profesor.
- Integración en tests de regresión de CI: incluir este checkpoint en una suite que verifique que cambios futuros en `zerokv_neo_compressor` no empeoran el comportamiento diagnóstico documentado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| GLUE SST-2 Validation Accuracy | nyu-mll/glue (config `sst2`) | validation | 49,08 % |

Comparación interna por rango de compresión, según la model card (evaluación física en RTX 3090, 872 muestras):

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,5 GB y el modelo tiene 109.483.778 parámetros; en FP32 son aproximadamente 0,44 GB de pesos, más activaciones y overhead del runtime. Cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó la compresión en una NVIDIA GeForce RTX 3090 (24 GB), pero esa cifra corresponde al proceso de compresión, no a la inferencia.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portátil con 4 GB o más.
- Opciones de despliegue: inferencia con PyTorch y `transformers` (`AutoTokenizer` + `BertForSequenceClassification`), cargando el `state_dict` tras reconstruir la topología con `neuralops.core.compression_pipeline.compress_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-zerokv-neo-compressor-sst2` | 109.483.778 | No disponible | 49,08 % | MIT | Hugging Face, 51 descargas |
| `google-bert/bert-base-uncased` (profesor, fine-tuned SST-2) | 109.483.778 | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `google-bert/bert-base-uncased` (base sin fine-tuning) | 109.483.778 | 512 tokens | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a su versión fine-tuned usada como profesor, que son las referencias que aparecen en la información proporcionada. No se dispone de datos de otros modelos de clasificación de sentimiento comparables en este contexto.

## Limitaciones y advertencias

- Resultado negativo documentado: la precisión en GLUE SST-2 (49,08 %) está al nivel del azar en una tarea binaria, frente al 91,63 % del profesor. El propio autor lo etiqueta como "Negative Result / Diagnostic" y lo conserva como checkpoint de fallo empírico.
- No apto para producción: no debe desplegarse como clasificador de sentimiento real; sus predicciones no son fiables.
- Ratio de compresión nulo: el compresor no reduce parámetros (1,00x, 0,0 % de ahorro) y aun así destruye la precisión, lo que indica que la poda L2 no estructurada con preservación de attention sinks no funciona en este régimen.
- El "LoRA healing" no se aplicó en este checkpoint (`LoRA Recovery Applied: False`), por lo que no hay evidencia de recuperación en los rangos evaluados.
- Sesgos: al derivar de `bert-base-uncased` y entrenarse sobre GLUE SST-2, hereda los sesgos del corpus y de las reseñas de películas del dataset; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí hay riesgo de predicciones erróneas sistemáticas dado el colapso de precisión.
- Limitación de idioma: solo inglés (`en`).
- Limitación de contexto: no se especifica en la información disponible; el modelo base admite 512 tokens.
- Restricción de licencia: MIT, que permite uso comercial, pero el estado del modelo desaconseja cualquier uso más allá del diagnóstico.
- Caveat técnico: la carga requiere reconstruir primero la topología con `compress_model` y después cargar el `state_dict` con `strict=False`; no es un checkpoint estándar de `transformers` y no funcionará con un `from_pretrained` directo.
- El identificador del repositorio en el ejemplo de código de la model card (`Hooshaai/bert-comp-zerokv-neo-compressor-sst2`) no coincide con el ID del repositorio (`tahamajs/bert-comp-zerokv-neo-compressor-sst2`), lo que puede provocar errores al copiar el snippet.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/bert-comp-zerokv-neo-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/zerokv_neo_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
