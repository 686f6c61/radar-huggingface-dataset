# SlayerLab/Wrobel-Cwir-1.7B-v0.2-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.2-GGUF es la version cuantizada en formato GGUF del checkpoint SlayerLab/Wrobel-Cwir-1.7B-v0.2, un modelo de chat y tool calling para polaco e ingles desarrollado por Fabryka AI / SlayerLab (Arkadiusz Slota). El modelo base esta construido sobre la arquitectura LFM3 y se ha entrenado con RLVR (Reinforcement Learning with Verifiable Rewards), segun indica la model card.

Esta version GGUF esta pensada para su uso en llama.cpp y en servidores compatibles con la API de OpenAI (LM Studio, llama-server). Incluye una plantilla de chat embebida que emite etiquetas think cerradas, de modo que el modo de razonamiento no se activa y el chat y el tool calling funcionan sin flags adicionales. Los pesos completos declarados en los metadatos del Hub son 1.728.801.600 parametros.

Su relevancia practica es acotada: se trata de un checkpoint de investigacion experimental con 0 descargas y 0 likes en el momento de la consulta, orientado a un nicho concreto (polaco, tool calling) y sujeto a una licencia con umbral de ingresos para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 (aprox. 1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso de llama-server emplea `-c 8192` |
| Tipos de cuantizacion | Q8_0 (1,85 GB), Q4_K_M (1,10 GB) |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (convertido con llama.cpp, release b13561) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como LFM3, pero no detalla el numero de capas, dimensiones de atencion, tipo de atencion ni si incorpora mecanismos adicionales. El modelo base se describe como un checkpoint de chat y tool calling en polaco entrenado con RLVR. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de SFT, RLHF o DPO adicionales.

La unica innovacion documentada en esta version GGUF es operativa: la plantilla de chat embebida emite siempre etiquetas think cerradas, de forma que el modelo no entra en modo de razonamiento y la integracion con clientes OpenAI-compatibles y con el formato XML oficial de tool calling de LFM3 funciona sin configuracion extra. Aparte de la cuantizacion y del bloque de generacion de la plantilla de chat, los pesos derivan directamente del modelo base.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Tool calling / function calling mediante el formato XML oficial de LFM3, invocable pasando `tools=[...]` en la peticion.
- Integracion con clientes compatibles con la API de OpenAI y con la interfaz web integrada de llama-server.
- Plantilla de chat embebida compatible con LM Studio y llama-server.
- Modo de razonamiento: no utilizado (la plantilla emite etiquetas think cerradas).
- Capacidades de vision, audio, agentes multi-paso o razonamiento matematico extendido: no disponibles segun la informacion proporcionada.

## Casos de uso

- Asistente conversacional en polaco para productos locales: el modelo cubre dialogos multi-turno en polaco e ingles con una ventana de contexto que en el ejemplo de despliegue se configura a 8192 tokens, suficiente para conversaciones de soporte de longitud media.
- Tool calling en agentes ligeros: al soportar el formato XML de LFM3 y exponerse mediante una API compatible con OpenAI, puede conectarse a funciones externas (consultas a bases de datos, APIs REST) en flujos de automatizacion sencillos.
- Prototipado rapido en local: con cuantizacion Q4_K_M de 1,10 GB, se puede ejecutar en un portatil con GPU consumer para probar pipelines de chat y function calling antes de pasar a modelos mayores.
- Clasificacion y extraccion de informacion en polaco: tareas de etiquetado, resumen o extraccion estructurada en textos polacos dentro de un entorno de investigacion.
- Evaluacion de cuantizaciones: util como banco de pruebas para comparar Q8_0 frente a Q4_K_M en calidad de tool calling y coherencia conversacional.
- Despliegue en entornos con recursos limitados: el tamano reducido permite servir el modelo en una unica GPU pequeña o incluso en CPU mediante llama.cpp para demos internas.
- Investigacion sobre RLVR en modelos pequenos: el checkpoint permite reproducir o analizar el comportamiento de un modelo de 1,7 B entrenado con recompensas verificables en un idioma de recursos medios como el polaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para Q8_0 (1,85 GB de pesos) y aproximadamente 1,2-1,5 GB para Q4_K_M (1,10 GB de pesos), mas el overhead de la cache KV segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio y cualquier servidor compatible con la API de OpenAI. Es necesario un runtime de llama.cpp con soporte LFM3 (release b11960 o posterior); versiones antiguas de LM Studio informan de "unsupported architecture".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo compite en la categoria de modelos de aproximadamente 1,7 B parametros con soporte de tool calling y enfoque multilingue (polaco e ingles), pero no se han encontrado metricas que permitan una comparacion cuantitativa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.2-GGUF | 1,7 B | no disponible | LFM Open License v1.0 | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigacion experimental: la propia model card advierte de que las salidas pueden ser inexactas, sesgadas o inseguras y no constituyen asesoramiento profesional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Cobertura idiomatica limitada a polaco e ingles; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la model card; el valor de 8192 del ejemplo es una configuracion de despliegue, no una garantia del modelo.
- Restriccion de licencia: la LFM Open License v1.0 condiciona el uso comercial a que el usuario o su entidad juridica no superen un umbral de 10 millones de dolares de ingresos anuales (seccion 5).
- Requiere un runtime de llama.cpp con soporte LFM3 (b11960 o posterior); versiones anteriores fallan con "unsupported architecture".
- El modo de razonamiento no esta disponible en esta plantilla de chat (etiquetas think cerradas).
- Sin historial de adopcion: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Licencia LFM Open License v1.0: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2-GGUF/blob/main/LICENSE
