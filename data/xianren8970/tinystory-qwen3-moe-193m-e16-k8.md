# Xianren8970/TinyStory-Qwen3-MoE-193M-E16-K8

## Resumen

TinyStory-Qwen3-MoE-193M-E16-K8 es un modelo de lenguaje de 193 millones de parametros desarrollado por el usuario Xianren8970, disenado especificamente para la generacion y continuacion de cuentos infantiles en ingles. Emplea una arquitectura de mezcla de expertos (MoE) sobre el bloque `Qwen3MoeForCausalLM`, con 16 capas transformer en las que cada token se enruta a 8 de los 16 expertos disponibles por capa. Se ha entrenado desde cero sobre el dataset TinyStories, un corpus sintetico de relatos cortos con vocabulario y estructuras gramaticales simples.

Con 193,2 millones de parametros totales y 155,5 millones activos por token, el modelo es lo suficientemente ligero como para ejecutarse en GPU de consumo e incluso en CPU, lo que lo convierte en una referencia practica para investigar arquitecturas MoE, tecnicas de enrutamiento y pipelines de entrenamiento completos en entornos con recursos limitados. Su ventana de contexto es de 1.024 tokens (incluyendo BOS, prompt y completado) y el vocabulario de 16.384 tokens fue entrenado especificamente para este corpus.

