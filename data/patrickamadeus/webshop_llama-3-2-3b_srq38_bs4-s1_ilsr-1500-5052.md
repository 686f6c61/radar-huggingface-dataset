# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1500.5052 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el experimento: entrenamiento sobre el entorno WebShop (un benchmark de agentes para compra online en lenguaje natural), con identificador de ejecución srrwsq38_s1, brazo "SRreal", rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, batch size 4, seed 1, y pesos guardados en el paso 1.500 de un total de 5.052.

Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción: el autor indica explícitamente que solo se publican los pesos y que el estado del optimizador permanece en la máquina de entrenamiento, mientras que la carpeta resume/ contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. Esta información es relevante para reproducibilidad, pero limita el uso directo del modelo fuera del contexto experimental.

El modelo hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct (3.606.752.256 parámetros reales según los safetensors, 7,2 GB de repositorio) y la licencia Llama 3.2. No hay model card descriptiva de capacidades, benchmarks ni idiomas; la información disponible se reduce a metadatos del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se hereda la del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3, del que este checkpoint es un ajuste fino. No se documentan cambios estructurales respecto al modelo base; el interés del artefacto está en el proceso de entrenamiento, no en la arquitectura.

El entrenamiento se realizó sobre el entorno WebShop, un benchmark de agentes que simula compras en una tienda online con instrucciones en lenguaje natural. Según la model card, los pesos corresponden al paso 1.500 de un schedule de 5.052 pasos, con batch size 4, seed 1, brazo "SRreal" y ejecución srrwsq38_s1 en la rama repro/srreal del repositorio imagined-experience. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento posterior; la carpeta resume/ del repositorio contiene los hashes del dataset y la configuración exacta, pero esa información no está disponible en esta ficha.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: interpretación de instrucciones de compra, navegación por catálogo y selección de productos.
- Formato de instrucciones chat (modelo Instruct de origen), aunque el ajuste fino puede haber alterado el comportamiento conversacional general.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; depende del modelo base y del posible olvido catastrófico durante el ajuste.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes para comercio electrónico: reproducir o comparar el brazo "SRreal" del experimento imagined-experience sobre WebShop, usando los pesos del paso 1.500 como punto de control intermedio.
- Análisis de checkpoints intermedios: estudiar la evolución del comportamiento del agente entre el paso 1.500 y el final del schedule (5.052 pasos), comparando con los pesos finales si se publican.
- Reproducibilidad de experimentos: combinar estos pesos con la carpeta resume/ (configuración, hashes del dataset y commit de git) para replicar el entrenamiento en otra máquina.
- Evaluación de olvido catastrófico: medir cuánto conserva el modelo de las capacidades del Llama 3.2 3B Instruct original tras el ajuste en una tarea de agente estrecha.
- Baseline para ajustes finos posteriores: partir de este checkpoint para experimentar con variantes de recompensa o de curriculum en WebShop.
- Docencia y divulgación: ilustrar el ciclo de vida de un ajuste fino de un LLM pequeño (3B) sobre un entorno de agente, con artefactos y metadatos trazables.
- Prototipado interno de agentes de compra: solo en entornos controlados y con evaluación previa, dado que no hay benchmarks publicados que garanticen su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2 GB, aunque estas cuantizaciones no están publicadas y habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia en fp16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con pesos safetensors de Llama 3.2 3B; para llama.cpp y Ollama habría que convertir previamente a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 3B, en una RTX 4090 se espera un throughput del orden de cientos de tokens por segundo en fp16, pero es una estimación general y no un dato medido para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1500.5052 | 3,6 B | no disponible | sin benchmarks publicados | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (según model card oficial) | benchmarks oficiales publicados por Meta | llama3.2 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | benchmarks oficiales publicados por Alibaba | Apache 2.0 (según versión) | Hugging Face, ampliamente adoptado |
| Mistral-7B-Instruct | 7,2 B | 32 K | benchmarks oficiales publicados por Mistral | Apache 2.0 | Hugging Face, ampliamente adoptado |

La comparación es asimétrica: los tres modelos de referencia son checkpoints generalistas con documentación y benchmarks, mientras que este artefacto es un checkpoint intermedio de un experimento de agente sin evaluación publicada. Para uso general conviene partir del modelo base; para investigación en WebShop, este checkpoint es el relevante.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.052, no al modelo final del schedule; su calidad puede ser inferior a la del checkpoint final.
- Solo pesos: no se publica el estado del optimizador, por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin la máquina original.
- Sin benchmarks: no hay métricas de MMLU, HumanEval, GSM8K ni de éxito en WebShop que permitan evaluar su calidad.
- Riesgo de olvido catastrófico: el ajuste fino sobre una tarea estrecha (WebShop) puede degradar capacidades generales del Llama 3.2 3B Instruct original.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de WebShop, no analizados en la información disponible.
- Riesgo de alucinación: no evaluado; en tareas de agente puede producir acciones o selecciones de producto inválidas.
- Idiomas: no se especifican; se asume el comportamiento del modelo base, pero no está confirmado tras el ajuste.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Uso en producción: no recomendado sin una evaluación propia en el dominio objetivo, dado que no hay model card descriptiva ni métricas publicadas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- WebShop (benchmark): https://webshop-pnlp.github.io/
