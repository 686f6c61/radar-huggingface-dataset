# Neurobrix/Phi-4-reasoning-nbx

## Resumen

Phi-4-reasoning-nbx es una conversión del modelo microsoft/Phi-4-reasoning al formato y runtime propietario de Neurobrix (extensión .nbx), desarrollado por el equipo de Neurobrix con soporte para ejecución local mediante Triton. Se trata de un modelo de razonamiento de tipo transformer denso afinado a partir de Phi-4-reasoning de Microsoft, orientado a generación de texto con capacidades de razonamiento multi-paso.

El modelo se distribuye bajo licencia MIT, pero el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face. El tamaño del repositorio, 29,3 GB, sugiere pesos en precisión alta (probablemente bf16) junto con los artefactos propios del formato .nbx. La ficha del modelo no proporciona datos detallados de arquitectura, contexto, benchmarks ni composición de entrenamiento, por lo que buena parte de las especificaciones se marcan como no disponibles.

Su relevancia radica en ofrecer una alternativa de despliegue local optimizada para GPU mediante kernels Triton, pensada para investigadores y desarrolladores que quieran ejecutar un modelo de razonamiento de la familia Phi-4 sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de microsoft/Phi-4-reasoning) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato nativo .nbx; se desconoce si admite cuantizacion adicional) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .nbx (formato Neurobrix); modelo base en safetensors en el repo original de Microsoft |

## Arquitectura y entrenamiento

El modelo es una conversión de microsoft/Phi-4-reasoning al formato Neurobrix, que emplea kernels Triton para inferencia local. La arquitectura subyacente corresponde a la de Phi-4-reasoning, un transformer denso afinado específicamente para tareas de razonamiento. No se dispone en la información proporcionada de detalles sobre el número de parámetros, la longitud de contexto nativa, el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

La innovación técnica destacable de esta variante es el soporte nativo de ejecución con Triton y el formato .nbx, que busca optimizar la inferencia local en GPU. No se documentan en la información disponible técnicas adicionales como decodificación especulativa, atención lineal o modos de pensamiento explícitos, aunque el modelo base Phi-4-reasoning sí está orientado a razonamiento.

## Capacidades

- Generación de texto con énfasis en razonamiento multi-paso (heredado de Phi-4-reasoning).
- Razonamiento matemático y lógico, presumiblemente, por la naturaleza del modelo base (no verificado en la información disponible).
- Generación de código y resolución de problemas de programación (capacidad esperable del modelo base, no confirmada en la ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a razonamiento, aunque no se detalla soporte de agentes.
- Capacidades multilingües: no disponible.
- Ejecución local optimizada con Triton mediante el runtime Neurobrix.

## Casos de uso

- Inferencia local de razonamiento en estación de trabajo: ejecutar el modelo en una GPU local con el runtime Neurobrix y kernels Triton para tareas de razonamiento sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Investigación en optimización de inferencia: comparar el rendimiento del formato .nbx con Triton frente a despliegues estándar (safetensors + vLLM/llama.cpp) para evaluar ganancias de latencia y throughput.
- Prototipado de asistentes de razonamiento: usar el modelo como base para experimentos de resolución de problemas matemáticos y lógicos en un entorno controlado.
- Evaluación de modelos de razonamiento en pipelines de I+D: integrar el modelo en bancos de pruebas internos para medir calidad de razonamiento frente a otras variantes de Phi-4.
- Despliegue en entornos aislados (air-gapped): al soportar ejecución local con Triton y licencia MIT, puede instalarse en infraestructura sin conexión externa una vez descargado el repositorio.
- Docencia y formación técnica: emplear el modelo para demostrar conceptos de razonamiento en LLM y de aceleración con Triton en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio (29,3 GB) sugiere pesos en bf16/fp16, lo que implicaría del orden de 28-30 GB de VRAM para cargar el modelo completo en precisión alta (estimación orientativa, no confirmada).
- GPU recomendadas: no disponible; por el volumen de pesos, serían necesarias GPU con 32 GB o más (A100 40/80 GB, H100, o configuraciones multi-GPU en consumer).
- Cabe en consumer GPU: probablemente no en GPUs de 24 GB en precisión completa; requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: runtime Neurobrix con Triton (nativo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-4-reasoning-nbx (este) | no disponible | no disponible | MIT | Gated en HF | Conversión .nbx con Triton |
| microsoft/Phi-4-reasoning | no disponible en esta ficha | no disponible | MIT (modelo base) | Público en HF | Modelo original de Microsoft |
| Otros modelos de razonamiento de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Formato propietario .nbx: la portabilidad fuera del runtime Neurobrix no está garantizada; no se documenta conversión a GGUF, safetensors u otros formatos.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: limita la planificación de casos de uso con ventanas largas.
- Riesgo de alucinación: inherente a los modelos de razonamiento; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base (microsoft/Phi-4-reasoning) y del runtime Neurobrix.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.
- No se documentan benchmarks ni métricas de calidad, por lo que la evaluación en producción requeriría pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Phi-4-reasoning-nbx
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
