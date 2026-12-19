# trixyL/transformerlm-ar-4k-simplestories

## Resumen

TransformerLM (AR 2048, vocabulario de 4K) es un checkpoint de un modelo de lenguaje autorregresivo de tipo Transformer, desarrollado por el usuario trixyL a partir del repositorio `triloy8/transformerlm`. Está entrenado sobre el dataset SimpleStories con una ventana de contexto de 2048 tokens y un tokenizador de vocabulario reducido (4096 tokens), lo que lo convierte en un modelo de escala muy pequeña orientado a experimentación y reproducción de pipelines de entrenamiento más que a uso en producción.

El modelo tiene 12 capas, 8 cabezas de atención, dimensión de modelo 512 y dimensión feed-forward 1344, y se entrenó en una única NVIDIA A40 (48 GB) durante aproximadamente 24 horas hasta el paso 60.000. Su relevancia es principalmente educativa y de investigación: sirve como referencia reproducible de un LM pequeño entrenado con Megatron sobre datos sintéticos de historias simples, con pesos en safetensors y estado completo de entrenamiento incluido.

Al tratarse de un checkpoint de 60k pasos con vocabulario de 4K y entrenado exclusivamente en inglés sobre SimpleStories, no debe esperarse capacidad generalista: es un artefacto de laboratorio para estudiar dinámica de entrenamiento, tokenización de vocabulario pequeño y generación de texto en un dominio muy restringido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (decoder-only) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye estado de optimizador y RNG) |
| Capas | 12 |
| Cabezas de atención | 8 |
| d_model | 512 |
| d_ff | 1344 |
| Vocabulario del tokenizador | 4096 |
| Dataset de entrenamiento | trixyL/simplestories-4k-megatron (SimpleStories) |
| Hardware de entrenamiento | 1x NVIDIA A40 (48 GB) |
| Duración del entrenamiento | ~24 horas (60k pasos) |
| Tamaño del repositorio | 29.9 GB |

## Arquitectura y entrenamiento

El modelo es un Transformer autorregresivo estándar de 12 capas con 8 cabezas de atención, dimensión de modelo 512 y dimensión feed-forward 1344. Emplea un tokenizador propio de vocabulario muy reducido (4096 tokens), lo que reduce el tamaño de la matriz de embeddings y acelera el entrenamiento a costa de una tokenización menos eficiente y de una cobertura léxica limitada. La ventana de contexto es de 2048 tokens.

El entrenamiento se realizó sobre el dataset SimpleStories (variante `trixyL/simplestories-4k-megatron`), un corpus de historias simples en inglés, durante 60.000 pasos en una única NVIDIA A40 (48 GB) con un tiempo aproximado de 24 horas. No se documenta en la información disponible el número total de tokens procesados, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El repositorio incluye el checkpoint completo con pesos en safetensors, estado del optimizador, estado del generador de números aleatorios, configuración del tokenizador y configuración de la ejecución, lo que facilita reanudar o auditar el entrenamiento.

## Capacidades

- Generación de texto autorregresiva en inglés dentro del dominio de historias simples.
- Contexto de 2048 tokens, suficiente para relatos cortos y continuaciones de texto.
- Tokenizador de vocabulario reducido (4096 tokens) que simplifica el pipeline de embeddings.
- Checkpoint reanudable: incluye estado de optimizador y RNG para continuar el entrenamiento.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre tokenización de vocabulario pequeño: el modelo permite estudiar cómo un vocabulario de 4096 tokens afecta a la perplejidad y a la calidad de generación en un corpus controlado como SimpleStories, sirviendo de línea base reproducible.
- Reproducción de pipelines de entrenamiento con Megatron: al incluir configuración de ejecución, estado de optimizador y RNG, es útil para validar recetas de entrenamiento distribuidas o de precisión mixta en hardware modesto (una sola A40).
- Generación de continuaciones de historias simples en inglés: adecuado para experimentos de generación condicionada por prompt dentro del dominio de SimpleStories, con contexto de hasta 2048 tokens.
- Estudio de dinámica de entrenamiento y escalado: al ser un modelo pequeño con checkpoint a 60k pasos, permite analizar curvas de pérdida, estabilidad y convergencia sin coste elevado.
- Docencia y formación en arquitecturas Transformer: su configuración compacta (12 capas, d_model 512, 8 cabezas) lo hace manejable para explicar atención multi-cabeza y bloques feed-forward con números concretos.
- Evaluación de técnicas de cuantización y despliegue ligero: aunque no se documentan cuantizaciones oficiales, el tamaño reducido del modelo permite probar conversiones a GGUF u otros formatos en entornos de laboratorio.
- Base para experimentos de ajuste fino (fine-tuning) en dominios sintéticos de historias: el checkpoint completo con estado de optimizador facilita continuar el entrenamiento con datos adicionales del mismo estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 29.9 GB porque incluye pesos, estado de optimizador y RNG; los pesos de inferencia por sí solos son una fracción de ese tamaño, pero no se documenta el desglose exacto.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A40 (48 GB); para inferencia debería bastar hardware muy inferior, aunque no se documenta.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de la arquitectura (12 capas, d_model 512, vocabulario 4096), pero no se confirma en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio apunta al proyecto `triloy8/transformerlm` como referencia de implementación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, se trata de un LM decoder-only de 12 capas con d_model 512 y contexto 2048, una escala propia de modelos de investigación pequeños; no se documentan alternativas equivalentes en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TransformerLM AR 2048 4K (SimpleStories) | no disponible | 2048 | Apache 2.0 | Hugging Face (trixyL) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés sobre SimpleStories; no se espera un rendimiento útil fuera de ese dominio ni en otros idiomas.
- Vocabulario de solo 4096 tokens: tokenización menos eficiente y cobertura léxica limitada, con mayor riesgo de fragmentación en palabras poco frecuentes.
- Riesgo elevado de alucinación fuera del dominio de historias simples, al ser un modelo pequeño entrenado en un corpus restringido.
- No se documentan evaluaciones de sesgo ni de seguridad; el comportamiento en dominios sensibles es desconocido.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes, pero el modelo no está pensado para producción.
- El repositorio incluye estado de optimizador y RNG (29.9 GB), lo que complica su descarga y despliegue si solo se necesitan los pesos de inferencia.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/trixyL/transformerlm-ar-4k-simplestories
- Repositorio de referencia: https://github.com/triloy8/transformerlm
- Dataset: https://huggingface.co/datasets/trixyL/simplestories-4k-megatron
