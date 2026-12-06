# tahamajs/bert-comp-mamba-shedder-sst2

## Resumen
bert-comp-mamba-shedder-sst2 es un checkpoint comprimido y "sanado" mediante LoRA de google-bert/bert-base-uncased, ajustado para clasificación de sentimiento en GLUE SST-2. Lo publica el autor tahamajs dentro del proyecto NeuralOps, una librería de compresión de modelos que agrupa distintos motores de poda y reducción bajo el nombre de "compressor zoo". El modelo aplica el motor mamba_shedder, que combina poda estructurada guiada por información de Fisher empírica con eliminación de capas de bajo residuo, y después recupera parte de la precisión perdida con un ajuste LoRA de rango 8.

El interés práctico es que sirve como ejemplo reproducible de un pipeline de compresión física: parte de un BERT-base de 109,48 millones de parámetros y lo reduce a 92,45 millones (un 15,56 % menos, ratio 1,18x), manteniendo la arquitectura transformer estándar de BERT y el tokenizador original. El resultado es un clasificador binario de sentimiento en inglés con una precisión del 83,03 % en el split de validación de SST-2, frente al 91,63 % del modelo profesor sin comprimir.

Es un artefacto de investigación y demostración más que un modelo de producción: su licencia MIT y su tamaño reducido (176,9 MB de pesos, repositorio de 0,2 GB) lo hacen fácil de inspeccionar, pero la caída de 8,60 puntos respecto al profesor y su naturaleza monolingüe limitan su uso fuera de experimentos de compresión o de clasificación de sentimiento de baja exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (encoder, 12 capas, dimensión oculta 768), comprimido con poda estructurada mamba_shedder |
| Parametros totales | 92.445.206 (profesor: 109.483.778; reducción del 15,56 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base-uncased admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en fp32 dentro de pytorch_model.bin) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado de PyTorch), más config.json, compression_summary.json y activos del tokenizador bert-base-uncased |

## Arquitectura y entrenamiento
La base es un transformer encoder de tipo BERT-base-uncased con 12 capas y dimensión 768, preentrenado por Google y ajustado posteriormente en GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica el motor mamba_shedder, descrito en la model card como una fábrica de poda estructurada y "layer shedding": identifica canales lineales no críticos mediante información de Fisher empírica y elimina capas con bajo residuo. El resultado es una topología comprimida con 92,45 millones de parámetros, un 15,56 % menos que el original.

Cuando la compresión en cero disparo reduce la precisión más de 2,0 puntos con una reducción superior a 1,10x, el pipeline activa un "LoRA healing" con rango 8, 50 pasos y tasa de aprendizaje 2e-4, con un presupuesto de 45 segundos. En este checkpoint el healing eleva la precisión del 79,93 % (zero-shot) al 83,03 %. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 de 24 GB sobre las 872 muestras de validación de SST-2. Los rangos k=256, 128, 64 y 32 producen, según la tabla del autor, exactamente el mismo recuento de parámetros y la misma precisión, lo que sugiere que el rango efectivo de poda queda determinado por la estructura de capas y no por k en este caso.

## Capacidades
- Clasificación binaria de sentimiento (negativo/positivo) en inglés, con dos etiquetas de salida.
- Generación de logits para downstream tasks de clasificación de texto corto, no generación de texto libre.
- Ajuste fino sobre GLUE SST-2, con vocabulario y tokenizador estándar de bert-base-uncased.
- No soporta tool calling ni function calling: es un cabezal de clasificación, no un modelo instructivo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no, únicamente inglés.
- No dispone de modo "thinking", visión ni audio.
- Compatible con el cargador universal de NeuralOps (`load_surgeried_model`) y con el flujo manual de reconstrucción de topología y carga de state dict.

## Casos de uso
- Clasificación de sentimiento en reseñas de producto en inglés: el modelo recibe texto corto y devuelve una etiqueta binaria; su tamaño de 92 millones de parámetros permite desplegarlo en CPU para volúmenes moderados.
- Filtrado de comentarios en foros o redes: se puede usar como primera etapa para separar tono positivo y negativo antes de un análisis más costoso, aceptando su precisión del 83,03 % como compromiso.
- Etiquetado automático de datasets de sentimiento: útil para preanotar grandes corpus en inglés y revisar después solo los casos de baja confianza.
- Demostración de pipelines de compresión: sirve como referencia reproducible para comparar mamba_shedder con otras técnicas de poda sobre un mismo profesor y dataset.
- Investigación en eficiencia de modelos: su reducción del 15,56 % y su caída de 8,60 puntos permiten estudiar la relación entre ratio de compresión y precisión en clasificación.
- Prototipado rápido en entornos con recursos limitados: los 176,9 MB de pesos caben en cualquier GPU de consumo e incluso en memoria de CPU, lo que facilita pruebas locales.
- Baseline en experimentos de destilación o cuantización: al estar basado en BERT-base, se integra sin cambios en herramientas estándar de transformers.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 83,03 % | No (declarado por el autor) |
| GLUE SST-2, compresión zero-shot | Accuracy | 79,93 % | No |
| GLUE SST-2, profesor bert-base-uncased | Accuracy | 91,63 % | No |

La model card reporta además que los rangos k=256, 128, 64 y 32 arrojan el mismo resultado (83,03 % tras healing), con una diferencia de paridad de -8,60 puntos frente al profesor. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (92,4 millones de parámetros, unos 370 MB de pesos más activaciones y overhead); en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU consumer sirve (RTX 3060, RTX 4090, etc.). El autor evaluó en una RTX 3090 de 24 GB, pero por comodidad, no por necesidad.
- Cabe en GPU de consumo: sí, en todas las actuales, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PyTorch (flujo documentado), el cargador `load_surgeried_model` de NeuralOps, y potencialmente ONNX Runtime o TorchScript tras exportación; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-mamba-shedder-sst2 | 92,4 M | No disponible | 83,03 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 tokens | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |

La comparación directa más justa es con el profesor: este checkpoint sacrifica 8,60 puntos de precisión a cambio de un 15,56 % menos de parámetros, un intercambio poco favorable frente a alternativas como DistilBERT, que reduce el tamaño alrededor de un 40 % con pérdidas habitualmente menores. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias
- Pérdida de precisión notable: 83,03 % frente al 91,63 % del profesor, una caída de 8,60 puntos que puede ser inaceptable en producción.
- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- Ámbito muy restringido: es un clasificador binario de sentimiento, no un modelo generativo ni conversacional.
- Riesgo de sesgos heredados de bert-base-uncased y de SST-2, un dataset de reseñas de películas con dominio y registro limitados; el rendimiento puede degradarse en otros dominios.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o de dominio distinto.
- La carga requiere reconstruir la topología comprimida con NeuralOps antes de aplicar el state dict; no es un checkpoint estándar de transformers y fallará si se carga directamente con `from_pretrained`.
- La model card no documenta la longitud de contexto efectiva tras la poda ni el impacto de la compresión en secuencias largas.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente.
- Licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base (Apache 2.0) y del dataset (GLUE) antes de redistribuir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-mamba-shedder-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor mamba_shedder: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/mamba_shedder.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
