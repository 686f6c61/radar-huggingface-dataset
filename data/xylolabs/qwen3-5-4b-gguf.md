# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-GGUF es una cuantización en formato GGUF del modelo Qwen3.5-4B de Alibaba Qwen, publicada por Xylolabs para su uso con llama.cpp y otros motores compatibles. El modelo base cuenta con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y está orientado a generación de texto conversacional. Esta distribución concreta ofrece una única cuantización Q4_K_M de 2,910 GB, junto con un fichero imatrix de 3,13 MB, lo que la hace adecuada para equipos con recursos limitados.

La relevancia de esta ficha radica en que el ecosistema de cuantizaciones GGUF es el principal vehículo para ejecutar modelos en hardware de consumo, y la calidad de la cuantización varía notablemente entre autores. El repositorio incluye una tabla comparativa de precisión (KL y top-1 frente a BF16 sobre WikiText-2, chat y texto reservado) que permite evaluar la fidelidad de esta cuantización frente a alternativas de Unsloth, bartowski, AtomicChat, SoAIHQ, ggml-org, llama.cpp y lmstudio-community.

El modelo se distribuye bajo licencia Apache 2.0, declara soporte para inglés y coreano, y excluye el módulo de predicción multi-token del modelo original. Con 899 descargas y sin likes en el momento de la consulta, es una publicación reciente (creada en noviembre de 2026) y de nicho dentro del ecosistema de cuantizaciones de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; detalles de atención no disponibles) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada); fichero imatrix asociado |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero principal Qwen3.5-4B-Q4_K_M.gguf de 2,910 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen3.5-4B en la documentación proporcionada: no se especifica si emplea atención lineal, decodificación especulativa, mezcla de expertos u otras innovaciones. Lo que sí se indica es que el fichero GGUF excluye el módulo de predicción multi-token (multi-token prediction) presente en el modelo original, por lo que la inferencia con llama.cpp no se beneficia de esa capacidad.

Respecto al proceso de cuantización, el autor documenta el uso de una matriz de importancia (imatrix) para guiar la cuantización Q4_K_M, un técnica que asigna distinto número de bits según la relevancia de cada peso y suele mejorar la fidelidad frente a cuantizaciones uniformes del mismo tamaño. No se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni si se aplicaron técnicas de alineación específicas.

## Capacidades

- Generación de texto conversacional en inglés y coreano, según los idiomas declarados en la model card.
- Inferencia local mediante llama.cpp y motores compatibles con GGUF (Ollama, LM Studio, entre otros).
- Compatibilidad con plantillas de chat Jinja mediante el flag `--jinja` en llama-cli.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking mode) en la información disponible.
- No se especifican capacidades especiales adicionales más allá de la generación de texto.

## Casos de uso

- Asistente conversacional local en equipos de consumo: con 2,910 GB en Q4_K_M, el modelo cabe en GPUs con 4-6 GB de VRAM y permite desplegar un chatbot en inglés o coreano sin conexión a servicios en la nube.
- Prototipado rápido de aplicaciones de texto: la integración con llama.cpp y el flag `--jinja` facilitan probar plantillas de chat y flujos conversacionales antes de escalar a modelos mayores.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del dispositivo, lo que resulta adecuado para borradores internos o procesamiento de documentos sensibles.
- Evaluación comparativa de cuantizaciones: la tabla de precisión incluida (KL y top-1 frente a BF16) permite al desarrollador decidir si Q4_K_M es suficiente para su tarea o si necesita una cuantización mayor de otro autor.
- Despliegue en dispositivos con recursos muy limitados: el tamaño reducido del fichero permite ejecutarlo en mini-PCs, portátiles sin GPU dedicada o incluso en CPU mediante llama.cpp.
- Filtrado y clasificación de texto ligera: para tareas de etiquetado o resumen de documentos cortos en inglés o coreano donde no se requiere un modelo de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente proporciona métricas de fidelidad de la cuantización frente a BF16 sobre WikiText-2, chat y texto reservado, expresadas como divergencia KL y precisión top-1. Los datos de esta cuantización concreta (Q4_K_M, 2,910 GB) son:

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL | 0,009382 | 0,008959 | 0,010765 |
| top-1 | 95,235% | 95,451% | 95,088% |

A modo de referencia, la cuantización Q8_0 de Unsloth (4,482 GB) alcanza un KL de 0,001947 y un top-1 de 98,319% en WikiText-2, mientras que la Q4_K_M de Unsloth (2,741 GB) obtiene un KL de 0,020122 y un top-1 de 93,127%. La Q4_K_M de este repositorio se sitúa, por tanto, en un punto intermedio de fidelidad entre ambas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para el fichero Q4_K_M de 2,910 GB, más el espacio para el contexto KV cache (variable según longitud de contexto y número de capas).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutarlo con holgura. También funciona en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas actuales con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (versión indicada en la model card o superior), Ollama, LM Studio y otros motores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-GGUF (esta ficha) | 4,2 B | no disponible | Q4_K_M (2,910 GB) | Apache 2.0 | Hugging Face |
| Unsloth Qwen3.5-4B GGUF | 4,2 B | no disponible | UD-Q8_K_XL, Q4_K_M, etc. | Apache 2.0 | Hugging Face |
| bartowski Qwen3.5-4B GGUF | 4,2 B | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M, etc. | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4,2 B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de cuantización del mismo modelo base, ya que no se dispone de información sobre modelos alternativos de otros desarrolladores con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo se publica una cuantización Q4_K_M; no hay opciones de mayor precisión (Q8_0, Q6_K) ni de menor tamaño (Q3, Q2) en este repositorio, lo que limita la elección según el hardware.
- El módulo de predicción multi-token del modelo original está excluido del fichero GGUF, por lo que no se aprovechan sus posibles ventajas de velocidad.
- Idiomas declarados únicamente inglés y coreano; el rendimiento en castellano u otros idiomas no está documentado y podría ser deficiente.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de 4 B de parámetros; no hay datos específicos sobre tasas de alucinación en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-4B y las dependencias de llama.cpp.
- La cuantización Q4_K_M introduce una pérdida de fidelidad medible (KL de 0,009382 y top-1 de 95,235% en WikiText-2 frente a BF16), aceptable para muchas tareas pero no para aplicaciones que requieran máxima precisión numérica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/LICENSE
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
