# SLM-Records/SupraLabs__Supra-50M-Base

## Resumen

Supra-50M Base es un modelo de lenguaje causal de aproximadamente 50 millones de parámetros desarrollado por SupraLabs y publicado en el Hub bajo el identificador `SLM-Records/SupraLabs__Supra-50M-Base`. Se trata de un modelo base (sin ajuste instruccional) entrenado desde cero con una arquitectura de tipo Llama sobre 20.000 millones de tokens del conjunto `HuggingFaceFW/fineweb-edu` (split `sample-100BT`). Es el primer modelo del plan de escalado de SupraLabs y su propuesta de valor es ofrecer un modelo muy pequeño, entrenable y desplegable en CPU, con un rendimiento que el autor sitúa a la altura o por encima de modelos de 2,5 a 5,4 veces más parámetros en varias tareas de evaluación de conocimiento y lingüística.

El modelo emplea un transformer decoder-only con 12 capas, `hidden_size` de 512, 8 cabezas de atención con GQA (`num_key_value_heads=4`), vocabulario de 32.000 tokens mediante un tokenizador Byte-Level BPE entrenado desde cero, y una ventana de contexto máxima de 1.024 tokens. El repositorio ocupa unos 0,2 GB en formato `safetensors` y la librería de referencia es `transformers`.

