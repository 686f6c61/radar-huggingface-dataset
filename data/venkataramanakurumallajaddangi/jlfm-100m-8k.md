# VenkataRamanaKurumallajaddangi/jlfm-100m-8k

## Resumen

JLFM-100M Base es un modelo de lenguaje de 106,61 millones de parámetros entrenado desde cero por VenkataRamanaKurumallajaddangi. Combina una arquitectura híbrida que alterna bloques de convolución causal de corto alcance con doble compuerta (ShortConv) y capas de atención con consultas agrupadas (GQA con RoPE y QK-Norm), junto con FFN de tipo SwiGLU. El modelo cubre inglés, telugu, hindi y código Python con licencia permisiva.

La relevancia de esta ficha es doble: por un lado, explora un diseño híbrido poco común a escala de 100 millones de parámetros con soporte nativo de tres idiomas y código; por otro, su estado de entrenamiento es embrionario. El autor registra el paso 500 de 2.500 de la etapa `stage2_8k`, con tan solo 32,8 millones de tokens procesados y una mejor pérdida de validación media de 2,6314. Conviene leer el resto de la ficha teniendo presente que se trata de un checkpoint intermedio de investigación, no de un modelo listo para producción.

El tamaño del repositorio es de 1,7 GB e incluye pesos, checkpoints reanudables, caché de validación y registros de métricas y muestras. La ventana de contexto declarada es de 8.192 tokens con extensión RoPE en modo YaRN.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques ShortConv con doble compuerta causal + GQA con RoPE y QK-Norm, FFN SwiGLU |
| Parametros totales | 106,61 M (con pesos atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE en modo YaRN, `mscale=1.2079`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en), telugu (te), hindi (hi); código Python como dominio adicional |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`: `jlfm_100m_best.pt`, `jlfm_100m_latest.pt`); no hay safetensors ni GGUF publicados |

Detalles de configuración adicionales: `d_model=768`, 12 capas, 12 cabezas de atención y 3 cabezas KV; capas con GQA en los índices [2, 5, 8, 11] y ShortConv en el resto; vocabulario de 32.768 tokens con el tokenizador `VenkataRamanaKurumallajaddangi/jlfm-32k-tokenizer`.

## Arquitectura y entrenamiento

El modelo es un decoder autorregresivo que alterna capas de atención y capas convolucionales. Las capas con GQA aplican RoPE y normalización QK, mientras que el resto utiliza bloques ShortConv con doble compuerta causal, un mecanismo que combina convoluciones locales con compuertas aprendidas para modelar contexto próximo sin el coste cuadrático de la atención. Las FFN emplean SwiGLU. El diseño apunta a reducir el coste de atención en secuencias largas manteniendo la capacidad de recuperación de contexto a través de las cuatro capas GQA.

El entrenamiento se realiza desde cero en DDP con dos procesos (`world size = 2`) y una semilla de flujo fija (`20261231`, `shuffle_buffer=2000`). En el paso 500 de la etapa `stage2_8k` se habían consumido 32,8 millones de tokens, con pérdidas de validación por dominio de 3,1837 en inglés, 3,1942 en telugu, 2,8680 en hindi y 1,2795 en código. Las pérdidas por cubetas de posición son 2,6516 (0-1K) y 2,6285 (1K-fin). No se informa de datos sobre volumen total del corpus, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva en inglés, telugu e hindi con etiquetas de idioma (`<|en|>`, `<|te|>`, `<|hi|>`) y etiqueta de código (`<|code|>`).
- Generación y continuación de código Python, incluida la continuación de firmas de funciones y docstrings.
- Modelado de contexto de hasta 8.192 tokens mediante RoPE en modo YaRN.
- Capacidad multilingüe limitada a tres idiomas entrenados.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible en la información publicada.

## Casos de uso

- Investigación de arquitecturas híbridas: el repositorio incluye checkpoints reanudables (`jlfm_100m_latest.pt`) con estado de optimizador y RNG, lo que permite reproducir y continuar el entrenamiento para estudiar el compromiso entre capas ShortConv y GQA.
- Experimentos de escalado de contexto: el modo YaRN con `mscale=1.2079` y las pérdidas por cubetas de posición permiten analizar el comportamiento degradado o no a partir de 1.000 tokens en modelos pequeños.
- Tokenización multilingüe para lenguas indias: el tokenizador de 32.768 tokens asociado sirve como base para pipelines de preprocesado en telugu e hindi en proyectos con presupuesto computacional reducido.
- Educación sobre modelos de lenguaje: por su tamaño reducido y su arquitectura poco convencional, es útil para enseñar cómo se entrenan modelos desde cero, incluyendo evaluación por dominio.
- Prototipado de continuaciones de Python en entornos de bajo recursos, siempre que se asuma la baja calidad actual y se validen las salidas manualmente.
- Línea base de ablación: puede servir como referencia interna frente a arquitecturas puramente transformer del mismo número de parámetros para medir el efecto de ShortConv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las pérdidas de validación del entrenamiento, que se recogen a continuación:

| Dominio | Pérdida de validación (paso 500) |
|---|---|
| Inglés | 3,1837 |
| Telugu | 3,1942 |
| Hindi | 2,8680 |
| Código | 1,2795 |
| Media (best avg) | 2,6314 |

| Cubeta de posición | Pérdida de validación |
|---|---|
| 0-1K | 2,6516 |
| 1K-fin | 2,6285 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 106,61 M de parámetros; en FP32 (4 bytes por peso) ocupa aproximadamente 0,43 GB de pesos, más buffers de activación. Cabe con holgura en cualquier GPU con 4 GB o más.
- En FP16/BF16 (2 bytes por peso) los pesos ocupan unos 0,21 GB; la cuantización a 8 y 4 bits no está documentada por el autor.
- GPU recomendadas: al ser un modelo de investigación de tamaño reducido, funciona en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para pruebas puntuales. No requiere A100 ni H100.
- Cabe en GPU consumer y en entornos de portátil con GPUs integradas, con la salvedad de que el contexto de 8.192 tokens incrementa el uso de memoria de activaciones.
- Opciones de despliegue: los pesos se publican en formato PyTorch, de modo que la inferencia requiere cargar `jlfm_100m_best.pt` en Python con la definición de arquitectura del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, поскольку no se han publicado pesos en GGUF ni safetensors.
- Latencia y throughput estimados: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa de categoría, los modelos de tamaño similar más habituales (por ejemplo, series de 100-135 M parámetros de código abierto en inglés) suelen declarar licencias permisivas y contextos de 2K a 8K, pero no se dispone de datos del autor ni de resultados comparativos para una tabla fiable.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento se encuentra en el paso 500 de 2.500 de la etapa `stage2_8k`, con solo 32,8 millones de tokens vistos. Las pérdidas de validación (en torno a 2,6-3,2) indican un modelo muy lejos de la convergencia.
- Muestras de calidad baja: en las propias muestras del autor se observan repeticiones, incoherencias y código Python con lógica incorrecta (por ejemplo, funciones duplicadas y condiciones contradictorias). No debe usarse en producción.
- Riesgo elevado de alusiones y alucinación: al haber sido entrenado con un volumen muy reducido de tokens, la probabilidad de generar contenido factual incorrecto es alta.
- Cobertura de idiomas limitada a inglés, telugu e hindi; no se garantiza calidad en otros idiomas, incluido el castellano.
- Sesgos: no hay documentación sobre la composición del corpus ni evaluación de sesgos; los textos de muestra en hindi y telugu presentan contenido potencialmente inventado sobre entidades.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; el autor no ofrece garantías de idoneidad.
- Formato de pesos: no hay safetensors ni GGUF publicados, lo que obliga a cargar `torch.load` y a confiar en el código y la configuración del repositorio. Se recomienda cargar los checkpoints con `weights_only=True` y revisar el archivo antes de ejecutarlo.
- La atención GQA se limita a las capas [2, 5, 8, 11]; el resto usa ShortConv, cuyo alcance efectivo de contexto puede ser menor que los 8.192 tokens declarados.
- La etiqueta `region:us` y las fechas de creación (24 de diciembre de 2026) indican un repositorio reciente con cero descargas y cero me gusta, sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-100m-8k
- Tokenizador: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-32k-tokenizer
- Archivos del repositorio: `jlfm_100m_best.pt`, `jlfm_100m_latest.pt`, `val_cache.pt`, `metrics.jsonl`, `samples.jsonl`, `config.json` (disponibles en la pestaña Files del repositorio)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
