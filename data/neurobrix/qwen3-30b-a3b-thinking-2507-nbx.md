# Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx

## Resumen

Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx es una adaptacion del modelo Qwen3-30B-A3B-Thinking-2507 publicada por Neurobrix bajo la libreria propietaria `neurobrix`, orientada a inferencia local con kernels Triton. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de Qwen con 30 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, disenado para tareas de razonamiento con modo "thinking" (etiquetas think en la model card del base).

La version `-nbx` no cambia la arquitectura ni los pesos de forma sustancial: es un empaquetado/reformateo para el runtime Neurobrix, con el tag `triton` y `local-inference`. Su relevancia radica en que permite ejecutar un MoE de 30B con solo ~3B activos en hardware local, reduciendo el coste de inferencia frente a un denso equivalente, y en que el repositorio ocupa 61.2 GB, lo que sugiere pesos en precision alta (bf16/fp16) y no cuantizados en el propio repo.

El acceso es restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones del autor antes de descargar. La licencia declarada es Apache 2.0, heredada del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, derivada de Qwen3-30B-A3B-Thinking-2507 |
| Parametros totales | 30B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria `neurobrix`; tamano del repo 61.2 GB) |
| Libreria / runtime | neurobrix |
| Modelo base | Qwen/Qwen3-30B-A3B-Thinking-2507 |
| Acceso | Restringido (gated) |
| Descargas / likes | 860 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-11-13 / 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-30B-A3B-Thinking-2507: un transformer con capas Mixture-of-Experts en las que se activan aproximadamente 3 000 millones de parametros por token de un total de 30 000 millones. El sufijo "Thinking" indica que el modelo base esta entrenado para emitir razonamiento explicito mediante etiquetas think antes de la respuesta final, lo que incrementa el consumo de tokens de salida a cambio de mejor rendimiento en tareas de razonamiento y matematicas.

El reempaquetado `-nbx` de Neurobrix no documenta un proceso de entrenamiento adicional en la informacion disponible; los tags indican `base_model:finetune`, pero no se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en esta version. La unica innovacion tecnica declarada es la integracion con kernels Triton para inferencia local a traves de la libreria `neurobrix`. No se dispone de informacion sobre tecnicas como decodificacion especulativa o atencion lineal en esta variante.

## Capacidades

- Generacion de texto en modo razonamiento con etiquetas think (heredado del modelo base Thinking).
- Razonamiento multi-paso y resolucion de problemas complejos.
- Generacion de codigo y matematicas (capacidades tipicas del base Qwen3-30B-A3B-Thinking-2507).
- Inferencia local optimizada mediante kernels Triton a traves del runtime `neurobrix`.
- Soporte multilingue: no confirmado en la informacion disponible para esta variante.
- Tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes: no confirmado en la informacion disponible para esta variante.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento local en estacion de trabajo: el modelo activa solo ~3B parametros por token, lo que permite ejecutar un MoE de 30B en GPU consumer con cuantizacion, usando el runtime Neurobrix con kernels Triton para reducir latencia.
- Asistente de codigo autoalojado: aprovecha el modo thinking del base para depuracion y explicacion de codigo en entornos sin conexion a APIs externas, con la ventaja de que los datos no salen de la organizacion.
- Resolucion de problemas matematicos y logicos: el entrenamiento Thinking del base esta orientado a tareas de razonamiento con pasos intermedios, adecuado para validacion de pipelines de calculo o generacion de pruebas.
- Prototipado de agentes con razonamiento: la ventana de contexto y el soporte de tool calling deben verificarse contra el modelo base, pero el empaquetado permite integrarlo en flujos multi-paso locales.
- Investigacion en eficiencia de inferencia: el tag `triton` y la libreria `neurobrix` lo convierten en un banco de pruebas para comparar kernels Triton frente a vLLM o llama.cpp en un MoE 30B-A3B.
- Despliegue en entornos con requisitos de privacidad: al ser pesos descargables (previa aceptacion gated) y licencia Apache 2.0, puede usarse en infraestructura propia sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repo de 61.2 GB en precision alta permite generar versiones cuantizadas propias y medir el impacto en calidad y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante `-nbx`. El modelo base Qwen/Qwen3-30B-A3B-Thinking-2507 cuenta con benchmarks publicados por Qwen, pero no se incluyen en la informacion proporcionada y no se reproducen aqui para no inventar cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo de 61.2 GB sugiere pesos en bf16/fp16, lo que requeriria del orden de 60 GB de VRAM sin cuantizar (estimacion basada en el tamano del repo, no en documentacion del autor).
- Con cuantizacion a 8 bits, un MoE de 30B suele requerir ~30-32 GB; a 4 bits, ~16-18 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles en la informacion; por tamano, encajan A100 80GB, H100 80GB o varias RTX 4090 en configuracion multi-GPU sin cuantizar.
- GPU consumer: viable en RTX 4090 (24 GB) solo con cuantizacion agresiva (4 bits) y posible offload; no confirmado.
- Opciones de despliegue: libreria `neurobrix` con kernels Triton (runtime nativo del repo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx | 30B totales / ~3B activos | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (base) | 30B totales / ~3B activos | no disponible en esta ficha | Apache 2.0 | Publico en Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras alternativas en la informacion proporcionada. La diferencia practica entre el `-nbx` y el base es el empaquetado para el runtime Neurobrix con Triton; el rendimiento numerico de ambos no esta documentado aqui.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; esto puede bloquear automatizaciones y CI.
- Dependencia de una libreria propietaria (`neurobrix`): no se documenta compatibilidad con runtimes estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el modo thinking del base no elimina este riesgo y ademas aumenta el consumo de tokens.
- Idiomas soportados no confirmados para esta variante; no asumir cobertura multilingue sin verificar contra el modelo base.
- Longitud de contexto no disponible: no planificar casos de uso con contexto largo sin consultar la model card del base Qwen.
- Sin benchmarks propios: no hay evidencia publicada de que el reempaquetado preserve exactamente el rendimiento del base; conviene validar en tareas propias.
- 0 likes y 860 descargas: adopcion muy baja, lo que implica poca comunidad y soporte limitado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated anade una capa contractual que debe revisarse.
- Tamano del repo (61.2 GB) exige almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
