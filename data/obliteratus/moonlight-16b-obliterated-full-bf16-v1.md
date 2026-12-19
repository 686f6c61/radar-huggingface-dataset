# OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1 es una variante derivada del modelo MoonshotAI/Moonlight-16B-A3B-Instruct, un transformer MoE (mixture of experts) de aproximadamente 16.000 millones de parametros totales y 3.000 millones de parametros activos por token. El checkpoint ha sido publicado por el autor manitcor bajo el proyecto OBLITERATUS, que aplica una edicion estatica del espacio de pesos para reducir el comportamiento de rechazo (refusal) del modelo base.

La edicion consiste en una variante "full refusal+pain" que elimina o atenua las direcciones de activacion asociadas a la negativa a responder, sin necesidad de hooks en tiempo de ejecucion. El modelo se distribuye en precision BF16 completa (31,9 GB en el repositorio) y mantiene la arquitectura, plantilla de chat y requisitos de servicio del modelo base.

Es relevante porque permite estudiar el efecto de las ediciones en el espacio de pesos sobre el comportamiento de seguridad y la calidad de las respuestas, y porque ofrece una alternativa de investigacion para despliegues controlados donde se necesita un modelo con menor tasa de rechazo por defecto. El propio autor lo etiqueta como variante de investigacion, no como ganador de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v3 segun tags; modelo base Moonlight-16B-A3B) |
| Parametros totales | 15.960.111.936 (~16B) |
| Parametros activos | ~3B (A3B, segun el modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo); no se documentan otras |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MoonshotAI/Moonlight-16B-A3B-Instruct, un transformer con capas de mezcla de expertos (MoE) en el que solo una fraccion de los parametros (aproximadamente 3.000 millones) se activa por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de 16B. Los tags del repositorio indican la familia `deepseek_v3`, coherente con el diseno MoE del modelo base.

El entrenamiento original del modelo base no se documenta en esta ficha; la model card remite a la documentacion upstream conservada en `BASE_MODEL_CARD.md`. La innovacion especifica de esta variante es la edicion estatica del espacio de pesos ("full refusal+pain") realizada con OBLITERATUS, que modifica los pesos para reducir el comportamiento de rechazo sin requerir hooks ni cambios en la arquitectura. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en el formato del modelo base.
- Capacidad de razonamiento y generacion de codigo heredada del modelo base (no se detalla en la model card).
- Comportamiento de rechazo reducido por defecto gracias a la edicion en el espacio de pesos.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas.
- Modo de pensamiento (etiquetas think): no documentado.
- Vision o audio: no documentado.

## Casos de uso

- Investigacion sobre edicion de pesos y seguridad: el modelo permite comparar el comportamiento de un checkpoint editado frente al modelo base original en tareas de evaluacion de rechazo, util para estudiar como las ediciones estaticas afectan a la alineacion.
- Evaluacion comparativa de variantes: sirve como referencia en estudios que comparan distintas tecnicas de ablacion (abliteration) sobre el mismo modelo base, ya que el repositorio conserva `PROVENANCE.json` y la model card original.
- Despliegue controlado en entornos empresariales con system prompts del operador: el autor lo destina a despliegues con gateways de politica y registro de auditoria, donde se necesita un modelo con menor tasa de rechazo por defecto.
- Generacion de texto en pipelines de investigacion: al mantener la arquitectura del modelo base, puede servirse con vLLM usando la plantilla de chat upstream y `trust_remote_code=true` cuando sea necesario.
- Experimentos de fine-tuning posterior: el checkpoint BF16 completo permite continuar el ajuste sobre la variante editada para estudiar la recuperacion o persistencia del comportamiento tras el entrenamiento adicional.
- Analisis de robustez de guardrails: util para probar si los filtros a nivel de aplicacion (guardrails del operador) compensan la reduccion de rechazo del modelo, midiendo tasas de respuesta y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica "Verified Results: Full refusal+pain variant" sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 32 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda al menos 40-48 GB para contexto moderado.
- GPU recomendadas: A100 80GB, H100, o configuraciones multi-GPU con tensor/expert parallelism; el autor recomienda validar el endpoint en un solo nodo antes de escalar.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantizacion; no se documentan versiones cuantizadas en este repositorio.
- Opciones de despliegue: vLLM (recomendado por el autor), transformers con `trust_remote_code=true`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moonlight-16B-OBLITERATED-Full-BF16-v1 | ~16B totales / ~3B activos | No disponible | MIT | Variante editada, rechazo reducido |
| MoonshotAI/Moonlight-16B-A3B-Instruct | ~16B totales / ~3B activos | No disponible | No disponible en esta ficha | Modelo base original, con alineacion estandar |
| Otras variantes abliterated de modelos MoE | Variable | Variable | Variable | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La edicion reduce el comportamiento de rechazo por defecto; el autor advierte que los guardrails a nivel de aplicacion son responsabilidad del operador.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos de lenguaje del mismo tamano.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- El autor lo declara explicitamente como variante de investigacion, no como ganador de produccion.
- Licencia MIT, pero se recomienda revisar los terminos de uso aceptable del modelo base antes de usar o redistribuir.
- Requiere `trust_remote_code=true` en algunos entornos por el codigo personalizado de la arquitectura base.
- El checkpoint ocupa 31,9 GB, lo que limita su despliegue a hardware con suficiente VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
- Modelo base: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
