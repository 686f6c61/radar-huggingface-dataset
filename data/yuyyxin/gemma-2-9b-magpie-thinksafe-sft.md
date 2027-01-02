# Yuyyxin/Gemma-2-9B-Magpie-ThinkSafe-SFT

## Resumen

Gemma-2-9B-Magpie-ThinkSafe-SFT es un ajuste fino supervisado (SFT) de Gemma 2 9B, publicado por el usuario Yuyyxin en Hugging Face. El modelo parte de nnhkyzy/Gemma-2-9B-Magpie-SFT-Final-2678 (una iteración SFT previa con datos de tipo Magpie) y se afina adicionalmente sobre una partición fija del conjunto de datos ThinkSafe, orientada a seguridad en formato de respuesta.

La ficha del repositorio registra 9.241.705.984 parámetros, arquitectura `gemma2` (transformer), entorno `transformers` y pesos en formato safetensors. No obstante, la información pública disponible es mínima: no declara licencia, idiomas soportados, longitudes de contexto ni resultados de evaluación. Tampoco se especifican características propias de la arquitectura Gemma 2 como el tamaño de capa o el uso de ventana deslizante.

El modelo es relevante únicamente como experimento de ajuste fino sobre una base pública de 9B; con 0 descargas y 0 likes en el momento de redactar, no hay evidencia de uso compartido ni de validación por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma2` (heredada de Gemma 2 9B) |
| Parametros totales | 9.241.705.984 (9,24 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento se realizó con un límite de 2.048 tokens) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible ("The Gemma terms apply" según la model card) |
| Formato de pesos | Safetensors (repo de 92,5 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje denso basado en la arquitectura `gemma2` de Gemma 2 9B. El proceso de ajuste fino parte de la revisión 2678 del checkpoint nnhkyzy/Gemma-2-9B-Magpie-SFT-Final-2678 y se entrena sobre 38.462 ejemplos de entrenamiento de un solo turno y 512 ejemplos de validación extraídos de una partición fija del dataset Sangsang/ThinkSafe.

El entrenamiento se realizó con ajuste completo de parámetros en precisión BF16, ventana máxima de 2.048 tokens, tamaño de lote efectivo 8 y 4.808 actualizaciones del optimizador por época. Las tres primeras épocas emplean un decaimiento coseno desde 1e-5 con un 10 % de warmup; las dos últimas reintroducen un segundo esquema coseno desde 5e-6. La función de pérdida se calcula únicamente sobre la respuesta final y el token de fin de turno de Gemma, ignorando el contexto de entrada y las etiquetas intermedias.

La revisión publicada corresponde a la época 5 (paso 24040) e incluye el modelo en BF16 y el tokenizador; el estado del optimizador no se publica. No se describe en la model card ningún uso de RLHF o DPO adicional.

## Capacidades

- Generación de texto en inglés técnico (la model card está en inglés y no se declara multilingüismo).
- Ajuste específico sobre el dataset ThinkSafe, orientado a respuestas con componentes asociados a seguridad; no se documenta la estructura exacta del formato.
- Inferencia con `transformers` y compatibilidad declarada con `text-generation-inference` y endpoints HTTP.
- Formato de instrucción heredado del modelo base (Magpie SFT); no se especifica la plantilla de chat.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión, audio, ni modo de pensamiento explícito.

## Casos de uso

- Evaluación comparativa de ajustes finos: usar el checkpoint como referencia para medir el impacto de un SFT adicional de dos épocas sobre ThinkSafe frente al modelo base nnhkyzy/Gemma-2-9B-Magpie-SFT-Final-2678 en una tarea de seguridad.
- Investigación en seguridad de LLM: analizar si el ajuste sobre ThinkSafe reduce la tasa de respuestas problemáticas en prompts de un solo turno (hasta 2.048 tokens), comparando generaciones con los mismos prompts.
- Generación de respuestas cortas en inglés: integrar el modelo vía `transformers` o endpoints compatibles con TGI para completar tareas de generación de texto en un solo turno.
- Reproducción de experimentos: la model card detalla hiperparámetros (LR, batch, warmup, épocas), lo que permite reproducir el entrenamiento sobre el mismo split de ThinkSafe.
- Estudio de currículos de ajuste fino: comparar el segundo esquema coseno desde 5e-6 con el entrenamiento continuo estándar en el mismo número de pasos.
- Base para experimentos posteriores: servir como punto de partida para nuevos SFT, SFT con DPO o cuantización, dado que los pesos se publican en BF16 y safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,5 GB solo para los pesos, más KV cache y activaciones; en la práctica se recomienda al menos 24 GB para contexto moderado.
- En cuantización de 4 bits (no publicada, pero aplicable mediante herramientas de terceros) el modelo puede situarse alrededor de 5-6 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para BF16 con contexto dentro de la ventana de entrenamiento (2.048 tokens). Con cuantización de 8 o 4 bits cabe en GPUs de consumo con 16-24 GB.
- Opciones de despliegue: `transformers` (revisión `epoch-5` según la model card), TGI (tag `text-generation-inference`), endpoints compatibles OpenAI y servidores propietarios que soporten safetensors. No se documenta compatibilidad con `llama.cpp` ni Ollama (no hay GGUF publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yuyyxin/Gemma-2-9B-Magpie-ThinkSafe-SFT | 9,24 B | No disponible (entrenado a 2.048) | No disponible ("Gemma terms") | Hugging Face, 0 descargas, 0 likes | Ajuste fino sobre ThinkSafe de un SFT previo |
| nnhkyzy/Gemma-2-9B-Magpie-SFT-Final-2678 | ~9,24 B | No disponible | No disponible | Publicado en HF, referenciado en el repositorio | Modelo base del ajuste anterior |
| Gemma 2 9B (Google) | 9,24 B | Hasta 8.192 tokens | Gemma Terms of Use | Muy extendido en HF y en entornos de producción | Modelo original sobre el que se derivan los dos ajustes |

## Limitaciones y advertencias

- Repositorio sin licencia explícita; la model card indica que se aplican los términos de Gemma, pero no hay una licencia legal publicada en el Hub. Verificar antes de cualquier uso comercial.
- Con 0 descargas y 0 likes, no hay evidencia pública de validación por terceros ni informes de calidad.
- No se declaran idiomas soportados; el entrenamiento se realizó con texto en inglés, por lo que el rendimiento en castellano es incierto.
- Ventana de entrenamiento limitada a 2.048 tokens; el comportamiento con contextos más largos no está documentado.
- La fórmula de pérdida aplica solo a la respuesta final y al token de fin de turno, sin supervisión sobre pasos intermedios; esto puede empobrecer el seguimiento de instrucciones con razonamiento intermedio.
- El modelo está asociado al término "ThinkSafe", pero no se proporcionan métricas objetivas de seguridad; el propio autor advierte: "Evaluate safety and suitability before deployment".
- Los avisos de sesgos y alucinación del modelo base Gemma 2 9B se heredan; no son documentados en la model card.
- Se desconoce si el tokenizador y la plantilla de chat están fijadas a la versión original de Gemma 2; usar la revisión `epoch-5` en `transformers` evita mezclar ficheros entre revisiones del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yuyyxin/Gemma-2-9B-Magpie-ThinkSafe-SFT
- Modelo base: https://huggingface.co/nnhkyzy/Gemma-2-9B-Magpie-SFT-Final-2678 (revisión `47ac54edd3a5ace44344e83af4e31b70f9294dca`)
- Dataset ThinkSafe: https://huggingface.co/datasets/Sangsang/ThinkSafe (revisión `a6026bf2c65e47b52ca35ac9912652abbdaaf529`)
- Modelo Gemma 2 (familia original de Google): no disponible en el material proporcionado
- Paper, blog y repositorio de código: no disponibles en el material proporcionado
