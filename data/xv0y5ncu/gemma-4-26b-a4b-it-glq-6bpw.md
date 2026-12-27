# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-6bpw

## Resumen

GLQ-6bpw es una version cuantizada a 6,0 bits por peso del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario `xv0y5ncu`. Emplea el metodo GLQ, que combina un codebook sobre la red E8, una transformada de Hadamard aleatorizada (RHT) y cuantizacion LDLQ, con descompresion en caliente mediante kernels CUDA fusionados. El resultado es un unico checkpoint de 21,1 GB en safetensors compatible con Transformers y con vLLM.

El modelo base sigue una arquitectura Mixture-of-Experts (denotada A4B, es decir, aproximadamente 4.000 millones de parametros activos sobre un total nominal de 26.000 millones) y procesa entradas de texto e imagen. La cuantizacion se aplica unicamente al decodificador de texto; las torres de vision y audio permanecen en su formato nativo. La relevancia principal en 6,0 bpw no es tanto el ahorro de peso como la posibilidad de combinarlo con la cache KV basada en E8, que reduce aproximadamente cuatro veces su huella y permite contextos mas largos o mayor concurrencia en la misma VRAM.

La publicacion es reciente (actualizada en diciembre de 2026) y cuenta con 46 descargas y ningun "like", por lo que debe considerarse un artefacto de nicho orientado a usuarios de vLLM que quieran ejecutar gemma-4 con memoria restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer multimodal (texto e imagen) con mezcla de expertos; cuantizacion GLQ en el decodificador de texto |
| Parametros totales | 10.545.504.206 (metadatos del Hub; el nombre del modelo indica 26B-A4B) |
| Parametros activos | No disponible explicitamente; el sufijo A4B sugiere ~4.000 millones activos |
| Longitud de contexto | No disponible en la informacion; los benchmarks usan presupuestos de 4k, 16k, 32k y 64k tokens en modo thinking |
| Tipos de cuantizacion | GLQ 6,0 bits por peso uniforme (codebook E8 + RHT + LDLQ); SQNR medio 27,06 dB sobre 7.885 capas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer multimodal con mezcla de expertos orientado a dialogos imagen-texto. GLQ sustituye los pesos del decodificador por una representacion cuantizada a 6,0 bpw construida con un codebook de capa E8 (retícula E8), una transformada de Hadamard aleatorizada aplicada a los pesos y cuantizacion LDLQ. La calibracion se realizo con 128 muestras de 2.048 tokens de WikiText-2, y la fidelidad media en terminos de SQNR fue de 27,06 dB sobre 7.885 capas cuantizadas. Los pesos permanecen comprimidos en memoria y se descomprimen en tiempo de ejecucion mediante kernels CUDA fusionados.

Las torres de vision y audio no se cuantizan y conservan su formato original, de modo que el checkpoint sigue siendo valido para el pipeline `image-text-to-text` aunque la card recomienda desactivarlas en despliegues solo de texto (`limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`). El modelo esta pensado para ejecutarse en modo thinking, y la propia card advierte que la evaluacion con la tarea `mmlu_pro` por defecto de lm-eval, sin plantilla de chat y con thinking desactivado, degrada a ~31 % en ambas precisiones por un artefacto de extraccion de respuestas.

## Capacidades

- Generacion de texto y razonamiento conversacional en modo thinking, con cadenas de razonamiento extensas (hasta 64k tokens segun los benchmarks).
- Resolucion de problemas matematicos competitivos: los resultados en AIME-2024 y AIME 2025+2026 muestran capacidad de razonamiento simbolico de alto nivel.
- Procesamiento multimodal imagen-texto en el modelo base (la capa cuantizada es el decodificador de texto).
- Conocimiento general y respuesta a preguntas de nivel avanzado (MMLU-Pro).
- Compatible con servidores OpenAI-compatibles mediante vLLM, lo que habilita agentes de codificacion como pi-code u opencode.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado explicitamente en la card.

## Casos de uso

- Servicio de razonamiento en produccion con VRAM contenida: el checkpoint de 21,1 GB permite desplegar un modelo MoE de gama alta en una sola GPU cuando el bf16 completo no entra, con latencia aceptable en vLLM.
- Evaluacion de agentes de codificacion: la integracion documentada con pi-code y opencode mediante `vllm serve` permite conectar el modelo a un agente como backend OpenAI-compatible.
- Resolucion de problemas matematicos asistida: los resultados de AIME 2025+2026 (90,0 % con presupuesto de 64k tokens) lo hacen util como asistente para entrenamiento competitivo o generacion de soluciones paso a paso.
- Atencion al cliente o asistencia tecnica multi-turno: la arquitectura instructa y el modo thinking permiten respuestas razonadas con contexto conversacional, siempre que se configure una ventana compatible con la memoria disponible.
- Extraccion y analisis de informacion a partir de imagenes: al ser un modelo `image-text-to-text`, puede emplearse para preguntas sobre capturas, documentos escaneados o graficos si se habilita la torre de vision.
- Prototipado y desarrollo local: un unico checkpoint de 21,1 GB cabe en GPU de 24 GB, lo que facilita experimentar con gemma-4 en estaciones de trabajo sin clúster.
- Integracion como backend de chat interno: compatible con vLLM y Transformers, se puede exponer via API compatible OpenAI sin reentrenamiento adicional.
- Comparativa de tecnicas de cuantizacion: util como caso de estudio para investigadores que evaluen la perdida de fidelidad de GLQ-6bpw frente a bf16 en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la card, comparando bf16 frente a GLQ 6bpw en modo thinking:

