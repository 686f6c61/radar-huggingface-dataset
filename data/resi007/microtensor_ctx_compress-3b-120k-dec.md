# Resi007/microtensor_ctx_compress-3b-120k-dec

## Resumen

`microtensor_ctx_compress-3b-120k-dec` es un artefacto de envío (submission artifact) para la arena `ctx_compress-3b-120k-dec` de la plataforma Microtensor, publicado por el usuario Resi007. No se trata de un modelo de lenguaje al uso, sino de un paquete de componentes que incluye el modelo especialista (`slm`), un arnés de ejecución (`harness`) y un mecanismo de reparación (`escalation`), sin router. El modelo especialista real reside en un repositorio companion separado, `mt_slm_ctx_compress-3b-120k-dec`, referenciado en el `manifest.json`.

La tarea que aborda es la compresión de contexto de sesiones de trabajo con herramientas: dado un historial completo de una sesión de desarrollo (peticiones, llamadas a funciones, ficheros editados, excepciones), el sistema genera un resumen estructurado en nueve secciones con un formato fijo. El modelo de 3B parámetros escribe únicamente las secciones que requieren generación (lista numerada de ficheros y excepciones ocurridas), mientras que un lector determinista en `harness/compact/` rellena el resto.

La relevancia de este artefacto es acotada: se trata de un envío a una competición interna de Microtensor, con licencia propia `microtensor-submission` y sin descargas ni likes en el momento de la consulta. Su interés técnico radica en el diseño híbrido modelo-determinista para comprimir contexto con un coste de tokens reducido (alrededor de 100 tokens menos por ítem según la model card) y en la estrategia de reparación sin modelo ante fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto es un paquete de servicio; el modelo especialista vive en repositorio companion) |
| Parametros totales | 3B (según el nombre del repositorio y la referencia al modelo especialista) |
| Parametros activos | no disponible |
| Longitud de contexto | 120k (según el sufijo `120k` del nombre) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (licencia `other`, enlace a términos de Microtensor) |
| Formato de pesos | no disponible (el artefacto contiene `main.py`, `manifest.json`, `config.json` y `harness/`; los pesos están en el repositorio companion) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo especialista de 3B parámetros: no se detalla si es un transformer denso, MoE o híbrido, ni se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El nombre sugiere una ventana de contexto de 120k tokens y el sufijo `dec` podría indicar una variante orientada a decodificación, pero esto no se confirma en la documentación.

Lo que sí se documenta es la innovación a nivel de sistema: el modelo se entrena para escribir texto alrededor de una lista de ficheros generada por un lector determinista. El lector en `harness/compact/` escribe las secciones uno y dos y el encabezado de la tercera al inicio del turno del modelo; la llamada se detiene en el quinto encabezado mediante stop string, y el lector añade las secciones cinco a nueve. El modelo continúa el texto como en entrenamiento y genera aproximadamente 100 tokens menos por ítem. Los parámetros `harness.reader_head` y `harness.reader_tail` de `config.json` permiten desactivar cada mitad y que el modelo escriba esas secciones por sí mismo. Con `harness.key_files` activo, el modelo responde a la línea `Key files:` con doce entradas (ficheros modificados en orden de primera edición, luego los abiertos primero) en lugar de los aproximadamente treinta y cinco ficheros que nombraría una llamada a herramienta.

## Capacidades

- Compresión de contexto de sesiones de desarrollo con herramientas: genera un resumen estructurado en nueve secciones a partir de la sesión canónica completa.
- Escritura de la lista numerada de ficheros de la sesión (sección tres) y de las excepciones ocurridas (sección cuatro).
- Respuesta a la línea `Key files:` con un subconjunto priorizado de doce ficheros clave.
- Ejecución en una sola llamada al modelo por ítem, sin chunking ni segunda llamada.
- Validación de formato mediante una compuerta del arena: nueve encabezados en orden, nada antes del primero y sin truncamiento en el presupuesto de tokens.
- Verificación de fundamentación en la sesión: se detectan identificadores que no aparecen en la sesión y se cuentan ficheros, excepciones y símbolos omitidos según el grader público.
- Reparación determinista sin modelo ante fallos (error, timeout, malformado o truncado), usando solo la biblioteca estándar.
- Eliminación de texto añadido a una respuesta del modelo (`SYSTEM NOTE: ...`) tratado como contenido.
- Sin aleatoriedad, sin escritura de ficheros y sin acceso de red más allá de las cuatro URL de servicio.
- No soporta tool calling general, agentes multi-paso, visión, audio ni modo de razonamiento extendido; sus capacidades están acotadas a la tarea de compresión de contexto.

