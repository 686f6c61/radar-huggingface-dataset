# RedHatAI/GLM-4.6-FP8-dynamic

## Resumen

GLM-4.6-FP8-dynamic es una versión cuantizada a FP8 del modelo GLM-4.6 desarrollado originalmente por Zhipu AI (zai-org). La cuantización la ha llevado a cabo el equipo de Red Hat AI (RedHatAI) utilizando LLM Compressor, una herramienta del ecosistema vLLM, y está publicada en formato compressed-tensors lista para servir con vLLM 0.11.0 o superior. El objetivo es reducir los requisitos de memoria del modelo original sin sacrificar de forma significativa la calidad de las respuestas.

Se trata de un transformer de tipo Mixture-of-Experts (arquitectura glm4_moe) con aproximadamente 356.800 millones de parámetros totales, lo que lo sitúa en la categoría de modelos de gran escala. La cuantización FP8 afecta únicamente a los pesos y activaciones de las capas lineales dentro de los bloques transformer, dejando intactas la cabeza de salida (lm_head) y otras componentes sensibles, lo que permite preservar buena parte del rendimiento del modelo original.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar un modelo de razonamiento de gran tamaño en infraestructura con GPUs modernas compatibles con FP8 (Hopper y posteriores), manteniendo métricas de recuperación cercanas al 95-100 % respecto a la versión FP8 de referencia en benchmarks como MMLU Pro, IFEVAL, AIME25, Math-500 y GPQA Diamond.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (glm4_moe) |
| Parametros totales | 356.785.898.816 (~356,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (los comandos de evaluación usan max_length=90000 y max_new_tokens=131072) |
| Tipos de cuantizacion | FP8 (pesos y activaciones, esquema FP8_DYNAMIC) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base GLM-4.6 emplea una arquitectura de tipo Mixture-of-Experts (MoE) identificada en el repositorio como glm4_moe, con alrededor de 356,8 mil millones de parámetros totales según los pesos publicados. La model card de esta versión cuantizada no detalla el número de expertos, los parámetros activos por token ni la composición del dataset de entrenamiento original, por lo que esos datos deben consultarse en la ficha de zai-org/GLM-4.6.

La innovación técnica principal de esta publicación es el proceso de cuantización: se aplica LLM Compressor con el modificador QuantizationModifier sobre los operadores lineales de los bloques transformer, usando el esquema FP8_DYNAMIC (cuantización de pesos y activaciones sin necesidad de dataset de calibración, pese a que el snippet menciona UltraChat como referencia de ejemplo), e ignorando explícitamente lm_head. El resultado se guarda en formato compressed-tensors, consumible directamente por vLLM. No se documenta en esta ficha si el modelo base usó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático y resolución de problemas de competición (evaluado en AIME25 y Math-500).
- Razonamiento científico y de nivel experto (evaluado en GPQA Diamond).
- Seguimiento de instrucciones complejas (evaluado en IFEVAL con resultados superiores al 92 %).
- Conocimiento general y de nivel profesional (evaluado en MMLU Pro).
- Soporte de plantilla de chat mediante apply_chat_template con roles system/user/assistant.
- Compatibilidad con servido OpenAI-compatible a través de vLLM.
- Capacidades de tool calling y agentes: no confirmadas explícitamente en la model card de esta versión cuantizada.
- Capacidades multimodales (visión, audio): no disponibles; la model card indica entrada y salida exclusivamente de texto.

## Casos de uso

- Razonamiento matemático asistido: el modelo obtiene un 90,40 % en Math-500 y un 93,33 % en AIME25, por lo que resulta adecuado para asistentes de resolución de problemas paso a paso en entornos educativos o de investigación.
- Evaluación de conocimiento experto: con un 77,78 % en GPQA Diamond, puede emplearse como apoyo en tareas de dominio científico-técnico donde se requiera razonamiento de nivel avanzado.
- Generación de respuestas con instrucciones estrictas: el 92,69 % en IFEVAL lo hace útil para pipelines donde el formato de salida y el cumplimiento de restricciones son críticos (por ejemplo, extracción estructurada o generación de informes con plantilla fija).
- Servicio de chat multi-turno en inglés y chino: desplegado con vLLM en modo OpenAI-compatible, puede atender aplicaciones conversacionales bilingües con contexto largo (los scripts de evaluación usan hasta 90.000 tokens de longitud de entrada).
- Backend de razonamiento para agentes: gracias a la ventana de contexto amplia observada en los comandos de evaluación y a la generación de hasta 131.072 tokens nuevos, puede sostener cadenas de razonamiento largas en pipelines agénticos.
- Despliegue en clústeres con GPUs Hopper: al estar cuantizado en FP8 y requerir vLLM >= 0.11.0, encaja en infraestructuras que ya explotan la aceleración FP8 nativa de H100/H200 para reducir el coste por token frente al modelo en BF16.
- Sustitución drop-in del modelo original en producción: al mantener la arquitectura y el tokenizador de GLM-4.6, puede reemplazar a la versión no cuantizada en despliegues vLLM existentes con menor huella de memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando la versión FP8 de referencia (zai-org/GLM-4.6-FP8) con esta versión dinámica:

| Categoria | Metrica | GLM-4.6-FP8 | GLM-4.6-FP8-dynamic | Recuperacion |
|---|---|---|---|---|
| Leaderboard | MMLU Pro | 50,65 % | 50,25 % | 99,21 % |
| Leaderboard | IFEVAL | 91,97 | 92,69 % | 100,78 % |
| Reasoning | AIME25 | 96,67 % | 93,33 % | 96,54 % |
| Reasoning | Math-500 (0-shot) | 88,80 % | 90,40 % | 101,80 % |
| Reasoning | GPQA Diamond (0-shot) | 81,82 % | 77,78 % | 95,06 % |

La recuperación se define como el cociente entre el rendimiento de esta versión y el de la referencia FP8. Los resultados se obtuvieron con lm-evaluation-harness y lighteval, con temperature=1.0, top_p=0.95 y generación de hasta 64.000-131.072 tokens según la tarea.

## Requisitos de hardware

- VRAM estimada: con pesos FP8, el modelo ronda los ~357 GB solo en pesos, más overhead de activaciones y caché KV. No cabe en una única GPU de consumo.
- GPU recomendadas: H100/H200 (80-141 GB) en configuraciones multi-GPU; el ejemplo oficial usa tensor_parallel_size=4, lo que sugiere un mínimo de 4 GPUs de 80 GB para un despliegue cómodo.
- GPUs de consumo: no es viable en RTX 4090 (24 GB) ni en configuraciones de una sola GPU consumer; requeriría sharding extremo y no está soportado de forma práctica por el formato compressed-tensors FP8.
- Opciones de despliegue: vLLM >= 0.11.0 (soporte nativo de compressed-tensors y FP8). llama.cpp, Ollama y TGI no están documentados para este formato en la información disponible.
- Latencia y throughput: no disponibles en la model card; dependen del número de GPUs, del tensor parallelism y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-4.6-FP8-dynamic | ~356,8 B (MoE) | no disponible | FP8 dynamic | no disponible | Hugging Face (vLLM) |
| zai-org/GLM-4.6-FP8 | ~356,8 B (MoE) | no disponible | FP8 | no disponible | Hugging Face |
| zai-org/GLM-4.6 (base) | ~356,8 B (MoE) | no disponible | BF16 | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño similar de otras familias), por lo que la comparativa se limita a las variantes del propio GLM-4.6.

