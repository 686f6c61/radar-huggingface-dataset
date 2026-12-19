# ukisai/Swift-Inkling-2-Mini-MLX-bf16

## Resumen

Swift Inkling 2 Mini es un derivado de razonamiento eficiente de Inkling 2 Mini, desarrollado por UkisAI a partir del modelo base de Thinking Machines. Su propuesta principal es reducir el coste de razonamiento: según la model card, emplea un 58,6 % menos de tokens de pensamiento que el modelo original manteniendo una pérdida inferior al 1 % en rendimiento, lo que se traduce en una aceleración de hasta 2,4x en varias tareas. El repositorio concreto que nos ocupa, `ukisai/Swift-Inkling-2-Mini-MLX-bf16`, es la conversión en formato nativo MLX con pesos no-expertos en BF16, pensada para ejecución en Apple Silicon.

El modelo pertenece a la familia Inkling 2 y se distribuye con pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada (imagen y texto) además de generación de texto. La arquitectura declarada en los tags es `inkling2_loop`, un diseño propietario de la familia Inkling. El repositorio ocupa 55,0 GB y está publicado bajo licencia Apache 2.0.

Su relevancia actual radica en dos frentes: por un lado, la optimización del gasto de tokens en modelos con modo de razonamiento explícito, un cuello de botella de coste y latencia en producción; por otro, la disponibilidad de una versión MLX que permite inferencia local en hardware Apple sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (familia Inkling, transformer con bucle; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; existen variantes GGUF y GSQ-RCO en otros repos de la familia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo MLX, pesos no-expertos en BF16) |

## Arquitectura y entrenamiento

La arquitectura se identifica en los tags como `inkling2_loop`, dentro de la familia Inkling 2 de Thinking Machines. No se dispone de detalles publicados en la información proporcionada sobre el número de capas, dimensiones, mecanismo de atención ni si emplea mezcla de expertos, aunque la mención explícita a "pesos no-expertos en BF16" sugiere que el modelo base contiene componentes de tipo experto (probablemente MoE) que en esta conversión se mantienen en otra precisión o formato. No hay datos disponibles sobre el número de tokens de entrenamiento ni la composición del dataset.

El entrenamiento diferencial de Swift Inkling 2 Mini respecto al base se describe con dos etapas: primero se identificaron los tokens asociados a "sobrepensamiento patológico" y se penalizaron sin recompensar directamente la brevedad del razonamiento; después, el modelo resultante se usó como profesor para una destilación contextual on-policy. El objetivo declarado es comprimir el uso de tokens manteniendo la precisión y reducir los errores de sobrepensamiento, definidos como bucles de razonamiento sin salida. La evaluación se realizó con protocolos guardados en el repositorio `UkisAI/Benchmark_configs` y promedios sobre cinco semillas (0 a 4).

## Capacidades

- Generación de texto conversacional y multimodal de entrada imagen-texto, según el pipeline declarado (`image-text-to-text`).
- Modo de razonamiento con trazas de pensamiento comprimidas: la model card menciona etiquetas think y una reducción del 58,6 % en tokens de pensamiento frente al modelo base.
- Razonamiento de varios pasos con menor tendencia a bucles sin salida, según las observaciones del autor.
- Capacidad de resolución de problemas de programación: la demo del autor usa un prompt de LiveCodeBench v6.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar en formato MLX nativo con pesos BF16, el modelo se ejecuta directamente sobre el framework MLX de Apple, lo que permite desplegar un modelo multimodal en estaciones de trabajo Mac sin GPU NVIDIA.
- Asistentes de programación con razonamiento acotado: la reducción de tokens de pensamiento y la demo sobre LiveCodeBench v6 lo hacen adecuado para tareas de generación y depuración de código donde el coste por consulta importa.
- Aplicaciones de razonamiento con presupuesto de latencia estricto: la aceleración declarada de hasta 2,4x en varias tareas permite usar el modelo en flujos interactivos donde un modelo de razonamiento estándar sería demasiado lento.
- Análisis de imágenes con preguntas en lenguaje natural: el pipeline image-text-to-text permite construir interfaces de consulta sobre capturas, documentos escaneados o figuras técnicas.
- Evaluación comparativa de técnicas de compresión de razonamiento: investigadores pueden reproducir los protocolos del autor (cinco semillas, configuraciones públicas en GitHub) para estudiar destilación on-policy y penalización de tokens.
- Prototipado de agentes conversacionales multi-turno: el formato conversacional y la naturaleza multimodal permiten construir demos de asistente que alternan texto e imagen, siempre que se valide empíricamente el soporte de tool calling, no confirmado en la documentación.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini y Swift Inkling 2 Mini con columnas de puntuación, tokens medios y cambio porcentual, pero los valores numéricos de esa tabla no están presentes en la información proporcionada (solo se muestra el encabezado y el estilo). Los únicos datos cuantitativos disponibles son los agregados declarados en el texto:

