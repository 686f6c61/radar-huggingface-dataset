# wegotomars/d1-3B-CoreAI-ANE

## Resumen

d1-3B-CoreAI-ANE es una conversión del modelo LiquidAI/d1-3B de Liquid AI al formato Core AI, optimizada para ejecutarse íntegramente en la Apple Neural Engine (ANE) de los chips Apple Silicon. El modelo original es un "decision model" de tipo system-one: en lugar de generar texto libre, emite decisiones tipadas (sí/no, elección entre opciones y puntuaciones) sobre texto e imágenes. Esta conversión la firma el desarrollador wegotomars mediante su herramienta tinkerbox-ane.

La relevancia de esta ficha está en la especialización: el backbone lingüístico y la torre de visión corren en la ANE, mientras que la tokenización, el preprocesado de imagen, la proyección multimodal en FP32 y la lectura de respuestas se ejecutan en CPU, dejando la GPU completamente inactiva. Esto permite clasificación zero-shot y toma de decisiones de baja latencia en portátiles y equipos de sobremesa Apple sin recurrir a aceleradores dedicados.

El modelo hereda la arquitectura Liquid de la familia LFM2.5 y el checkpoint base LiquidAI/d1-3B. Está pensado para cargas de decisión estructurada (por ejemplo, clasificar tickets de soporte o validar recibos) más que para generación abierta, y requiere macOS 27, Apple Silicon M4 o superior y Python 3.12 o 3.13.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM2.5), conversión Core AI para Apple Neural Engine |
| Parametros totales | 3B (heredados del checkpoint base LiquidAI/d1-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; en benchmarks se evaluaron prompts de hasta 32.768 tokens |
| Tipos de cuantizacion | FP16 para los pesos en ANE; proyector multimodal en FP32 en CPU |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors, empaquetado en bundles Core AI por SoC (librería coreai) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-3B pertenece a la familia Liquid LFM2.5, una arquitectura de tipo Liquid con backbone lingüístico y torre de visión. La conversión de wegotomars distribuye el cómputo: el backbone de lenguaje y la torre de visión se ejecutan en la Apple Neural Engine en FP16, mientras que la tokenización, el preprocesado de imagen, la búsqueda de embeddings de tokens, el proyector multimodal (en FP32) y la lectura de la respuesta final se ejecutan en CPU. El resultado es un pipeline híbrido ANE/CPU que no utiliza la GPU.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el checkpoint base. La model card únicamente referencia el commit exacto del checkpoint upstream (LiquidAI/d1-3B@051bcc46...) y confirma que los pesos, el código upstream y los assets convertidos conservan la LFM Open License v1.0. La innovación técnica destacable de esta ficha es la propia conversión Core AI: el empaquetado por SoC (h16g, h16s, h16c, h17g, h17s, h17c, h17d, h18g) hace que la carga descargue solo el bundle correspondiente al Mac del usuario, y cada resultado reporta tokens, tiempo de Neural Engine y FLOPs contados.

## Capacidades

- Toma de decisiones tipadas: respuestas sí/no ("noul"), elección entre opciones y puntuaciones sobre texto.
- Clasificación zero-shot mediante instrucciones en lenguaje natural por cada pregunta.
- Procesamiento multimodal: acepta texto, imágenes o ambos combinados (por ejemplo, validar un recibo).
- Evaluación de múltiples preguntas independientes en paralelo sobre una misma entrada, compartiendo cómputo.
- Ejecución íntegra en Apple Neural Engine con la GPU inactiva, orientada a eficiencia energética.
- Reporte de métricas de uso por resultado: tokens, tiempo en ANE y FLOPs.
- Soporte de prompts largos: se han medido entradas de hasta 32.768 tokens.
- No es un modelo de generación de texto libre ni de razonamiento multi-paso abierto; su salida es una decisión estructurada.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket y devuelve decisiones tipadas como "¿es una solicitud de reembolso?" o "¿requiere respuesta urgente?", con latencias de decenas de milisegundos en M5 Pro.
- Validación de documentos e imágenes: con una foto de un recibo, responde a preguntas como "¿es un recibo?" sin salir del dispositivo, útil en apps de finanzas personales o gastos.
- Moderación y triaje en local: clasificar contenido entrante en categorías mediante preguntas sí/no, aprovechando la ejecución en ANE para no consumir GPU ni batería de forma agresiva.
- Enrutamiento de peticiones en pipelines: decidir a qué cola o servicio enviar una consulta según respuestas booleanas, con latencia mediana de ~39 ms por pregunta corta.
- Procesamiento por lotes de preguntas paralelas: lanzar varias decisiones sobre un mismo texto compartiendo cómputo, adecuado para etiquetado masivo de datos.
- Herramientas de escritorio para macOS: integrar decisiones zero-shot en apps nativas que requieran privacidad (todo el cómputo es local) y bajo consumo energético.
- Análisis de formularios escaneados: combinar texto e imagen para verificar si un documento cumple ciertos criterios antes de subirlo a un sistema central.

## Benchmarks y rendimiento

Medidos el 19 de octubre de 2026 en un Apple M5 Pro (h17s, 24 GiB) con macOS 27.0.1:

| Metrica | Resultado |
|---|---:|
| Concordancia con la respuesta top del referente FP32 en texto | 100% (204/204) |
| Deriva absoluta de probabilidad, media / máxima | 0,000665 / 0,009730 |
| Una pregunta de texto, 26-251 tokens: mediana / p95 | 39,3 / 79,9 ms |
| Prompt de texto de 4.096 tokens: mediana | 1,49 s |
| Prompt de texto de 32.768 tokens | 51,8 s |
| Dos preguntas paralelas sobre un texto corto: mediana / p95 | 39,2 / 39,7 ms |
| Una pregunta con imagen: mediana / p95 | 216,8 / 220,1 ms |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon M4 o superior (M4, M4 Pro, M4 Max, M5, M5 Pro, M5 Max, M5 Ultra, M6), con macOS 27 y Python 3.12 o 3.13.
- Memoria: el benchmark se realizó en un M5 Pro con 24 GiB; el tamaño del repo es de 23,3 GB, aunque la carga descarga solo el bundle del SoC correspondiente.
- VRAM: no aplica; el modelo no usa GPU. El cómputo pesado va a la Neural Engine y el resto a CPU.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta conversión, que está atada al ecosistema Apple.
- Despliegue: mediante la librería coreai y el paquete tinkerbox-ane>=2.1.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de ~39 ms por pregunta de texto corta, ~217 ms por pregunta con imagen y ~1,49 s para prompts de 4.096 tokens en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-3B-CoreAI-ANE (esta ficha) | 3B | hasta 32.768 tokens evaluados | Decisiones tipadas en ANE | LFM Open License v1.0 | Hugging Face, solo Apple Silicon |
| LiquidAI/d1-3B (base) | 3B | no disponible | Decisiones tipadas | LFM Open License v1.0 | Hugging Face, multiplataforma |
| Modelos de clasificación zero-shot tipo NLI (p. ej. DeBERTa) | variable, habitualmente <1B | 512 tokens típicamente | Clasificación zero-shot | variable | Hugging Face, multiplataforma |

La comparación con alternativas de generación general (LLaMA, Qwen, Mistral de tamaño similar) no es directa porque d1-3B no genera texto libre, sino decisiones estructuradas; no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Restricción de plataforma total: solo funciona en Apple Silicon M4 o superior con macOS 27; no es desplegable en Linux, Windows ni GPUs NVIDIA.
- No es un modelo generativo: no produce texto libre, por lo que no sirve para chat, redacción ni razonamiento abierto.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe más allá del inglés de los ejemplos.
- Contexto máximo oficial no disponible; los 32.768 tokens son una medición de benchmark, no una especificación garantizada.
- Riesgo de alucinación en las decisiones: aunque la concordancia con el referente FP32 es del 100% en la muestra medida, la deriva máxima de probabilidad alcanza 0,0097 y el modelo puede equivocarse en entradas ambiguas.
- Sesgos del checkpoint base no documentados en la información disponible.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de uso comercial, ya que se etiqueta como "other" y no como licencia permisiva estándar.
- Dependencia de una herramienta de terceros (tinkerbox-ane) y de un único autor para el mantenimiento de la conversión; el repo tiene 53 descargas y 1 like, lo que indica adopción muy temprana.
- La licencia y los avisos del código upstream y los assets convertidos deben conservarse según el NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wegotomars/d1-3B-CoreAI-ANE
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Repositorio de la herramienta de conversión: https://github.com/WeGoToMars/tinkerbox
- Licencia LFM Open License v1.0: incluida en el repositorio del modelo (archivo LICENSE)
