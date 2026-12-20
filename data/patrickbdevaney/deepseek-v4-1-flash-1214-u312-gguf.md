# patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-U312-GGUF es una cuantización agresiva del modelo DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos (MoE) de aproximadamente 763.000 millones de parámetros desarrollado por DeepSeek. El autor de esta ficha, patrickbdevaney, ha aplicado poda de expertos y cuantización mixta para comprimir el modelo a un GGUF de 104,8 GB repartido en seis shards, con el objetivo de que quepa en una única máquina con 128 GB de memoria unificada, como una NVIDIA Jetson AGX Thor.

La ficha incluye además un proyector multimodal (mmproj) de 0,97 GB para entrada de imagen, un drafter especulativo opcional DSpark de 7,98 GB y la plantilla de chat original del modelo base embebida en el GGUF. El modelo conserva 312 de los 384 expertos enrutados por capa (de ahí la denominación U312) y usa una mezcla de precisiones dominada por IQ1_M, con una media de aproximadamente 1,77 bits por peso.

Es relevante porque demuestra que un MoE de escala frontera puede servirse en hardware de borde de 128 GB mediante poda guiada por saliencia y cuantización extrema, a cambio de una velocidad de decodificación modesta (en torno a 8-9 tokens por segundo) y de la necesidad de un fork específico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 40 capas, 384 expertos enrutados por capa en el modelo base |
| Parametros totales | 449.944.496.952 segun metadatos del Hub (el modelo base tiene aproximadamente 763.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K probado en llama.cpp; el motor CUDA reporta funcionamiento hasta 200K |
| Tipos de cuantizacion | IQ1_M (mayoría de expertos), mezcla de precisiones con media de ~1,77 bits por peso; mmproj en bf16; drafter en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, 104,8 GB) + mmproj GGUF (0,97 GB) + drafter GGUF opcional (7,98 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas en el que casi todos los parámetros residen en 384 expertos enrutados por capa, complementado con dos tablas de búsqueda n-grama Engram de aproximadamente 203 GB. Esta ficha no documenta el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO); esa información no está disponible en la documentación proporcionada.

La innovación técnica de esta release es el proceso de compresión en cuatro pasos. Primero, poda de expertos: se conservan 312 de 384 expertos por capa, seleccionados por saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibración). Segundo, un pool de expertos en precisión mixta de ~1,77 bits por peso, mayoritariamente IQ1_M. Tercero, el uso de archivos de filas Engram que deben construirse una vez a partir del modelo base y almacenarse en NVMe (unos 203 GB). Cuarto, un drafter especulativo DSpark opcional que añade aproximadamente un 14 % de velocidad de decodificación. El autor reporta una fidelidad medida frente al modelo sin podar de 0,7295 de acuerdo top-1 y 0,7406 de KL top-32 sobre 104.107 tokens reservados.

## Capacidades

- Generación de texto conversacional con la plantilla de chat original del modelo 1214 embebida en el GGUF.
- Entrada de imagen mediante el proyector mmproj (pipeline image-text-to-text); el autor reporta una comprobación de cordura de imagen con 12/12 aciertos.
- Soporte de llamadas a herramientas y llamadas a herramientas en paralelo, con parser incluido.
- Razonamiento y generación de código (capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214).
- Decodificación especulativa opcional con el drafter DSpark.
- Capacidades multilingües: no disponible en la documentación.

## Casos de uso

- Despliegue en borde con 128 GB de memoria unificada: el modelo cabe en una Jetson AGX Thor con 16K de contexto, lo que permite ejecutar un MoE de escala frontera en un dispositivo embebido sin conexión a la nube.
- Asistente multimodal local: con el mmproj cargado, el modelo puede recibir imágenes junto con texto y mantener conversaciones multi-turno, útil en entornos con requisitos de privacidad o sin conectividad.
- Agentes con uso de herramientas: el parser de tool calling y de llamadas en paralelo permite integrar el modelo en flujos de agentes que consultan APIs o ejecutan acciones estructuradas.
- Evaluación e investigación de cuantización extrema: la ficha documenta métricas de fidelidad (KL top-32, acuerdo top-1) frente al modelo sin podar, lo que la convierte en una referencia reproducible para estudiar el impacto de la poda de expertos y IQ1_M.
- Prototipado de pipelines de visión-lenguaje en local: la combinación de mmproj y plantilla de chat permite validar casos de uso de image-text-to-text antes de invertir en infraestructura GPU de mayor escala.
- Servicio OpenAI-compatible en red interna: el servidor llama-server expone /v1/chat/completions, por lo que puede actuar como backend local para aplicaciones existentes que ya hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

