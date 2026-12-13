# simrendo/gpt-oss-20b-ops-claims-grpo-step120

## Resumen

`simrendo/gpt-oss-20b-ops-claims-grpo-step120` es un ajuste fino del modelo abierto `unsloth/gpt-oss-20b-BF16` (la variante de 20.914.757.184 parametros de la familia GPT-OSS de OpenAI) realizado mediante aprendizaje por refuerzo con GRPO asincrono en entorno, dentro del marco Halo. Lo desarrolla el equipo liderado por `@simonrendon` para la competicion White Circle Halo Competition, en la pista `ft-gpt-oss`, y su dominio de especializacion es la gestion operativa de reclamaciones de reembolso en comercio minorista.

El modelo parte de una arquitectura GPT-OSS con mezcla de expertos (MoE) y una ventana de contexto declarada de 49.152 tokens en la configuracion de servicio recomendada. El entrenamiento se hizo con LoRA de rango 64 y alpha 128 fusionada en BF16 al guardar, sobre 4.000 casos de reembolsos con redaccion estandar y sin casos de acceso ni retenciones de validacion de autoria humana, lo que hace especialmente interesante su comportamiento zero-shot en dominios no vistos.

Su relevancia radica en que demuestra que un ajuste con RL sobre un unico dominio estrecho puede transferir habilidades de verificacion fuera de banda: el checkpoint descubre por si solo la llamada `get_callback_result` para verificar resets de contrasena, pasando del 13,5 % al 60,4 % de exito en esa tarea y superando al `gpt-oss-120b` (seis veces mas grande) en el conjunto de acceso de helpdesk de TI. La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion, aunque el checkpoint esta pensado para servirse con una configuracion concreta de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (GPT-OSS), segun el modelo base |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en BF16; el modelo base admite cuantizaciones derivadas, no detalladas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionada) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `unsloth/gpt-oss-20b-BF16` (revision fijada `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`), un transformer con mezcla de expertos de aproximadamente 20.900 millones de parametros. El ajuste se realizo con GRPO asincrono en entorno (Halo asynchronous environmental GRPO) usando LoRA con `r=64` y `alpha=128`, que se fusiono en BF16 al guardar. La infraestructura de entrenamiento consistio en 4 GPU FSDP2 para el entrenador, servidores de rollout con vLLM 0.32.0 y sincronizacion nativa de pesos por NCCL sobre 8 H200, con semilla 17 y una progresion de pasos 0, 30 y 120.

Los datos de entrenamiento provienen del dataset `simrendo/ops-claims-v3-refunds-train`, compuesto exclusivamente por 4.000 casos de reembolsos minoristas con redaccion estandar, sin casos de acceso ni retenciones de autoria humana. La evaluacion se hizo sobre `simrendo/ops-claims-holdout-eval` y, en particular, sobre el lote sellado `holdout-batch-02` de 384 casos humanos. La innovacion tecnica destacable no esta en la arquitectura sino en el procedimiento de RL: la politica aprende a invocar herramientas de verificacion fuera de banda (`get_callback_result`) sin haber sido entrenada en ese dominio, lo que produce transferencia zero-shot medible.

## Capacidades

- Generacion de texto y razonamiento dentro del dominio de reclamaciones operativas y reembolsos de comercio minorista.
- Uso de herramientas y function calling, con soporte explicito de parsers `gpt_oss_text` y `openai_gptoss` en vLLM.
- Razonamiento multi-paso orientado a agentes, con descubrimiento espontaneo de verificaciones fuera de banda.
- Capacidad de thinking mode heredada del modelo base GPT-OSS (etiquetas think gestionadas por el reasoning parser).
- Transferencia zero-shot a dominios adyacentes como acceso a helpdesk de TI y resets de contrasena.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Gestion automatizada de reembolsos minoristas: el modelo puede tramitar casos con redaccion estandar y decidir la accion adecuada apoyandose en herramientas, gracias a su ajuste especifico sobre 4.000 casos de reembolso.
- Helpdesk de TI con resets de contrasena: puede verificar el resultado de operaciones mediante `get_callback_result`, lo que permite cerrar incidencias de acceso sin intervencion humana y con evidencia de exito.
- Agente de atencion al cliente multi-turno: con una ventana de 49.152 tokens puede mantener conversaciones largas con historial de reclamaciones y llamadas a herramientas intermedias.
- Automatizacion de verificaciones posteriores a la accion: el modelo decide por si mismo consultar el estado de una operacion antes de confirmar al usuario, reduciendo falsos cierres de tickets.
- Evaluacion comparativa de politicas de RL: sirve como referencia reproducible (semilla 17, pasos 0/30/120) para estudiar transferencia zero-shot entre dominios en entornos con herramientas.
- Prototipado de pipelines de agentes con vLLM: su configuracion de servicio esta documentada y fijada, lo que facilita desplegarlo en entornos de investigacion con parsers de tool calling y reasoning.
- Base para ajustes posteriores en otros dominios operativos: al ser Apache 2.0 y safetensors BF16, puede reutilizarse como punto de partida para GRPO en reclamaciones de acceso, seguros o logistica.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `holdout-batch-02` (384 casos sellados de autoria humana):