## Limitaciones y advertencias

- Idiomas: la model card declara explícitamente que el uso fuera de inglés (y chino, según los tags) está fuera de alcance; el rendimiento en castellano no está evaluado.
- Licencia: no disponible en la información proporcionada; es imprescindible verificar los términos de zai-org/GLM-4.6 antes de un uso comercial.
- Cuantización: aunque la recuperación es alta en la mayoría de benchmarks, GPQA Diamond cae al 95,06 % y AIME25 al 96,54 %, lo que implica una pérdida medible en tareas de razonamiento complejo.
- Alucinación: no se documentan tasas de alucinación ni evaluaciones de veracidad; como todo LLM de gran escala, puede generar contenido plausible pero incorrecto.
- Formato: al estar en compressed-tensors FP8, no es directamente compatible con runtimes que no soporten este formato (llama.cpp, Ollama, TGI), lo que limita las opciones de despliegue.
- Hardware: requiere GPUs con soporte FP8 (Hopper o superior) y múltiples dispositivos; no es apto para entornos con GPUs consumer.
- Uso legal: la model card excluye explícitamente cualquier uso que viole leyes aplicables, incluidas las de cumplimiento comercial (trade compliance).
- Contexto: la longitud máxima de contexto no se declara en la ficha; los scripts de evaluación usan max_length=90000, pero no se confirma como límite oficial del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-4.6-FP8-dynamic
- Modelo base: https://huggingface.co/zai-org/GLM-4.6
- LLM Compressor (repositorio): https://github.com/vllm-project/llm-compressor
- Ejemplo de cuantización FP8 en LLM Compressor: https://github.com/vllm-project/llm-compressor/blob/main/examples/quantization_w4a4_fp4/llama3_example.py
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness (fork de Neural Magic): https://github.com/neuralmagic/lm-evaluation-harness
- lighteval (fork de Neural Magic): https://github.com/neuralmagic/lighteval
