# UnstableLlama/Qwen3.5-9B-Base-exl3-6.00bpw

## Resumen

Qwen3.5-9B-Base-exl3-6.00bpw es una cuantización de 6 bits por peso (bpw) del modelo base Qwen/Qwen3.5-9B-Base, publicada por el usuario UnstableLlama. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales en bf16 al formato EXL3 mediante exllamav3, una librería de inferencia optimizada para GPUs de consumo con soporte de decodificación especulativa y kernels de baja precisión. El objetivo es reducir el peso en disco y la VRAM necesaria para servir el modelo sin degradar de forma apreciable la calidad de la distribución de salida.

El modelo base pertenece a la familia Qwen3.5 de Alibaba, en su variante Base (sin ajuste por instrucciones, sin RLHF ni DPO), lo que significa que está pensado como punto de partida para fine-tuning y no como asistente conversacional listo para usar. El repositorio cuantizado conserva la licencia Apache 2.0 del original y se distribuye en safetensors con pesos EXL3, con un tamaño de 8,09 GiB frente a los 17,98 GiB del bf16.

La relevancia de esta ficha es doble: por un lado documenta una alternativa práctica para desplegar un modelo de aproximadamente 4.300 millones de parámetros en hardware modesto; por otro, sirve de ejemplo de las cuantizaciones auto-calibradas que la comunidad publica con métricas de divergencia KL y perplejidad medidas contra el bf16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), pesos en formato EXL3 |
| Parametros totales | 4.344.958.336 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6.00 bpw (existe tambien una revision a 4.00 bpw del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (requiere exllamav3 para cargar) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-9B-Base, un transformer decoder-only de la familia Qwen3.5. La model card del repositorio cuantizado no aporta detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni composición del dataset de entrenamiento original; esa información corresponde a la model card del modelo base, que no se incluye en la información proporcionada. Tampoco se documenta si el base fue entrenado con RLHF, DPO u otras técnicas de alineación, aunque por su denominación "Base" cabe esperar que no las incluya.

La innovación técnica de este repositorio concreto es la cuantización EXL3 realizada con exllamav3 y automatizada mediante la herramienta ezexl3 del propio autor. La model card reporta métricas de calidad medidas por qbench sobre texto muestreado del propio modelo: la revisión de 6.00 bpw presenta una divergencia KL media de 0,000658 y una perplejidad de 1,4849, frente a 1,4855 del bf16 original. La revisión de 4.00 bpw, con mezcla de bitrate auto-calibrada, sube a KLD 0,005083 y PPL 1,4932. El autor advierte explícitamente que estas cifras no son comparables con las de wikitext porque se miden contra el propio modelo.

## Capacidades

- Generación de texto autoregresiva: al ser un modelo Base, produce continuaciones de texto coherentes pero no está ajustado para seguir instrucciones.
- Razonamiento y conocimiento general: hereda las capacidades del Qwen3.5-9B-Base original, sin que la model card detalle evaluaciones específicas.
- Código y matemáticas: no se documenta ningún resultado específico en la información disponible.
- Tool calling / function calling: no disponible; los modelos Base no suelen incluir este comportamiento sin ajuste posterior.
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razón.
- Capacidades multilingües: no disponibles en la model card; dependen del modelo base.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; el repositorio no las menciona.
- Base para fine-tuning: es su uso principal, ya que el modelo original está pensado como punto de partida.

## Casos de uso

- Fine-tuning supervisado en dominio específico: el modelo Base sirve como inicialización para SFT con datasets propios (legal, médico, atención al cliente) y la revisión de 6 bpw permite iterar en una sola GPU de 24 GB.
- Destilación de conocimiento: al mantener una perplejidad de 1,4849 prácticamente idéntica al bf16, se puede usar como profesor en pipelines de destilación sin cargar los pesos completos.
- Investigación en cuantización: el repositorio incluye gráficas de KLD y PPL frente a bpw, lo que lo convierte en un caso de estudio para comparar métodos de cuantización.
- Evaluación de modelos base: útil para reproducir benchmarks de lenguaje sobre Qwen3.5-9B sin necesidad de un clúster con GPUs de 80 GB.
- Generación de texto en lote offline: con 8,09 GiB en disco y una ventana de contexto no documentada, encaja en tareas de generación masiva donde la latencia no es crítica.
- Desarrollo de prototipos con exllamav3: permite validar integraciones de la librería (kernels EXL3, decodificación especulativa) antes de pasar a producción con pesos completos.
- Servicio de inferencia en GPUs de consumo: una RTX 4090 o 3090 con 24 GB puede alojar el modelo y dejar margen para caché KV, algo inviable con el bf16 de 18 GiB en tarjetas de 16 GB.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Revision | GiB | KLD | PPL | Metodo |
|---|---|---|---|---|
| 4.00 bpw | 6,48 | 0,005083 | 1,4932 | self-calibrated, mixed bitrate |
| 6.00 bpw (este repo) | 8,09 | 0,000658 | 1,4849 | standard |
| bf16 (original) | 17,98 | — | 1,4855 | original |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8,09 GiB; con caché KV y overhead de exllamav3 conviene reservar entre 10 y 14 GiB según la longitud de contexto efectiva (no documentada).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) para contextos cortos, A100 y H100 para servir varias instancias en paralelo.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más; en 12 GB podría entrar con contexto muy reducido.
- Opciones de despliegue: exllamav3 es el runtime nativo del formato EXL3. No es compatible con llama.cpp, Ollama, vLLM ni TGI sin reconversión previa a otro formato (por ejemplo, GGUF) a partir del modelo base original.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-exl3-6.00bpw | 4.344.958.336 | no disponible | Apache 2.0 | safetensors EXL3 | Cuantizacion comunitaria, 8,09 GiB |
| Qwen/Qwen3.5-9B-Base | 4.344.958.336 | no disponible | Apache 2.0 | safetensors bf16 | Modelo original, 17,98 GiB |
| UnstableLlama/Qwen3.5-9B-Base-exl3-4.00bpw | 4.344.958.336 | no disponible | Apache 2.0 | safetensors EXL3 | Misma familia, 6,48 GiB, KLD 0,005083 |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de otros autores; la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- Es un modelo Base: no sigue instrucciones ni mantiene formato conversacional sin un ajuste posterior.
- Alucinación: como cualquier modelo de lenguaje, puede generar contenido factualmente incorrecto; la cuantización a 6 bpw introduce además una divergencia KL de 0,000658 respecto al bf16, pequeña pero no nula.
- Sesgos: no documentados en la model card; hereda los del corpus de entrenamiento de Qwen3.5, que no se detalla.
- Idioma: no se especifican los idiomas soportados; la cobertura depende del modelo base.
- Contexto: la longitud máxima no está documentada en este repositorio.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base original y las condiciones de uso de exllamav3.
- Compatibilidad: el formato EXL3 solo se carga con exllamav3; no funciona con runtimes estándar como transformers, llama.cpp u Ollama.
- Métricas: las cifras de KLD y PPL se miden contra el propio modelo sobre texto muestreado por él, por lo que no son comparables con wikitext ni con otras cuantizaciones externas.
- Madurez: el repositorio tiene 21 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de validación por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Qwen3.5-9B-Base-exl3-6.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Revisión de 4.00 bpw del mismo autor: https://huggingface.co/UnstableLlama/Qwen3.5-9B-Base-exl3-4.00bpw
- exllamav3: https://github.com/turboderp-org/exllamav3
- ezexl3: https://github.com/UnstableLlama/ezexl3
