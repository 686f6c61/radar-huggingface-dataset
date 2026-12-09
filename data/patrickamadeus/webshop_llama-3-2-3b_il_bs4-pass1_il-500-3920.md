# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920

## Resumen

El modelo `webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. Por la nomenclatura del identificador (`webshop`, `IL`, `bs4`, `pass1`, `IL.500.3920`) y el contexto de la familia Llama 3.2 Instruct, se trata de un modelo derivado orientado a tareas de interacción en entornos tipo WebShop (navegación y decisión en tiendas web simuladas), presumiblemente entrenado mediante aprendizaje por imitación (IL, imitation learning) sobre trayectorias de demostración. No obstante, la model card publicada no incluye ninguna descripción técnica, por lo que esta interpretación debe tratarse como inferencia a partir del nombre y no como dato confirmado.

El modelo conserva la arquitectura y el tamaño del Llama 3.2 3B Instruct original: un transformer denso de aproximadamente 3.600 millones de parámetros (3.606.752.256 según los pesos en safetensors), con una ventana de contexto de 128.000 tokens según la especificación del modelo base de Meta. El repositorio ocupa 7,2 GB y contiene pesos en formato safetensors.

Su relevancia es limitada y muy específica: se trata de un experimento de investigación con 34 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación de entrenamiento. Resulta útil únicamente como referencia para quien investigue ajustes finos de Llama 3.2 3B sobre tareas de agente en entornos WebShop, no como modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct; detalles del ajuste no disponibles) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct; no verificada en este fine-tune) |
| Tipos de cuantizacion | No disponible en el repositorio (pesos en safetensors sin cuantizar; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el fine-tune no documenta idiomas) |
| Licencia | llama3.2 (Licencia comunitaria de Llama 3.2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de 128.256 entradas, entrenado originalmente por Meta sobre aproximadamente 9 billones de tokens y posteriormente alineado con SFT y RLHF (DPO). El fine-tune aquí presentado no documenta cambios estructurales; los pesos safetensors suman 3.606.752.256 parámetros, coherentes con el modelo base sin modificaciones de tamaño.

No se dispone de información sobre el proceso de entrenamiento del ajuste: ni el número de tokens, ni la composición del dataset, ni si se empleó RLHF, DPO o únicamente aprendizaje por imitación supervisado. El identificador sugiere un entrenamiento por imitación (`IL`) con tamaño de lote 4 (`bs4`), primera pasada (`pass1`) y un conjunto de datos de 500 episodios o muestras (`IL.500`), pero estos detalles no están confirmados en la model card, que se limita a la línea "Built with Llama".

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama 3.2 3B Instruct base.
- Ajuste específico (presunto) para tareas de agente en entornos WebShop: selección de productos, navegación por categorías y decisión de compra en un simulador de tienda web.
- Soporte de tool calling y function calling: no documentado en este fine-tune; el modelo base lo soporta oficialmente, pero no hay garantía de que el ajuste lo preserve.
- Razonamiento multi-paso y comportamiento de agente: posible degradación respecto al base tras el ajuste, sin datos que lo confirmen.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles (Llama 3.2 3B es solo texto).

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el modelo sirve como punto de partida o referencia para reproducir experimentos de IL sobre entornos WebShop, comparando el efecto de distintos volúmenes de datos (500 episodios) y configuraciones de lote.
- Evaluación de degradación tras fine-tune: útil para estudiar cuánto pierde un Llama 3.2 3B Instruct en capacidades generales (razonamiento, código) al especializarse en una tarea de agente concreta.
- Prototipado de agentes de compra simulada: en un entorno de laboratorio, el modelo puede generar secuencias de acciones (buscar, filtrar, seleccionar) sobre un catálogo sintético, siempre con validación humana y sin conexión a tiendas reales.
- Baseline para comparativas de fine-tunes: al ser un ajuste pequeño y reproducible en una sola GPU, resulta adecuado como línea base en estudios que comparen distintas estrategias de alineación sobre modelos de 3B.
- Generación de trayectorias sintéticas: puede emplearse para producir datos de entrenamiento adicionales en tareas de navegación web, que luego se filtren y validen antes de usarse.
- Docencia y experimentación con Llama 3.2: su tamaño (3,6B parámetros, 7,2 GB en safetensors) permite ejecutarlo en GPUs de consumo para demostrar el ciclo completo de fine-tune y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits (GPTQ/AWQ/GGUF Q4), unos 2-2,5 GB. El autor no publica cuantizaciones, por lo que habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) para inferencia en fp16 con comodidad.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores en fp16; en 4 bits cabe incluso en GPUs de 6-8 GB, aunque con contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al no haber GGUF publicado, para llama.cpp/Ollama habría que convertir los safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920 | 3,6B | 128k (heredado) | llama3.2 | Hugging Face, 34 descargas | Fine-tune sin documentar; sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Competidor directo en el rango 3-4B con licencia MIT |

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe datos de entrenamiento, hiperparámetros ni evaluación, lo que impide verificar qué hace realmente el modelo.
- Riesgo alto de sobreajuste a la tarea WebShop: un ajuste con 500 muestras y lote 4 puede degradar gravemente las capacidades generales del Llama 3.2 3B Instruct original.
- Alucinación: sin evaluación, no hay garantía de que el modelo mantenga la fiabilidad del base; en tareas de agente, una alucinación puede traducirse en acciones incorrectas.
- Licencia llama3.2: permite uso comercial bajo las condiciones de la Licencia comunitaria de Llama 3.2 (incluida la política de uso aceptable y la obligación de atribución "Built with Llama"); conviene revisar los términos antes de desplegarlo.
- Idiomas: no documentados; si el ajuste se hizo solo en inglés, el rendimiento en castellano puede ser deficiente.
- Sin cuantizaciones ni pipeline declarado: el campo `pipeline` está vacío y no hay GGUF, AWQ ni GPTQ publicados, lo que añade trabajo de conversión para despliegue.
- Reputación mínima: 34 descargas y 0 likes; no hay evidencia de uso en producción ni de validación por terceros.
- Fecha de creación futura (2026-12-03) en los metadatos, lo que sugiere posible error de registro o repositorio de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4-pass1_IL.500.3920
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Paper de Llama 3 (arquitectura y entrenamiento del base): https://arxiv.org/abs/2407.21783
- Entorno WebShop (paper de referencia): https://arxiv.org/abs/2207.01206
