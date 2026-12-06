# puretensor/OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly

## Resumen

OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly es una cuantización de 4 bits del modelo OLMoE-1B-7B-0125-Instruct de AllenAI, publicada por PureTensor. Se trata de un modelo de mezcla de expertos (MoE) con 6.919 millones de parámetros totales y aproximadamente 1.300 millones activos por token (8 de 64 expertos por bloque, 16 bloques). La innovación principal de esta ficha no es el modelo base, sino la receta de cuantización: solo las capas de expertos se cuantizan a NVFP4 (4 bits E2M1 con escalas FP8 por grupo de 16), mientras que la atención, los routers, los embeddings, las normas y las activaciones permanecen en BF16.

El resultado es un checkpoint de 4,58 GB frente a los 13,84 GB del BF16 original, que conserva prácticamente intacta la calidad en GSM8K (67,78 frente a 67,85 offline) y pierde solo 0,54 puntos en MMLU (52,94 frente a 53,48, p = 0,025). En vLLM 0.34.0 sobre una GPU Blackwell, el modelo sirve entre 1,4 veces (un stream) y 2,25 veces (32 streams) más rápido que BF16.

Es relevante ahora porque demuestra empíricamente que en modelos MoE la atención, pese a representar solo el 4 % de los pesos por bloque, concentra casi la mitad del daño de una cuantización agresiva a 4 bits. La publicación es un test release no afiliado a los autores del modelo base y requiere vLLM para funcionar correctamente; cargarlo de forma estándar en Transformers produce salidas incorrectas sin error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE): 16 bloques, 64 expertos por bloque, 8 activos por token |
| Parametros totales | 6.919.161.856 |
| Parametros activos | Aproximadamente 1.300 millones por token (8 de 64 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base OLMoE-1B-7B-0125-Instruct soporta 4.096 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | NVFP4A16: expertos en 4 bits E2M1 con escala FP8 E4M3 por grupo de 16 y escala FP32 por tensor; atencion, routers, embeddings, cabeza de salida, normas y activaciones en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors `nvfp4-pack-quantized`, cuantizado con GPTQ (block_size 128, dampening_frac 0.01, actorder static) |

## Arquitectura y entrenamiento

El modelo base es OLMoE-1B-7B-0125-Instruct, un transformer decoder-only con arquitectura MoE: 16 bloques, cada uno con 64 expertos y enrutamiento top-8 por token. Esta versión no reentrena el modelo; aplica cuantización GPTQ post-entrenamiento sobre los pesos BF16 oficiales. Se cuantizan las 3.072 capas de expertos (el 96 % de los pesos por bloque) y se mantienen en BF16 las proyecciones de atención (4 % de los pesos por bloque, 0,39 GB adicionales), los routers de expertos, los embeddings de tokens, la cabeza de salida, todas las normas y todas las activaciones.

La calibración usó 512 muestras en formato chat de `mlabonne/open-perfectblend`, de hasta 2.048 tokens cada una. Cada token de calibración pasa por todos los expertos: los tokens que el router no envió a un experto cuentan con peso 0,1 en las estadísticas de ese experto, lo que garantiza que todos reciban señal (el menos usado recibió unos 7.000 tokens). Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La decisión de dejar la atención en 16 bits se justifica por medición: redondear solo la atención a 4 bits (4 % de los pesos) produce una KL de 0,0616 en WikiText y cambia el 4 % de las elecciones de expertos del router; redondear solo los expertos (96 % de los pesos) produce una KL de 0,0760. Redondear ambos eleva la KL a 0,1204. La versión totalmente cuantizada (no publicada) ocupa 4,19 GB y es más rápida (1,53x/2,29x/2,36x), pero con una KL un tercio mayor; se publica la variante con atención en BF16 por solo 0,39 GB más.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat del modelo base.
- Razonamiento multi-paso y matemáticas: GSM8K con extracción flexible alcanza 67,78 (offline) y 68,23 (servido en vLLM).
- Conocimiento general y respuesta a preguntas de opción múltiple: MMLU con 14.042 preguntas.
- Mezcla de expertos con enrutamiento top-8: 96,8 % de coincidencia media en la elección de expertos respecto a BF16.
- Capacidad de servir con vLLM mediante la ruta weight-only FP4 para los expertos y BF16 para la atención.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking explícito para este checkpoint.
- Multilingüe: solo inglés declarado.

## Casos de uso

- Servicio de chat conversacional en inglés con vLLM: el checkpoint está pensado para servirse con vLLM 0.34.0 o superior, donde los expertos corren por la ruta FP4 y la atención en BF16; es adecuado para despliegues que necesitan reducir huella de memoria un 67 % respecto a BF16 (4,58 GB frente a 13,84 GB).
- Razonamiento matemático de nivel escolar en producción: con GSM8K a 68,23 servido, puede integrarse en pipelines de resolución de problemas aritméticos donde el coste por token importa y la precisión debe estar dentro del ruido estadístico del modelo original.
- Evaluación comparativa de recetas de cuantización: sirve como referencia reproducible para estudiar el impacto de cuantizar atención frente a expertos en arquitecturas MoE, con métricas de KL, perplejidad y coincidencia de enrutamiento publicadas.
- Despliegue en GPU Blackwell con presupuesto de VRAM ajustado: al ocupar 4,58 GB de pesos, deja margen para caché KV y procesamiento por lotes en una sola GPU de estación de trabajo con compute capability 12.0.
- Generación de texto a gran escala con concurrencia moderada: el rendimiento de 2,11x a 8 streams y 2,25x a 32 streams frente a BF16 lo hace adecuado para APIs de generación con múltiples usuarios simultáneos.
- Investigación sobre enrutamiento de expertos: la coincidencia del 96,8 % en la selección de expertos y las tablas de KL por componente permiten estudiar cómo la cuantización afecta al router sin modificarlo.
- Base para experimentos de cuantización mixta: la comparación publicada entre la variante experts-only y la totalmente cuantizada facilita replicar el análisis en otros modelos MoE, como el Qwen3-30B-A3B citado.

## Benchmarks y rendimiento

| Metrica | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 53,48 | 52,94 | -0,54 | 597 perdidas, 521 ganadas, p = 0,025 |
| GSM8K offline (1.319 problemas, flexible-extract) | 67,85 | 67,78 | -0,07 | 92 perdidas, 91 ganadas, p = 1,0 |
| GSM8K via API de completions de vLLM | 68,39 | 68,23 | -0,16 | 89 perdidas, 87 ganadas, p = 0,94 |
| Perplejidad WikiText-2 (65.536 tokens) | 11,33 | 11,60 | +0,27 | No disponible |

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 65.536 | 0,074 | 0,62 | 87,9 % |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 128 conversaciones) | 111.884 | 0,035 | 0,36 | 92,7 % |

