# PrompttoPage/prompt-to-page-native-0.3-granite-4.1-3b-spec

## Resumen

Prompt to Page native 0.3 (Granite 4.1 3B, spec mode) es un ajuste fino del modelo IBM Granite 4.1 3B desarrollado por Courtney Allen para el proyecto independiente Prompt to Page. A diferencia de un modelo conversacional general, su función es generar una página de prototipo de servicio público como una especificación estructurada en JSON (formato `ptp-page/0.1.1`), no como HTML. La aplicación de escritorio Prompt to Page se encarga de transformar esa especificación en HTML compatible con GOV.UK Frontend o USWDS.

El modelo parte de la arquitectura de Granite 4.1 3B de IBM (publicado bajo Apache 2.0) y se ha especializado mediante un ajuste fino LoRA fusionado en los pesos base, seguido de conversión a GGUF y cuantización a Q4_K_M con llama.cpp. Con 3.402.836.480 parámetros totales, está diseñado para ejecutarse localmente dentro de la aplicación mediante un servidor llama.cpp integrado.

Es relevante ahora porque ejemplifica un patrón de modelos pequeños, altamente especializados y desplegables en local para tareas de generación estructurada con validación por esquema. El modelo se encuentra en estado beta, no tiene puntuación de calidad asignada y la aplicación nunca lo recomienda automáticamente. Está pensado exclusivamente para generar páginas nuevas en inglés con dos sistemas de diseño concretos (GOV.UK y USWDS) y seis tipos de página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de IBM Granite 4.1 3B) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base IBM Granite 4.1 3B, que conserva la arquitectura transformer del original. El proceso de adaptación consistió en un ajuste fino LoRA fusionado en los pesos base, seguido de conversión a GGUF y cuantización a Q4_K_M usando llama.cpp b9784. Los archivos del modelo base no se editaron.

El conjunto de datos de entrenamiento, denominado `e2-5`, contiene 1.774 registros: 1.038 para GOV.UK y 736 para USWDS, divididos en 1.689 para entrenamiento y 85 para validación. Cada registro es un turno de chat compuesto por un system prompt, una petición de página y un objetivo en formato JSON `ptp-page/0.1.1`. Los datos se generaron mediante scripts que ensamblan cadenas fijas (nombres de servicio, preguntas, etiquetas, opciones, textos de guía, encabezados y formas de petición); no se ejecutó ningún modelo para producir los registros ni los objetivos. Los scripts y las cadenas se escribieron con la asistencia de Claude Code, por lo que el autor advierte que no sería exacto afirmar que el conjunto de datos no contiene salida de ningún modelo. Los patrones de componentes y nombres de clase provienen de GOV.UK Frontend 6.3.0 (licencia MIT) y del corpus USWDS del proyecto (CC0 1.0). Cada registro superó comprobaciones de esquema, renderizado sin pérdidas, puntuación de 100 en el scorer de página del proyecto y ausencia de violaciones de axe-core. No se incluyen datos de clientes ni salidas o pesos de modelos Qwen, QwQ o DeepSeek.

## Capacidades

- Generación de especificaciones de página estructuradas en JSON (`ptp-page/0.1.1`) a partir de una petición en lenguaje natural.
- Generación de páginas para dos sistemas de diseño: GOV.UK Frontend y USWDS.
- Generación de seis tipos de página: formulario, journey, check answers, confirmación, página de inicio de servicio y página de contenido.
- Salida estructurada garantizada mediante decodificación contra un JSON Schema en llama.cpp.
- Ejecución local mediante llama.cpp integrado en la aplicación de escritorio.
- Soporte de conversación de un solo turno orientada a tarea (system prompt + petición + objetivo).
- No es un modelo de chat general: no está diseñado para conversación libre, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No genera HTML directamente; la aplicación se encarga de la renderización.

## Casos de uso

