# Xylolabs/Qwen3-4B-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-MLX-3bit es una cuantización en formato MLX de 3 bits del modelo Qwen/Qwen3-4B, publicada por Xylolabs (commit base fijado en `1cfa9a720891`). El modelo original es un transformer causal denso de 4.000 millones de parámetros (3.600 millones sin embeddings) y 36 capas, desarrollado por el equipo Qwen de Alibaba, que combina modos de razonamiento (thinking) y no-thinking dentro de un mismo modelo. La cuantización está pensada para entornos con memoria limitada sobre Apple Silicon, donde el modelo ocupa 2,039 GB con una media de 4,05 bits por peso (bpw).

La relevancia de esta versión radica en que permite ejecutar un modelo de 4B de la familia Qwen3 en equipos Mac con memoria unificada reducida mediante MLX y `mlx-lm`, a cambio de una pérdida de calidad medida y documentada por el autor: una divergencia KL de 0,157 frente a los pesos BF16 originales en WikiText-2, con un 84,89 % de acuerdo top-1. El autor ofrece además variantes de 4, 6 y 8 bits para quienes dispongan de más memoria.

El corpus de entrenamiento del modelo base no está detallado en la información disponible. La ficha se apoya en la documentación del autor, en las especificaciones publicadas del modelo base y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4,0 B (3,6 B sin embeddings) en el modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN (según model card del base) |
| Tipos de cuantizacion | MLX affine 3 bits con grupos de tamaño 64 (OBS/GPTQ); mezcla 4/3 bits en atención y capas sensibles, 6 bits en embeddings y LM head, RMSNorms en BF16 |
| Idiomas soportados | No disponible en la model card del modelo cuantizado; el base declara soporte de más de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de la serie Qwen3. El modelo cuantizado conserva la arquitectura y aplica una cuantización de precisión mixta: proyecciones MLP (gate/up/down_proj) a 3 bits affine con grupo 64, atención y capas tempranas/tardías sensibles en mezcla de 4 y 3 bits, embeddings y LM head en 6 bits y RMSNorms en BF16. El método de cuantización indicado por el autor es OBS/GPTQ, no cuantización round-to-nearest. El repositorio ocupa 2,1 GB y el autor reporta 2,039 GB para los pesos con 4,05 bpw.

La model card no detalla el número de tokens ni la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF/DPO. Sí describe que Qwen3 introduce cambio seamless entre modo thinking y modo no-thinking dentro de un mismo modelo, con mejoras que la documentación del base afirma superar a QwQ en modo thinking y a Qwen2.5 instruct en modo no-thinking en matemáticas, generación de código y razonamiento lógico cotidiano. No se describe decodificación especulativa ni mecanismos de atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional y completado de texto.
- Razonamiento complejo en modo thinking y diálogo general en modo no-thinking, con conmutación dentro del mismo modelo (etiquetas think).
- Generación de código y matemáticas, con mejora anunciada frente a Qwen2.5 instruct y QwQ.
- Capacidades de agente: integración con herramientas externas en ambos modos, con soporte de tool calling y function calling.
- Seguimiento de instrucciones multilingüe y traducción en más de 100 idiomas según la model card del base.
- Soporte de conversaciones multi-turno y role-playing, con alineación de preferencias mejorada según el autor del base.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de código local en Mac: ejecutar el modelo con `mlx-lm` para autocompletado y explicación de código en portátiles Apple Silicon con memoria unificada de 8 o 16 GB, aprovechando el modo thinking para depuración de errores.
- Agente de automatización con tool calling: conectar el modelo a funciones locales en un flujo de varios pasos (consulta de calendario, búsqueda de ficheros) usando la ventana nativa de 32K tokens para mantener contexto de la sesión.
- Atención al cliente en español y otros idiomas: asistente multi-turno con contexto largo para resumir historiales de conversación de hasta 32K tokens, aunque la cobertura idiomática real de la cuantización debe validarse empiricamente.
- Procesamiento y resumen de documentos extensos: análisis de artículos, contratos o informes que quepan en 32.768 tokens, o hasta 131.072 con activación de YaRN si la longitud es realmente necesaria.
- Generación selectiva de código en pipelines de integración continua sobre runners macOS: el modelo puede invocarse desde scripts de revisión para clasificar diffs o proponer mensajes de commit, con la advertencia de que la calidad de la cuantización de 3 bits es inferior a la del BF16.
- Prototipado educativo y de investigación: experimentar con modelos Qwen3 en entornos sin GPU dedicada, como aulas o laboratorios con Macs, usando la variante de 3 bits cuando no hay memoria para las de 6 u 8 bits.
- Evaluación comparativa de cuantizaciones: uso de esta variante como referencia de bajo presupuesto de memoria frente a las versiones de 4, 6 y 8 bits del mismo autor, usando las métricas KL y top-1 publicadas.

