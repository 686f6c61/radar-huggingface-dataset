# stardust-eques/llmjp42-pharma2b-ta-w0p7

## Resumen

`llmjp42-pharma2b-ta-w0p7` es un modelo experimental de tipo merge obtenido mediante task arithmetic con un peso de 0,7 a partir de tres modelos de la familia LLM-jp: `llm-jp/llm-jp-4-8b-base`, `llm-jp/llm-jp-4.2-8b-thinking` y el checkpoint de continuación de preentrenamiento en dominio farmacéutico `stardust-eques/llmjp4-pharma2b-hf`. Lo publica el usuario `stardust-eques` en Hugging Face como artefacto de investigación orientado a razonamiento farmacéutico y SFT posterior.

El objetivo declarado es combinar un backbone base de 8,59 mil millones de parámetros, la capacidad de razonamiento en modo pensamiento del modelo activado por etiquetas think y el dominio farmacéutico del checkpoint CPT, sin volver a entrenar. El autor advierte explícitamente de que no ha sido evaluado para uso clínico ni realiza ninguna afirmación de rendimiento clínico.

Es relevante como ejemplo reproducible de merge con versiones inmutables de los checkpoints fuente, parámetros documentados en JSON y conservación de tokenizer, plantilla de chat y configuración de generación del modelo de pensamiento. No obstante, la ausencia de resultados de benchmarks y de licencia explícita limita su uso fuera de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`, familia LLM-jp-4; detalles de capas y disposición de atención no disponibles) |
| Parametros totales | 8.590.200.832 (8,59 B) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se almacenan en BF16 y el merge se calculó en FP32. El repo usa safetensors, por lo que cualquier cuantización GGUF/AWQ requeriría conversión posterior |
| Idiomas soportados | No disponible en la ficha; el modelo base es de LLM-jp (orientación a japonés), con cobertura multilingüe no especificada |
| Licencia | No disponible en los metadatos de la ficha; el autor remite a las licencias de los modelos upstream |
| Formato de pesos | safetensors (biblioteca transformers) |
| Tamaño del repositorio | 17,2 GB |
| Método de fusión | Task arithmetic, peso 0,7, densidad de pensamiento 1,0, densidad CPT 1,0, sin normalización |
| Versión de revisión de los modelos fuente | Fijadas por commit hash (ver enlaces) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es el resultado de una fusión por task arithmetic entre tres checkpoints. Se toma como base `llm-jp/llm-jp-4-8b-base` (8,59 B parámetros, tag `llama`), se le suma el delta de razonamiento de `llm-jp/llm-jp-4.2-8b-thinking` con un coeficiente de 0,7 y se incorpora el delta de continuación de preentrenamiento farmacéutico de `stardust-eques/llmjp4-pharma2b-hf`. La model card indica que el cálculo de la fusión se realizó en FP32 y el almacenamiento final en BF16, y que la variante "protect" aplica el delta completo de pensamiento antes del consenso de signos (TIES) desactivando la normalización.

La operación se hizo con `mergekit` y los parámetros están documentados en JSON (`task_arithmetic`, `weight: 0.7`, `thinking_density: 1.0`, `cpt_density: 1.0`, `normalize: false`). Se conservan el tokenizer original, la plantilla de chat, los ficheros Python personalizados y la configuración de generación del modelo de pensamiento, de modo que la salida puede incluir etiquetas think. El autor advierte de que asumir un checkpoint común para los tres modelos fuente es una hipótesis: dimensiones tensoriales iguales no prueban ancestros compartidos, lo que introduce incertidumbre sobre la fiabilidad del merge. No se proporciona información sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en el dominio farmacéutico, heredada del checkpoint CPT.
- Razonamiento en modo pensamiento mediante etiquetas think, heredado de `llm-jp-4.2-8b-thinking`.
- Contexto de chat multi-turno con la plantilla de diálogo original del modelo de pensamiento.
- Capacidad multilingüe no especificada; la familia LLM-jp está orientada primariamente a japonés.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo pensamiento podría habilitarlo, pero no hay evaluación que lo respalde.
- Capacidades multimodales (visión, audio): no disponibles.
- Compatibilidad con Text Generation Inference y endpoints compatible según los tags del repositorio.

## Casos de uso

- Investigación en fusión de modelos: servir como referencia reproducible de task arithmetic sobre la familia LLM-jp, con parámetros y revisión de origen documentados, para experimentos de ablación con distintas densidades de pensamiento y CPT.
- Pre-entrenamiento y SFT posterior en dominio farmacéutico: usar el checkpoint como punto de partida adicional o como teacher para generar datos sintéticos de entrenamiento antes de un ajuste supervisado.
- Prototipado de asistentes de consulta farmacéutica interna: en entornos de laboratorio, generar explicaciones sobre conceptos de farmacología, farmacocinética y farmacovigilancia, siempre con revisión humana y sin uso clínico.
- Generación de documentación regulatoria auxiliar (borradores de fichas técnicas, resúmenes de estudios): con revisión obligatoria, aprovechando la combinación de conocimiento de dominio y modo pensamiento para estructurar argumentaciones.
- Análisis exploratorio de corpus japoneses de farmacia: el modelo base es de LLM-jp, por lo que es un candidato para tareas en japonés antes de validarlo con benchmarks propios; el soporte real de japonés en la fusión no está verificado.
- Integración con tool calling en pipelines internos de extracción de información: la model card menciona compatibilidad con TGI y endpoints, pero no documenta function calling, así que el uso requeriría evaluación previa de esa capacidad.
- Base para experimentos de destilación: por su tamaño de 8,59 B y formato safetensors, puede destilarse a modelos más pequeños en el dominio farmacéutico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo no ha sido evaluado para uso clínico.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~17 GB de pesos más activaciones y KV cache, aproximadamente 18-22 GB según longitud de contexto, por lo que encaja en GPUs de 24 GB.
- VRAM estimada en cuantización FP8 o INT8: ~9-10 GB de pesos; en INT4 (.gguf Q4_K_M) alrededor de 5-6 GB, si se convierte el checkpoint.
- GPUs recomendadas: NVIDIA A100 40/80 GB o H100 para servirlo con TGI o vLLM con contexto largo; L40S o RTX 6000 Ada (48 GB) como alternativa.
- GPUs de consumo: RTX 4090 (24 GB) puede ejecutarlo en BF16 para contextos cortos; RTX 3090 o 4080 (16-24 GB) requieren cuantización INT8/INT4.
- Opciones de despliegue: transformers y Text Generation Inference están soportados por los tags del repositorio; vLLM, llama.cpp y Ollama no están documentados e implicarían conversión a formatos adicionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Relacion |
|---|---|---|---|---|---|
| stardust-eques/llmjp42-pharma2b-ta-w0p7 | 8,59 B | No disponible | Fusión farmacéutica + pensamiento (LLM-jp) | No disponible | Este modelo |
| llm-jp/llm-jp-4-8b-base | ~8,59 B | No disponible | Base japonés multilingüe | Licencia LLM-jp (consultar upstream) | Uno de los modelos fuente |
| llm-jp/llm-jp-4.2-8b-thinking | ~8,59 B | No disponible | Razonamiento con etiquetas think | Licencia LLM-jp (consultar upstream) | Modelo fuente del delta de pensamiento |
| stardust-eques/llmjp4-pharma2b-hf | No disponible | No disponible | CPT en dominio farmacéutico | No disponible | Modelo fuente del delta CPT |

No hay modelos comparables de otra familia con métricas verificadas en la información disponible.

## Limitaciones y advertencias

- No evaluado para uso clínico; el propio autor indica que no hay ninguna afirmación de rendimiento clínico, por lo que no debe usarse en decisiones de salud.
- Riesgo de alucinación en contenido farmacéutico: el merge no incluye garantías de veracidad y no se han publicado métricas de exactitud en dominio.
- La fusión asume un checkpoint común entre modelos fuente con dimensiones tensoriales iguales, hipótesis que no está probada; esto puede degradar el modelo respecto a sus fuentes.
- La variable "protect" descrita en la model card corresponde a un consenso experimental de signos con normalización desactivada, sin evaluación documentada.
- Licencia no disponible en la ficha; el uso comercial exige revisar las licencias de LLM-jp-4 y de los checkpoints propios del autor.
- Idiomas no declarados: el soporte de japonés y de otros idiomas tras el merge no está verificado.
- Longitud de contexto no documentada; el uso con ventanas largas requiere medición propia.
- Con estado de descargas y likes 0, el repositorio no cuenta con validación comunitaria ni terceros que hayan reproducido resultados.
- El modelo conserva ficheros Python personalizados y configuración de generación del upstream, lo que implica ejecutar código de confianza al cargarlo con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/stardust-eques/llmjp42-pharma2b-ta-w0p7
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-base (revisión `eb7a6efc0e28d180ad1efb26a399f340042f51eb`)
- Modelo de pensamiento: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking (revisión `505077473272386be3de44eea539cb3fbda72dc3`)
- Checkpoint CPT farmacéutico: https://huggingface.co/stardust-eques/llmjp4-pharma2b-hf (revisión `dc49bd9a04f127ca501c1edb1da131aa65176152`)
- Mergekit: https://github.com/arcee-ai/mergekit
