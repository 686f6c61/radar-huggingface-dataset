# pabloreyespo/MiniCPM5-2B-CATQ-ternary-GGUF

## Resumen

MiniCPM5-2B-CATQ-ternary-GGUF es una cuantización ternaria experimental del modelo openbmb/MiniCPM5-2B, publicada por el usuario pabloreyespo. Aplica el método CAT-Q (Wang et al., ICML 2026) para almacenar cada peso lineal de las 42 capas del decodificador como valores {-1, 0, +1} con una escala fp16 cada 128 pesos, lo que resulta en 2,125 bits por peso. El archivo GGUF ocupa 0,87 GiB frente a los 1,78 GiB de una cuantización Q5_K_M del mismo modelo.

El interés de esta publicación es fundamentalmente documental: mide de forma empírica qué ocurre al ternarizar un modelo de 2B sin entrenamiento consciente de cuantización. Los resultados son contundentes y negativos. El modelo pierde la capacidad aritmética (GSM8K cae de 77/100 a 2/100), el 90% de las respuestas de IFEval entran en bucle, la perplejidad en WikiText-2 se multiplica por 2,5 y la precisión media en cinco benchmarks de sentido común cae 12,6 puntos. El propio autor lo etiqueta como experimental y no apto para uso real.

La relevancia actual radica en que cuantifica y hace pública la brecha entre la teoría de la cuantización extrema post-entrenamiento y su comportamiento real en modelos pequeños. La ganancia de velocidad (1,5 a 1,9 veces en CPU) no compensa la pérdida de capacidades. Requiere además un fork específico de llama.cpp (PrismML) que no es compatible con la línea principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (MiniCPM5-2B), 42 capas, lineales ternarios |
| Parámetros totales | 2.516.756.480 (2,52B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Ternaria W1.58A16 (tipo ggml PQ2_0, grupos de 128 pesos, 2,125 bits/peso); embeddings Q5_K, cabeza de salida Q6_K, normas F32 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo MiniCPM5-2B-catq-pq2_0.gguf, 935 MB) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer decoder denso de 42 capas y 2,52 mil millones de parámetros. La versión publicada aquí sustituye los pesos lineales del decodificador (294 tensores) por representaciones ternarias: cada peso se almacena como -1, 0 o +1 con una única escala fp16 compartida por cada grupo de 128 pesos. Las activaciones permanecen en 16 bits (W1.58A16). Los tensores no ternarios (token_embd en Q5_K, output en Q6_K y todas las normas en F32) se copian sin modificar de la cuantización Q5_K_M de bartowski.

El método CAT-Q es post-entrenamiento puro: no hay quantization-aware training ni ajuste fino posterior. La calibración utiliza 512 secuencias. Es importante señalar que esta publicación no es un lanzamiento oficial de CAT-Q: Intel publica el código de inferencia y exportación en BitTern, pero no el código de calibración. El autor reimplementó esta parte combinando las capas y el cuantizador de BitTern con el bucle de ventana deslizante de SliderQuant. La model card no detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino, con fluidez superficial aceptable.
- El modelo base es un modelo de razonamiento, pero la ternarización degrada severamente matemáticas, código y razonamiento de cadena larga.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible y previsiblemente degradado por la pérdida de capacidades.
- Capacidades multilingües limitadas a inglés y chino.
- Modo thinking del modelo base: presente en el modelo original, pero el autor advierte que el razonamiento se degrada más que los benchmarks de sentido común.
- La aritmética está colapsada: el modelo mantiene el formato de respuesta pero produce igualdades incorrectas del tipo "4 x 6 = 6".

## Casos de uso

- Documentación de investigación en cuantización extrema: sirve como referencia empírica reproducible de qué le ocurre a un modelo de 2B al ternarizar sus pesos sin QAT, con métricas de perplejidad, GSM8K e IFEval publicadas.
- Pruebas de infraestructura del fork PrismML de llama.cpp: permite validar el tipo ggml PQ2_0 y el soporte de tensores ternarios en despliegues de CPU y Vulkan antes de adoptar el fork en otros modelos.
- Benchmarking de velocidad en hardware de consumo: útil para medir throughput de decodificación ternaria en CPU (42,9 a 56,5 tok/s en un Core Ultra 7 155H) frente a cuantizaciones tradicionales.
- Generación de texto de relleno o borradores no verificables: en escenarios donde solo importa la fluidez superficial y no la exactitud factual, el modelo produce texto gramatical en inglés y chino.
- Experimentos educativos sobre cuantización: ilustra de forma tangible la diferencia entre compresión de pesos y preservación de capacidades para cursos o artículos técnicos.
- No se recomienda para atención al cliente, generación de código en producción, análisis factual, agentes ni ningún flujo donde la exactitud sea requisito, según advierte el propio autor.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-eval 0.4.7 a través del código de evaluación de BitTern:

| Modelo | PIQA | ARC-e | ARC-c | HellaSwag | WinoGrande | Media-5 |
|---|---|---|---|---|---|---|
| MiniCPM5-2B bf16 | 72,42 | 68,73 | 44,54 | 58,84 | 59,75 | 60,86 |
| Este archivo (equivalente fake-quantized) | 65,89 | 51,09 | 29,01 | 42,91 | 52,57 | 48,29 |

GSM8K con gbench (8-shot chain of thought, temperatura 0, 256 tokens de respuesta, thinking desactivado, 100 primeras preguntas):

