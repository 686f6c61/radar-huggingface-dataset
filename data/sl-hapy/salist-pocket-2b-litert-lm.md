# sl-hapy/Salist-Pocket-2B-litert-lm

## Resumen

Salist Pocket 2B es un modelo multimodal de 1.881.825.088 parámetros (aproximadamente 2.2B según el autor) desarrollado por Salist Labs (sl-hapy), orientado a la ejecución completamente offline en dispositivos móviles y de escritorio. Se distribuye en formato GGUF y LiteRT-LM, lo que lo hace compatible con motores de inferencia en dispositivo como LiteRT-LM de Google para Android y con el ecosistema GGUF. Su foco principal es el persa (farsi), con soporte adicional de inglés, y combina comprensión de imágenes (512x512), modo de razonamiento con etiquetas think y llamada a herramientas (tool calling).

El modelo emplea una arquitectura híbrida de 24 capas (18 GDN, presumiblemente Gated DeltaNet, y 6 capas de atención completa), un vocabulario de 248 000 tokens y una ventana de contexto de 262 000 tokens según la model card. El pipeline declarado en el Hub es image-text-to-text, lo que confirma sus capacidades de visión. Es relevante porque representa uno de los primeros modelos en formato LiteRT-LM diseñados específicamente para persa y para despliegue en dispositivo, un nicho poco cubierto por los modelos occidentales dominantes.

La licencia es PolyForm Strict 1.0.0, una licencia restrictiva que limita el uso comercial y la redistribución, por lo que conviene revisar sus términos antes de integrarlo en productos. El repositorio ocupa 27.7 GB, lo que indica que incluye múltiples cuantizaciones y artefactos auxiliares además de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas (18 GDN + 6 de atención completa) |
| Parametros totales | 1 881 825 088 (aprox. 2.2B según el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 000 tokens (según la model card) |
| Tipos de cuantizacion | No disponible (formato GGUF y LiteRT-LM; cuantizaciones concretas no detalladas) |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | PolyForm Strict 1.0.0 (license: other) |
| Formato de pesos | GGUF y LiteRT-LM |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 24 capas, de las cuales 18 son capas GDN (Gated DeltaNet, un mecanismo de atención lineal recurrente) y 6 son capas de atención completa. Este diseño híbrido busca reducir el coste computacional y de memoria en contexto largo, algo crítico para inferencia en dispositivo, manteniendo la ventana de contexto declarada de 262 000 tokens. El vocabulario es de 248 000 tokens, un tamaño elevado que sugiere un tokenizador optimizado para persa y para reducir el número de tokens por palabra en ese idioma.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. La model card menciona un dataset asociado, sl-hapy/salist-persian-benchmarks, que parece ser un conjunto de evaluación más que de entrenamiento. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa. Las capacidades de visión operan a resolución 512x512 según la model card.

## Capacidades

- Generación de texto conversacional en persa e inglés.
- Comprensión de imágenes (image-text-to-text) a resolución 512x512.
- Modo de razonamiento con etiquetas think (thinking mode).
- Llamada a herramientas (tool calling / function calling).
- Ejecución completamente offline en dispositivo (on-device), orientada a móvil y escritorio.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto declarada de 262 000 tokens.
- Capacidades multilingües limitadas a persa e inglés.
- No se documentan capacidades de audio ni de generación de código específicas en la información disponible.

## Casos de uso

- Asistente personal offline en móvil Android: el modelo puede ejecutarse mediante LiteRT-LM sin conexión, gestionando conversaciones multi-turno en persa con contexto largo (hasta 262 000 tokens) y manteniendo la privacidad al no enviar datos a la nube.
- Atención al cliente en persa: con tool calling puede consultar bases de datos o APIs internas (estado de pedidos, reservas) y responder en farsi de forma natural, aprovechando el vocabulario de 248 000 tokens para reducir errores de tokenización en ese idioma.
- Accesibilidad para usuarios con discapacidad visual: la capacidad de visión a 512x512 permite describir imágenes capturadas por la cámara del móvil y leer texto en pantalla, todo en dispositivo y sin latencia de red.
- Procesamiento de documentos con imágenes: extracción de información de capturas, formularios o recibos en persa combinando visión y razonamiento con etiquetas think para verificar la coherencia de los datos extraídos.
- Agentes locales con múltiples pasos: el soporte de tool calling y el modo de razonamiento permiten construir agentes que encadenen llamadas a herramientas locales (calendario, archivos, cálculos) en un entorno sin conexión.
- Evaluación y benchmarking de modelos persas: el dataset sl-hapy/salist-persian-benchmarks asociado facilita reproducir evaluaciones comparativas frente a otros modelos en tareas de persa.
- Prototipado de aplicaciones de escritorio con GGUF: al distribuirse en GGUF, puede integrarse en herramientas como llama.cpp u Ollama para pruebas rápidas en portátiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.88B parámetros, en cuantización de 4 bits se situaría en torno a 1-1.5 GB de memoria, y en 8 bits en torno a 2-2.5 GB, pero estos valores son estimaciones basadas en el tamaño de parámetros y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo está pensado para ejecución en dispositivo (móvil y escritorio), por lo que no requiere GPU de centro de datos.
- Cabe en GPU de consumo: sí, por tamaño (1.88B parámetros) es apto para GPUs de consumo como RTX 3060 o superiores, aunque el autor no publica requisitos específicos.
- Opciones de despliegue: LiteRT-LM (motor de Google para Android y dispositivo), GGUF (compatible con llama.cpp, Ollama y otros motores GGUF). El Hub indica endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Salist Pocket 2B | 1.88B | 262 000 | fa, en | PolyForm Strict 1.0.0 | GGUF, LiteRT-LM |
| Gemma 2B | 2.6B | 8 192 | Multilingüe | Gemma Terms | safetensors, GGUF |
| Qwen2.5 1.5B | 1.5B | 32 768 | Multilingüe | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B | 1.2B | 128 000 | Multilingüe | Llama 3.2 Community | safetensors, GGUF |

Nota: los datos de los modelos comparables son de conocimiento general y no provienen de la información proporcionada; se incluyen como referencia de categoría. Salist Pocket 2B destaca por su contexto declarado de 262 000 tokens y por el enfoque específico en persa y en formato LiteRT-LM, pero su licencia restrictiva y la falta de benchmarks publicados limitan la comparación objetiva de rendimiento.

## Limitaciones y advertencias

- Licencia PolyForm Strict 1.0.0: restringe el uso comercial y la redistribución; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos de tamaño similar no está verificado de forma independiente.
- El soporte de idiomas se limita a persa e inglés; no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinación no cuantificado; como modelo de 2B parámetros, es esperable una tasa de error mayor que modelos de mayor tamaño en tareas de razonamiento complejo.
- La ventana de contexto declarada de 262 000 tokens no está respaldada por benchmarks de recuperación en contexto largo en la información disponible.
- El tamaño del repositorio (27.7 GB) sugiere múltiples artefactos; conviene verificar qué cuantizaciones están realmente disponibles antes de descargar.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- El modo de razonamiento con etiquetas think puede incrementar la latencia y el consumo de tokens en dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B-litert-lm
- Modelo base relacionado: https://huggingface.co/sl-hapy/Salist-Pocket-2B
- README en inglés: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- GitHub: https://github.com/sl-HapY/salist-pocket
- Space de demostración: https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- Sitio web: https://salist.ir
- Apoyo financiero: https://daramet.com/salist
