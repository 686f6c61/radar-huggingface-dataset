# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 4-bit es una cuantización en 4 bits del modelo instructivo Aion 1.0 Instruct 2.3B de Microsoft, publicada por Xylolabs y empaquetada para el framework MLX de Apple. El modelo base es un transformer de 2.300 millones de parámetros afinado para conversación y generación de texto, con soporte declarado para ocho idiomas (inglés, alemán, castellano, portugués, italiano, francés, chino y japonés) y una ventana de contexto de 32.000 tokens según la tabla de hardware de la model card.

La relevancia de esta ficha concreta está en el formato: al estar cuantizado a 4 bits en MLX, el peso del repositorio es de 1,64 GB, lo que permite ejecutar un modelo de 2,3B en equipos Apple Silicon con memoria unificada modesta (desde 36 GB según la tabla del autor, aunque el tamaño real de los pesos permitiría entornos mucho más ajustados). Xylolabs incluye además su propio puerto del código del modelo (`aion_instruct.py`) y una comparativa de divergencia KL frente a los pesos BF16.

La licencia es MIT tanto para los pesos cuantizados como, presumiblemente, para el modelo base. El repositorio acumula 638 descargas y fue creado en noviembre de 2026, con última actualización en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la información proporcionada) |
| Parámetros totales | 2,3B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantización | MLX 4-bit (esta ficha); existe también una variante MLX 8-bit del mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con código de modelo personalizado `aion_instruct.py` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de identificarlo como un transformer de 2,3B parámetros. La model card de esta cuantización no incluye datos sobre composición del dataset de entrenamiento, número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifica si emplea innovaciones como decodificación especulativa o atención lineal.

Lo que sí documenta el autor es el proceso de cuantización: los pesos originales en BF16 de `microsoft/Aion-1.0-Instruct-2.3B` se convirtieron a MLX 4-bit, y se añadió un puerto propio del código del modelo (`aion_instruct.py`) que mlx-lm carga únicamente con `--trust-remote-code`. La evaluación de fidelidad se realizó en float32 sobre chat reservado y WikiText-2, midiendo divergencia KL media y acuerdo top-1 frente a los pesos BF16.

## Capacidades

- Generación de texto y conversación multi-turno en ocho idiomas.
- Modo chat/instructivo (etiqueta `chat` y `conversational` en los tags).
- Generación de texto condicionada por prompt largo, hasta 32K tokens de contexto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües limitadas a los ocho idiomas declarados (en, de, es, pt, it, fr, zh, ja).

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 1,64 GB de pesos y se ejecuta con `mlx_lm.generate`, lo que permite desplegar un chatbot privado en un MacBook sin conexión a servicios externos.
- Generación de texto en aplicaciones de escritorio para macOS: al integrarse vía MLX, se puede embeber en apps nativas de Apple Silicon con latencia baja y sin dependencia de CUDA.
- Procesamiento de documentos de hasta 32K tokens: resúmenes, extracción de entidades o preguntas sobre contratos e informes que quepan en la ventana de contexto.
- Atención al cliente multilingüe: cubre ocho idiomas y permite conversaciones multi-turno, adecuado para prototipos de soporte en mercados europeos y asiáticos.
- Generación de contenido y redacción asistida: borradores, reescritura y respuestas a correos en entornos donde no se quiere enviar datos a la nube.
- Evaluación e investigación de cuantización: sirve como caso de estudio para medir la degradación de un modelo instructivo pequeño al pasar de BF16 a 4 bits (KL 0,01738, top-1 94,17%).
- Filtrado y clasificación de texto ligera: por su tamaño reducido, puede ejecutarse en paralelo a otras tareas en el mismo equipo.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente a los pesos BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Métrica | MLX 4-bit (Xylolabs) | MLX 8-bit (Xylolabs) |
|---|---:|---:|
| Tamaño | 1,64 GB | 2,432 GB |
| Divergencia KL media (texto mixto) | 0,01738 | 0,00047 |
| Acuerdo top-1 | 94,17% | 98,96% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,64 GB de pesos en 4-bit; el autor indica que el modelo se ejecuta en equipos con 36 GB de memoria unificada o más, aunque el tamaño real de los pesos sugiere que cabría en configuraciones mucho más modestas.
- GPU recomendadas según el autor: Apple Silicon M5 Max (32 o 40 núcleos GPU), M5 Ultra (80 núcleos GPU) en Mac Studio, y MacBook Pro de 14 pulgadas con M5 Max.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se documenta soporte para GPUs NVIDIA o AMD en esta ficha (el formato es MLX).
- Opciones de despliegue: `mlx-lm==0.32.2` con `--trust-remote-code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Aion 1.0 Instruct 2.3B MLX 4-bit | 2,3B | 32K | MLX 4-bit | MIT | Hugging Face |
| Xylolabs Aion 1.0 Instruct 2.3B MLX 8-bit | 2,3B | 32K | MLX 8-bit | MIT | Hugging Face |
| microsoft/Aion-1.0-Instruct-2.3B (base) | 2,3B | no disponible | BF16 | MIT (según herencia) | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros autores; la comparación se limita a las variantes del mismo modelo publicadas por Xylolabs.

## Limitaciones y advertencias

- Requiere `--trust-remote-code` para cargar `aion_instruct.py`; esto implica ejecutar código del autor del repositorio, con el riesgo de seguridad asociado.
- Solo funciona con MLX; no es portable a llama.cpp, vLLM ni GPUs NVIDIA sin reconversión.
- La cuantización 4-bit introduce una divergencia KL media de 0,01738 y un acuerdo top-1 del 94,17% frente a BF16, lo que puede degradar tareas sensibles a la precisión.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación en tareas estándar.
- El soporte multilingüe se limita a los ocho idiomas declarados; el rendimiento en cada uno no está documentado.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base de Microsoft antes de desplegarlo en producción.
- El recuento de parámetros del repositorio está sin verificar según la información de Hugging Face; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Comparativa completa de ficheros: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
