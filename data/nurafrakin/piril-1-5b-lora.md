# nurafrakin/Piril-1.5B-LoRA

## Resumen

Piril-1.5B-LoRA es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario nurafrakin sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador está orientado al idioma turco y se distribuye como pesos PEFT en formato safetensors, con un tamano de repositorio de 0,2 GB, lo que es coherente con un adaptador de rango bajo y no con un modelo completo. El entrenamiento se realizó durante 3 épocas con r=16, alpha=32 y aplicado a todas las capas lineales del transformer base.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible) y soporte multilingüe, incluyendo turco. El adaptador hereda por tanto la arquitectura, el tokenizador y las capacidades del base, y añade un ajuste fino específico para turco cuyo alcance exacto no está documentado en la model card del adaptador.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador pequeño, con licencia Apache 2.0 y un número muy bajo de descargas (27 en el momento de la consulta), sin métricas publicadas en su propia model card. El autor remite a la model card del modelo principal Piril-1.5B para el informe y las mediciones, de modo que cualquier evaluación de calidad debe hacerse contra ese repositorio o mediante pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (probablemente fp16/bf16); el base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad |
| Idiomas soportados | Turco (tr) segun la model card; el base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el base en safetensors |
| Rango LoRA | r=16, alpha=32 |
| Capas objetivo | Todas las capas lineales |
| Epocas de entrenamiento | 3 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA, es decir, el modelo base se cuantiza (habitualmente a 4 bits NF4) y se congelan sus pesos mientras se entrenan matrices de bajo rango A y B insertadas en las capas lineales. Con r=16 y alpha=32, el factor de escala alpha/r es 2, lo que amplifica la contribución del adaptador respecto a la configuración estándar alpha=r. Se aplica a todas las capas lineales, lo que incluye las proyecciones de atención (q, k, v, o) y las del MLP (gate, up, down) del transformer Qwen2.5.

No se especifican en la model card del adaptador el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO posterior ni la mezcla de datos en turco e inglés. El autor indica que el informe y las mediciones están en la model card del modelo principal Piril-1.5B, por lo que esos detalles deben consultarse allí. No hay innovaciones técnicas declaradas más allá del propio ajuste QLoRA.

## Capacidades

- Generación de texto en turco, heredando el tokenizador y el vocabulario multilingüe de Qwen2.5.
- Razonamiento y respuesta a instrucciones, ya que el base es un modelo Instruct con ajuste por preferencias.
- Generación de código y matemáticas a nivel de un modelo de 1.500 millones de parámetros; el adaptador no documenta mejoras específicas en estas áreas.
- Soporte de tool calling y function calling heredado del formato de chat de Qwen2.5-Instruct.
- Capacidad de conversación multi-turno dentro de la ventana de contexto del base (32.768 tokens).
- Capacidades multilingües del base (incluye inglés, chino y otras lenguas), aunque el ajuste del adaptador se declara solo en turco.
- No se documentan capacidades de visión, audio ni modo thinking en el adaptador.

## Casos de uso

- Atención al cliente en turco: el adaptador puede emplearse para respuestas conversacionales multi-turno en turco, apoyándose en la ventana de contexto del base para mantener el hilo de la conversación con historial largo.
- Clasificación y extracción de información en textos turcos: ajuste ligero sobre un modelo pequeño que cabe en GPU de consumo, útil para etiquetado de tickets, correos o reseñas.
- Generación de borradores de contenido en turco: redacción asistida de respuestas, descripciones de producto o publicaciones, con revisión humana dado el tamano del modelo.
- Prototipado rápido de asistentes en turco: al ser un adaptador de 0,2 GB, permite iterar sobre el base Qwen2.5-1.5B-Instruct sin reentrenar el modelo completo y con un coste de almacenamiento mínimo.
- Investigación sobre ajuste QLoRA en lenguas de recursos medios: sirve como caso de estudio reproducible de un adaptador r=16/alpha=32 sobre todas las capas lineales con 3 épocas.
- Despliegue en entornos con recursos limitados: combinado con el base cuantizado a 4 bits, puede ejecutarse en una GPU de consumo para tareas de generación de texto en turco con baja concurrencia.
- Filtrado y moderación de contenido en turco: como clasificador de segunda etapa sobre el base, aprovechando el bajo coste de inferencia de un modelo de 1.500 millones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del adaptador remite al repositorio del modelo principal Piril-1.5B para el informe y las mediciones, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para el adaptador: despreciable (0,2 GB en disco); el coste real lo determina el modelo base.
- Modelo base en fp16/bf16: aproximadamente 3 GB de VRAM para los pesos, más overhead de activaciones y caché KV.
- Modelo base cuantizado a 4 bits (QLoRA/AWQ/GPTQ): aproximadamente 1-1,5 GB de pesos, apto para GPU de consumo con 6-8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o A100/H100 para mayor throughput y concurrencia.
- Cabe en GPU de consumo: sí, tanto en fp16 (8 GB o más) como cuantizado (6 GB o más).
- Opciones de despliegue: transformers + peft para cargar el adaptador, vLLM y TGI para servir el base con el adaptador fusionado, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Piril-1.5B-LoRA | Adaptador sobre 1.500 M | 32.768 (base) | Apache 2.0 | Ajuste turco con QLoRA r=16; sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Apache 2.0 | Base sin ajuste específico en turco; referencia obligada |
| Qwen2.5-3B-Instruct | 3.000 M | 32.768 | Apache 2.0 | Mayor capacidad a coste de más VRAM; alternativa si el tamano de 1,5B es insuficiente |
| Llama-3.2-1B-Instruct | 1.200 M | 128.000 | Llama 3.2 Community License | Alternativa de tamano similar con contexto mayor, pero licencia no Apache |

No se dispone de datos de rendimiento comparativo del adaptador frente a estas alternativas.

## Limitaciones y advertencias

- No hay métricas publicadas en la model card del adaptador; la calidad real del ajuste en turco no está verificada de forma independiente y las 27 descargas indican una adopción muy baja.
- El adaptador depende del modelo base Qwen2.5-1.5B-Instruct; no es un modelo autónomo y requiere cargar ambos.
- Riesgo de alucinación propio de un modelo de 1.500 millones de parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- El alcance del ajuste en turco no está documentado (dataset, número de tokens, proporción de datos), lo que dificulta estimar su comportamiento fuera del dominio de entrenamiento.
- El factor alpha/r=2 puede producir una influencia del adaptador mayor de la habitual; conviene validar la estabilidad de las respuestas en producción.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base (Apache 2.0 en Qwen2.5-1.5B-Instruct).
- El repositorio no declara pipeline ni idiomas en los metadatos de Hugging Face, aunque la model card indica turco.
- No se documentan limitaciones específicas de sesgo; se heredan los sesgos del corpus de entrenamiento del base y del dataset de ajuste, no publicado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/nurafrakin/Piril-1.5B-LoRA
- Modelo principal Piril-1.5B: https://huggingface.co/nurafrakin/Piril-1.5B
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