| Benchmark | bf16 base | GLQ 6bpw |
|---|---|---|
| MMLU-Pro (n=60, 16k) | 91,7 % | 88,3 % |
| AIME-2024 (n=30, 32k) | 93,3 % (28/30) | 93,3 % (28/30) |
| AIME 2025+2026 (n=60, 64k) | 93,3 % (56/60), 7 truncados | 90,0 % (54/60), 7 truncados |

Los intervalos de confianza para muestras pequenas (≈ ±8 % en MMLU-Pro y ±15 % en AIME) hacen que las diferencias descritas se consideren ruido estadistico. En particular, GLQ-6bpw no trunca mas cadenas que bf16 en AIME 2025+2026 (7/60 en ambos), a diferencia de variantes de 4 bits que truncan 14/60. La tarjeta tambien advierte que una ejecucion estandar de `mmlu_pro` sin pensar da ~31 % en ambas precisiones por un artefacto de extraccion de respuestas, por lo que la evaluacion debe hacerse con thinking activado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,1 GB solo para los pesos en 6,0 bpw, mas la cache KV; los pesos se mantienen comprimidos y se descomprimen en tiempo de ejecucion.
- GPU recomendadas: A100 40GB/80GB, H100 80GB o RTX 4090 24GB. En 4090 cabe el modelo en modo texto y con ventana moderada; para ventanas de 64k tokens o concurrencia alta se recomienda combinar con la cache KV E8 o subir a A100/H100.
- Compatibilidad con consumer GPU: si en RTX 4090 24GB, siempre que se limite `max_model_len` y se desactiven las torres multimodales en despliegues solo de texto.
- Opciones de despliegue: vLLM 0.27.1 (recomendado) con `quantization="glq"`, y Transformers con `transformers>=5.13.1,<5.15` y el paquete `glq`. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Requisito importante: `transformers<5.15` obliga a fijar la version, porque 5.15.0 paso gemma-4 a configuracion por capa y rompe la carga en vLLM (aplica tambien al bf16 stock de gemma-4).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xv0y5ncu/gemma-4-26B-A4B-it-GLQ-6bpw` | ~26B nominales, 10,5B en el checkpoint cuantizado | No disponible (benchmarks hasta 64k) | MMLU-Pro 88,3 %; AIME-2024 93,3 %; AIME 2025+2026 90,0 % | Apache 2.0 | Hugging Face (46 descargas) |
| `google/gemma-4-26B-A4B-it` (bf16) | ~26B | No disponible | MMLU-Pro 91,7 %; AIME-2024 93,3 %; AIME 2025+2026 93,3 % | Apache 2.0 | Hugging Face |
| Variantes GLQ de 4 bits del mismo base | ~26B | No disponible | Tasa de truncado 14/60 en AIME 2025+2026 | Apache 2.0 | Hugging Face |

En este caso el competidor natural es el propio bf16 del modelo base: GLQ-6bpw практически iguala su rendimiento (diferencia de 2 preguntas en MMLU-Pro y 2 sobre 60 en AIME 2025+2026, dentro del ruido) ofreciendo un checkpoint de 21,1 GB en lugar del bf16 completo. No se han encontrado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la card; al ser una cuantizacion del base, hereda los sesgos de `google/gemma-4-26B-A4B-it`.
- Riesgo de alucinacion: no medido en la informacion disponible; el modelo es de razonamiento y puede generar cadenas extensas, por lo que conviene limitar presupuestos de thinking.
- Pensar en modo thinking es obligatorio hacia la calidad: sin plantilla de chat y sin thinking activado, los benchmarks de la propia card caen a ~31 % de acierto por artefacto de extraccion, lo que advierte contra integraciones naive.
- Restriccion de version de librerias: con `transformers>=5.15` el modelo no carga en vLLM; hay que fijar `<5.15`.
- Cuantizacion solo del decodificador: la torre de vision y la de audio permanecen en su formato nativo, asi que el ahorro de memoria en despliegues multimodales es parcial.
- Limitaciones de idioma y contexto: no documentadas; la card no indica idiomas soportados ni ventana nominal maxima.
- Licencia: se declara Apache 2.0, pero la card remite tambien a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar el uso comercial y las condiciones que pueda imponer esa licencia.
- Artefacto de nicho: 46 descargas y ningun "like" en el Hub; el mantenimiento por parte de un usuario individual puede ser irregular.
- Compatibilidad: los modos de serializacion y cuantizacion GLQ requieren `glq[vllm]` y no funcionan con `llama.cpp`, `Ollama` ni `TGI` segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-6bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