| Metrica | llama.cpp fork (este repo) | Motor CUDA (repo Thor) |
|---|---|---|
| Decodificacion simple | ~8,1 tok/s (contexto 16K) | 24,1 tok/s a 8K; 22,4 a 200K |
| Decodificacion especulativa | ~9,1 tok/s (drafter DSpark) | 32,1 tok/s a 8K |
| Prefill | ~36 tok/s en prompts cortos; lento en prompts largos | 311 tok/s a 8K |
| KL top-32 frente al base | 0,7406 | 0,7511 |
| Acuerdo top-1 | 0,7295 | 0,7278 |
| Pesos | 104,8 GB GGUF en 6 shards + 0,97 GB mmproj + 7,98 GB drafter | 108,3 GiB + 3,42 GiB overlay |

Las velocidades de llama.cpp son medianas sobre 12 prompts con salidas de 256 tokens. El autor indica que todas las comprobaciones de release se registraron antes de obtener los datos y pasaron: fidelidad, 20/20 prompts de humo, plantilla de chat (con una enmienda documentada), fin de turno y drafter. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: aproximadamente 128 GB de memoria unificada. Probado solo en NVIDIA Jetson AGX Thor (128 GB, CUDA, sm_110). A 16K de contexto, el mínimo de memoria libre observado fue de 11,6 GiB en modo simple (con mmproj) y 3,8 GiB con el drafter (sin mmproj).
- Plataformas no probadas: DGX Spark, AMD Strix Halo de 128 GB y Apple Silicon de 128 GB se consideran plausibles, pero no se han ejecutado; hay recetas en el directorio PORTING del repositorio.
- Disco: unos 105 GB para el GGUF y, por separado, unos 203 GB en NVMe local para los dos archivos de filas Engram, que se construyen una vez a partir del modelo base.
- Despliegue: requiere el fork patrickbdevaney/llama.cpp, rama deepseek-v4.1-reap-thor, etiqueta v41-1214-u312. llama.cpp estándar, Ollama y LM Studio no pueden cargar el archivo todavía.
- GPU recomendadas: Jetson AGX Thor (única plataforma probada). Otras GPU NVIDIA con capacidad de cómputo distinta de 110 no están probadas.
- Latencia y throughput: ~8,1 tok/s en decodificación simple y ~9,1 tok/s con drafter en llama.cpp; el motor CUDA del autor alcanza 24,1 tok/s a 8K y 22,4 tok/s a 200K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-U312-GGUF (esta ficha) | ~450B según metadatos del Hub (base ~763B, 312/384 expertos) | 16K probado en llama.cpp | ~8,1 tok/s en Jetson Thor; KL top-32 0,7406 | MIT | GGUF en HF, requiere fork de llama.cpp |
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor (mismo autor) | Mismos pesos podados | Hasta 200K | 24,1 tok/s a 8K; 32,1 con drafter | MIT | Motor CUDA propio en HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | ~763B | no disponible | Referencia de fidelidad | no disponible | Pesos originales en HF |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos y la cuantización IQ1_M introducen degradación medible: el acuerdo top-1 con el modelo sin podar es de 0,7295, lo que implica divergencias sustanciales en la distribución de salida.
- El prefill es lento en prompts largos en el fork de llama.cpp (~36 tok/s en prompts cortos), lo que limita su uso en cargas con entradas extensas.
- Requiere el fork específico de llama.cpp; llama.cpp estándar, Ollama y LM Studio no cargan el archivo.
- Los archivos de filas Engram son obligatorios y no están incluidos: deben construirse a partir del modelo base y ocupan unos 203 GB en NVMe.
- Solo se ha probado en Jetson AGX Thor; el comportamiento en DGX Spark, Strix Halo o Apple Silicon es desconocido.
- Con el drafter cargado no se recomienda cargar también el mmproj: en el build 1017 la combinación dejaba menos de 3 GiB libres.
- Sesgos conocidos, idiomas soportados y restricciones adicionales de uso comercial no están documentados en la información disponible; la licencia declarada es MIT.
- Riesgo de alucinación: no cuantificado en la documentación; debe asumirse el propio de un modelo de este tamaño con cuantización extrema.

## Enlaces

- Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-GGUF
- Repo CUDA (Thor): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repositorio del proyecto (recetas de portabilidad): https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card; sin URL directa en la información proporcionada)