- Creación de prototipos de páginas de servicio público: diseñadores e investigadores pueden describir una página y obtener una especificación estructurada que la aplicación renderiza como HTML de GOV.UK o USWDS, acelerando la exploración de variantes de diseño.
- Evaluación de patrones de interfaz gubernamental: el modelo permite generar páginas de formulario, journey o confirmación para probar flujos completos antes de invertir en implementación manual.
- Investigación sobre generación estructurada: sirve como caso de estudio de ajuste fino pequeño orientado a salida JSON validada por esquema, útil para quienes investigan decodificación restringida.
- Docencia y formación en diseño de servicios: permite a estudiantes generar prototipos rápidos y revisar la correspondencia entre la especificación y el HTML resultante.
- Pruebas de accesibilidad tempranas: las páginas generadas pasan por comprobaciones de axe-core en el pipeline del proyecto, lo que permite detectar problemas de accesibilidad antes de la revisión humana.
- Despliegue local sin conexión: al ser un GGUF de 2,1 GB ejecutado con llama.cpp, puede usarse en entornos con requisitos de privacidad o sin acceso a la nube.
- Integración en la aplicación Prompt to Page: el modelo se descarga desde este repositorio en la revisión `2937b7f259ee248c0005bfae00c42dac915b8dca` y se verifica su SHA-256 antes de ejecutarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo no tiene puntuación de calidad asignada y que la aplicación nunca lo recomienda. Como dato de evaluación interna, en 19 de 100 ejecuciones de guía sobre el conjunto de desarrollo del proyecto la página afirmó una cifra que la petición no proporcionaba.

## Requisitos de hardware

- Tamaño del repositorio: 2,1 GB, correspondiente al archivo GGUF cuantizado a Q4_K_M.
- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para el archivo de pesos más overhead de contexto (estimación basada en el tamaño del GGUF; no confirmada en la información disponible).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), aunque el dato exacto no está disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: llama.cpp (versión b9784 o compatible), con decodificación restringida por JSON Schema. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prompt to Page native 0.3 (Granite 4.1 3B, spec mode) | 3,4 B | no disponible | Apache 2.0 | GGUF en Hugging Face | Especializado en specs de página para GOV.UK/USWDS; solo inglés; beta sin puntuación de calidad |
| IBM Granite 4.1 3B (base) | 3,4 B | no disponible | Apache 2.0 | Hugging Face | Modelo general; el ajuste fino parte de él |
| Alternativas de 3B para generación estructurada | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo puede inventar texto de guía: en 19 de 100 ejecuciones de guía sobre el conjunto de desarrollo afirmó una cifra no proporcionada en la petición.
- Una página de confirmación solicitada sin pasos siguientes no genera ninguno.
- Una página de inicio solicitada sin indicar qué necesita tener listo el usuario genera una necesidad genérica, como "your date of birth".
- Las comprobaciones automatizadas con axe-core no establecen conformidad con WCAG; son un mínimo, no una certificación de accesibilidad.
- No debe usarse para contenido de producción, hechos legales, de elegibilidad, tarifas o plazos, ni para páginas publicadas sin revisión humana.
- No soporta otros sistemas de diseño, edición de páginas existentes ni escritura directa de HTML.
- Solo genera páginas nuevas y únicamente en inglés.
- El archivo del modelo por sí solo no produce páginas: la aplicación aporta el system prompt, el JSON Schema y el renderizador, que no están en el repositorio.
- Estado beta sin puntuación de calidad; la aplicación nunca lo recomienda.
- El proyecto es independiente y no está afiliado ni respaldado por IBM, el Government Digital Service ni ningún gobierno.
- La licencia Apache 2.0 exige conservar los avisos de atribución del archivo NOTICE al redistribuir; no concede derechos de marca.
- Los archivos `model-card.md`, `data-card.md` y `verify.md` del repositorio están firmados y contienen afirmaciones desactualizadas (por ejemplo, que el modelo "no está publicado"); no deben modificarse sin romper la firma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrompttoPage/prompt-to-page-native-0.3-granite-4.1-3b-spec
- Modelo base IBM Granite 4.1 3B: https://huggingface.co/ibm-granite/granite-4.1-3b
- Aplicación Prompt to Page: https://prompttopage.xyz
- Revisión del modelo usada por la aplicación: `2937b7f259ee248c0005bfae00c42dac915b8dca`
- Revisión del modelo base: `c0650403e44e78ec0262dab1c90914c65b196c4e`
- GOV.UK Frontend 6.3.0: no disponible en la información proporcionada (referenciado como licencia MIT, Crown copyright, Government Digital Service)
