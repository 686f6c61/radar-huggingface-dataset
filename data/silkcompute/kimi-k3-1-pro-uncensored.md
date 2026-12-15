# silkcompute/Kimi-K3.1-Pro-Uncensored

## Resumen

Kimi K3.1 Pro Uncensored es una variante "abliterated" de moonshotai/Kimi-K3.1-Pro, distribuida por silkcompute. El termino abliterated indica que el comportamiento de rechazo ha sido eliminado de los pesos del modelo, de modo que el modelo no declina peticiones que el modelo base rechazaria. Silk Compute lo ofrece exclusivamente como servicio de API, sin publicar pesos descargables en el repositorio de Hugging Face.

El modelo acepta texto, imagenes y video como entrada, con una ventana de contexto de 1.048.576 tokens y una salida maxima de 131.072 tokens. Por defecto opera con esfuerzo de razonamiento "max", con opciones "low" y "high". Esta orientado a agentes de programacion, investigacion de seguridad y generacion de salidas largas.

Su relevancia radica en que combina una ventana de contexto de un millon de tokens con capacidades multimodales (imagen y video) y compatibilidad con las APIs de OpenAI (Chat Completions y Responses) y Anthropic (Messages), lo que facilita su integracion en herramientas de agentes de codigo existentes. La precision declarada es MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (precision declarada en la API) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (solo se sirve via API; no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (tipo de transformer, si es MoE, numero de capas o dimensiones), ni sobre los datos de entrenamiento del modelo base moonshotai/Kimi-K3.1-Pro. La informacion disponible indica unicamente que esta variante es un build abliterated del modelo base, es decir, una modificacion de los pesos que elimina el comportamiento de rechazo. No se detalla la tecnica concreta de abliteration empleada ni si hubo ajuste posterior (fine-tuning, RLHF o DPO).

La model card tampoco documenta innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion particulares. El unico dato tecnico de despliegue es la precision MXFP4 utilizada en el servicio de API.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: "max" (por defecto), "high" y "low".
- Capacidades multimodales de entrada: texto, imagenes y video (pipeline image-text-to-text).
- Soporte de tool calling y function calling, segun las etiquetas del modelo.
- Orientado a agentes de programacion (coding-agents) y razonamiento multi-paso.
- Salidas largas: hasta 131.072 tokens de salida maxima.
- Contexto muy largo: 1.048.576 tokens, adecuado para repositorios de codigo completos o documentos extensos.
- Comportamiento sin rechazo (abliterated) y sin filtro de contenido adicional por parte del proveedor.
- Compatibilidad de API con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Uso previsto declarado para investigacion de seguridad y red-teaming.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede integrarse en Claude Code, Codex, OpenCode, Cursor o Hermes Agent mediante el CLI `npx silkcompute`. Su contexto de 1.048.576 tokens permite cargar repositorios completos o multiples ficheros y mantener el estado de la tarea a lo largo de sesiones largas.
- Analisis de codigo multihilo y depuracion de concurrencia: con tool calling y contexto de un millon de tokens, puede rastrear el orden de bloqueos en estructuras de datos complejas y senalar rutas de interbloqueo, como muestra el ejemplo de la model card.
- Investigacion de seguridad y red-teaming: al no aplicar filtros de contenido ni rechazo en los pesos, es adecuado para generar escenarios de ataque, analizar vulnerabilidades y redactar informes de seguridad sin bloqueos.
- Revision de documentacion tecnica extensa: la ventana de contexto permite analizar manuales, especificaciones o contratos de gran volumen, incluyendo diagramas e imagenes adjuntas.
- Analisis de video y contenido visual: al aceptar video e imagenes como entrada, puede resumir grabaciones, extraer informacion de capturas de pantalla o revisar interfaces de usuario.
- Generacion de salidas largas: con 131.072 tokens de salida maxima, es util para redactar documentacion extensa, informes o codigo de gran tamano en una sola generacion.
- Integracion en pipelines existentes: gracias a la compatibilidad con las APIs de OpenAI y Anthropic, puede sustituir al modelo por defecto en aplicaciones ya construidas sobre esos SDK sin reescribir el codigo de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es posible ejecutar el modelo en local: Silk Compute no publica pesos descargables en el repositorio de Hugging Face y lo ofrece unicamente como API.
- VRAM estimada para inferencia local: no disponible (no hay pesos publicados).
- GPU recomendadas: no aplica para despliegue local; el acceso es via API en `https://api.silkcompute.com`.
- Compatibilidad con GPU de consumo: no disponible, al no existir pesos descargables.
- Opciones de despliegue: API HTTP compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages; CLI `npx silkcompute` para configurar agentes de codigo.
- Latencia y throughput: no disponibles.
- Precio declarado (diciembre de 2026): 2,80 USD por millon de tokens de entrada, 0,28 USD por millon de tokens cacheados y 8,00 USD por millon de tokens de salida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros para comparar el rendimiento con alternativas. La model card menciona otros modelos del mismo proveedor, que se recogen a continuacion con los datos disponibles:

| Modelo | Modalidades | Entrada / Cacheado / Salida por 1M |
|---|---|---|
| Kimi K3.1 Pro Uncensored | Texto, imagenes, video | 2,80 / 0,28 / 8,00 USD |
| DeepSeek-V4.1-Flash-1214-Uncensored | Texto, imagenes | 0,24 / 0,038 / 0,90 USD |
| GLM-5.3-Uncensored | Texto | 1,50 / 0,30 / 3,00 USD |
| GLM-5.3-Flash-Uncensored | Texto, imagenes | 0,24 / 0,06 / 1,00 USD |
| Qwen4-35B-A3B-Uncensored | Texto, imagenes, video | 0,10 / 0,012 / 0,30 USD |
| Hy4-Uncensored | Texto, imagenes | 1,60 / 0,30 / 3,20 USD |
| Ergo-1.0-Cyber | Texto | 1,20 / 0,036 / 3,60 USD |

No se dispone de datos de parametros, contexto ni rendimiento de estos modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de filtros de contenido: al ser un modelo abliterated y sin filtro adicional del proveedor, puede generar contenido danino, ilegal o inseguro. No es adecuado para aplicaciones de cara al publico sin una capa de moderacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como cualquier modelo generativo, puede producir informacion incorrecta con apariencia de certeza.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia no disponible: no se especifican los terminos de uso, lo que impide confirmar si el uso comercial esta permitido o que restricciones aplican.
- Sin pesos descargables: el modelo solo puede usarse a traves de la API de Silk Compute, lo que implica dependencia del proveedor, costes por token y envio de datos a un servicio externo (aunque el proveedor declara que no almacena prompts ni salidas).
- Trazabilidad limitada: al no documentarse la arquitectura, los datos de entrenamiento ni la tecnica de abliteration, es dificil auditar el comportamiento del modelo o reproducir su entrenamiento.
- Precios sujetos a cambio: la tabla de precios corresponde a diciembre de 2026 y debe verificarse en la pagina del modelo.
- Contexto de un millon de tokens: aunque la ventana es amplia, no se han publicado datos sobre la degradacion de la calidad en contextos muy largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Pagina del modelo y precios: https://silkcompute.com/models/kimi-k3.1-pro-uncensored
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Documentacion del CLI: https://silkcompute.com/docs/cli
- Blog con benchmarks y guia: https://silkcompute.com/blog/kimi-k3-1-uncensored
- Registro para obtener clave de API: https://platform.silkcompute.com/signup
- Otros modelos del proveedor:
  - https://huggingface.co/silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored
  - https://huggingface.co/silkcompute/GLM-5.3-Uncensored
  - https://huggingface.co/silkcompute/GLM-5.3-Flash-Uncensored
  - https://huggingface.co/silkcompute/Qwen4-35B-A3B-Uncensored
  - https://huggingface.co/silkcompute/Hy4-Uncensored
  - https://huggingface.co/silkcompute/Ergo-1.0-Cyber