Su relevancia actual radica en el nicho de los SLM (small language models) extremadamente reducidos: sirve como referencia reproducible de entrenamiento a escala pequeña, como base para experimentos de ajuste fino y como modelo de juguete para prototipado en entornos sin GPU. Conviene tener presente que, al ser un modelo base de 50M parámetros y contexto de 1.024 tokens, sus capacidades generativas y de razonamiento son muy limitadas en términos absolutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`) |
| Parametros totales | 51.786.240 (~50M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; pesos en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Hiperparámetros adicionales declarados por el autor: `vocab_size` 32.000, `hidden_size` 512, `intermediate_size` 1.408, 12 capas, 8 cabezas de atención, 4 cabezas KV (GQA), `rope_theta` 10.000, `tie_word_embeddings=True`. Tokenizador ByteLevelBPETokenizer con tokens especiales `<s>`, `<pad>`, `</s>`, `<unk>`, `<mask>`, frecuencia mínima 2.

## Arquitectura y entrenamiento

Supra-50M Base es un transformer decoder-only de la familia Llama con atención agrupada por consultas (GQA, 4 cabezas KV frente a 8 cabezas de consulta), embeddings de entrada y salida compartidos (`tie_word_embeddings`) y RoPE con `theta` 10.000. Con 12 capas y una dimensión oculta de 512, el bloque MLP tiene `intermediate_size` de 1.408. No se declaran innovaciones técnicas adicionales como atención lineal, SSM híbridos ni decodificación especulativa: es una arquitectura Llama convencional a escala reducida.

El entrenamiento se realizó desde cero sobre 20.000 millones de tokens de `HuggingFaceFW/fineweb-edu` (split `sample-100BT`), una única época, con secuencias de 1.024 tokens almacenadas en un binario mapeado en memoria en `uint16`. La configuración declarada es: batch por dispositivo 32, acumulación de gradiente 4, batch efectivo de 128 secuencias de 1.024 tokens, tasa de aprendizaje 6e-4 con scheduler coseno, 2 % de warmup, optimizador AdamW Fused (`beta1=0.9`, `beta2=0.95`), weight decay 0,1, clipping de norma de gradiente a 1,0, precisión bfloat16, `torch.compile` activado y una única GPU como hardware de entrenamiento. La pérdida final reportada es 3,259. No se menciona RLHF, DPO ni ningún tipo de ajuste por preferencias: es un modelo estrictamente base o preentrenado. El tokenizador se entrenó aparte sobre 500.000 documentos muestreados de `fineweb-edu (sample-10BT)`.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prefijo (modelo base, no instruccional).
- Continuación de texto y modelado de lenguaje: el uso natural es completar o continuar un texto dado, no seguir instrucciones.
- Conocimiento factual básico y sentido común elemental, medido en evaluaciones tipo ARC, SciQ, PIQA, HellaSwag y OpenBookQA.
- Capacidad lingüística superficial (concordancia, sintaxis) evaluada con BLiMP.
- No incluye soporte documentado de tool calling ni function calling.
- No incluye soporte documentado de agentes ni razonamiento multiturno.
- No dispone de modo de razonamiento ni de etiquetas think.
- Multilingüismo: no disponible; la model card declara únicamente inglés.
- No dispone de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Prototipado de pipelines de generación de texto en CPU: el modelo ocupa unos 0,2 GB en disco y se puede cargar con `transformers.pipeline` en `float32` sin GPU, lo que permite validar código de inferencia, tokenización y servidores tipo TGI antes de escalar a modelos mayores.
- Investigación sobre entrenamiento a pequeña escala: su receta completa (20B tokens, 1 época, 6e-4, AdamW Fused, bfloat16, `torch.compile`) es reproducible y sirve como línea base para estudios de leyes de escalado o ablaciones de hiperparámetros en modelos de ~50M.
- Ajuste fino experimental (continued pretraining o fine-tuning supervisado): con 50M parámetros, un ajuste completo cabe en una GPU de consumo y permite explorar dominios específicos (por ejemplo, texto técnico en inglés) partiendo de un modelo ya entrenado en `fineweb-edu`.
- Generación de continuaciones de texto educativo en inglés: dada su ventana de 1.024 tokens y su entrenamiento en texto educativo, es adecuado para completar párrafos breves o generar borradores de texto descriptivo en ese registro.
- Evaluación comparativa de modelos pequeños: sirve como referencia de 50M dentro de suites de evaluación tipo lm-evaluation-harness, comparándose con GPT-2 (124M), SmolLM-135M u OpenELM-270M en tareas como ARC-Easy, PIQA, HellaSwag o SciQ.
- Filtrado o puntuación de texto por perplejidad: al ser un modelo causal pequeño y rápido, puede utilizarse para calcular log-verosimilitudes y puntuar o filtrar candidatos en tareas de selección de texto en inglés.
- Educación y demostraciones: su tamaño reducido permite ejecutarlo en portátiles y entornos docentes para ilustrar cómo funciona un transformer causal y cómo se evalúa.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentajes tal como aparecen):

| Benchmark | Supra-50M | GPT-2 (124M) | SmolLM-135M | OpenELM-270M |
|---|---|---|---|---|
| Parametros | 50M | 124M (2,5x) | 135M (2,7x) | 270M (5,4x) |
| BLiMP (linguistica) | 76,3 % | 63,0 % | 69,8 % | No disponible |
| SciQ (ciencia) | 77,2 % | 53,2 % | 73,4 % | 84,70 % |
| ARC-Easy (conocimiento) | 52,2 % | 42,0 % | 49,2 % | 45,08 % |
| PIQA (logica) | 62,2 % | 63,0 % | 67,3 % | 69,75 % |
| HellaSwag (contexto) | 31,8 % | 29,5 % | 42,0 % | 46,71 % |

Detalle por tarea de la evaluacion del autor (metrica `acc` y `acc_norm`, con error estandar):

| Tarea | Metrica | Valor |
|---|---|---|
| arc_easy | acc | 0,5185 (stderr 0,0103) |
| arc_easy | acc_norm | 0,4600 (stderr 0,0102) |
| arc_challenge | acc | 0,2159 (stderr 0,0120) |
| arc_challenge | acc_norm | 0,2517 (stderr 0,0127) |
| hellaswag | acc | 0,2903 (stderr 0,0045) |
| hellaswag | acc_norm | 0,3172 (stderr 0,0046) |
| winogrande | acc | 0,5154 (stderr 0,0140) |
| piqa | acc | 0,6251 (stderr 0,0113) |
| piqa | acc_norm | 0,6219 (stderr 0,0113) |
| openbookqa | acc | 0,1860 (stderr 0,0174) |
| openbookqa | acc_norm | 0,3080 (stderr 0,0207) |
| boolq | acc | 0,5303 (stderr 0,0087) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de código o matemáticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,8M parámetros, los pesos ocupan en torno a 207 MB en fp32 y unos 104 MB en fp16/bf16. Sumando estado de KV cache (12 capas, 4 cabezas KV, dimensión de cabeza 64, contexto 1.024) y overhead del runtime, el modelo cabe holgadamente en menos de 1 GB de memoria en cualquiera de esas precisiones.
- GPU recomendadas: no requiere GPU. Cualquier GPU con más de 1 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100); el autor menciona explícitamente el soporte de CPU en las etiquetas del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y en muchas integradas; también en CPU con `float32`.
- Opciones de despliegue: `transformers` (el ejemplo de la model card usa `pipeline("text-generation", device_map="auto")`), y las etiquetas del Hub indican compatibilidad con `text-generation-inference` y `endpoints_compatible`. No se ha publicado soporte verificado de vLLM, llama.cpp u Ollama (no hay pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Por tamaño, el coste computacional por token es muy bajo, pero no hay cifras oficiales.
- El entrenamiento se realizó en una única GPU (modelo del dispositivo no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | SciQ | ARC-Easy | PIQA | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|---|
| Supra-50M Base | 51,8M | 1.024 | 76,3 % | 77,2 % | 52,2 % | 62,2 % | 31,8 % | Apache 2.0 | Hugging Face (SLM-Records) |
| GPT-2 | 124M | 1.024 | 63,0 % | 53,2 % | 42,0 % | 63,0 % | 29,5 % | MIT (pesos OpenAI) | Amplia |
| SmolLM-135M | ~135M | 2.048 (en la variante base publicada por Hugging Face) | 69,8 % | 73,4 % | 49,2 % | 67,3 % | 42,0 % | Apache 2.0 | Hugging Face |
| OpenELM-270M | ~270M | 2.048 | No disponible | 84,70 % | 45,08 % | 69,75 % | 46,71 % | Apple Sample Code License | Hugging Face |

Los valores de contexto de SmolLM-135M y OpenELM-270M no figuran en la información proporcionada para Supra-50M; verifíquelos en sus respectivas model cards antes de usarlos como referencia. En la comparación publicada, Supra-50M lidera en BLiMP y ARC-Easy, queda por detrás en SciQ frente a OpenELM-270M, y pierde en PIQA y HellaSwag frente a SmolLM-135M y OpenELM-270M, lo cual es coherente con su menor número de parámetros.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para seguir instrucciones, responder preguntas ni mantener conversaciones. Los usos tipo chat o asistente requieren ajuste previo.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos, RAG con muchos fragmentos o conversaciones multiturno extensas.
- Solo inglés: no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo alto de alucinación y de texto incoherente: con 50M parámetros y un vocabulario de 32.000 tokens, la generación degrada rápidamente más allá de unas decenas de tokens; el propio ejemplo de la model card muestra afirmaciones incorrectas e incoherencias.
- Rendimiento débil en tareas de sentido común y contexto: HellaSwag 31,8 % y OpenBookQA `acc_norm` 30,8 %, muy por debajo de modelos de cientos de millones de parámetros.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero al derivar de datos de `fineweb-edu` conviene revisar las condiciones del dataset, que incluye contenido filtrado de la web (en particular material educativo de terceros).
- La model card indica el identificador `SupraLabs/Supra-50M_BASE` en el ejemplo de inferencia, distinto de la ruta real del repositorio `SLM-Records/SupraLabs__Supra-50M-Base`; el código de ejemplo puede fallar si no se corrige la ruta.
- No hay variantes cuantizadas publicadas ni soporte GGUF/llama.cpp verificado, por lo que el despliegue en CPU requiere convertirlo a partir de los safetensors con `transformers` o herramientas externas.
- Métricas y benchmarks son autoconseguidos por el autor con 0 descargas y 0 likes en el momento de registrar la ficha; no hay revisión independiente del entrenamiento.
- Al ser un modelo de 50M entrenado sobre `fineweb-edu`, cabe esperar sesgos propios del texto web educativo en inglés y una representación deficitaria de dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra-50M-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Imágenes de benchmarks publicadas por el autor: https://cdn-uploads.huggingface.co/production/uploads/697f2832c2c5e4daa93cece7/tTgsWh576T2sdVzetvZ8C.png
- Segunda imagen de benchmarks: https://cdn-uploads.huggingface.co/production/uploads/697f2832c2c5e4daa93cece7/Jwa95LBR5UgZAuq7IZ4Uu.png
- No se han encontrado paper, blog técnico, repositorio de código ni demo adicionales en la información disponible.
