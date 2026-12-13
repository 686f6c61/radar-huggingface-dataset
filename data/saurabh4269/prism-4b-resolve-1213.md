# saurabh4269/Prism-4B-Resolve-1213

## Resumen

Prism-4B-Resolve-1213 es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario saurabh4269 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 4.022.468.096 parámetros orientado a la extracción de información estructurada: recibe un documento, una pregunta y un JSON Schema, y devuelve una respuesta en JSON. El autor lo describe como un modelo de extracción en BF16 obtenido mediante fusión de pesos y LoRA con supervisión únicamente sobre completions.

El entrenamiento se realizó sobre datos sintéticos generados programáticamente: 384 documentos con objetivos JSON calculados, más 1.536 ejemplos programáticos, 256 ejemplos adicionales, 48 ejemplos de listas habladas y 72 pares de preferencia sintéticos. El modelo conserva la ventana de contexto nativa de 262.144 tokens del Qwen3-4B-Instruct-2507 original y emplea una plantilla de chat modificada respecto al modelo base.

La relevancia de este modelo es acotada: se trata de un experimento de ajuste muy específico para extracción JSON, con cero descargas y cero likes en el momento de la consulta, y con advertencias explícitas del propio autor sobre la naturaleza sintética de los datos y la necesidad de verificar las salidas numéricas. No es un modelo de propósito general, sino una especialización de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (límite nativo preservado) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (un único archivo BF16 según la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Sobre esa base, el autor aplicó LoRA con supervisión solo en las completions (completion-only LoRA) y fusionó los pesos resultantes en un único archivo BF16. El entrenamiento se compone de varias fases descritas en la model card: 384 documentos generados programáticamente con objetivos JSON calculados, 1.536 ejemplos programáticos, 256 ejemplos adicionales, una adaptación de rango 16 sobre 48 ejemplos sintéticos de listas habladas con menciones repetidas y 16 ejemplos de replay mixto, y finalmente 72 pares de preferencia sintéticos con elementos duplicados y ausentes, con supervisión solo en la respuesta y usando un modelo de referencia.

No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la descripción anterior. El autor indica explícitamente que todos los ejemplos y etiquetas de verificación son sintéticos y que no se usaron registros de competición ni de tipo SOB. Como innovaciones destacables, la model card menciona una plantilla de chat modificada (Jinja revisada), terminación explícita de arrays JSON y token EOS, y la preservación del límite nativo de 262.144 tokens. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de información estructurada: recibe un documento, una pregunta y un JSON Schema, y genera una respuesta JSON conforme al esquema.
- Generación de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card; heredable del modelo base pero no verificado en este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (el autor no especifica idiomas).
- Capacidad especial: resúmenes aritméticos opcionales de listas de ítems, tramos de GST (impuesto sobre bienes y servicios) y saldos corrientes, calculados únicamente a partir del mensaje actual del usuario.
- Manejo de listas habladas con menciones repetidas y terminación explícita de arrays JSON.
- Contexto largo: hasta 262.144 tokens, aunque el autor advierte que los contextos largos pueden superar los objetivos de latencia interactiva.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo puede recibir el texto de una factura y un JSON Schema con campos como importe, fecha, emisor y líneas de detalle, y devolver el JSON estructurado. Es adecuado por su especialización en extracción con esquema y su capacidad de resúmenes aritméticos de saldos.
- Procesamiento de listas de la compra o inventarios hablados: gracias al ajuste sobre listas habladas con menciones repetidas, puede consolidar listas transcritas por voz en arrays JSON terminados correctamente.
- Extracción de datos de formularios y documentos administrativos: con contexto de hasta 262.144 tokens, puede procesar documentos largos y extraer campos definidos por esquema en una sola pasada.
- Cálculo de resúmenes aritméticos en documentos financieros: los resúmenes opcionales de tramos de GST y saldos corrientes permiten obtener totales agregados directamente en la respuesta JSON, aunque el autor recomienda verificar las correcciones finales y el OCR.
- Integración en pipelines de extracción con vLLM: la model card etiqueta el modelo con vLLM y text-generation-inference, lo que facilita su despliegue como servicio de extracción JSON en producción con decodificación greedy.
- Prototipado de asistentes de captura de datos: para equipos que necesitan convertir texto libre en JSON conforme a un esquema, el modelo ofrece una alternativa de 4B parámetros con licencia Apache 2.0 y contexto muy largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: unos 4-5 GB para pesos; en 4 bits, unos 2,5-3 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100, H100 o L40S para contextos largos y throughput alto; RTX 4090 (24 GB) para inferencia en BF16 con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización, aunque no se distribuyen pesos cuantizados oficialmente.
- Opciones de despliegue: transformers (librería indicada), vLLM y text-generation-inference (etiquetas de la model card); llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles; el autor advierte que los contextos largos pueden superar los objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Resolve-1213 | 4.022 M | 262.144 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | 262.144 | Apache 2.0 | Hugging Face (modelo oficial) |
| Qwen2.5-3B-Instruct | ~3.000 M | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | ~3.200 M | 131.072 | Llama 3.2 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo para Prism-4B-Resolve-1213, por lo que la comparación se limita a parámetros, contexto y licencia. Frente a su modelo base, la diferencia principal es la especialización en extracción JSON con plantilla de chat modificada y datos sintéticos, no una mejora general de capacidades.

## Limitaciones y advertencias

- Entrenamiento exclusivamente con datos sintéticos: todos los ejemplos y etiquetas de verificación son generados programáticamente, lo que puede limitar la generalización a documentos reales con ruido, OCR imperfecto o formatos no vistos.
- Riesgo de alucinación en salidas numéricas: el propio autor recomienda usar decodificación greedy y verificar los resultados numéricos.
- Advertencia sobre OCR: el autor indica que se comprueben el OCR y las correcciones finales, lo que sugiere sensibilidad a errores de transcripción.
- Contexto largo y latencia: aunque conserva 262.144 tokens, los contextos largos pueden superar los objetivos de latencia interactiva.
- Idiomas no documentados: no se especifica qué idiomas soporta el ajuste.
- Tool calling y capacidades de agente no verificadas en este ajuste concreto.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-4B-Instruct-2507 conviene revisar también las condiciones del modelo base.
- Madurez: cero descargas y cero likes en el momento de la consulta; es un experimento reciente sin validación comunitaria.
- Plantilla de chat modificada: requiere usar la plantilla Jinja revisada incluida; no es compatible sin más con la plantilla estándar de Qwen3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Resolve-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
