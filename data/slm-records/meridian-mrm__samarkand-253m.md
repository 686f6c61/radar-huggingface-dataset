# SLM-Records/Meridian-MRM__Samarkand-253m

## Resumen

Samarkand-253M es un modelo de lenguaje base de 253,5 millones de parámetros desarrollado por SLM-Records (la model card referencia también el repositorio `dragosMediv/Samarkand-253m`). Se trata de un transformer decoder-only entrenado desde cero en JAX/Flax NNX sobre TPU de Google, con tokenizador BPE propio a nivel de byte de 30.002 entradas y una ventana de contexto de 2048 tokens.

El modelo se publica en el layout de Qwen3, por lo que carga con `Qwen3ForCausalLM` en transformers y se ejecuta en llama.cpp como arquitectura `qwen3`. Su entrenamiento se limita a FineWeb-Edu y DCLM, sin conjuntos de evaluación, lo que lo convierte en una referencia interesante para estudiar el rendimiento de un modelo pequeño entrenado únicamente con datos de alta calidad educativa y web filtrada.

Es relevante ahora porque reduce el coste de experimentación en modelos de menos de 300 millones de parámetros: cabe en GPU de consumo, se puede cuantizar y ejecutar en local, y ofrece pesos en safetensors y GGUF bajo licencia Apache 2.0. No es un modelo instructivo ni tiene plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, layout Qwen3, 26 capas |
| Parámetros totales | 253.556.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | GGUF f16 publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (f16) |

Detalles adicionales de arquitectura: `d_model` 896, 14 cabezas de atención con 2 cabezas KV (GQA), `head_dim` 64, FFN SwiGLU con `d_ff` 2560, QK-norm, RoPE con theta 10000, embeddings atados y vocabulario de 30.002 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 26 capas con atención por grupos (GQA), normalización QK-norm, RoPE de theta 10000 y embeddings atados entre entrada y salida. La FFN utiliza SwiGLU con dimensión intermedia 2560. El tokenizador es un BPE a nivel de byte de 30.002 entradas, entrenado a medida para este modelo. Se almacena en el layout de Qwen3 para facilitar la compatibilidad con transformers y llama.cpp.

El entrenamiento se realizó íntegramente desde cero con JAX/Flax NNX sobre una TPU v5e (8 chips en la fase de entrenamiento), con un batch de 131.072 tokens por paso, optimizador AdamW, pico de learning rate de 1e-3 y esquema warmup-stable-decay. Los datos provienen exclusivamente de FineWeb-Edu y DCLM; no se usaron conjuntos de entrenamiento de benchmarks. La estrategia de mid-training ajustó de forma dinámica la proporción de DCLM para preservar la calidad de FineWeb-Edu aportando registro general. No se menciona RLHF, DPO ni ajuste instructivo alguno.

## Capacidades

- Generación de texto autorregresiva en inglés, en modo zero-shot y few-shot a partir de completados.
- Razonamiento básico de sentido común y ciencia elemental, con resultados irregulares según el benchmark (ver sección de benchmarks).
- Capacidad aritmética limitada: 35,10 % de precisión en ArithMark-3.0.
- Fluidez gramatical moderada-alta en inglés (81,39 % en BLiMP), consistente con el entrenamiento en datos educativos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Al ser un modelo base, no sigue instrucciones ni admite plantilla de chat.

## Casos de uso

- Experimentación e investigación en modelos pequeños: permite reproducir y comparar recetas de entrenamiento (FineWeb-Edu frente a DCLM, proporciones de mezcla) con un coste de cómputo reducido, usando los resultados declarados como línea base.
- Completado de texto en inglés en pipelines documentales: el modelo predice continuaciones sobre corpus cortos de 2048 tokens, útil para autocompletado de plantillas, resúmenes de campos o normalización de texto en inglés.
- Fine-tuning instructivo propio: al ser un modelo base con licencia Apache 2.0, se puede adaptar con LoRA o SFT completo a tareas concretas de dominio sin restricciones de uso comercial.
- Inferencia en local y en CPU: el fichero GGUF f16 permite ejecutar el modelo con llama.cpp en portátiles o equipos sin GPU, reduciendo el coste operativo de prototipos y demos.
- Aplicaciones educativas de demostración: el modelo es adecuado para explicar cómo funciona un LLM (generación token a token, perplejidad, efecto de la ventana de contexto) en talleres y laboratorios.
- Generación de datos sintéticos de bajo coste en inglés: con entrenamiento supervisado, puede producir continuaciones masivas para filtrar, clasificar o aumentar corpus antes de pasar los datos a modelos mayores.
- Evaluación reproducible de cuantizaciones: sirve como sujeto de pruebas para medir el impacto de distintos formatos GGUF e implementaciones en perplejidad y velocidad con puertas de entrada simples.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, fp32, sobre los pesos de Hugging Face, con lm-evaluation-harness (salvo ArithMark, fuente AxiomicLabs). Todos los valores tienen `verified: false`.

