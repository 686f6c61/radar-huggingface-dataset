# SLM-Records/BananaMind__MicroBananaMind-v1

## Resumen
MicroBananaMind-v1 es un modelo de lenguaje causal de escala extrema (902.272 parametros) desarrollado por SLM-Records dentro de la familia BananaMind, orientado a generacion de texto en ingles. Emplea una arquitectura decoder de estilo Llama de codigo propio, con 4 capas, dimension oculta de 128 y una ventana de contexto de 1.024 tokens. Frente a otros modelos del rango sub-millon, no se limita a datos sinteticos tipo TinyStories: se entrena sobre corpus reales y matemcaptura educativos de gran escala.

Su interes practico reside en dos decisiones tecnicas: un tokenizador BPE a nivel de byte de 1.536 tokens con tratamiento especifico de digitos, y un esquema de entrenamiento con aproximadamente 21.981 millones de tokens vistos (ratio de ~24.000 tokens por parametro). Es un caso de estudio util para investigar el regimen de sobreentrenamiento en modelos diminutos, el impacto del tokenizador en aritmetica basica y el despliegue en entornos sin GPU.

El modelo se publica con licencia Apache 2.0 en safetensors, pero exige `trust_remote_code=True` al cargarse, lo que anade una dependencia de codigo remoto en cualquier pipeline de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal de estilo Llama con codigo propio (4 capas, hidden size 128, intermediate size 352, 4 cabezas de atencion, 1 cabeza KV) |
| Parametros totales | 902.272 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, `custom_code` / `trust_remote_code=True`) |

Otros datos de la arquitectura: embeddings de entrada y salida compartidos (tied), vocabulario de 1.536 tokens, tokenizador BPE a nivel de byte con tokenizacion consciente de digitos.

## Arquitectura y entrenamiento

MicroBananaMind-v1 es un transformer decoder causal denso con grupo de atencion de 4 cabezas de consulta por 1 cabeza KV (razon 4:1), 4 capas y dimension oculta de 128, con capa intermedia de 352. Los embeddings de entrada y salida estan vinculados, lo que reduce el conteo total a 902.272 parametros. La implementacion no corresponde a una clase estandar de Transformers, por lo que requiere cargar el codigo del repositorio con `trust_remote_code=True`.

El entrenamiento combina tres corpus, todos retokenizados con el tokenizador propio de 1.536 tokens: FineWeb-Edu sample-10BT (16.799.039.898 tokens en el dataset), FineMath (1.740.373.303 tokens) y Cosmopedia-v2 (3.458.958.651 tokens). Los ratios de muestreo son 70% FineWeb, 10% FineMath y 20% Cosmopedia. Con secuencia de 1.024, batch de 128 y acumulacion de gradientes de 8, cada paso del optimizador procesa 1.048.576 tokens; a lo largo de 20.963 pasos el modelo ve aproximadamente 21,98 mil millones de tokens. El optimizador usa tasa maxima 8e-4, minima 8e-5, 500 pasos de warmup, weight decay 0,1 y semilla 1337. La model card no documenta RLHF, DPO ni ajuste por instrucciones: es un modelo base de preentrenamiento.

La innovacion mas destacable es el tokenizador: 1.536 tokens con tokenizacion consciente de digitos y a nivel de byte, que reserva capacidad para representar cifras de forma granular en un vocabulario muy pequeno. El autor recomienda temperature de 0 o 0,1, coherente con un modelo base no alineado.

## Capacidades
- Generacion de texto autoregresiva en ingles con contexto de 1.024 tokens.
- Continuacion de secuencias y completado de texto simple (prompt completion), no de instrucciones: no se documenta entrenamiento de chat.
- Razonamiento matematico elemental y reconocimiento de cifras, favorecido por el tokenizador consciente de digitos y la mezcla con FineMath (10% del muestreo).
- Contenido de caracter educativo y divulgativo, derivado de FineWeb-Edu y Cosmopedia-v2 (20% del muestreo).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes, multi-step reasoning ni modo de razonamiento explicito.
- Sin capacidades multimodales (visión, audio) ni decodificacion especulativa documentada.
- Multilingue: solo ingles; no se reporta cobertura de otros idiomas.