## Casos de uso

- Compresión de historiales de sesión en asistentes de código: el sistema toma la sesión completa (petición inicial, llamadas a funciones, ficheros editados, excepciones) y produce un resumen de nueve secciones que un agente posterior puede consumir sin arrastrar todo el historial, aprovechando la ventana de 120k tokens para sesiones largas.
- Reducción de coste en pipelines de agentes: al delegar las secciones mecánicas a un lector determinista y limitar la generación del modelo a unas pocas secciones, se ahorran aproximadamente 100 tokens por ítem frente a una generación completa, lo que se traduce en menor latencia y coste en flujos con muchos ítems.
- Generación de resúmenes de depuración: la sección de excepciones y la de ficheros clave permiten reconstruir qué falló y qué se tocó en una sesión, útil para informes automáticos de incidencias en CI/CD.
- Priorización de ficheros relevantes: con `harness.key_files` activo, el modelo selecciona doce ficheros clave (modificados primero, luego abiertos) en lugar de los treinta y cinco que nombrarían las llamadas a herramienta, lo que facilita la revisión humana de cambios.
- Tolerancia a fallos en producción: cuando la llamada al modelo falla o el borrador no valida, el lector determinista escribe el resumen desde la sesión sin coste adicional de tokens ni latencia, lo que hace el sistema adecuado para entornos donde la disponibilidad del modelo no está garantizada.
- Integración en plataformas de evaluación tipo arena: el artefacto sirve como envío reproducible para la arena `ctx_compress-3b-120k-dec`, con endpoints `/system/run`, `/harness/run` y `/escalation/repair` derivados de la plantilla de minero de Microtensor.
- Auditoría de sesiones: la validación de fundamentación (identificadores inexistentes, ficheros y excepciones omitidos) permite detectar resúmenes que alucinan contenido y sustituirlos por la versión determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo especialista es de 3B parámetros, pero no se especifica la cuantización ni el formato de pesos, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; un modelo de 3B en FP16 requeriría del orden de 6 GB de VRAM solo para pesos, pero este dato no se confirma en la documentación.
- Opciones de despliegue: el artefacto se sirve mediante `main.py` con los endpoints `/system/run`, `/harness/run` y `/escalation/repair`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la llamada al modelo está limitada a 1.024 tokens nuevos y que un ítem fallido no añade tokens ni latencia extra gracias a la reparación determinista, pero no se aportan cifras absolutas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (compresión de contexto de sesiones con herramientas) ni alternativas de 3B parámetros con ventana de 120k y licencia equivalente.

## Limitaciones y advertencias

- El artefacto no es un modelo de propósito general: solo realiza la tarea de compresión de contexto en el formato de nueve secciones de la arena, y no admite tool calling, agentes ni otras capacidades.
- La licencia `microtensor-submission` es una licencia `other` con términos en `https://www.microtensor.cloud/terms`; no se detalla si permite uso comercial, por lo que debe revisarse antes de cualquier despliegue en producción.
- No se especifican los idiomas soportados; la tarea y los prompts de la arena están en inglés según la documentación, y no hay garantía de funcionamiento en castellano u otros idiomas.
- Riesgo de alucinación acotado pero presente: el modelo puede generar identificadores que no aparecen en la sesión o omitir ficheros, excepciones y símbolos; la compuerta de validación y el contador del grader público mitigan este riesgo, pero no lo eliminan.
- La reparación determinista sustituye al modelo ante cualquier fallo, lo que puede producir resúmenes correctos en formato pero menos informativos que los generados.
- El sistema no activa escalado (`route` es siempre `local`) y no tiene acceso de red más allá de las cuatro URL de servicio, lo que limita su integración con servicios externos.
- La llamada al modelo está limitada a 1.024 tokens nuevos; una respuesta que alcanza el límite se considera truncada y se repara, lo que puede descartar contenido válido en sesiones muy densas.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción ni comunidad que lo respalde.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Resi007/microtensor_ctx_compress-3b-120k-dec
- Términos de licencia de Microtensor: https://www.microtensor.cloud/terms
- Repositorio companion del modelo especialista: `mt_slm_ctx_compress-3b-120k-dec` (referenciado en `manifest.json`, sin URL directa en la información disponible)
