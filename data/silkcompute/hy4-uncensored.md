# silkcompute/Hy4-Uncensored

## Resumen

Hy4-Uncensored es una variante "abliterated" de tencent/Hy4, el modelo multimodal de referencia de Tencent para lectura de contexto largo y ejecución de agentes. Silk Compute, el autor del repositorio, elimina el comportamiento de rechazo del modelo original y lo distribuye exclusivamente como servicio gestionado a través de su propia API, sin publicar pesos descargables en Hugging Face.

El modelo acepta entradas de texto e imagen y ofrece tres niveles de esfuerzo de razonamiento (`low`, `high` y `max`). Su ventana de contexto alcanza 1.048.576 tokens con una salida máxima de 65.536 tokens, lo que lo sitúa en la categoría de modelos de contexto ultra-largo orientados a tareas de agente y análisis de documentos extensos.

La relevancia de esta ficha radica en que se trata de un despliegue comercial con precios públicos (1,60 USD por millón de tokens de entrada, 0,30 USD en caché y 3,20 USD de salida, tarifas de diciembre de 2026) y compatibilidad con las APIs de OpenAI y Anthropic, lo que facilita su integración en agentes de programación como Claude Code, Codex, OpenCode o Cursor mediante el CLI `npx silkcompute`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de tencent/Hy4; multimodal texto-imagen) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 (precisión de servicio en la API) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen pesos; solo API) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna de Hy4-Uncensored en la documentación disponible. Se sabe que deriva de tencent/Hy4, descrito por el autor como el modelo multimodal insignia de Tencent para lectura de contexto largo y ejecución de agentes, y que la variante ha sido sometida a un proceso de "abliteration" para eliminar el comportamiento de rechazo del modelo base.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal. El modelo se sirve en precisión FP8 y expone tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`), lo que sugiere un modo de razonamiento configurable, aunque no se detalla su implementación.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Comprensión de imágenes (pipeline `image-text-to-text`), con entradas multimodales de texto e imagen.
- Soporte de tool calling y function calling, según las etiquetas del repositorio.
- Orientado a agentes de programación y razonamiento multi-paso (`coding-agents`, `reasoning`).
- Contexto ultra-largo de 1.048.576 tokens, adecuado para lectura de repositorios, documentos extensos y sesiones de agente prolongadas.
- Comportamiento de rechazo eliminado (abliterated) y sin filtro de contenido adicional por parte de Silk Compute.
- Compatibilidad con las APIs de OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Agentes de programación integrados en IDE: el modelo puede conectarse a Claude Code, Codex, OpenCode, Cursor o Hermes Agent mediante `npx silkcompute`, aprovechando el soporte de tool calling y la ventana de 1.048.576 tokens para mantener el contexto de un repositorio completo durante sesiones largas.
- Análisis de bases de código extensas: con más de un millón de tokens de contexto, es posible cargar varios servicios o módulos completos y comparar su manejo de errores, como ilustra el ejemplo de la model card con dos servicios en Go.
- Revisión de documentación técnica y contratos: la entrada de imágenes permite procesar diagramas, capturas de pantalla y documentos escaneados junto con texto, útil en auditorías y revisiones legales o de arquitectura.
- Pipelines de CI/CD con agentes autónomos: la compatibilidad con las APIs de OpenAI y Anthropic facilita sustituir el backend de herramientas existentes sin reescribir el cliente, manteniendo razonamiento multi-paso en tareas de corrección y refactorización.
- Asistentes de investigación sobre corpus largos: lectura y síntesis de informes, papers o expedientes que superan la ventana de modelos convencionales, con salidas de hasta 65.536 tokens.
- Escenarios que requieren ausencia de rechazos: análisis de seguridad ofensiva, pruebas de penetración o investigación de contenido sensible donde el modelo base bloquearía solicitudes legítimas.
- Procesamiento multimodal en producción: extracción de información de capturas, gráficos o imágenes combinadas con texto en flujos de atención al cliente o back-office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se distribuyen pesos descargables: el modelo solo está disponible como API gestionada por Silk Compute, por lo que no requiere hardware propio.
- No es posible ejecutarlo en GPU de consumo (RTX 4090, etc.) ni en instancias propias con vLLM, llama.cpp, Ollama o TGI, al no existir artefactos de pesos en el repositorio.
- El acceso se realiza mediante el endpoint `https://api.silkcompute.com` con claves de API de Silk Compute.
- No se han publicado datos de latencia ni throughput del servicio.
- La precisión de servicio es FP8, según la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Modalidades | Contexto | Precio entrada / caché / salida (USD por 1M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silkcompute/Hy4-Uncensored | Texto, imágenes | 1.048.576 | 1,60 / 0,30 / 3,20 | no disponible | Solo API |
| silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored | Texto, imágenes | no disponible | 0,24 / 0,038 / 0,90 | no disponible | Solo API |
| silkcompute/Kimi-K3.1-Pro-Uncensored | Texto, imágenes, vídeo | no disponible | 2,80 / 0,28 / 8,00 | no disponible | Solo API |
| silkcompute/GLM-5.3-Uncensored | Texto | no disponible | 1,50 / 0,30 / 3,00 | no disponible | Solo API |

Hy4-Uncensored se posiciona como la opción de contexto más largo de la familia Silk Compute, con un precio intermedio entre DeepSeek-V4.1-Flash y Kimi-K3.1-Pro. No se dispone de datos de parámetros ni de benchmarks para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- El modelo está "abliterated": se ha eliminado el comportamiento de rechazo y Silk Compute no aplica filtro de contenido, lo que traslada al usuario la responsabilidad sobre el uso y el cumplimiento normativo.
- No se distribuyen pesos: existe dependencia total del servicio de Silk Compute y de sus condiciones comerciales.
- La licencia no está especificada en el repositorio, por lo que no puede confirmarse el régimen de uso comercial ni las obligaciones derivadas del modelo base tencent/Hy4.
- El idioma soportado es únicamente inglés según la etiqueta del repositorio; el rendimiento en castellano no está garantizado.
- No hay información sobre sesgos, tasa de alucinación ni evaluación de seguridad del proceso de abliteration.
- No se han publicado benchmarks que permitan validar la calidad del modelo ni compararlo con el base tencent/Hy4.
- Los precios indicados corresponden a diciembre de 2026 y pueden variar; la model card remite a la página del modelo para tarifas en vivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso público verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/Hy4-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4
- Página del modelo y precios: https://silkcompute.com/models/hy4-uncensored
- Documentación de inicio rápido: https://silkcompute.com/docs/quickstart
- Documentación del CLI: https://silkcompute.com/docs/cli
- Blog con benchmarks y guía: https://silkcompute.com/blog/hy4-uncensored
- Registro para obtener clave de API: https://platform.silkcompute.com/signup
- DeepSeek-V4.1-Flash-1214-Uncensored: https://huggingface.co/silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored
- Kimi-K3.1-Pro-Uncensored: https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored
- GLM-5.3-Uncensored: https://huggingface.co/silkcompute/GLM-5.3-Uncensored
- GLM-5.3-Flash-Uncensored: https://huggingface.co/silkcompute/GLM-5.3-Flash-Uncensored
- Qwen4-35B-A3B-Uncensored: https://huggingface.co/silkcompute/Qwen4-35B-A3B-Uncensored
- Ergo-1.0-Cyber: https://huggingface.co/silkcompute/Ergo-1.0-Cyber
