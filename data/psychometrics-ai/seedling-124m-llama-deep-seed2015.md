# psychometrics-ai/seedling-124m-llama-deep-seed2015

## Resumen
El modelo `psychometrics-ai/seedling-124m-llama-deep-seed2015` es un modelo de lenguaje de tipo decoder-only con arquitectura Llama, desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos concebidos para la investigación psicométrica de arquitecturas de LLM. Cuenta con 124,6 millones de parámetros (124.558.272 según los metadatos del Hub), 27 capas y una longitud de contexto de 1.024 tokens. Fue entrenado sobre 20.000 millones de tokens procedentes de una mezcla al 50% de FineWeb y FineWeb-Edu, con un tokenizador BPE a nivel de byte compartido por toda la suite.

Su relevancia reside en que forma parte de un diseño experimental controlado: los cuatro modelos `seedling-124m-llama-deep` (semillas 1974, 2012, 2015 y 2026) vieron exactamente los mismos datos en el mismo orden con la misma configuración, difiriendo solo en la semilla aleatoria de los pesos iniciales. Además, el repositorio conserva 87 checkpoints (desde la inicialización hasta los 20.000 millones de tokens) como ramas, lo que permite estudiar la evolución del comportamiento del modelo a lo largo del entrenamiento. El modelo publicado en la rama `main` es el checkpoint final (`20B`).

Se trata de un modelo pequeño orientado a investigación, con licencia MIT, disponible en formato safetensors y transformers, y con resultados de referencia publicados en tareas de lenguaje, conocimiento y percepción física.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder-only (transformer); grouped-query attention, rotary position embeddings (RoPE), RMSNorm, SwiGLU |
| Parametros totales | 124,6 M (124.558.272) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; compatible con texto-generation-inference y endpoints) |
| Capas del decoder | 27 |
| Dimensiones de embedding | 576 |
| Cabezas de atencion | 9 |
| Cabezas key/value | 3 |
| Tamano del repositorio | 43,3 GB (incluye 87 ramas de checkpoints) |
| Descargas | 346 |
| Likes | 0 |

## Arquitectura y entrenamiento
Es un transformer decoder-only de estilo Llama con 27 capas, dimensión de embedding 576, 9 cabezas de atención y 3 cabezas key/value (grouped-query attention). Usa codificaciones posicionales rotatorias (RoPE), normalización RMSNorm y activaciones SwiGLU, y está disponible en la librería `transformers` con pesos en safetensors.

El entrenamiento consumió 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno. Los datos proceden de una mezcla equitativa de FineWeb y FineWeb-Edu (Penedo et al., 2024), ambos bajo licencia ODC-By 1.0. El tokenizador es un BPE a nivel de byte entrenado sobre OpenWebText (Gokaslan y Cohen, 2019) y compartido por todos los modelos Seedling. Se optimizó con AdamW (weight decay 0,1; betas 0,9 y 0,95), con tasa de aprendizaje que sube linealmente hasta 0,0006 en 200 pasos y luego sigue un esquema coseno hasta 0,00006. El entrenamiento se ejecutó en una NVIDIA A100-SXM4 de 80 GB durante 42,68 horas, con un coste estimado de GPU de 93,47 USD (90,49 USD correspondientes solo a los pasos de entrenamiento). No se documenta RLHF ni DPO en la información disponible.

La innovación metodológica está en el diseño: la misma semilla de datos y el mismo orden para los cuatro modelos de la familia, lo que permite aislar el efecto del seed inicial, y la retención de 87 checkpoints (`0`, `step1` a `step128`, y luego cada 10M, 25M, 50M, 250M o 500M tokens hasta `20B`) accesibles como ramas del repositorio mediante el parámetro `revision`. El estado final de entrenamiento para continuar el preentrenamiento está en el repositorio `seedling-124m-llama-deep-seed2015-training`.

