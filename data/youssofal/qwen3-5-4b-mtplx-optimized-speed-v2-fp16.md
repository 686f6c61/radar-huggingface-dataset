# Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16

## Resumen
Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16 es una conversión optimizada del modelo Qwen/Qwen3.5-4B de Alibaba Qwen, publicada por el usuario Youssofal dentro del ecosistema MTPLX. Se trata de un modelo multimodal de 4B parámetros (lenguaje más visión) empaquetado específicamente para ejecutarse de forma local en Macs con Apple Silicon (familias M1 y M2), usando pesos calibrados en precisión mixta con escalas y normas en FP16 nativo.

El pack integra tres componentes: el modelo de lenguaje (3,74 GB), el codificador de visión completo en FP16 (0,67 GB, 297 tensores) y una cabeza nativa de predicción multi-token (MTP) de 0,09 GB que propone hasta tres tokens por paso para decodificación especulativa. El tamaño total del repositorio es de 4,5 GB (4,52 GB de descarga completa).

Su relevancia radica en ofrecer una alternativa local, sin dependencia de la nube, para tareas de chat, programación y análisis de capturas de pantalla en hardware Apple Silicon de gama M1/M2, con una degradación de calidad medida frente al modelo BF16 original (KL de 0,0029 y 96,81 % de coincidencia Top-1 en el pack BF16 hermano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión) con cabeza nativa de predicción multi-token (MTP) |
| Parametros totales | 4B (según el nombre del modelo base Qwen/Qwen3.5-4B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos enteros calibrados de 8 bits en atención y proyecciones recurrentes; cabeza MTP de 4 bits afín; escalas, normas y visión en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4B parámetros que combina un modelo de lenguaje con un codificador de visión. Sobre esa base, el autor aplica una calibración con rotación de Hadamard con signo y ajuste por mínimos cuadrados ponderados, manteniendo los pesos enteros calibrados del pack Optimized Speed V2 y convirtiendo únicamente las escalas flotantes, las normas, los flotantes de la cabeza draft y los tensores de visión de BF16 a FP16 nativo para GPUs Apple M1 y M2.

La innovación técnica principal es la cabeza nativa de predicción multi-token (MTP), que propone hasta tres tokens por paso y el modelo principal verifica cada propuesta, lo que permite decodificación especulativa sin un modelo draft separado. La proyección final de visión sigue la rotación del modelo de lenguaje. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto conversacional (chat multi-turno).
- Programación y generación de código (etiquetas del repositorio: coding, claude-code, codex, opencode).
- Razonamiento y matemáticas (etiquetas del repositorio: hadamard, kl-divergence, uso en pruebas de math).
- Visión y comprensión imagen-texto (pipeline image-text-to-text, codificador de visión completo en FP16).
- Decodificación especulativa nativa mediante predicción multi-token (hasta 3 tokens propuestos por paso).
- Soporte de agentes y uso de herramientas (etiquetas: tool use, agentes de programación como claude-code, codex, opencode, pi, hermes).
- Ejecución local en Apple Silicon (M1, M2, M1 Max, M1 Ultra, M2 Max, M2 Ultra) mediante MTPLX.
- Servidor local compatible con API de OpenAI y Anthropic (`mtplx serve` en 127.0.0.1:8000).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de programación local: el modelo puede integrarse con agentes como claude-code, codex u opencode mediante el servidor local compatible con las API de OpenAI y Anthropic, ejecutándose íntegramente en un Mac M1/M2 sin enviar código a la nube.
- Chat conversacional en local: para conversaciones multi-turno en un MacBook Pro o Mac Studio, aprovechando el empaquetado de 4,52 GB y la cabeza MTP para acelerar la generación.
- Análisis de capturas de pantalla: el codificador de visión en FP16 permite procesar imágenes y texto (pipeline image-text-to-text) para describir o extraer información de screenshots en flujos de trabajo locales.
- Automatización de tareas de desarrollo en CI/CD local: el soporte de tool calling y agentes permite encadenar pasos de razonamiento y ejecución de herramientas en pipelines de desarrollo ejecutados en estaciones Mac.
- Prototipado de aplicaciones de IA sin coste de API: gracias a la licencia Apache 2.0 y al servidor local, se puede desarrollar y probar aplicaciones con API compatible OpenAI/Anthropic antes de migrar a producción.
- Investigación sobre decodificación especulativa: la cabeza MTP integrada permite estudiar y experimentar con predicción multi-token y verificación en un modelo de 4B en hardware de consumo Apple.
- Evaluación de cuantización y calibración: el pack sirve como referencia para comparar calidad (KL, Top-1) frente a los packs hermanos Optimized Speed, Optimized Speed V2 BF16 y Optimized Quality.

## Benchmarks y rendimiento
Calidad frente al modelo Qwen/Qwen3.5-4B BF16 original, medida sobre 10.240 posiciones de tokens retenidas en prosa, matemáticas, Rust y uso de herramientas (menor KL y mayor coincidencia Top-1 son mejores). La tabla corresponde a los packs BF16; el pack FP16 de esta ficha mantiene los mismos pesos enteros calibrados y convierte solo escalas, normas, flotantes de la cabeza draft y visión a FP16, y no reporta puntuaciones KL directas en FP16.

| Pack (referencia Qwen 3.5 4B BF16) | KL divergence | Top-1 match |
|---|---:|---:|
| Upstream BF16 | 0,0000 | 100 % |
| Optimized Speed (BF16) | 0,0803 | 86,56 % |
| Optimized Speed V2 (BF16 parent) | 0,0029 | 96,81 % |
| Optimized Quality (BF16) | 0,0013 | 98,19 % |

Velocidad de referencia del pack BF16 parent en Apple M5 Max (GPU de 40 núcleos, 128 GB), con caché de prompt en frío y modo Lossless; la prueba de código produjo los mismos 3.552 tokens en ambos motores y cada fila promedia dos ejecuciones sin límite:

| Pack (referencia Qwen 3.5 4B BF16) | Motor | Decode | Tiempo total |
|---|---|---:|---:|
| Optimized Speed V2 (BF16) | MTPLX 3.0.1 | 138,9 tok/s | 25,69 s |
| Optimized Speed V2 (BF16) | MTPLX 3.1 development build | 212,2 tok/s | 16,87 s |

El rendimiento nativo en Apple M1 y M2 no se ha medido en esta ficha y depende del número de núcleos GPU y del ancho de banda de memoria de cada chip.

## Requisitos de hardware
- VRAM estimada para inferencia: el pack completo ocupa 4,52 GB de descarga (lenguaje 3,74 GB, visión 0,67 GB, cabeza MTP 0,09 GB); se requiere memoria unificada suficiente para los pesos más el contexto y las activaciones, no cuantificada en la información disponible.
- GPU recomendadas: Apple Silicon de las familias M1 y M2 (M1, M2, M1 Max, M1 Ultra, M2 Max, M2 Ultra) con MTPLX. Para M3, M4 y M5 el autor recomienda el pack BF16 Optimized Speed V2.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon M1/M2 dentro de la memoria unificada del sistema; no se indica compatibilidad con GPUs NVIDIA.
- Opciones de despliegue: MTPLX (app de Mac y CLI `mtplx`), con servidor local compatible con OpenAI y Anthropic en `http://127.0.0.1:8000`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para M1/M2; en M5 Max con el pack BF16 parent se midieron 138,9 tok/s (MTPLX 3.0.1) y 212,2 tok/s (build 3.1 de desarrollo) en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16 (este) | 4B | No disponible | No reportado en FP16 (padre BF16: 0,0029 / 96,81 %) | Apache 2.0 | Hugging Face, MTPLX para M1/M2 |
| Qwen3.5-4B-MTPLX-Optimized-Speed-V2 (BF16) | 4B | No disponible | 0,0029 / 96,81 % | Apache 2.0 | Hugging Face, MTPLX para M3/M4/M5 |
| Qwen3.5-4B-MTPLX-Optimized-Speed (BF16) | 4B | No disponible | 0,0803 / 86,56 % | Apache 2.0 | Hugging Face, descarga más pequeña |
| Qwen3.5-4B-MTPLX-Optimized-Quality (BF16) | 4B | No disponible | 0,0013 / 98,19 % | Apache 2.0 | Hugging Face, mayor fidelidad al original |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia (0,0000 / 100 %) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- El pack está diseñado específicamente para Apple Silicon M1 y M2; en M3, M4 y M5 el autor recomienda el pack BF16 Optimized Speed V2.
- El rendimiento nativo en M1/M2 no está medido; los datos de velocidad publicados corresponden a un M5 Max con el pack BF16 parent.
- No se reportan puntuaciones KL directas en FP16 para este pack; la calidad se infiere del pack BF16 parent.
- El recuento de parámetros (4B) procede del nombre del modelo base y no está verificado según la información de Hugging Face.
- No se especifican la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base.
- Riesgo de alucinación inherente a modelos de 4B parámetros; no se han publicado evaluaciones específicas de sesgo o alucinación en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B.
- La decodificación especulativa mediante la cabeza MTP depende del motor MTPLX; otros motores de inferencia no están soportados según la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pack hermano Optimized Speed V2 (BF16): https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed-V2
- Pack hermano Optimized Speed (BF16): https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed
- Pack hermano Optimized Quality (BF16): https://huggingface.co/Youssofal/Qwen3.5-4B-MTPLX-Optimized-Quality
- Motor MTPLX: https://mtplx.com
