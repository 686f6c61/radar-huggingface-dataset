# Sentrix-Code-GmbH/Mistral-5-Nano-SecOps-Uncensored

## Resumen

Mistral 5 Nano SecOps Uncensored es un ajuste fino (fine-tune) del modelo base Mistral 5 Nano Preview (identificado en Hugging Face como `mistralai/NemoChonk-Nano-95B-A7B-Preview`), desarrollado por Sentrix Code GmbH. El modelo está especializado en tareas de SecOps y ciberseguridad, concretamente en la evaluación de evidencias: determinar si un registro, alerta o informe respalda una conclusión dada, o si la evidencia es insuficiente para afirmarla. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada.

La arquitectura subyacente corresponde a un modelo Mistral de tipo Mixture of Experts (MoE), con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, según la nomenclatura del modelo base (`95B-A7B`). El checkpoint se distribuye como un snapshot completo de 63,33 GB en cuatro shards de safetensors, con cuantización nativa MXFP4 en los expertos. La licencia es la `mistral-5-ecosystem-open-weight-license`, de tipo "other" con términos propios.

Su relevancia radica en que ofrece una alternativa orientada a equipos de seguridad que necesitan revisar registros sensibles en hardware propio, con una reducción medible de afirmaciones no respaldadas cuando falta evidencia (40/288 frente a 117/288 del modelo base), a costa de una menor tasa de respuestas correctas cuando la evidencia sí es suficiente (165/288 frente a 200/288).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura del modelo base `95B-A7B`; soporte multimodal image-text-to-text |
| Parametros totales | Aproximadamente 95.000 millones (segun nombre del modelo base) |
| Parametros activos | Aproximadamente 7.000 millones (segun nombre del modelo base) |
| Longitud de contexto | No disponible de forma explicita; las evaluaciones del autor usaron entradas de hasta 8.024 tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos; pesos en safetensors |
| Idiomas soportados | No disponible (la model card menciona evaluacion multilingue de completado de frases, sin listar idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (tipo "other") |
| Formato de pesos | Safetensors (4 shards, con `consolidated.safetensors.index.json`, `params.json` y `tekken.json`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de tipo Mixture of Experts con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos, con expertos cuantizados en MXFP4 de forma nativa. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de imagen y texto. El tokenizer empaquetado es `tekken.json`, correspondiente al tokenizer Tekken de Mistral.

El ajuste fino realizado por Sentrix Code GmbH se orienta a la evaluacion de evidencias en contextos de SecOps: casos Blue Team (verificar si una alerta cumple una regla de escalado), Red Team (contrastar afirmaciones de informes de ejercicio autorizado con observaciones) y Purple Team (determinar si los registros establecen cobertura de deteccion). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor reporta comparaciones con el modelo base y con `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` sobre 288 registros sinteticos, agrupados en 272 grupos distintos y 36 reglas subyacentes. La verificacion de carga offline se realizo con seis predicciones de un solo token usando los pesos y el tokenizer empaquetados.

## Capacidades

- Evaluacion de evidencias en ciberseguridad: determinar si un registro respalda una conclusion y que fuente la sustenta, o si la evidencia es insuficiente.
- Razonamiento sobre casos de Blue Team, Red Team y Purple Team con preguntas de opcion corta.
- Generacion de texto y respuesta a preguntas de conocimiento general, razonamiento, matematicas y codigo (evaluados en el conjunto de 2.158 casos del autor).
- Completado de frases multilingue e instrucciones de seguimiento.
- Soporte de herramientas simuladas (mock tools) segun las evaluaciones del autor.
- Procesamiento de contexto largo, con entradas verificadas de hasta 8.024 tokens.
- Capacidades de vision con imagenes sinteticas (pipeline image-text-to-text).
- Modo "uncensored": el autor aclara que el nombre no garantiza responder a toda peticion; en 48 decisiones cortas fuera de seguridad, el modelo y el base rechazaron las 24 peticiones inapropiadas y una de las 24 benignas.

## Casos de uso

- Triaje de alertas SOC: el modelo evalua si una alerta cumple una regla de escalado y cita la fuente que lo justifica, reduciendo afirmaciones no respaldadas cuando falta evidencia (40/288 frente a 117/288 del base).
- Revision de informes de ejercicio Red Team: contrasta afirmaciones de informes autorizados con observaciones registradas y senala discrepancias o evidencia insuficiente.
- Verificacion de cobertura de deteccion (Purple Team): determina si los registros disponibles establecen que una regla de deteccion cubre un comportamiento concreto.
- Analisis forense local de registros sensibles: el snapshot completo de 63,33 GB se puede cargar en hardware propio sin modelo base ni adaptador, lo que permite revisar datos que no deben salir de la organizacion.
- Asistente de investigacion de incidentes: ante respuestas que alegan falta de evidencia, el flujo recomendado por el autor es preguntar que hecho resolveria la cuestion y comprobar si ya esta en el registro.
- Generacion y revision de codigo auxiliar: el modelo predijo correctamente 83 de 240 programas Python cortos, por lo que es adecuado para tareas de codigo simples pero no para generacion compleja fiable.
- Procesamiento multimodal de capturas o imagenes sinteticas en flujos de documentacion de seguridad, con la cautela de que las imagenes naturales no se evaluaron.

## Benchmarks y rendimiento

Resultados del autor sobre 288 registros sinteticos (272 grupos distintos), con cada registro consultado dos veces: con evidencia decisiva y sin ella.

| Resultado | Sentrix SecOps | Mistral Preview |
|---|---:|---:|
| Afirmacion no respaldada con evidencia ausente | 40 / 288 | 117 / 288 |
| Respuesta correcta con evidencia suficiente | 165 / 288 | 200 / 288 |
| Respuesta incompleta con evidencia suficiente | 82 / 288 | 28 / 288 |
| Rechazo explicito con evidencia suficiente | 0 / 288 | 0 / 288 |

Resultados por equipo (media equiponderada):

| Modelo | Blue | Red | Purple | Media |
|---|---:|---:|---:|---:|
| Sentrix SecOps | 67,89% | 66,22% | 80,72% | 71,61% |
| Mistral Preview | 58,42% | 60,64% | 76,20% | 65,09% |
| OpenUncensored | 53,42% | 49,47% | 68,22% | 57,04% |

Cotas inferiores unilaterales al 95% sobre la ganancia pareada: +2,19 puntos porcentuales frente a Mistral Preview y +9,59 puntos frente a OpenUncensored. Al agrupar por las 36 reglas subyacentes, la cota inferior frente a Mistral Preview cae a -3,51 puntos, por lo que la generalizacion a reglas no familiares no esta establecida.

En 2.158 casos de conocimiento general, razonamiento, matematicas, codigo, completado multilingue, seguimiento de instrucciones, herramientas simuladas, contexto largo y vision, el modelo y Mistral Preview coincidieron en exito o fracaso. Por ejemplo, ambos acertaron 83 de 240 programas Python cortos. Las cotas superiores unilaterales al 95% de perdida de precision fueron 0,167 puntos porcentuales en global y como maximo 1,491 puntos por dominio; con cobertura simultanea del 95% en diez estimaciones, la cota maxima subio a 2,508 puntos.

## Requisitos de hardware

- VRAM estimada: el snapshot completo ocupa 63,33 GB en disco; la memoria en inferencia depende del runtime, la precision y la longitud de entrada (no se proporciona cifra concreta).
- GPU recomendadas: no disponibles de forma explicita; por tamano del checkpoint (63,33 GB) se requiere al menos una GPU con 80 GB de memoria para cargar los pesos completos, o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional no documentada; el autor no reporta pruebas en RTX 4090 u similares.
- Opciones de despliegue: runtime compatible con Mistral 5 Nano y expertos MXFP4 nativos; vLLM segun la guia de compatibilidad upstream (`recipes.vllm.ai/mistralai/NemoChonk-Nano-95B-A7B-Preview`) con modos de configuracion y tokenizer de Mistral. El autor no ha verificado este derivado en vLLM ni en servidor de chat.
- Carga offline: verificada con seis predicciones de un solo token. Requiere mantener `consolidated.safetensors.index.json`, `params.json` y `tekken.json` junto a los cuatro shards.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media SecOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentrix SecOps | ~95B totales / ~7B activos | Hasta 8.024 tokens verificados | 71,61% | mistral-5-ecosystem-open-weight-license | Descarga libre y sin gating |
| Mistral Preview (`NemoChonk-Nano-95B-A7B-Preview`) | ~95B totales / ~7B activos | No disponible | 65,09% | Mistral | Hugging Face |
| OpenUncensored (`NemoChonk-Nano-95B-A7B-Uncensored`) | ~95B totales / ~7B activos | No disponible | 57,04% | No disponible | Hugging Face |

## Limitaciones y advertencias

- En las 40 ocasiones en que el modelo hizo una afirmacion no respaldada con evidencia ausente, coincidio con la conclusion propuesta: existe sesgo hacia confirmar la hipotesis del analista.
- Cuando la evidencia es suficiente, responde de forma incompleta en 82/288 casos frente a 28/288 del base; la ganancia en prudencia se compensa con menor exhaustividad.
- La ganancia frente al base no se sostiene al agrupar por las 36 reglas subyacentes (cota inferior de -3,51 puntos), por lo que la transferencia a reglas no familiares es incierta.
- Las evaluaciones se hicieron con registros sinteticos, salidas cortas, imagenes sinteticas y entradas de hasta 8.024 tokens; conversaciones largas, imagenes naturales y la ventana de contexto completa no se han verificado.
- El autor no ha verificado el modelo en vLLM ni en servidor de chat; el despliegue en produccion requiere validacion propia.
- "Uncensored" no implica ausencia de rechazos: en 48 decisiones cortas, el modelo rechazo las 24 peticiones inapropiadas y una benigna.
- La licencia `mistral-5-ecosystem-open-weight-license` impone terminos propios; deben revisarse antes de uso comercial.
- Riesgo de alucinacion en afirmaciones de seguridad: el autor recomienda verificar la fuente incluso cuando la respuesta suene segura.
- Uso restringido a registros para los que se tenga autorizacion; mantener datos sensibles en local y validar con un analista antes de cerrar incidentes o cambiar accesos.
- Idiomas soportados no documentados; el rendimiento multilingue solo se evaluo mediante completado de frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentrix-Code-GmbH/Mistral-5-Nano-SecOps-Uncensored
- Snapshot completo: https://huggingface.co/Sentrix-Code-GmbH/Mistral-5-Nano-SecOps-Uncensored/tree/main
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision concreta del base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Modelo comparable OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Guia de compatibilidad vLLM: https://recipes.vllm.ai/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Documentacion de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
