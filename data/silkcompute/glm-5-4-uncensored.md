# silkcompute/GLM-5.4-Uncensored

## Resumen
GLM-5.4-Uncensored es una versión abliterada de zai-org/GLM-5.4, publicada por silkcompute en Hugging Face el 23 de diciembre de 2026. La abliteración elimina del propio peso del modelo el comportamiento de rechazo (refusal), y Silk Compute no añade ningún filtro de contenido adicional. Según la model card, está orientado a código y a ejecuciones largas de agentes.

El modelo acepta texto e imágenes como entrada (pipeline image-text-to-text), soporta razonamiento configurable con tres niveles (`low`, `high`, `max`) y llama a herramientas. La ventana de contexto especificada es de 1.048.576 tokens, con un máximo de salida de 131.072 tokens, y la precisión indicada es FP8.

Es relevante ahora por dos motivos: por un lado, el contexto de más de un millón de tokens y el soporte de tool calling lo sitúan en la categoría de modelos para agentes autónomos y tareas de código a largo plazo; por otro, en el momento de redactar esta ficha los pesos no están subidos al repositorio, por lo que el único acceso es la API alojada de Silk Compute con el identificador `glm-5.4-uncensored`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; el modelo base es zai-org/GLM-5.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Maximo de salida | 131.072 tokens |
| Tipos de cuantizacion | FP8 (precision indicada); no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos aun no estan subidos al repositorio) |
| Entradas | texto e imagenes |
| Modo de razonamiento | low, high, max |

## Arquitectura y entrenamiento
La model card no proporciona detalles sobre la arquitectura del modelo ni sobre su proceso de entrenamiento: no indica número de parámetros, tipo de transformer o si emplea mezcla de expertos (MoE), ni número de tokens de entrenamiento, composición del dataset o uso de RLHF o DPO.

Lo único que se documenta es la técnica de ajuste aplicada por silkcompute: abliteración, es decir, una modificación a nivel de pesos para eliminar el comportamiento de rechazo heredado del modelo base zai-org/GLM-5.4. No se indican los detalles de ese procedimiento ni cómo afecta al rendimiento del modelo.

## Capacidades
- Generación de texto en inglés con modo de razonamiento configurable en tres niveles (`low`, `high`, `max`).
- Generación y edición de código, con el modelo base declarado como orientado a programación.
- Soporte de tool calling y function calling.
- Uso en agentes y ejecuciones de varios pasos (la model card lo describe como orientado a "long agent runs").
- Entrada multimodal de texto e imágenes (pipeline image-text-to-text).
- Compatibilidad con clientes OpenAI y Anthropic mediante la API de Silk Compute.
- Integración documentada con Claude Code, Codex, OpenCode, Cursor y Hermes Agent mediante el CLI `npx silkcompute`.
- Sin filtro de contenido adicional por parte de Silk Compute (comportamiento de rechazo eliminado en los pesos).

## Casos de uso
- Refactorización de código en pipelines de CI/CD: el modelo puede recibir fragmentos de repositorio y proponer migraciones o refactorizaciones, aprovechando su contexto de 1.048.576 tokens para incluir varios ficheros a la vez; la model card incluye como ejemplo la refactorización de una migración de SQLite.
- Agentes de desarrollo con varias herramientas: el soporte de tool calling y el modo de razonamiento permiten construir flujos de varios pasos que leen ficheros, ejecutan comandos y corrigen errores de forma iterativa.
- Asistentes integrados en editores (Cursor, Claude Code, Codex, OpenCode): el CLI `npx silkcompute` configura el acceso a la API para estos clientes, lo que facilita su uso como backend de codificación asistida.
- Revisión de código a gran escala: la ventana de contexto permite analizar repositorios completos o conjuntos de cambios extensos, con salida de hasta 131.072 tokens para informes detallados.
- Análisis de documentación técnica con imágenes: al aceptar texto e imágenes, puede extraer información de diagramas de arquitectura, capturas o esquemas junto con documentación textual.
- Tareas de código y contenido sin rechazos: la abliteración está pensada para entornos donde se requiere que el modelo no se niegue a responder; es adecuado solo en contextos con marcos de seguridad propios, ya que no hay filtros adicionales.
- Ejecuciones de agentes de larga duración: el contexto de más de un millón de tokens y el razonamiento en nivel `max` permiten mantener registros extensos de conversación y estado de herramientas en una sola ventana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. La model card no indica número de parámetros ni el tamaño del modelo, por lo que no es posible estimar requisitos de memoria; la precisión indicada es FP8.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos no están subidos al repositorio, por lo que no hay despliegue local documentado. El acceso actual es exclusivamente mediante la API alojada de Silk Compute (`https://api.silkcompute.com`), compatible con clientes OpenAI y Anthropic.
- Latencia y throughput: no disponible.
- Nota: Silk Compute declara que no almacena prompts ni salidas del modelo.