El modelo alcanza una entropia cruzada de validacion de 1,3376 y una perplejidad de 3,8098 sobre una muestra fija de 262.144 tokens de validacion, lo que demuestra que modelos pequenos pueden producir texto narrativo coherente cuando se restringen a un dominio acotado como TinyStories. Su publicacion reciente (diciembre de 2026) y licencia Apache 2.0 lo hacen interesante para experimentacion academica y prototipado de generacion de historias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen3MoeForCausalLM`), 16 capas, hidden size 1.024 |
| Parametros totales | 193.238.016 |
| Parametros activos | 155.489.280 (~80,5%) |
| Longitud de contexto | 1.024 tokens (incluyendo BOS, prompt y completado) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP32; el ejemplo de la model card usa BF16 en CUDA y FP32 en CPU) |
| Idiomas soportados | Ingles (solo `en` en metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (un unico archivo, FP32) |

Datos adicionales relevantes: atencion con grouped-query (16 cabezas query, 8 cabezas key/value, dimension 128 por cabeza), 16 expertos por capa con top-8, tamaño intermedio de experto de 96, vocabulario de 16.384 tokens con embeddings de entrada y cabeza de salida atados, IDs especiales 0 (pad), 1 (BOS) y 2 (EOS). Tamaño del repositorio: 0,8 GB.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de 16 capas con mezcla de expertos completa ("all 16 transformer layers use a mixture of experts"): cada capa tiene 16 expertos y enruta cada token a 8 de ellos. La atencion usa grouped-query attention con 16 cabezas de consulta y 8 de clave/valor, con dimensiones de 128 por cabeza. La cuenta de parametros activos incluye la matriz de vocabulario compartida una sola vez: atencion, normalizacion, enrutamiento y proyeccion de vocabulario suman 117.740.544 parametros, mientras que los expertos seleccionados aportan otros 37.748.736 por token. La arquitectura se inspira en `bayliner1980/Qwen3-0.6B-MoE-A0.5B`, todos los pesos se inicializaron aleatoriamente y el tokenizador (BPE byte-level con normalizacion NFC y pre-tokenizacion estilo Qwen3) aprendio su propio vocabulario y merges a partir del split de entrenamiento.

El entrenamiento utilizo `TinyStories-train.txt` y `TinyStories-valid.txt` (revision `f54c09fd23315a6f9c86f9dc80f725de7d8f9c64`), con limpieza de espacios y eliminacion de 6.601 registros de entrenamiento identicos a historias de validacion, dejando 2.112.888 historias de entrenamiento y 21.990 de validacion. Cada historia se envolvio con BOS y EOS y el pipeline concateno historias, barajo bloques de 1.024 tokens y uso lotes globales completos durante una epoca. Se entrenaron 444.268.544 tokens en 6.779 pasos con 4 x NVIDIA A100 40 GB en BF16 (parametros en FP32), batch global de 65.536 tokens, AdamW (betas 0,9/0,95, weight decay 0,1 en matrices, gradiente recortado a 1,0), warmup lineal de 204 pasos hasta 3e-4 y decaimiento coseno hasta 3e-5. La funcion objetivo fue entropia cruzada de siguiente token mas 0,001 x perdida de balanceo de carga del router. Semilla 42. Los resultados finales: loss de entrenamiento 1,2773 (incluyendo el termino del router), entropia cruzada de validacion 1,3376 y perplejidad 3,8098.

## Capacidades

- Generacion de texto narrativo en ingles: continuacion de cuentos infantiles a partir de un prompt de apertura.
- Generacion de historias cortas con estructura narrativa simple (inicio, desarrollo y desenlace) dentro del dominio TinyStories.
- Escritura en estilo narrativo infantil con vocabulario y sintaxis sencillas.
- Generacion autoregresiva con muestreo configurable (temperature, top_p, top_k) y seed reproducible.
- Inferencia en CUDA (BF16) y CPU (FP32) mediante la implementacion integrada `Qwen3MoeForCausalLM` de `transformers`.
- No soporta tool calling ni function calling (no documentado).
- No soporta modo de razonamiento, vision, audio ni agentes multi-paso (no documentado).
- Capacidad multilingue muy limitada: el modelo esta entrenado exclusivamente en ingles y su vocabulario esta ajustado al corpus TinyStories.

## Casos de uso

- Investigacion sobre arquitecturas MoE: el modelo permite estudiar el comportamiento del enrutamiento top-8 sobre 16 expertos por capa, el balanceo de carga del router y el impacto de la esparsidad en un transformer de 16 capas a escala reducida.
- Prototipado de generacion de cuentos infantiles: dado un prompt como "Once upon a time, a little fox found a golden key", el modelo genera continuaciones coherentes dentro del dominio TinyStories, util para demos educativas.
- Educacion y docencia sobre LLMs: el modelo es lo suficientemente pequeno para ejecutarse en un portatil o CPU, lo que facilita demostraciones de fine-tuning, evaluacion de perplejidad y experimentacion con tokens especiales en aulas.
- Benchmarking de pipelines de inferencia: al caber en una GPU de consumo y en CPU, sirve para comparar backends (`transformers` eager, SDPA, cuantizacion) y medir latencia sin necesidad de hardware de datacenter.
- Generacion de datasets sinteticos de historias cortas: el modelo puede usarse para ampliar un corpus TinyStories- like con nuevas historias al estilo del dataset original, como paso previo a entrenar modelos mayores o de destilacion.
- Estudio de tokenizadores BPE: el tokenizador entrenado desde cero (vocabulario de 16.384 tokens, normalizacion NFC) permite analizar el efecto del vocabulario y los merges en la perplejidad de un modelo MoE pequeno.
- Reproducibilidad de entrenamiento: los datos de entrenamiento publicados (444M tokens, 6.779 pasos, hiperparametros completos, semilla 42, CSV de metricas) lo hacen util como referencia para replicar un entrenamiento MoE end-to-end en 4 x A100 40 GB.

## Benchmarks y rendimiento

| Metrica | Valor | Medicion |
|---|---:|---|
| Training loss | 1,2773 | Media de pasos 6.771-6.779, incluido el termino del router |
| Training cross-entropy | 1,2693 | Mismos nueve pasos |
| Validation cross-entropy | 1,3376 | Paso 6.779, muestra fija de 262.144 tokens |
| Validation perplexity | 3,8098 | Exponencial de la entropia cruzada de validacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas publicadas son unicamente perdida de entrenamiento y validacion sobre TinyStories; el autor advierte que las comparaciones entre modelos dependen del tokenizador, el split de datos y el procedimiento de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,77 GB solo de pesos (193,2 M x 4 bytes), mas activaciones y cache KV. En BF16 los pesos ocupan aproximadamente 0,39 GB.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090, RTX 4080, RTX 4070, RTX 3060 (12 GB) y similares; incluso tarjetas con 2 GB de VRAM son suficientes en BF16 o FP16.
- Tambien funciona en CPU en FP32 (el ejemplo oficial contempla `device = "cpu"`), con latencia mayor.
- Opciones de despliegue documentadas: `transformers==5.5.0` con `Qwen3MoeForCausalLM`, `attn_implementation="sdpa"` y `experts_implementation="eager"`. No se documentan vLLM, llama.cpp, Ollama ni TGI (los pesos estan en safetensors FP32, sin GGUF publicado).
- Hardware de entrenamiento de referencia: 4 x NVIDIA A100 40 GB con BF16 y parametros en FP32.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| TinyStory-Qwen3-MoE-193M-E16-K8 | 193,2 M | 155,5 M | 1.024 | Apache 2.0 | Hugging Face | PPL validacion 3,8098 (TinyStories) |
| bayliner1980/Qwen3-0.6B-MoE-A0.5B | 0,6 B (aprox.) | 0,5 B (aprox.) | No disponible | No disponible | Hugging Face | No disponible; referente arquitectonico citado por el autor |
| Modelos densos TinyStories (no especificados) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar los dos modelos Qwen3-MoE citados; cualquier otro modelo TinyStories de referencia no se detalla en la model card. Las diferencias clave son el tamano (193 M multis 0,6 B) y el uso de enrutamiento top-8 sobre 16 expertos en las 16 capas.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo esta entrenado en TinyStories, por lo que no debe esperarse coherencia fuera del estilo narrativo infantil. Prompting con temas adultos o tecnicos producira salidas degeneradas o irrelevantes.
- Solo ingles: los metadatos y la model card indican exclusivamente `en`; no hay soporte multilingue.
- Ventana de contexto de 1.024 tokens contando BOS, prompt y completado; la model card advierte que hay que acortar el prompt si no queda espacio para la historia (`remaining < 1` lanza `ValueError`).
- Riesgo de alucinacion y repeticiones: como cualquier modelo autoregresivo pequeno, puede generar texto plausible pero factualmente incorrecto o bucles de repeticion, especialmente con temperaturas bajas y prompts largos.
- Sesgos: derivados del corpus TinyStories (estereotipos narrativos infantiles, personajes arquetipicos); no hay analisis de sesgos publicado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, no se ofrecen garantias ni soporte.
- Caveat de produccion: los pesos se distribuyen en FP32 (0,8 GB de repo); para produccion conviene convertirlos a BF16 o cuantizarlos, aunque no hay recetas oficiales ni GGUF publicado.
- Dependencia de version: el ejemplo oficial requiere `transformers==5.5.0` para `Qwen3MoeForCausalLM`, `experts_implementation="eager"` y SDPA; versiones anteriores pueden no cargar el modelo correctamente.
- Evaluacion limitada: solo se reporta perplejidad sobre TinyStories; no hay benchmarks de calidad narrativa, correccion gramatical ni human evaluation.
- Procedimiento de evaluacion: la perplejidad se mide con 256 bloques aleatorios de 1.024 objetivos cada 250 pasos y en el paso final, por lo que no es directamente comparable con evaluaciones de otros modelos que usen distinto tokenizador o split.

## Enlaces

- Hugging Face: https://huggingface.co/Xianren8970/TinyStory-Qwen3-MoE-193M-E16-K8
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Revision del dataset usada en entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories/tree/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64
- Modelo arquitectonico de referencia: https://huggingface.co/bayliner1980/Qwen3-0.6B-MoE-A0.5B
- Metrica de entrenamiento (CSV): https://huggingface.co/Xianren8970/TinyStory-Qwen3-MoE-193M-E16-K8/blob/main/training_metrics.csv
- Grafico de perdidas: https://huggingface.co/Xianren8970/TinyStory-Qwen3-MoE-193M-E16-K8/blob/main/loss.png