| Metrica | Valor |
|---|---|
| Reduccion de tokens de pensamiento | 58,6 % menos frente a Inkling 2 Mini |
| Perdida de rendimiento | inferior al 1 % |
| Aceleracion | hasta 2,4x en varias tareas |
| Metodologia | protocolos guardados, promedio de 5 semillas (0-4) |

No se han publicado en la información disponible resultados individuales por benchmark (MMLU, HumanEval, GSM8K u otros) con sus cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 55,0 GB en disco, pero el tamaño del repositorio no equivale a la memoria necesaria en inferencia (puede incluir múltiples ficheros, pesos duplicados o material adicional). No debe inferirse VRAM a partir de ese dato.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; MLX requiere hardware Apple.
- Opciones de despliegue: framework MLX (librería declarada `mlx`). Existen variantes GGUF en `ukisai/Swift-Inkling-2-Mini-GGUF` y GSQ-RCO en `ukisai/Swift-Inkling-2-GSQ-RCO-GGUF`, que ampliarían las opciones de despliegue (por ejemplo llama.cpp u Ollama), aunque no se detallan en la información disponible.
- Latencia y throughput: no disponibles de forma absoluta; solo se declara la aceleración relativa de hasta 2,4x frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Inkling 2 Mini (MLX BF16) | no disponible | no disponible | 58,6 % menos tokens de pensamiento, <1 % de perdida, hasta 2,4x mas rapido que el base | Apache 2.0 | Hugging Face (MLX, GGUF, GSQ-RCO) |
| Inkling 2 Mini (Thinking Machines) | no disponible | no disponible | Referencia base de la comparativa del autor | no disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Swift Inkling 2 (no Mini) | no disponible | no disponible | no disponible | Apache 2.0 (segun repos de la familia) | Hugging Face (`ukisai/Swift-Inkling-2-GSQ-RCO-GGUF`) |

No se dispone de datos suficientes para comparar con alternativas externas a la familia Inkling (por ejemplo, modelos multimodales de otros proveedores) sin inventar cifras.

## Limitaciones y advertencias

- Los datos de parámetros, contexto e idiomas no están publicados en la información disponible; cualquier planificación de capacidad debe validarse con el repositorio del modelo base.
- El recuento de parámetros del repositorio está marcado como no verificado y no debe usarse para estimar VRAM.
- El modelo está especializado en reducir tokens de razonamiento; existe el riesgo de que la compresión elimine pasos intermedios necesarios en problemas muy complejos, aunque el autor declara una pérdida inferior al 1 % en su evaluación.
- No hay confirmación de soporte de tool calling ni de comportamiento agéntico; no debe asumirse en producción.
- El campo de idiomas está vacío: no hay garantía documentada de rendimiento multilingüe.
- El formato MLX limita el despliegue a hardware Apple; para otros entornos habría que recurrir a las variantes GGUF o GSQ-RCO.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE enlazado por el autor por si añade condiciones.
- El pipeline es image-text-to-text, pero no se documentan en la información disponible los detalles de resolución de imagen, preprocesado ni límites de entradas multimodales.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible.

## Enlaces

- Repositorio MLX BF16: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Variante GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Web del autor: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16/blob/main/LICENSE