## Comparativa con modelos similares
No hay datos suficientes en la información proporcionada para comparar parámetros, rendimiento o licencia con modelos alternativos. Se puede señalar únicamente la relación con su modelo base:

| Modelo | Autoria | Contexto | Precision | Modo de razonamiento | Acceso a pesos | Licencia |
|---|---|---|---|---|---|---|
| GLM-5.4-Uncensored | silkcompute (sobre zai-org/GLM-5.4) | 1.048.576 tokens | FP8 | low, high, max | No (solo API; pesos pendientes) | no disponible |
| GLM-5.4 | zai-org | no disponible | no disponible | no disponible | Repositorio de Hugging Face (zai-org/GLM-5.4) | no disponible |

La diferencia declarada entre ambos es la abliteración: en la versión de silkcompute se elimina el comportamiento de rechazo de los pesos y se añade soporte de API compatible con clientes OpenAI y Anthropic.

## Limitaciones y advertencias
- Pesos no publicados: en el momento de la ficha el repositorio no contiene los pesos; el modelo solo está disponible a través de la API alojada de Silk Compute.
- Licencia no disponible: no se indica la licencia, lo que impide determinar si se permite el uso comercial o la redistribución; conviene consultar con silkcompute antes de usar el modelo en producción.
- Eliminación del comportamiento de rechazo: la abliteración y la ausencia de filtros en Silk Compute implican que el modelo puede generar contenido que el modelo base rechazaría; se debe aplicar una capa de seguridad y moderación propia si el despliegue está expuesto a usuarios finales.
- Riesgo de alucinación: no hay datos de benchmarks ni de evaluación de fiabilidad; la abliteración puede reducir además el rendimiento en tareas alineadas, aunque no se documenta impacto alguno.
- Idiomas: solo se declara inglés (`en`); no hay soporte documentado de castellano ni de otros idiomas.
- Contexto y multimodalidad: aunque se declara un contexto de 1.048.576 tokens, no se documenta cómo se comporta el modelo con ventanas muy largas ni con entradas de imagen.
- Sin datos de entrenamiento ni de arquitectura publicados: no se puede verificar la composición del dataset, el número de parámetros ni los requisitos de hardware para un despliegue propio.
- Fecha de actualización reciente (23 de diciembre de 2026) y 0 descargas/0 likes en el momento de la consulta; el ecosistema de uso y la comunidad alrededor del modelo son todavía inexistentes.

## Enlaces
- Hugging Face: https://huggingface.co/silkcompute/GLM-5.4-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Página del modelo en Silk Compute: https://silkcompute.com/models/glm-5.4-uncensored?utm_source=huggingface&utm_medium=model_card&utm_campaign=glm-5.4-uncensored
- Documentación de inicio rápido: https://silkcompute.com/docs/quickstart?utm_source=huggingface&utm_medium=model_card&utm_campaign=glm-5.4-uncensored
- Guía del CLI: https://silkcompute.com/docs/cli?utm_source=huggingface&utm_medium=model_card&utm_campaign=glm-5.4-uncensored
- Endpoint de la API: https://api.silkcompute.com