## Capacidades
- Generación de texto en inglés en tareas de continuación y secuencias cortas (el modelo responde correctamente al 97,0% en la tarea "Next in a sequence").
- Comprensión de gramática a nivel de oración: 81,7% de exactitud en BLiMP (0-shot, 3.350 ítems, 67 subtests).
- Conocimiento y sentido físico básico: 66,8% en PIQA y 52,4% en ARC-Easy (primeros 500 ítems, 0-shot).
- Razonamiento sencillo sobre secuencias y sentido común narrativo (42,6% en HellaSwag, 39,0% en LAMBADA).
- Capacidad muy limitada en matemáticas y aritmética (entre 0,0% y 33,3% en las tareas de matemáticas evaluadas).
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: solo inglés.
- Sin capacidades especiales (no hay vision, audio ni modo thinking documentados).

## Casos de uso
- Investigación psicométrica sobre ICC y comportamiento emergente: los checkpoints de las 87 ramas permiten medir cómo evolucionan las respuestas del modelo a ítems de test a lo largo del preentrenamiento, algo que la suite Seedling está explícitamente diseñada para estudiar.
- Estudios de reproducibilidad y variabilidad por semilla: comparar `seed2015` con las semillas 1974, 2012 y 2026 permite cuantificar cuánta varianza introduce el seed inicial en los resultados a igualdad de datos y configuración.
- Análisis de curvas de aprendizaje en entrenamiento: cargar checkpoints intermedios (`10M`, `100M`, `1B`, `10B`, etc.) con `revision` permite trazar la evolución de la pérdida de validación y de métricas de lenguaje sin reentrenar.
- Evaluación de modelos base pequeños como línea base: sus resultados en WikiText-2 (0,943 bits por byte), BLiMP (81,7%), LAMBADA (39,0%) o HellaSwag (42,6%) sirven de referencia para comparar otros modelos de 100-150 M de parámetros.
- Experimentos de continuidad de entrenamiento: el repositorio `-training` permite reanudar el preentrenamiento desde el estado final para probar técnicas de ajuste o continuar con más datos.
- Investigación educativa en NLP: por su tamaño reducido y su coste de entrenamiento documentado (93,47 USD en una A100), es un sujeto asequible para experimentos de docencia y experimentación de pipelines de transformers en entornos académicos.
- Estudios de cómo afecta la arquitectura (Llama profundo frente a otras variantes de Seedling) al rendimiento en tareas de lenguaje natural, al compartir tokenizador y datos con el resto de la suite.

## Benchmarks y rendimiento
Resultados del checkpoint final (`20B`), que fue el de menor pérdida de validación. En WikiText-2 (62 artículos de test, zero-shot), 0,943 bits por byte (menor es mejor). Pérdida de validación 3,102 y perplejidad 22,243. La siguiente tabla muestra exactitud (mayor es mejor); los "shots" cuentan los ejemplos en el prompt.

| Tarea | Shots | Ítems | Exactitud |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matemáticas graduadas, escrita | 3 | 60 | 11,7% |
| Matemáticas graduadas, elección | 3 | 60 | 33,3% |
| Siguiente en una secuencia | 3 | 33 | 97,0% |
| Siguiente primo | 3 | 21 | 9,5% |
| Gramática (BLiMP) | 0 | 3.350 | 81,7% |
| Última palabra (LAMBADA) | 0 | 500 | 39,0% |
| Final de historia (HellaSwag) | 0 | 500 | 42,6% |
| Sentido físico (PIQA) | 0 | 500 | 66,8% |
| Ciencia (ARC-Easy) | 0 | 500 | 52,4% |

