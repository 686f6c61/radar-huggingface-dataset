# Wolkyen/Neptun3-One-Safetensors

## Resumen

Neptun3 One es un modelo de lenguaje compacto de 354 millones de parámetros (354.483.968 exactos) desarrollado por Wolkyen, orientado a inferencia en CPU y dispositivos de borde (edge devices). Se distribuye en formato Safetensors BF16 bajo licencia Apache-2.0 y está construido sobre la arquitectura `Lfm2ForCausalLM`, un diseño híbrido que intercala bloques de convolución corta con bloques de atención con grouped-query attention (GQA).

El modelo resuelve el problema de desplegar generación de texto conversacional con soporte nativo de tool calling en hardware con recursos muy limitados. Su ventana de contexto de 128.000 tokens es notablemente grande para su tamaño, lo que permite manejar documentos extensos o conversaciones multi-turno largas sin salir de un presupuesto de memoria de aproximadamente 900 MB en BF16.

Es relevante ahora por la tendencia creciente hacia modelos pequeños especializados para entornos locales y de borde, donde la latencia, el consumo de memoria y la privacidad pesan más que el rendimiento bruto en benchmarks. Su licencia permisiva (Apache-2.0) facilita su integración en productos comerciales sin restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2ForCausalLM` híbrida (16 capas: 10 de convolución corta, 6 de atención completa) |
| Parametros totales | 354.483.968 (~354M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (`max_position_embeddings: 128000`) |
| Tipos de cuantizacion | BF16, FP16, Q8_0, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_XS (GGUF en repo hermano) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en `Wolkyen/Neptun3-One` |

## Arquitectura y entrenamiento

La arquitectura es una variante `Lfm2ForCausalLM` de 16 capas que combina 10 bloques de convolución corta con 6 bloques de atención completa. Emplea un tamaño oculto de 1024, una dimensión de FFN de 6656 con activación SwiGLU, 16 cabezas de consulta y 8 cabezas KV (GQA), y un vocabulario de 65.536 tokens con embeddings atados. Esta mezcla de convolución y atención reduce el coste computacional frente a un transformer puramente atencional, lo que explica su idoneidad para CPU y dispositivos de borde.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. El dato disponible sobre entrenamiento se limita a la arquitectura y al soporte nativo de tool calling declarado por el autor.

## Capacidades

- Generación de texto conversacional en inglés.
- Soporte nativo de tool calling / function calling.
- Ventana de contexto de 128.000 tokens para documentos largos y diálogos multi-turno.
- Ejecución en CPU y dispositivos de borde con requisitos de memoria reducidos (~900 MB en BF16 a 2k de contexto).
- Cuantización agresiva disponible (hasta IQ2_XS) para despliegue en hardware muy limitado.
- Capacidad de razonamiento multi-paso limitada, según advierte el propio autor.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes conversacionales locales: el modelo puede gestionar diálogos multi-turno en inglés con contexto largo (128k tokens) ejecutándose en CPU, adecuado para aplicaciones de escritorio o móviles que requieren privacidad sin enviar datos a la nube.
- Automatización de herramientas en el borde: su soporte nativo de tool calling permite construir agentes ligeros que invocan funciones locales (calendario, ficheros, APIs internas) en dispositivos con poca memoria.
- Procesamiento de documentos extensos: la ventana de 128k tokens permite resumir o extraer información de contratos, manuales o transcripciones largas en una sola pasada, incluso con cuantización Q4_K_M.
- Clasificación y extracción de entidades en pipelines de datos: con 354M de parámetros y licencia Apache-2.0, se puede desplegar en servidores modestos para tareas de etiquetado o normalización de texto a gran escala.
- Prototipado rápido de chatbots: el bajo requisito de memoria (~900 MB) permite iterar en portátiles sin GPU dedicada usando transformers o llama.cpp con GGUF.
- Filtrado de seguridad y moderación de contenido: las etiquetas `safety` del modelo sugieren uso en tareas de detección de contenido inapropiado en entornos con recursos limitados.
- Integración en aplicaciones IoT o embebidas: las variantes IQ2/IQ3 permiten ejecutar el modelo en dispositivos con menos de 500 MB de RAM disponible, útil para interfaces de voz o texto en hardware empotrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~900 MB en BF16 con contexto de 2k; ~1,1 GB con contexto de 8k. Las cuantizaciones Q4 e IQ reducen considerablemente estos valores (no se especifican cifras exactas en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo está diseñado principalmente para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en iGPU.
- Opciones de despliegue: transformers (BF16 safetensors), llama.cpp y Ollama mediante los GGUF del repo `Wolkyen/Neptun3-One`, vLLM (compatibilidad no confirmada), TGI (no confirmado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neptun3 One | 354M | 128k | Apache-2.0 | safetensors, GGUF | Híbrido conv+atención, tool calling nativo |
| Qwen2.5-0.5B | 494M | 32k | Apache-2.0 | safetensors, GGUF | Transformer denso, multilingüe |
| SmolLM2-360M | 362M | 8k | Apache-2.0 | safetensors, GGUF | Transformer denso, orientado a borde |
| Llama-3.2-1B | 1.2B | 128k | Llama 3.2 Community | safetensors, GGUF | Mayor tamaño, licencia restrictiva |

Los datos de los modelos comparados provienen de conocimiento general y no de la información proporcionada; los benchmarks comparativos no están disponibles.

## Limitaciones y advertencias

- Modelo de 354M de parámetros: puede fallar en razonamiento multi-paso complejo, matemáticas avanzadas, recuperación factual de nicho y tareas de horizonte largo, según advierte el autor.
- Riesgo de alucinación elevado en consultas factuales; se recomienda verificar salidas en aplicaciones críticas.
- Solo soporta inglés de forma declarada; el rendimiento en otros idiomas no está documentado.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones adicionales conocidas.
- La ventana de 128k tokens en un modelo de este tamaño puede degradar la calidad en contextos muy largos; no hay datos publicados sobre rendimiento por longitud.
- El soporte de tool calling está declarado pero no se documenta su fiabilidad ni el formato esperado.

## Enlaces

- Hugging Face (safetensors): https://huggingface.co/Wolkyen/Neptun3-One-Safetensors
- Hugging Face (GGUF): https://huggingface.co/Wolkyen/Neptun3-One
- Web oficial: https://wolkyen.com/neptun3
- Web del desarrollador: https://wolkyen.com
