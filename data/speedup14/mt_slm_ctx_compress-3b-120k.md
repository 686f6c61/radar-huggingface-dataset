# speedup14/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un ajuste fino (fine-tune) del modelo `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario speedup14 en Hugging Face. Su proposito es muy concreto: recibir el contexto largo de una sesion de agente de programacion (hasta 120.000 tokens) y producir un resumen comprimido siguiendo un formato de nueve encabezados exigido por el validador de la tarea `ctx_compress-3b-120k` dentro de la subred Bittensor SN129 (proyecto microtensor). No es un modelo de proposito general, sino una herramienta especializada de compresion de contexto para pipelines de agentes.

El modelo conserva la arquitectura del base, un transformer hibrido de tipo MoE (`granitemoehybrid`) con aproximadamente 3.190 millones de parametros totales y un repositorio de 6,4 GB en formato safetensors (bf16). Sobre esa base se aplico un ajuste LoRA en tres etapas (rango 32, 48 y 64) que se fusiono con los pesos originales. El resultado es un checkpoint de pesos completos listo para `transformers`.

Su relevancia actual es acotada pero clara: la compresion de contexto en agentes de codigo es un cuello de botella real en produccion, y este modelo es un ejemplo de fine-tune orientado a una tarea de infraestructura (resumir sesiones largas con cadenas de tool calls). Aun asi, su licencia restrictiva y su naturaleza de participacion en una competicion limitan su uso fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`granitemoehybrid`), heredada de granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (objetivo de la tarea) |
| Tipos de cuantizacion | no disponible (repo publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (other, enlace a terminos de Microtensor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro`, un transformer hibrido con mezcla de expertos (MoE) de la familia Granite 4.0 de IBM. El autor no detalla la configuracion interna de expertos ni el numero de parametros activos, por lo que ese dato queda como no disponible. El checkpoint publicado contiene los pesos completos fusionados en bf16.

El ajuste se realizo mediante LoRA en tres etapas consecutivas con rangos crecientes (32, 48 y 64), learning rates de 8e-5, 5e-5 y 2e-5 con decaimiento coseno por etapa, y 240, 160 y 110 pasos respectivamente, con semillas 13, 23 y 41. Los adaptadores se fusionaron en los pesos base. Los datos provienen del split de entrenamiento de `microtensor-io/ctx-compress-3b-120k`, que combina sesiones reales y sinteticas; se dio mas peso a sesiones reales largas (≥60k tokens) y se incluyeron sesiones estilo SWE-bench con cadenas de tool calls. No se menciona RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Compresion de contexto largo: resume sesiones de agente de programacion de hasta 120k tokens en un formato estructurado de nueve encabezados.
- Manejo de cadenas de tool calls: entrenado con sesiones que incluyen secuencias de llamadas a herramientas.
- Resumen tecnico de codigo: orientado a preservar informacion relevante de sesiones de desarrollo (estilo SWE-bench).
- Generacion de texto: capacidad heredada del modelo base Granite 4.0.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling nativo, modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Compresion de contexto en agentes de codigo: dado un historial de sesion de hasta 120k tokens, el modelo genera un resumen en nueve encabezados que un agente posterior puede consumir, reduciendo el coste de tokens en cada turno.
- Memoria persistente entre sesiones: almacenar resumenes comprimidos de sesiones pasadas para que un agente recupere el estado de un proyecto sin recargar el historial completo.
- Integracion en pipelines de validacion de Bittensor SN129: el modelo esta ajustado especificamente para el formato que exige el validador de la arena `ctx_compress-3b-120k`.
- Preprocesado de logs de desarrollo: resumir trazas largas de sesiones de programacion asistida antes de enviarlas a un modelo mayor o a un sistema de analisis.
- Destilacion de historial para sistemas multiagente: comprimir el contexto compartido entre agentes para reducir el consumo de ventana y mejorar la latencia.
- Investigacion sobre compresion de contexto: servir como checkpoint de referencia para estudiar como un modelo de ~3B se comporta en tareas de resumen estructurado de contextos muy largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, mas el coste de la cache KV, que crece de forma significativa con contextos de hasta 120k tokens.
- GPU recomendadas: A100 (40/80 GB) o H100 para contextos largos completos; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: el modelo en bf16 puede cargarse en GPUs de 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) si se limita la longitud de contexto; procesar 120k tokens requiere cuantizacion y gestion cuidadosa de la cache KV.
- Opciones de despliegue: `transformers` (ejemplo oficial de la model card), vLLM o TGI para servir con mayor throughput; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, no publicadas en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | hasta 120k | Compresion de contexto de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (MoE hibrido) | no disponible | Proposito general | Apache 2.0 (Granite) | Hugging Face |
| Modelos de resumen genericos de ~3B | variable | variable | Resumen general | variable | Hugging Face |

La comparacion con alternativas especificas de compresion de contexto de agente no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para un formato de nueve encabezados y una tarea concretos; su rendimiento fuera de ese esquema no esta documentado.
- Licencia restrictiva: `microtensor-submission` con terminos propios en microtensor.cloud; el uso comercial requiere revisar dichos terminos y no se garantiza.
- Idiomas no documentados: no se especifica cobertura multilingue; probablemente herede el sesgo hacia ingles del base y de los datos de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar detalles al resumir sesiones largas, especialmente en contextos proximos al limite de 120k tokens.
- Coste de contexto: procesar 120k tokens exige recursos de GPU considerables y una gestion de cache KV que el autor no detalla.
- Procedencia de competicion: el modelo se publico como envio a una subred de Bittensor; no hay garantia de mantenimiento, evaluacion independiente ni soporte.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/speedup14/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio de la subred: https://github.com/microtensor-io/microtensor-subnet
- Terminos de licencia: https://www.microtensor.cloud/terms
