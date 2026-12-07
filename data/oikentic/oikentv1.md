# Oikentic/OikentV1

## Resumen

OikentV1 es un modelo de lenguaje publicado por Oikentic en Hugging Face con un total de 1.543.714.304 parámetros (aproximadamente 1,54 mil millones) almacenados en formato safetensors. El repositorio ocupa 3,1 GB, lo que es coherente con un modelo denso de ese tamaño en precisión de 16 bits. La model card disponible no describe el modelo en sí, sino la aplicación "Oikent Chat 2.4.1", un espacio de trabajo de chat local que carga los pesos de `Oikentic/Oikent1` mediante Hugging Face Transformers.

La información pública no detalla la arquitectura interna, los datos de entrenamiento, los idiomas soportados ni la licencia. La model card se centra en las capacidades de la aplicación que lo acompaña: un agente de programación con cambios multiarchivo revisables, validación estática, journal de deshacer persistente en SQLite y un sandbox Docker con montaje de solo lectura por defecto. También menciona soporte de imágenes (pegado y arrastre en la interfaz), lo que sugiere cierta capacidad multimodal, aunque no se confirma en las especificaciones.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos pequeños empaquetados dentro de aplicaciones de escritorio con flujos de agente revisables y controles de seguridad explícitos. No obstante, la dependencia de un servicio de verificación de acceso remoto (`OIKENTIC_ACCESS_URL` y `OIKENTIC_ACCESS_KEY`) condiciona su uso y debe evaluarse con cuidado antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (~1,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. El tamaño de 1,54 mil millones de parámetros y el formato safetensors son compatibles con un transformer denso, pero no se confirma si emplea atención lineal, mezcla de expertos, arquitectura híbrida SSM o alguna innovación concreta. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La model card describe únicamente la capa de aplicación: un agente de programación que recibe contenidos de hasta seis archivos existentes (250 KB por archivo y 1 MB total), devuelve un changeset JSON completo y exige aprobación explícita del usuario antes de aplicar cambios. El servidor valida el JSON, rechaza rutas fuera del conjunto seleccionado y aplica comprobaciones SHA-256 optimistas con rollback por archivo. Estas son características del entorno de ejecución, no del modelo, y no aportan información sobre su entrenamiento.

## Capacidades

- Generación de texto conversacional dentro de la aplicación Oikent Chat.
- Soporte de imágenes en la interfaz (pegado, arrastre y selector), lo que sugiere entrada multimodal, aunque no se especifica el mecanismo.
- Generación de código y cambios multiarchivo en formato JSON estructurado, limitados a seis archivos por operación.
- Planificación de cambios con previsualización antes/después, comandos de verificación recomendados y riesgos residuales declarados.
- Integración con un agente de programación con sandbox Docker de solo lectura por defecto.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso más allá del flujo del agente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia conversacional local: la aplicación Oikent Chat permite mantener conversaciones multi-turno con historial agrupado por fecha, búsqueda y controles de renombrado y borrado, adecuado para entornos donde se prefiere no enviar datos a la nube.
- Edición de código supervisada: el agente recibe hasta seis archivos seleccionados y propone un changeset revisable, útil para refactorizaciones acotadas con aprobación humana obligatoria.
- Revisión de cambios con validación estática: el flujo parsea Python, JSON, TOML, XML/SVG y JavaScript antes de aplicar cambios, lo que reduce el riesgo de introducir errores sintácticos en pipelines de integración.
- Recuperación ante fallos en sandbox: cuando un comando falla, el modelo recibe la salida del error y genera un nuevo changeset solo de revisión, sin aplicar reparaciones automáticas.
- Detección básica de secretos: el escaneo advisory marca patrones de claves privadas, AWS y tokens de GitHub, útil como primera barrera en revisiones de código.
- Prototipado de agentes con journal persistente: el historial de deshacer en SQLite sobrevive a reinicios del backend, lo que facilita experimentar con flujos de agente en estaciones de trabajo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de ~1,54 mil millones de parámetros en FP16 se requieren aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, así como en A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: previsiblemente sí, aunque no hay confirmación oficial ni requisitos publicados.
- Opciones de despliegue: la aplicación usa Hugging Face Transformers; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de tamaño similar.

## Limitaciones y advertencias

- La licencia no está publicada, por lo que no puede confirmarse si se permite uso comercial.
- El modelo depende de un servicio de verificación de acceso remoto (`OIKENTIC_ACCESS_URL` y `OIKENTIC_ACCESS_KEY`) antes de cada generación, lo que introduce una dependencia externa y posibles implicaciones de privacidad.
- No se documentan sesgos conocidos, pero al no haber información sobre datos de entrenamiento, no pueden descartarse.
- Riesgo de alucinación inherente a los modelos de lenguaje; en el flujo de agente se mitiga con revisión humana obligatoria y validación estática, pero el propio autor advierte que un parseo correcto no garantiza corrección en tiempo de ejecución.
- El escaneo de secretos es advisory y no exhaustivo; no debe considerarse una barrera de seguridad completa.
- Límites operativos del agente: máximo seis archivos, 250 KB por archivo y 1 MB total; planes que excedan el contexto o el presupuesto de tokens se rechazan en lugar de aplicarse parcialmente.
- El montaje Docker es de solo lectura por defecto; habilitar escritura requiere una decisión explícita del operador.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para casos multilingües o de contexto largo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oikentic/OikentV1
- Guía de alojamiento local (referenciada en la model card): LOCAL_HOSTING_GUIDE.md
- Guía de conexión al servicio (referenciada en la model card): SERVICE_CONNECTION_GUIDE.md