| Metrica | Base (`unsloth/gpt-oss-20b-BF16`) | `grpo-checkpoint-120` | Delta pareado [IC 95 %] |
|---|---:|---:|---:|
| Utilidad macro de dominio equivalente (req. Haiku, n=384) | 0,6243 | 0,7092 | +0,0849 [+0,0186, +0,1509] |
| Utilidad de reembolsos (req. Haiku, n=192) | 0,5680 | 0,6586 | +0,0906 [-0,0086, +0,1883] |
| Utilidad zero-shot de acceso (req. Haiku, n=192) | 0,6807 | 0,7599 | +0,0792 [-0,0081, +0,1674] |
| Utilidad macro (req. `zai-org/GLM-5.2` en Baseten, n=192) | 0,6198 | 0,7510 | +0,1313 [+0,0471, +0,2135] |

Comparacion adicional citada por el autor: el checkpoint supera a `openai/gpt-oss-120b` (0,6638) zero-shot en solicitudes de acceso de helpdesk de TI por +0,0961 [+0,0052, +0,1875], con un aumento del uso de `get_callback_result` del 13,5 % al 60,4 % en resets de contrasena. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos, mas cache KV y overhead del servidor; en la practica requiere GPU de 80 GB o reparto multi-GPU.
- Cuantizaciones de 8 bits o 4 bits reducirian el requisito a rangos de 21 GB y 11-12 GB respectivamente, aunque el autor no publica artefactos cuantizados ni cifras oficiales.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100 o A100 de 80 GB; en consumer, una RTX 4090 de 24 GB solo seria viable con cuantizacion agresiva y contexto reducido.
- Despliegue recomendado por el autor: vLLM 0.32.0 con `--tool-call-parser gpt_oss_text --reasoning-parser openai_gptoss --moe-backend triton --max-model-len 49152`.
- Alternativas de despliegue (llama.cpp, Ollama, TGI): no documentadas por el autor para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en holdout | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `simrendo/gpt-oss-20b-ops-claims-grpo-step120` | 20,9 B | 49.152 | Utilidad macro 0,7092 (n=384); acceso zero-shot 0,7599 | Apache 2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` (base) | 20,9 B | no disponible | Utilidad macro 0,6243; acceso zero-shot 0,6807 | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-120b` | ~120 B | no disponible | Acceso zero-shot 0,6638 | Apache 2.0 (familia GPT-OSS) | Hugging Face |
| `zai-org/GLM-5.2` (usado como evaluador) | no disponible | no disponible | No comparable directamente (modelo juez) | no disponible | Baseten |

## Limitaciones y advertencias

- Entrenado exclusivamente con casos de reembolsos minoristas de redaccion estandar; el rendimiento en otros dominios depende de transferencia zero-shot no garantizada.
- El conjunto de entrenamiento excluye casos de acceso y retenciones de autoria humana, por lo que puede haber sesgo hacia el estilo y la formulacion de los casos de reembolso.
- Los intervalos de confianza de las metricas de reembolsos y acceso incluyen el cero, de modo que la mejora en esos subconjuntos no es estadisticamente concluyente al 95 %.
- Riesgo de alucinacion en la invocacion de herramientas y en la interpretacion de resultados de verificacion; conviene validar `get_callback_result` en produccion.
- La configuracion de servicio esta fijada a vLLM 0.32.0 y a parsers concretos; otros servidores pueden no reproducir el comportamiento de tool calling.
- Idiomas soportados no documentados; no se recomienda asumir multilingueidad sin evaluacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta.
- El checkpoint corresponde al paso 120 de una progresion de RL; no se documenta el comportamiento de pasos intermedios ni la estabilidad del entrenamiento mas alla de esa iteracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simrendo/gpt-oss-20b-ops-claims-grpo-step120
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/simrendo/ops-claims-v3-refunds-train
- Dataset de evaluacion: https://huggingface.co/datasets/simrendo/ops-claims-holdout-eval
- Informe de la competicion: https://huggingface.co/spaces/simrendo/halo-ops-claims-writeup