## Benchmarks y rendimiento

Resultados del autor frente a `Qwen/Qwen3-4B` BF16 (step=1024). KL más baja es mejor; top-1 es el porcentaje de acuerdo de token frente al BF16.

| Cuantizacion | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Verificacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | No disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | No disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible para el modelo cuantizado. El autor remite a BENCHMARKS.md del repositorio para la comparación completa con rivales de la comunidad y líneas base RTN.

## Requisitos de hardware

- VRAM/Memoria unificada: 2,039 GB para los pesos en 3 bits según el autor; en memoria unificada de Apple Silicon sumar el overhead de KV cache (32 cabezas Q, 8 KV, 36 capas, contexto hasta 32K) y del runtime MLX. El repositorio pesa 2,1 GB.
- GPU recomendadas: solo Apple Silicon; esta variante está pensada para configuraciones de memoria limitada de Apple Silicon. No es un formato utilizable en CUDA directamente con esta librería.
- Consumer GPU: no aplica a GPUs de NVIDIA o AMD de consumo; el formato MLX es específico de Apple Silicon. Cabe en Macs con memoria unificada reducida, aunque el autor no publica el umbral mínimo exacto.
- Opciones de despliegue: `mlx-lm` es la librería declarada. Otras opciones como vLLM, llama.cpp, Ollama o TGI no son compatibles con este formato salvo conversión, y no se documenta ninguna.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-3bit | 4,0 B (base) | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | 3-bit MLX, 2,039 GB |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0 B (base) | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | 4-bit MLX, 2,318 GB, KL 0,0604 |
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0 B (base) | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | 6-bit MLX, 3,366 GB, KL 0,0040 |
| Qwen/Qwen3-4B | 4,0 B | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | BF16, referencia de calidad |

Entre las variantes del mismo autor, la de 3 bits ocupa un 12 % menos de espacio que la de 4 bits, pero multiplica por casi tres la KL (0,157 frente a 0,060) y pierde unos 4,3 puntos de acuerdo top-1 en WikiText-2. La de 6 bits ocupa un 65 % más de espacio que la de 3 bits, con una KL de 0,004, unas 39 veces menor. No hay datos de rendimiento frente a modelos de otros proveedores de 4B publicados en la información disponible.

## Limitaciones y advertencias

- Pérdida de calidad medible: la KL de 0,157 y el 84,89 % de acuerdo top-1 indican una degradación relevante; el propio autor etiqueta esta variante como «below 4.5 bits per weight: for memory-limited use». No es adecuada para tareas sensibles a la fidelidad idiomática o al razonamiento de precisión.
- Riesgo de alucinación aumentado: la cuantización agresiva puede intensificar errores de generación, especialmente en contextos largos y fuera del dominio del texto de calibración.
- Repeticiones: el modelo base advierte de repeticiones sin fin en algunos casos y recomienda ajustar los parámetros de muestreo y fijar `presence_penalty` a 1,5; esta advertencia no se ha revalidado para la variante de 3 bits.
- Cobertura idiomática no verificada: la model card del base declara más de 100 idiomas, pero no hay evaluación del modelo cuantizado en español ni en otros idiomas.
- Contexto: la extensión con YaRN hasta 131.072 no está verificada en esta cuantización, y su uso con contextos muy largos en memoria unificada reducida puede ser inviable por el KV cache.
- Licencia: Apache 2.0 permite uso comercial y modificación, con las condiciones de atribución y aviso de la licencia; no se declara ninguna restricción adicional por parte de Xylolabs, aunque las cuantizaciones derivadas deben conservar la licencia upstream.
- Compatibilidad: solo MLX; la etiqueta `mlx` y el formato safetensors requieren Apple Silicon y `mlx-lm`, lo que limita su despliegue en servidores x86 o CUDA sin conversión.
- Recuento de parámetros sin verificar: los metadatos advierten que el conteo de parámetros no está verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- Repositorio recién creado (diciembre de 2026) con 0 likes y 904 descargas: no existe evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-3bit/
- mlx-lm (ml-explore): https://github.com/ml-explore/mlx-lm
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Variantes MLX del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit , https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit , https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