Notas metodológicas: BLiMP cubre 50 pares de oraciones por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 ítems de cada tarea; HellaSwag se limita a ActivityNet; HellaSwag y PIQA usan exactitud normalizada por longitud. La model card incluye una figura comparativa con seis modelos abiertos (dos tamaños cada uno de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve pruebas de exactitud; los valores numéricos de esa comparación no se detallan en el texto más allá de la gráfica.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la documentación del modelo. Con 124,6 M de parámetros en precisión completa (fp32) se necesitan aproximadamente 0,5 GB de pesos, más overhead de activaciones y KV-cache para 1.024 tokens de contexto; en bf16/fp16 aproximadamente la mitad.
- GPU recomendadas: no hay recomendaciones oficiales; el propio entrenamiento se realizó en una NVIDIA A100-SXM4 de 80 GB, pero el tamaño del modelo permite inferencia en GPU mucho más pequeñas.
- Compatibilidad con GPU de consumo: por tamaño de parámetros, cabe previsiblemente en cualquier GPU consumer moderna con al menos unos pocos GB de VRAM (p. ej., RTX 3060, RTX 4090), aunque no se aportan mediciones de latencia ni de throughput.
- Opciones de despliegue: `transformers` (cargando con `AutoModelForCausalLM` y `AutoTokenizer`), `text-generation-inference` (etiqueta official en el Hub) y endpoints compatibles. No se documentan instrucciones ni ficheros para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La model card muestra una comparación gráfica con seis modelos abiertos: dos tamaños de GPT-2, dos de SmolLM2 y dos de Pythia, evaluados en WikiText-2 y nueve pruebas de exactitud. Los valores concretos de esa comparación no se transcriben en el texto, por lo que la tabla siguiente recoge solo lo que sí está documentado para el modelo Seedling y marca como "no disponible" los datos comparativos numéricos.

| Criterio | seedling-124m-llama-deep-seed2015 | GPT-2 (dos tamaños) | SmolLM2 (dos tamaños) | Pythia (dos tamaños) |
|---|---|---|---|---|
| Parámetros | 124,6 M | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Contexto | 1.024 tokens | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Rendimiento comparado | Incluido en gráfica con los seis modelos; valores numéricos no detallados | Gráfica comparativa; valores no detallados | Gráfica comparativa; valores no detallados | Gráfica comparativa; valores no detallados |
| Licencia | MIT | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Disponibilidad | Hub, 87 ramas de checkpoints, 346 descargas | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |

## Limitaciones y advertencias
- Modelo de 124,6 M de parámetros entrenado con 20 B de tokens: su capacidad de razonamiento, matemáticas y conocimiento factual es muy limitada (0,0% en la tabla del 9, 9,5% en el siguiente primo, 33,3% en matemáticas de elección).
- Ventana de contexto de solo 1.024 tokens: no apto para documentos largos, conversaciones extensas ni resúmenes de varios documentos.
- Solo inglés; cualquier uso en castellano u otros idiomas queda fuera de su entrenamiento y no está respaldado por resultados.
- Ventana de entrenamiento sin etapa de instrucciones documentada: es un modelo base (preentrenado), no un modelo de chat o instrucciones, y no se documentan RLHF ni DPO.
- Riesgo de alucinación alto y no cuantificado en esta ficha: no se ha evaluado con benchmarks dedicados a factualidad.
- Licencia MIT: permite uso comercial sin restricciones, pero debe tenerse en cuenta que los datos de entrenamiento (FineWeb y FineWeb-Edu) están bajo ODC-By 1.0, lo que exige atribución.
- Tamaño del repositorio de 43,3 GB por la retención de 87 checkpoints como ramas: el almacenamiento y la descarga completa son pesados si no se selecciona una revisión concreta.
- En la investigación psicométrica para la que fue creado, los resultados deben interpretarse como mediciones sobre un modelo pequeño y no extrapolarse directamente a modelos de mayor escala.
- No se documentan cuantizaciones oficiales ni resultados de despliegue en entornos de producción, por lo que cualquier estimación de latencia o memoria es orientativa.

## Enlaces
- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015
- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015-training
- Modelo semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep
- Modelo semilla 2012: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012
- Modelo semilla 2026: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2026
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv citada en los metadatos: arxiv.org/abs/2406.17557
- Figura de pérdida de entrenamiento y validación: ./figures/loss.png (en el repositorio del modelo)
- Figura comparativa con seis modelos abiertos: ./figures/benchmark-comparison.png (en el repositorio del modelo)
