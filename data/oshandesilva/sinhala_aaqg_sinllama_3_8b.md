# OshanDeSilva/sinhala_aaqg_sinllama_3_8b

## Resumen

OshanDeSilva/sinhala_aaqg_sinllama_3_8b es un adaptador LoRA (PEFT) ajustado mediante SFT sobre el modelo base SAWithanage/SinLlama-Llama-3-8B-Merged, una variante de Llama 3 de 8.000 millones de parámetros adaptada al sinhala. El nombre del repositorio sugiere que el ajuste se orienta a tareas de "aaqg" (generación automática de preguntas y respuestas, del inglés *automatic answer/question generation*) en sinhala, aunque la model card no detalla la tarea exacta.

El modelo se distribuye como adaptador PEFT en formato safetensors (tamaño del repositorio: 0,1 GB), lo que implica que debe cargarse junto al modelo base de 8B. Es relevante para la comunidad de PLN de bajos recursos porque combina una arquitectura Llama 3 consolidada con datos y ajuste específicos para sinhala, un idioma con cobertura limitada en los modelos multilingües generalistas.

El acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. No se dispone de información sobre licencia, idiomas declarados, benchmarks ni detalles de entrenamiento más allá de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B), ajustado con LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3 8B soporta 8.192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles en la model card; el nombre indica sinhala |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | SAWithanage/SinLlama-Llama-3-8B-Merged |
| Libreria | peft |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre SinLlama-Llama-3-8B-Merged, que a su vez deriva de Llama 3 8B. La arquitectura subyacente es un transformer decoder-only con atención por grupos de consultas (GQA) y tokenizador de Llama 3, aunque la model card no proporciona detalles específicos sobre la configuración.

Las etiquetas del repositorio indican un ajuste supervisado (SFT) mediante la librería TRL, con adaptadores LoRA entrenados con PEFT. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El nombre "sinhala_aaqg" sugiere un dataset de generación de preguntas y respuestas en sinhala, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto en sinhala (inferido del nombre y del modelo base SinLlama).
- Ajuste orientado a tareas de pregunta-respuesta o generación de preguntas y respuestas (inferido del sufijo "aaqg", no confirmado).
- Capacidades heredadas del modelo base Llama 3 8B: razonamiento, código y matemáticas, aunque el ajuste LoRA puede degradarlas parcialmente.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo base Llama 3 es multilingüe, pero el ajuste se centra en sinhala.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Generación automática de preguntas y respuestas en sinhala: el adaptador puede emplearse para crear pares pregunta-respuesta a partir de pasajes, útil para construir datasets de evaluación o material educativo en sinhala.
- Sistemas de tutoría y educación: dado su ajuste a tareas de QA, puede generar preguntas de comprensión lectora sobre textos en sinhala para plataformas de aprendizaje.
- Construcción de datasets de PLN de bajos recursos: el modelo puede servir para aumentar datos anotados en sinhala mediante generación supervisada de QA.
- Chatbots de atención al ciudadano en sinhala: el modelo base Llama 3 8B permite conversaciones multi-turno; el ajuste LoRA añade competencia en sinhala, aunque no hay datos de evaluación que lo confirmen.
- Evaluación de modelos SinLlama: como adaptador ligero (0,1 GB) sobre un modelo base ya adaptado al sinhala, es útil para experimentar con ajuste fino adicional sin reentrenar el modelo completo.
- Investigación en ajuste eficiente de parámetros (PEFT): el repositorio sirve como ejemplo reproducible de SFT con LoRA sobre un modelo de 8B para un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base SinLlama-Llama-3-8B-Merged (8B parámetros) requiere aproximadamente 16 GB de VRAM en FP16/BF16 para inferencia.
- Con cuantización de 8 bits: ~8-9 GB de VRAM; con 4 bits (GPTQ/AWQ/GGUF Q4): ~5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S para producción en FP16; RTX 4090 (24 GB) para FP16 con margen; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16; en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) solo con cuantización de 4 bits.
- Opciones de despliegue: el adaptador PEFT se carga con transformers + peft; para servir en producción puede fusionarse con el modelo base y desplegarse con vLLM, TGI o llama.cpp (tras conversión a GGUF). Ollama es posible si se publica una versión GGUF fusionada, no disponible en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OshanDeSilva/sinhala_aaqg_sinllama_3_8b | 8B (base) + LoRA | No disponible | No disponible | Gated | Adaptador LoRA sobre SinLlama-Llama-3-8B-Merged |
| SAWithanage/SinLlama-Llama-3-8B-Merged | 8B | No disponible | No disponible | Público (según el ID) | Modelo base sobre el que se aplica el adaptador |
| Llama 3 8B (Meta) | 8B | 8.192 tokens | Llama 3 Community License | Público | Modelo generalista multilingüe; cobertura limitada en sinhala |
| Otros modelos específicos de sinhala | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Llama 3 y de un ajuste sobre datos en sinhala, puede heredar sesgos del modelo base y del dataset de SFT, pero no hay documentación al respecto.
- Riesgo de alucinación: presente, como en todos los modelos generativos de 8B; no hay evaluación específica en sinhala.
- Limitaciones de contexto o idioma: la model card no declara idiomas ni longitud de contexto; el ajuste LoRA puede degradar el rendimiento en inglés u otros idiomas respecto al modelo base.
- Restricciones de licencia: la licencia no está disponible en el repositorio; además, el acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar. El uso comercial queda sujeto a la licencia del modelo base (Llama 3 Community License) y a las condiciones del repositorio, que no se detallan.
- Caveats para producción: el adaptador requiere cargar el modelo base SinLlama-Llama-3-8B-Merged; no es un modelo autónomo. No hay benchmarks, ni ficha de datos, ni documentación de entrenamiento, lo que dificulta evaluar su calidad antes de desplegarlo. El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OshanDeSilva/sinhala_aaqg_sinllama_3_8b
- Modelo base: https://huggingface.co/SAWithanage/SinLlama-Llama-3-8B-Merged
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
