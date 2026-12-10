# Pavithra-246/Pavithra-246_Nepali

## Resumen

Pavithra-246_Nepali es un modelo de pesos abiertos publicado en Hugging Face por el usuario Pavithra-246 bajo licencia CC-BY-4.0. El repositorio contiene únicamente los pesos en formato safetensors (5,2 GB) y una model card reducida a la declaración de licencia, sin información sobre arquitectura, datos de entrenamiento, idiomas o uso previsto. El nombre sugiere un modelo orientado al nepalí, pero esta circunstancia no está confirmada en la documentación disponible.

El recuento real de parámetros a partir de los tensores es de 336.068.290, lo que sitúa al modelo en la franja de los 300-350 millones de parámetros, un tamaño típico de modelos pequeños para tareas de generación de texto o ajuste fino específico de dominio. No se dispone de información sobre la longitud de contexto, la composición del dataset ni el proceso de alineación.

La relevancia de esta ficha es limitada y fundamentalmente descriptiva: se trata de un modelo sin descargas ni interacciones en el momento de la consulta, con documentación prácticamente inexistente. Cualquier evaluación rigurosa exige inspeccionar los pesos, el tokenizador y ejecutar pruebas propias antes de considerarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 336.068.290 |
| Parametros activos | no aplica (no hay indicios de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible (el nombre sugiere nepalí, sin confirmar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El recuento de parámetros (336.068.290) es compatible con un transformer decoder-only de escala pequeña, pero no hay confirmación documental ni detalles sobre número de capas, dimensión oculta, cabezas de atención o tipo de tokenizador.

Tampoco se documentan los datos de entrenamiento: no consta el número de tokens, la composición del corpus, la proporción de texto en nepalí frente a otros idiomas, ni si se aplicaron técnicas de ajuste supervisado, RLHF o DPO. No se describen innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto autoregresiva: capacidad esperable por el formato de pesos, no verificada en la documentación.
- Idiomas: no disponible; el nombre del repositorio apunta al nepalí, pero no hay evidencia en la model card.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multimodales (visión, audio): no disponible; el repositorio solo contiene pesos de lenguaje.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Experimentación académica con modelos pequeños en nepalí: serviría como punto de partida para evaluar calidad lingüística en este idioma, siempre que se validen previamente los pesos y el tokenizador.
- Ajuste fino específico de dominio: con 336 millones de parámetros, el modelo puede adaptarse con LoRA en una única GPU consumer para tareas acotadas como clasificación de texto o extracción de entidades.
- Prototipado rápido de asistentes conversacionales de bajo coste: su tamaño permite desplegarlo en CPU o en GPUs modestas para pruebas de concepto, no para producción sin evaluación previa.
- Generación de texto en entornos con recursos limitados: cuantizado a 8 o 4 bits podría ejecutarse en hardware de gama baja, aunque la calidad resulta incierta sin benchmarks.
- Investigación sobre sesgos lingüísticos: útil como caso de estudio de modelos de bajos recursos y su comportamiento en idiomas minoritarios.
- Base para comparativas de eficiencia: su reducido tamaño permite medir latencia y throughput en distintos backends (llama.cpp, ONNX Runtime) como referencia de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 0,7 GB para los pesos (336 M de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en int8: alrededor de 0,35 GB; en int4, en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también cabe en GPUs de gama de entrada e incluso en CPU.
- Despliegue: al publicarse solo en safetensors, requiere conversión previa a GGUF para llama.cpp u Ollama, o carga directa con Transformers, vLLM o TGI (compatibilidad no verificada).
- Latencia y throughput: no disponibles; dependen de la arquitectura y del backend, que no están documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pavithra-246_Nepali | 336 M | no disponible | CC-BY-4.0 | Hugging Face, sin descargas |
| SmolLM2-360M (HuggingFace) | 362 M | 8.192 tokens (referencia pública) | Apache-2.0 | Ampliamente adoptado |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (referencia pública) | Apache-2.0 | Ampliamente adoptado |

La comparación se limita a escala de parámetros y licencia, ya que no existen datos de rendimiento del modelo analizado. Los modelos de referencia cuentan con documentación completa y benchmarks publicados, a diferencia de Pavithra-246_Nepali.

## Limitaciones y advertencias

- Documentación inexistente: la model card solo declara la licencia, lo que impide conocer el uso previsto, los datos de entrenamiento y las limitaciones declaradas por el autor.
- Riesgo elevado de alucinación y comportamiento impredecible: sin información sobre alineación ni evaluación, no hay garantías de calidad.
- Idiomas no confirmados: el nombre sugiere nepalí, pero no se especifica cobertura multilingüe ni calidad por idioma.
- Contexto desconocido: se desconoce la ventana máxima, lo que impide planificar aplicaciones con documentos largos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no exime de verificar la procedencia de los datos de entrenamiento, que no se documenta.
- Sin tracción comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que los fallos estén detectados.
- Repositorio de 5,2 GB para 336 M de parámetros: el tamaño sugiere posibles pesos en fp32 o artefactos adicionales; conviene inspeccionar el contenido antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Pavithra-246/Pavithra-246_Nepali