## Casos de uso
- Investigacion sobre sobreentrenamiento de modelos diminutos: sirve como punto de control reproducible (semilla 1337, hiperparametros y ratios documentados) para medir como un modelo de menos de 1 M de parametros capitaliza ~22.000 millones de tokens y donde satura la perdida.
- Experimentos de tokenizacion: comparar el tokenizador de 1.536 tokens con tokenizacion consciente de digitos frente a tokenizadores BPE estandar en tareas de aritmetica y copia de cifras, midiendo tokens por operacion y accuracy.
- Generacion de texto de bajo coste en entornos embebidos: el peso de 902 K parametros ocupa menos de 2 MB en fp16, por lo que puede ejecutarse en CPU en dispositivos de borde como sensores o microcontroladores con Linux, generando frases cortas o autocompletados sin GPU.
- Filtrado y puntuacion local de texto: uso como modelo de lenguaje de referencia para calcular perplejidad sobre documentos y descartar contenido fuera de dominio antes de procesar con modelos mayores, a coste de computo minimo.
- Ensenanza de arquitecturas transformer: su codigo personalizado, con 4 capas y 1 cabeza KV, es inspeccionable y ejecutable en un portatil, lo que lo hace util como material didactico para explicar GQA, embeddings atados y bucles de entrenamiento.
- Datos sinteticos a escala masiva en pipeline: combinado con un orquestador, puede generar continuaciones de bajo valor semantico para tareas de aumentacion de datos o pruebas de carga en sistemas de inferencia sin consumir presupuesto de GPU.
- Pruebas de regresion de infraestructura: como el modelo es minusculo y determinista con temperature 0, es adecuado para validar pipelines de despliegue (carga con `trust_remote_code`, batching, serializacion) antes de pasar a modelos de produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente datos de entrenamiento (tokens por corpus, pasos, hiperparametros) y no reporta MMLU, HumanEval, GSM8K, perdida final ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 2 MB para los pesos en fp16 o bf16 (902.272 parametros), por lo que el limite practico lo marca la longitud de contexto (1.024 tokens) y el overhead del framework, no el modelo.
- GPU recomendadas: cualquier GPU con soporte de fp16, incluso las mas antiguas; el modelo cabe en tarjetas de 4 GB o inferiores. Ejecucion en CPU es perfectamente viable y, para lotes pequenos, el cuello de botella sera el lanzamiento de kernels de PyTorch mas que la memoria.
- Cabe en GPU consumer: si, en toda la gama, desde GTX 1050 hasta RTX 4090; tambien en Apple Silicon y en dispositivos ARM con Python.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. No se publican pesos GGUF, por lo que llama.cpp, Ollama y LM Studio no son compatibles de forma directa sin conversion previa. vLLM y TGI no estan verificados con esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 902.272 parametros y contexto de 1.024, se espera alta tasa de tokens por segundo por procesador, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroBananaMind-v1 | 902.272 | 1.024 | en | Apache 2.0 | Hugging Face, codigo remoto requerido |
| TinyStories 1M (SmolLM/TinyStories) | ~1 M | 512-1.024 | en | MIT / Apache (segun variante) | Hugging Face, transformers estandar |
| SmolLM2-135M | 135 M | 2.048 | en | Apache 2.0 | Hugging Face, transformers estandar, GGUF, vLLM |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama |

Datos de los modelos comparados tomados de la documentacion publica de cada uno; para MicroBananaMind-v1 no hay resultados de evaluacion que permitan comparar rendimiento numerico contra estas alternativas. La diferencia principal respecto a TinyStories es el corpus de entrenamiento (FineWeb-Edu, FineMath y Cosmopedia-v2 en lugar de historias sinteticas). Frente a SmolLM2-135M y Qwen2.5-0.5B, la brecha de parametros (150x y 548x) hace que el modelo solo sea competitivo en escenarios de recursos extremadamente limitados.

## Limitaciones y advertencias
- Riesgo alto de alucinacion y de texto incoherente: con 902.272 parametros no se puede sostener un razonamiento complejo ni plausibilidad factual; no es apto para respuestas de cara al usuario.
- Es un modelo base de preentrenamiento, sin ajuste de instrucciones ni alineacion (no se documenta RLHF ni DPO); responder a instrucciones no es una capacidad prevista.
- La model card recomienda temperature de 0 o 0,1, lo que indica que el modelo degrada rapidamente con muestreo creativo.
- Contexto muy corto (1.024 tokens): no actua como memoria en conversaciones multi-turno ni procesa documentos largos.
- Monolingue: los tags y la ficha declaran solo ingles; el rendimiento en castellano no esta evaluado y sera previsiblemente bajo.
- Requiere `trust_remote_code=True`: se ejecuta codigo publicado en el repositorio, lo que implica riesgos de revision y compatibilidad en pipelines de produccion; conviene fijar una version concreta del repositorio.
- Sesgos: se desconocen analisis de sesgo; FineWeb-Edu y Cosmopedia tienen sesgo hacia contenido educativo en ingles, y el desplazamiento de dominio hacia matematicas (10%) puede introducir artefactos en la generacion general.
- Issues de tokenizador desconocidos: no se documenta el tratamiento de espacios iniciales, la existencia de token EOS/PAD ni la serializacion de prompts con plantilla; el ejemplo de uso pasa `pad_token_id=tokenizer.eos_token_id`, lo que sugiere que no hay token de padding propio.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero los datasets de origen (FineWeb-Edu, FineMath, Cosmopedia-v2) tienen sus propios terminos que conviene revisar antes de uso derivado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni pruebas independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__MicroBananaMind-v1
- Model card original (referencia mencionada en el README): https://huggingface.co/BananaMind/MicroBananaMind-v1
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Corpus SmolLM (incluye Cosmopedia-v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
