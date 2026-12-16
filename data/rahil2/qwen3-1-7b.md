# Rahil2/Qwen3-1.7B

## Resumen

Qwen3-1.7B es un modelo de lenguaje causal denso de la familia Qwen3, desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a la réplica publicada por el usuario Rahil2 en Hugging Face, que apunta como modelo base a Qwen/Qwen3-1.7B-Base y conserva la licencia Apache 2.0 del original. Con 1.700 millones de parámetros (1.400 millones sin contar los embeddings) y una ventana de contexto de 32.768 tokens, está pensado para despliegue en entornos con recursos limitados sin renunciar a razonamiento, generación de código y soporte multilingüe.

Su rasgo diferencial es la capacidad de alternar entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro del mismo modelo mediante el parámetro `enable_thinking` de la plantilla de chat. Esto permite usar el modelo para tareas de lógica, matemáticas o programación con razonamiento explícito, o bien para diálogo general con menor latencia. La arquitectura es un transformer denso de 28 capas con atención GQA (16 cabezas de query y 8 de key/value), y el modelo se distribuye en formato safetensors para `transformers`, con soporte en vLLM, SGLang, Ollama, llama.cpp y LM Studio.

Es relevante ahora porque la familia Qwen3 cubre desde modelos de 1.7B hasta variantes MoE de gran tamaño, y esta versión pequeña permite ejecutar razonamiento de calidad en GPU de consumo o incluso en CPU con cuantización, algo crítico para prototipado y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, 28 capas, atención GQA (16 cabezas Q / 8 cabezas KV) |
| Parametros totales | 1,7B (1,4B sin embeddings; metadatos del Hub: 2.031.739.904) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No especificados en la información disponible; compatible con cuantización estándar en llama.cpp/Ollama (Q4, Q8, etc.) y con `torch_dtype="auto"` en transformers |
| Idiomas soportados | Más de 100 idiomas y dialectos según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) |

## Arquitectura y entrenamiento

Qwen3-1.7B es un transformer causal denso con 28 capas y atención con query/key-value agrupadas (GQA), lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa. El modelo pasó por dos fases: preentrenamiento y postentrenamiento (instrucción y alineación). La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni si se empleó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacada es el soporte nativo de conmutación entre modo thinking y non-thinking en un único modelo. En modo thinking, el modelo genera contenido de razonamiento delimitado por etiquetas think antes de la respuesta final; en modo non-thinking responde directamente. La model card recomienda parámetros de muestreo específicos para cada modo (por ejemplo, Temperature=0.6, TopP=0.95, TopK=20 y MinP=0 para thinking) y advierte de que, si aparecen repeticiones infinitas, se ajuste `presence_penalty` a 1.5. También se menciona soporte de decodificación con `max_new_tokens` de hasta 32.768.

## Capacidades

- Generación de texto y razonamiento lógico, matemáticas y código, con modo thinking opcional para tareas complejas.
- Modo non-thinking para diálogo general de baja latencia.
- Soporte de tool calling y function calling, integrable con herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso, orientadas a tareas complejas con herramientas.
- Multilingüe: más de 100 idiomas y dialectos, con buen rendimiento en instrucciones y traducción según la model card.
- Alineación con preferencias humanas: escritura creativa, role-playing y diálogos multi-turno.
- Compatibilidad con plantillas de chat (`apply_chat_template`) y parámetros de muestreo recomendados por modo.
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y responder en modo non-thinking para reducir latencia en producción.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite integrarlo en flujos que invocan linters, ejecutores de tests o APIs de repositorio, usando el modo thinking para depuración de errores complejos.
- Asistentes de razonamiento matemático en educación: el modo thinking genera pasos intermedios verificables, útil para explicar problemas de forma didáctica.
- Agentes autónomos ligeros: al caber en GPU de consumo, sirve para prototipar agentes con herramientas en local antes de escalar a modelos mayores.
- Traducción y procesamiento multilingüe en el borde: con más de 100 idiomas soportados y cuantización, puede desplegarse en dispositivos con recursos limitados para tareas de traducción y resumen.
- Generación de documentación técnica y resúmenes: la ventana de 32K permite procesar documentos largos completos sin trocear en exceso.
- Clasificación y extracción de información estructurada: mediante prompts de instrucción y salida controlada, útil para pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog, GitHub y documentación de Qwen3 para detalles de evaluación, pero no incluye tablas numéricas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,4-4 GB para los pesos, más caché KV para 32K tokens (que puede añadir varios GB según el batch).
- Con cuantización de 4 bits: alrededor de 1-1,5 GB de pesos, apto para GPU de consumo.
- GPU recomendadas: cabe en RTX 3060/4060 (8-12 GB) y superiores; en A100/H100 sobra capacidad y permite batches grandes.
- También puede ejecutarse en CPU con llama.cpp u Ollama, aunque con mayor latencia.
- Opciones de despliegue: vLLM (>=0.8.5, con `--enable-reasoning --reasoning-parser deepseek_r1`), SGLang (>=0.4.6.post1, con `--reasoning-parser qwen3`), Ollama, LM Studio, llama.cpp, MLX-LM y KTransformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B (esta ficha) | 1,7B | 32.768 | Apache 2.0 | Modo thinking/non-thinking, tool calling, 100+ idiomas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Generación anterior, sin modo thinking nativo |
| Llama 3.2 1B Instruct | 1,2B | 128K | Llama 3.2 Community License | Contexto mayor, licencia con restricciones comerciales |
| Gemma 3 1B | 1B | 32K | Gemma Terms of Use | Multilingüe, licencia con condiciones específicas |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos web, puede reflejar sesgos de género, cultura o idioma.
- Riesgo de alucinación: presente, especialmente en modo non-thinking y en tareas factuales sin verificación externa.
- Limitaciones de contexto: 32.768 tokens; superar ese límite requiere truncado o estrategias de chunking.
- Repeticiones: la model card advierte de posibles repeticiones infinitas si no se ajustan los parámetros de muestreo; recomienda `presence_penalty=1.5` en esos casos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original (Qwen/Qwen3-1.7B-Base) y la del repositorio replicado.
- Caveat de producción: esta ficha corresponde a una réplica publicada por un usuario (Rahil2) con 0 descargas y 0 likes; para producción se recomienda usar el repositorio oficial Qwen/Qwen3-1.7B.
- Requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/Rahil2/Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo oficial Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat: https://chat.qwen.ai/
- Paper (arXiv): https://arxiv.org/abs/2505.09388
- Licencia: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
