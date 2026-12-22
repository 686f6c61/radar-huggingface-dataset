# orqan137/Kanana-OR137-Agent-Decisions

## Resumen

Kanana-OR137-Agent-Decisions es un modelo de clasificación de texto en coreano desarrollado por el usuario orqan137, construido sobre el encoder congelado de kakaocorp/kanana-2-v-decide-3b-2611. El modelo resuelve dos tareas concretas dentro de flujos de agentes: recomendar una herramienta adecuada para una petición en coreano y evaluar si el resultado reportado por un agente se corresponde con lo solicitado. Forma parte del conjunto OR137 Agent Tools, que incluye además utilidades de checklist y revisión documental.

Técnicamente, se trata de dos cabezas lineales entrenadas sobre características congeladas del encoder Kanana, por lo que el modelo no genera texto libre sino que produce clasificaciones. Está orientado a integraciones mediante MCP (Model Context Protocol) y a la verificación de acciones de agentes, un nicho relevante ahora que los sistemas agénticos necesitan mecanismos fiables para comprobar qué han hecho realmente. El modelo está etiquetado como text-classification, soporta únicamente coreano y se distribuye bajo la licencia kanana-open-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer congelado (Kanana) con dos cabezas lineales de clasificación |
| Parametros totales | No disponible (el modelo base es de 3B; el repo ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona una versión cuantizada del modelo base en los tags) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (other) |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Kanana-2-V-Decide-3B-2611 en modo congelado y añade dos cabezas lineales entrenadas para sendas tareas: sugerir una herramienta ante una petición en coreano y evaluar la coherencia del resultado reportado por un agente. No se trata de un modelo generativo, sino de un clasificador que no ejecuta comandos externos, no concede permisos ni realiza escrituras a partir de una predicción.

Los datasets citados en la model card son AmazonScience/massive y klue/klue, ambos en coreano. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La model card menciona una evaluación original del modelo de decisiones y una regla posterior basada en casos sintéticos que redujo las finalizaciones falsas de 88 a cero sobre 400 fallos sintéticos, manteniendo 598 aciertos de 600 en ejemplos sintéticos nuevos y 16 de 24 en ejemplos escritos a mano; esa regla es posterior a la evaluación del modelo.

## Capacidades

- Clasificación de texto en coreano para recomendar herramientas de agente.
- Evaluación de si el resultado reportado por un agente coincide con la petición original.
- Integración con MCP (Model Context Protocol) para conectar servidores de herramientas.
- Verificación de registros guardados en la herramienta Checklist (combinada con una lectura independiente del registro local).
- Revisión de borradores en coreano: partículas, formas pasivas redundantes, cifras y conclusiones (a través de las herramientas Desk y paper.cjs).
- Comprobación de afirmaciones frente a fuentes y clasificación de titulares (a través de Desk).
- No soporta generación de texto libre, visión, audio ni tool calling generativo.

## Casos de uso

- Recomendación de herramientas en agentes MCP: el modelo clasifica una petición en coreano y sugiere qué herramienta del servidor MCP conectado debe invocarse, evitando que el agente elija a ciegas.
- Verificación de acciones de agentes: tras la ejecución, el modelo evalúa si el resultado reportado corresponde a lo solicitado, lo que permite detectar finalizaciones falsas o incompletas antes de dar por buena una tarea.
- Revisión de manuscritos en coreano desde terminal: mediante paper.cjs (Node.js 22+) se revisan borradores y solo los párrafos modificados respecto a una versión anterior, sin modificar los archivos del usuario.
- Corrección de partículas y pasivas redundantes: el flujo review_paper y verify_paper_revision detecta cambios indebidos en cifras o conclusiones, como un recuento que pasa de 84 a 48.
- Comprobación de cifras copiadas de hojas de cálculo: el verificador offline sheet.html permite pegar un rango de hoja y un borrador en coreano, saltar a la celda fuente de cada afirmación y aplicar correcciones individuales.
- Clasificación de titulares y comprobación de afirmaciones: Desk clasifica titulares (por ejemplo, deportes) y detecta contradicciones entre fuente y borrador.
- Inspección de enlaces: URLGate, ejecutado por separado, evalúa señales de enlaces sin descargar la página, útil para filtrar URLs antes de procesarlas.
- Revisión de informes privados en local: el HTML generado contiene las entradas completas, por lo que el flujo está pensado para mantener informes privados en local y revisar cada sugerencia antes de actuar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una evaluación propia del modelo de decisiones y datos de una regla posterior (finalizaciones falsas de 88 a cero sobre 400 fallos sintéticos; 598 de 600 en ejemplos sintéticos nuevos y 16 de 24 en ejemplos escritos a mano), pero no tablas comparativas con MMLU, HumanEval, GSM8K ni métricas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de un encoder de 3B con cabezas lineales, la inferencia en CPU es viable según los ejemplos de la model card (se incluyen salidas de CPU en outputs.jsonl).
- GPU recomendadas: no disponible. El flujo de ejemplo está pensado para ejecutarse en CPU en un entorno Linux con Python 3.12 aislado.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del encoder base (3B), aunque no se especifica VRAM concreta.
- Opciones de despliegue: PyTorch y ONNX; integración vía MCP; scripts en Python (review_draft.py, try_desk.py) y Node.js 22+ (paper.cjs); verificador offline en navegador (sheet.html).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores de decisión de herramientas para agentes en coreano) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo soporta coreano; no hay capacidades multilingües declaradas.
- Es un clasificador, no un generador: no produce texto libre ni ejecuta acciones por sí mismo.
- La evaluación del modelo de decisiones es anterior a la regla añadida para reducir finalizaciones falsas; los datos de esa regla provienen de casos sintéticos y de un conjunto pequeño de ejemplos escritos a mano (24), por lo que la generalización no está garantizada.
- La model card advierte de que la comprobación de integración no estima la precisión en campo y que una señal baja no establece la seguridad de un enlace.
- El HTML generado contiene las entradas completas; los informes privados deben mantenerse en local.
- Se recomienda revisar cada sugerencia antes de actuar y revisar el código descargado antes de ejecutarlo.
- Licencia kanana-open-license (other): deben consultarse los términos del archivo LICENSE antes de uso comercial.
- El repositorio ocupa 0.0 GB y no se detallan los pesos ni su cuantización; la disponibilidad de artefactos debe verificarse en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- README en coreano: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/blob/main/README_KO.md
- Colección de modelos OR137: https://huggingface.co/collections/orqan137/or137-models
- Colección Agent Tools: https://huggingface.co/collections/orqan137/or137-agent-tools
- Instrucciones de agente (paper-agent.md): https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/resolve/main/paper-agent.md?download=true
- paper.cjs: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/resolve/main/paper.cjs?download=true
- Verificador offline (sheet.html): https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/resolve/main/sheet.html?download=true
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Modelo relacionado News Topics: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Modelo relacionado Text Inference: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- Modelo relacionado URLGate: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- Referencias arXiv citadas en los tags: arxiv:2406.12045, arxiv:2606.09863