| GGUF | Servidor | Correctas (estricto) | Correctas (extracción flexible) | Respuestas cortadas a 256 tokens | Respuestas en bucle |
|---|---|---|---|---|---|
| bartowski Q5_K_M | llama.cpp mainline Vulkan, build 12651 | 77/100 | 85/100 | no registrado | no registrado |
| Este archivo | PrismML Vulkan, build 12178 | 2/100 | 4/100 | 30 | 23 |

Perplejidad e IFEval (mismo servidor, PrismML Vulkan build 12178, iGPU Intel Arc):

| Prueba | Q5_K_M (bartowski) | Este archivo |
|---|---|---|
| Perplejidad WikiText-2, 100 fragmentos de 512 tokens (menor es mejor) | 15,43 ± 0,29 | 39,04 ± 0,81 |
| IFEval, gbench, primeras 100 prompts, estricto a nivel de prompt | no ejecutado | 12,09% (21,5% a nivel de instrucción) |
| Respuestas IFEval en bucle | no ejecutado | 90 de 100 |

MMLU no pudo ejecutarse en ninguno de los dos archivos por una limitación del servidor llama-server (no devuelve las 100 log-probabilidades del siguiente token), no por un resultado del modelo.

Velocidad en CPU (Intel Core Ultra 7 155H, 15,4 GB RAM, Windows, PrismML b12178 CPU, llama-bench -p 0 -n 128):

| Archivo | 6 hilos (tok/s) | 16 hilos (tok/s) |
|---|---|---|
| Q5_K_M (bartowski) | 22,9; 22,8 | 34,0; 34,1 |
| Este archivo | 42,9; 41,2 | 49,8; 56,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 935 MB; con overhead de contexto y caché KV, cabe holgadamente en GPUs con 2 GB o más de memoria.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) puede alojarlo completo; también funciona en iGPU Intel Arc mediante Vulkan.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta o integrada con al menos 2 GB de memoria disponible.
- Opciones de despliegue: exclusivamente el fork PrismML de llama.cpp (rama prism), probado con las builds prism-b12178-03ec600 (CPU y Vulkan) y prism-b12128 (Vulkan). La línea principal de llama.cpp no puede cargar el archivo. No hay soporte conocido para vLLM, TGI, Ollama ni llama.cpp mainline.
- Latencia y throughput: en CPU de portátil, 42,9 a 56,5 tok/s según número de hilos, frente a 22,9 a 34,1 tok/s de la Q5_K_M; en iGPU Intel Arc se ejecutó vía llama-server con Vulkan, sin cifras de throughput desglosadas en la información disponible. Las mediciones en CPU presentan deriva térmica del 10% o más y deben tomarse como indicativas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (media-5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (ternario CAT-Q) | 2,52B | no disponible | 48,29 | Apache 2.0 | GGUF, solo fork PrismML |
| MiniCPM5-2B bf16 (original) | 2,52B | no disponible | 60,86 | Apache 2.0 | safetensors, ecosistema estándar |
| MiniCPM5-2B Q5_K_M (bartowski) | 2,52B | no disponible | no medido en media-5; GSM8K 77/100 | Apache 2.0 | GGUF, llama.cpp mainline |

La comparación directa muestra que la versión ternaria pierde 12,6 puntos de media en benchmarks de sentido común y 75 puntos en GSM8K respecto a la Q5_K_M, a cambio de reducir el tamaño a la mitad y ganar entre 1,5 y 1,9 veces de velocidad en CPU. Para cualquier uso práctico, la Q5_K_M del mismo modelo base es superior en todos los ejes salvo tamaño y velocidad.

## Limitaciones y advertencias

- Estado experimental explícito: el autor declara que no es apto para uso real.
- Aritmética destruida: GSM8K cae a 2/100 en modo estricto; el modelo produce igualdades incorrectas y respuestas truncadas.
- Bucles de generación: 90 de 100 respuestas de IFEval entran en bucle; también aparecen bucles en prompts cortos.
- Perplejidad 2,5 veces superior a la Q5_K_M (39,04 frente a 15,43 en WikiText-2).
- Fiabilidad factual baja: el autor documenta que la continuación greedy de "The capital of Chile is" no nombra Santiago.
- IFEval estricto a nivel de prompt del 12,09%, muy bajo para uso en producción.
- Compatibilidad restringida: solo carga en el fork PrismML de llama.cpp; los archivos etiquetados con el id antiguo 42 (Q2_0, grupo 128) no cargan en la build b12178, que interpreta el id 42 como formato de grupo 64.
- Idiomas limitados a inglés y chino; sin soporte documentado de castellano.
- No es un lanzamiento oficial de CAT-Q: la calibración es una reimplementación independiente y su fidelidad respecto al método original no está cuantificada en la información disponible.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen inviable su explotación en producción.
- El modelo base es de razonamiento; se espera una degradación mayor en matemáticas, código y razonamiento largo que la observada en los benchmarks de sentido común.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pabloreyespo/MiniCPM5-2B-CATQ-ternary-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Cuantización Q5_K_M de referencia: https://huggingface.co/bartowski/MiniCPM5-2B-GGUF
- Paper de CAT-Q (arXiv:2606.26650): https://arxiv.org/abs/2606.26650
- Repositorio BitTern de Intel: https://github.com/IntelChina-AI/BitTern
- Repositorio SliderQuant: https://github.com/deep-optimization/SliderQuant
- Fork PrismML de llama.cpp: https://github.com/PrismML-Eng/llama.cpp
- gbench (Google DeepMind): https://github.com/google-deepmind/gbench
