# pranavvdhawann/deberta-finetuned

## Resumen

DeBERTa fine-tuned es un checkpoint de la familia DeBERTa v2 publicado por el usuario pranavvdhawann en Hugging Face, asociado a un proyecto de deteccion y enmascaramiento de informacion personal identificable (PII) en texto. El modelo parte de la arquitectura DeBERTa v2 de Microsoft y ha sido ajustado para una tarea de clasificacion de tokens, es decir, etiquetado a nivel de token para localizar entidades sensibles dentro de un documento.

El checkpoint cuenta con 183.916.911 parametros y se distribuye en formato safetensors con un tamano de repositorio de aproximadamente 0,7 GB, lo que corresponde a pesos en precision completa (fp32) o media (fp16) sin cuantizar. La licencia es MIT, lo que permite uso comercial y modificacion con atribucion.

La relevancia de este modelo es limitada pero concreta: sirve como punto de partida para prototipos de redaccion de PII y revision de divulgacion de documentos. La propia model card advierte de que no se ha vinculado ninguna evaluacion al checkpoint subido, no se identifica el dataset de entrenamiento ni el mapeo de etiquetas, y el split de evaluacion del proyecto original no esta verificado. Por tanto, debe tratarse como un artefacto de investigacion y no como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa v2 (transformer encoder con atencion disentangled) |
| Parametros totales | 183.916.911 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa v2 base soporta hasta 512 tokens, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa v2, un transformer encoder que introduce atencion disentangled, donde el contenido y la posicion de cada token se codifican en vectores separados, y un mecanismo de decodificacion mejorada de la atencion. Esta arquitectura esta disenada para tareas de comprension del lenguaje (NLU) y clasificacion a nivel de token, lo que encaja con la deteccion de entidades PII.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el mapeo de etiquetas ni si se aplicaron tecnicas de ajuste fino supervisado, RLHF o DPO. La model card indica explicitamente que los metadatos del Hub no identifican el dataset de entrenamiento, el split de evaluacion, el mapeo de etiquetas ni los umbrales de decision del checkpoint. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la propia arquitectura DeBERTa v2.

## Capacidades

- Clasificacion de tokens para deteccion de PII en texto (nombres, direcciones, identificadores y entidades similares, segun el proyecto asociado).
- Enmascaramiento o redaccion de entidades detectadas, si se combina con logica de postprocesado externa.
- Ajuste fino adicional sobre datos propios, al distribuirse con licencia MIT y pesos safetensors.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; los idiomas soportados figuran como no disponibles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Prototipo de redaccion de PII en documentos: el modelo etiqueta tokens candidatos a informacion personal y un pipeline externo los enmascara antes de la divulgacion; encaja por su naturaleza de clasificacion de tokens.
- Revision de divulgacion documental: se usa como primera pasada para senalar posibles entidades sensibles que un revisor humano confirma o descarta, tal como recomienda la model card.
- Investigacion sobre deteccion de PII: sirve como baseline ajustable para comparar arquitecturas encoder en tareas de etiquetado de entidades.
- Filtrado previo en pipelines de datos: integrado como etapa de preprocesado para marcar texto antes de almacenarlo o compartirlo, siempre con validacion sobre datos representativos.
- Ajuste fino especifico de dominio: al ser MIT y safetensors, puede reentrenarse sobre un corpus propio con un mapeo de etiquetas definido por el equipo.
- Evaluacion comparativa de encoders: util como referencia de la familia DeBERTa v2 en experimentos de clasificacion de tokens frente a otros encoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se reporta ninguna puntuacion de evaluacion para este checkpoint y que la evaluacion guardada del proyecto no esta vinculada al artefacto subido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 (183,9 M de parametros), alrededor de 0,4 GB en fp16 y menos de 0,2 GB en int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch con transformers, ONNX Runtime, TorchScript y llama.cpp no aplica (no es un modelo generativo); vLLM y TGI no estan orientados a este tipo de encoder de clasificacion.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 184 M de parametros se espera baja latencia en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deberta-finetuned (este) | 183,9 M | no disponible | Clasificacion de tokens (PII) | MIT | Hugging Face |
| DeBERTa v2 base (Microsoft) | ~184 M | 512 tokens | Encoder NLU generico | MIT | Hugging Face |
| DeBERTa v2 large (Microsoft) | ~435 M | 512 tokens | Encoder NLU generico | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint frente a las alternativas, ya que no se han publicado benchmarks asociados.

## Limitaciones y advertencias

- No se ha vinculado ninguna evaluacion al checkpoint subido; el split de evaluacion del proyecto original no esta verificado.
- No se identifica el dataset de entrenamiento, el mapeo de etiquetas ni los umbrales de decision, lo que impide reproducir el comportamiento esperado.
- Riesgo de falsos negativos y falsos positivos en la deteccion de entidades; los resultados pueden variar segun dominio, formato de documento y tipo de entidad.
- No debe usarse para tomar decisiones de divulgacion sin revision humana previa, tal como advierte la model card.
- Los idiomas soportados no estan documentados; el rendimiento fuera del idioma de entrenamiento es incierto.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento traslada al usuario la responsabilidad de validar el cumplimiento normativo (por ejemplo, RGPD) en su dominio.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/pranavvdhawann/deberta-finetuned
- Repositorio oficial de DeBERTa v2 (Microsoft): https://huggingface.co/microsoft/deberta-v2-base
- Paper de DeBERTa v2: https://arxiv.org/abs/2006.03654