| Rendimiento en vLLM 0.34.0 (GPU Blackwell, CC 12.0) | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via API de completions | 68,39 | 68,23 |
| Throughput, un stream | 1,00x | 1,40x |
| Throughput, 8 concurrentes | 1,00x | 2,11x |
| Throughput, 32 concurrentes | 1,00x | 2,25x |

Los benchmarks usan las configuraciones por defecto de `mmlu` y `gsm8k` de lm-evaluation-harness 0.4.13 sin plantilla de chat; el test pareado es un McNemar exacto sobre corrección por pregunta. La KL se calcula sobre la distribución completa del siguiente token con ventanas de 1.024 tokens. La fila de chat procede de la misma familia de dataset que parte de la calibración, por lo que es favorable. Una sola tirada de calibración, sin semillas repetidas.

## Requisitos de hardware

- VRAM estimada para los pesos: 4,58 GB en NVFP4A16; el BF16 equivalente ocupa 13,84 GB. Añadir espacio para caché KV y activaciones según la longitud de contexto y el número de secuencias concurrentes.
- GPU recomendadas: NVIDIA Blackwell con compute capability 12.0 para la ruta FP4 de vLLM (la medición se hizo en una estación de trabajo Blackwell). No se documenta soporte en GPUs anteriores en la información disponible.
- GPU de consumo: con 4,58 GB de pesos, cabría en GPUs de consumo con suficiente VRAM, pero la ruta NVFP4 de vLLM está validada en Blackwell; no hay datos de funcionamiento en RTX 4090 u otras arquitecturas en la información proporcionada.
- Despliegue: vLLM 0.34.0 o superior es obligatorio según el autor; cargar el checkpoint de forma estándar en Transformers produce salidas incorrectas sin error. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Throughput: 1,40x (un stream), 2,11x (8 concurrentes) y 2,25x (32 concurrentes) frente a BF16, con generaciones greedy de 256 tokens fijos; variará en otro hardware.
- Latencia: no se publican valores absolutos de latencia, solo ratios relativos a BF16.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Este checkpoint (NVFP4A16 experts-only) | 6,92 B / ~1,3 B | No disponible | 52,94 | 67,78 offline | Apache 2.0 | safetensors NVFP4A16 |
| OLMoE-1B-7B-0125-Instruct (BF16, base) | 6,92 B / ~1,3 B | No disponible | 53,48 | 67,85 offline | Apache 2.0 | safetensors BF16 |
| Variante totalmente cuantizada (no publicada) | 6,92 B / ~1,3 B | No disponible | 52,78 | 67,63 offline | Apache 2.0 | NVFP4 completo |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly | 30 B / ~3 B | No disponible | No disponible | No disponible | No disponible | safetensors NVFP4A16 |

La comparación con el modelo base y con la variante totalmente cuantizada procede de las tablas del autor. El Qwen3-30B-A3B se cita como ejemplo de la misma receta en un modelo mayor, sin datos de rendimiento en la información disponible.

## Limitaciones y advertencias

- Requiere vLLM para inferencia correcta: cargarlo de la forma estándar en Transformers produce salidas erróneas sin lanzar ningún error.
- Es un test release no afiliado ni respaldado por los autores del modelo base (AllenAI); no debe tratarse como una versión oficial.
- Pérdida de calidad medible en MMLU: -0,54 puntos con significación estadística (p = 0,025); en GSM8K la diferencia está dentro del ruido.
- Solo inglés declarado; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en esta cuantización.
- Sesgos del modelo base no analizados en la información proporcionada.
- La calibración usó una sola tirada sin semillas repetidas, lo que limita la reproducibilidad exacta de las estadísticas.
- La fila de KL en chat procede de la misma familia de dataset que parte de la calibración (filas distintas), por lo que es optimista.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado conviene verificar las condiciones del modelo base y citar ambos.
- El soporte de la ruta FP4 está validado en Blackwell con vLLM 0.34.0; el comportamiento en otras GPUs o versiones no está documentado.
- No se documentan capacidades de tool calling, agentes, visión ni modo thinking para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Variante equivalente en Qwen3-30B-A3B: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly
- Paper OLMoE (arXiv:2406.08155): https://arxiv.org/abs/2406.08155
- Paper GPTQ (arXiv:2310.16795): https://arxiv.org/abs/2310.16795
- Paper NVFP4 (arXiv:2505.03804): https://arxiv.org/abs/2505.03804
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