| Benchmark | Métrica | Valor |
|---|---|---|
| ARC-Easy (test) | Accuracy | 56,94 |
| ARC-Easy (test) | Accuracy normalizada | 50,84 |
| ARC-Challenge (test) | Accuracy | 25,26 |
| ARC-Challenge (test) | Accuracy normalizada | 26,96 |
| HellaSwag | Accuracy | 32,68 |
| HellaSwag | Accuracy normalizada | 38,15 |
| PIQA | Accuracy | 67,25 |
| PIQA | Accuracy normalizada | 66,49 |
| WinoGrande | Accuracy | 50,43 |
| OpenBookQA | Accuracy | 19,60 |
| OpenBookQA | Accuracy normalizada | 32,80 |
| SciQ | Accuracy | 79,20 |
| SciQ | Accuracy normalizada | 71,50 |
| BLiMP | Accuracy | 81,39 |
| ArithMark-3.0 | Accuracy | 35,10 |
| ArithMark-3.0 | Accuracy normalizada | 35,50 |
| WikiText-2 | Word perplexity | 29,71 |
| WikiText-2 | Byte perplexity | 1,8855 |
| WikiText-2 | Bits per byte | 0,9150 |

No se han publicado resultados de benchmarks adicionales ni comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para f16 (253M parámetros a 2 bytes), aproximadamente 0,5 GB en cuantización de 8 bits y en torno a 0,25 GB en 4 bits, más el espacio de caché KV para 2048 tokens (2 cabezas KV, 26 capas, `head_dim` 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para f16; H100, A100 y L40S funcionan sin problema con gran margen de memoria.
- GPU de consumo: cabe con facilidad en RTX 4090, RTX 3090, RTX 3060 o incluso en iGPU modernas en cuantizaciones bajas; es viable en CPU con llama.cpp y el GGUF f16/publicado.
- Opciones de despliegue: transformers (clase `Qwen3ForCausalLM`), llama.cpp (compilación reciente con soporte de Qwen3), vLLM y TGI si la versión admite la arquitectura Qwen3; Ollama es posible convirtiendo el GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó sobre TPU v5e, lo que no informa directamente del rendimiento en inferencia.

## Comparativa con modelos similares

No se han facilitado datos de comparativa con modelos de la misma categoría. La tabla siguiente recoge la información disponible del propio modelo y deja explícito cuando no hay suficiente información para comparar.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Samarkand-253M | 253,5M | 2048 | Apache 2.0 | Inglés | safetensors y GGUF |
| Alternativas de ~250M | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no tiene plantilla de chat y produce texto coherente localmente, pero sin adherencia a una tarea concreta.
- Riesgo alto de alucinación en preguntas factuales: en OpenBookQA obtiene 19,60 % de precisión y en ARC-Challenge 25,26 % en accuracy bruta, muy por encima solo del azar en algunos conjuntos.
- Contexto limitado a 2048 tokens; las tareas que requieran documentos largos o conversaciones multi-turno complejas no son adecuadas sin truncado o resumen previo.
- Solo inglés: no hay soporte declarado para castellano ni otros idiomas, por lo que su uso en mercados hispanohablantes exige fine-tuning adicional.
- Sin capacidades de tool calling, agentes ni razonamiento explícito, lo que impide integrarlo en flujos que dependan de llamadas a API o planificación iterativa.
- Los resultados de benchmark están marcados como no verificados (`verified: false`) por los autores; conviene reproducirlos antes de usarlos como referencia en una comparativa pública.
- La licencia Apache 2.0 permite uso comercial, modificación y redistribución, pero no se ofrecen garantías ni declaración de datos de origen distintos de FineWeb-Edu y DCLM; revisa licencias de dichos datasets si distribuyes derivados.
- La model card cita un repositorio diferente (`dragosMediv/Samarkand-253m`) para el ejemplo de uso; comprueba el identificador correcto al descargar.
- El formato GGUF publicado es f16; la disponibilidad de cuantizaciones más pequeñas depende de que terceros las generen.
- Rendimiento aritmético bajo: 35,10 % en ArithMark-3.0, por lo que no es adecuado para cálculo numérico sin herramientas externas.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Meridian-MRM__Samarkand-253m
- Repositorio citado en la model card: https://huggingface.co/dragosMediv/Samarkand-253m
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- ArithMark (AxiomicLabs): https://github.com/AxiomicLabs/ArithMark
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
