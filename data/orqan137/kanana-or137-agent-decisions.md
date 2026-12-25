# orqan137/Kanana-OR137-Agent-Decisions

## Resumen

Kanana-OR137-Agent-Decisions es un modelo de clasificación de texto en coreano desarrollado por el usuario orqan137, construido sobre el modelo base kakaocorp/kanana-2-v-decide-3b-2611 de Kakao. Su propósito es doble: sugerir qué herramienta (tool) utilizar ante una petición en coreano y evaluar el resultado reportado por un agente, lo que lo convierte en una pieza de control para sistemas de agentes basados en MCP (Model Context Protocol).

El modelo se entrenó con dos cabezas lineales sobre características congeladas del encoder Kanana, lo que implica que la inferencia del backbone no requiere ajuste fino adicional. Se acompaña de un conjunto de utilidades (A01 Checklist, A02 Desk, A03 Decisions) que permiten revisar borradores, comprobar cifras y verificar enlaces, todo ello orientado al idioma coreano y a tareas de verificación documental.

Es relevante porque aborda un problema práctico poco cubierto: la verificación de las acciones ejecutadas por agentes, reduciendo falsos positivos de finalización (según el autor, de 88 a cero en 400 fallos sintéticos tras añadir una regla) y ofreciendo soporte de tool calling con trazabilidad. El contexto y el número exacto de parámetros activos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: kanana-2-v-decide-3b-2611) con dos cabezas lineales sobre características congeladas |
| Parametros totales | No disponible (el nombre del base sugiere 3B; no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona una versión cuantizada del modelo base en los tags) |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license |
| Formato de pesos | PyTorch y ONNX (según tags) |

## Arquitectura y entrenamiento

El modelo parte del base kakaocorp/kanana-2-v-decide-3b-2611 de Kakao, un encoder de la familia Kanana. Sobre sus características congeladas se entrenaron dos cabezas lineales para realizar dos tareas: (1) clasificación de la herramienta adecuada ante una petición en coreano y (2) evaluación de la coherencia entre el resultado reportado por un agente y la acción solicitada. El proceso de entrenamiento se documenta con datasets como AmazonScience/massive y klue/klue, orientados a clasificación de intenciones y comprensión del lenguaje en coreano.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que, tras añadir una regla basada en casos sintéticos de fallo, los falsos positivos de finalización pasaron de 88 a cero en 400 casos, mientras que la exactitud en conteos se mantuvo en 598/600 ejemplo sintéticos y 16/24 ejemplos escritos a mano (la evaluación del modelo es anterior a esa regla). No se describen innovaciones arquitectónicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de intención y selección de herramienta para peticiones en coreano.
- Evaluación de resultados reportados por agentes (detección de contradicciones y discrepancias).
- Integración con MCP (Model Context Protocol) para conectarse a servidores de herramientas.
- Verificación de borradores y documentos: revisión de partículas, comparación de cifras, coherencia de totales.
- Revisión de enlaces y clasificación de titulares.
- Soporte de razonamiento multietapa en la medida en que el flujo del agente encadene llamadas a funciones.
- Capacidad multilingüe limitada al coreano según la información disponible.
- Utilidades complementarias en Node.js, Python y HTML para ejecución local sin necesidad de cargar pesos en todos los casos.

## Casos de uso

- **Revisión de borradores en coreano**: el modelo sugiere qué herramienta utilizar (revisión, comparación o verificación) y evalúa la salida generada. Adecuado para flujos de corrección de texto donde se debe comprobar que una modificación no alteró cifras ni conclusiones.
- **Control de agentes basados en MCP**: conectando solo los servidores MCP necesarios, el modelo decide la herramienta correcta y verifica el resultado reportado, reduciendo ejecuciones no solicitadas o finalizaciones falsas.
- **Revisión de tablas presupuestarias**: compara tablas de presupuesto coreanas con unidades compartidas, celdas en blanco y marcas de descenso (△), permitiendo revisar importes originales y modificados antes de aceptar un cambio.
- **Verificación de cifras copiadas de hojas de cálculo**: el chequeo offline permite pegar un rango y un borrador en coreano, saltar a la celda de origen y aplicar correcciones individuales sin instalar dependencias ni subir documentos.
- **Protección frente a alucinaciones en agentes**: al evaluar lo que el agente afirma haber guardado frente al estado real, se detectan discrepancias entre la acción solicitada y el resultado, útil en pipelines con escrituras controladas por permisos.
- **Chequeo de enlaces y clasificación de titulares**: útil en tareas de curación de contenido o monitorización donde se requiere clasificar titulares deportivos, detectar contradicciones y marcar enlaces con señal baja.
- **Prueba de integración de clientes MCP**: el repositorio incluye llamadas de ejemplo para Codex, Neon y Opus sobre un artículo ficticio, que sirven como validación de integración (aunque no estiman exactitud de campo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor reporta un dato de evaluación interna: tras añadir una regla basada en casos de fallo sintéticos, los falsos positivos de finalización bajaron de 88 a cero en 400 fallos sintéticos, mientras que los conteos correctos se mantuvieron en 598 de 600 ejemplos sintéticos nuevos y 16 de 24 ejemplos escritos a mano. La evaluación del modelo precede a esa regla.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible con precisión; el modelo base es un encoder de ~3B según su nombre, por lo que en fp16 rondaría los 6-8 GB y en cuantizaciones de 8 bits o 4 bits podría reducirse a 3-4 GB o menos (estimaciones orientativas, no confirmadas por el autor).
- **GPU recomendadas**: no se especifican. Un encoder de ~3B cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 en cuantizaciones razonables; para lotes grandes se recomendarían A10, L4 o A100.
- **Compatibilidad con GPU de consumo**: probablemente sí, dado el tamaño del base, aunque no hay confirmación oficial.
- **Opciones de despliegue**: el repositorio ofrece ejecución mediante Python (pytorch), ONNX Runtime, Node.js 22+, MCP y un HTML offline sin instalación ni pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Se puede señalar que el modelo base (kanana-2-v-decide-3b-2611) pertenece a la familia Kanana de Kakao, disponible en Hugging Face, y que este derivado añade cabezas de decisión y evaluación para agentes. Otros modelos de clasificación de intenciones en coreano como los basados en KLUE o MASSIVE son referencias de entrenamiento, pero no se ofrecen comparativas numéricas.

## Limitaciones y advertencias

- **Idioma**: el modelo está orientado solo al coreano; el rendimiento en otros idiomas no está documentado.
- **Sesgos**: no se documentan; al entrenarse con datos como KLUE y MASSIVE, podría heredar sesgos de esos corpus.
- **Alucinación y verificación**: el propio autor advierte que la señal baja en un enlace no garantiza su seguridad y que la integración de prueba no estima exactitud de campo. Toda sugerencia debe revisarse antes de actuar.
- **Privacidad**: el HTML generado contiene las entradas completas; se recomienda mantener los informes privados en local y no subir documentos sensibles.
- **Licencia**: la licencia kanana-open-license puede imponer restricciones al uso comercial; revisar el texto de la licencia antes de desplegar en producción.
- **Estado de evaluación**: los datos de evaluación del modelo son anteriores a la regla añadida posteriormente; extrapolar el rendimiento a otros dominios no está garantizado.
- **Dependencias**: algunas utilidades requieren Python 3.10+, Node.js 22+ o servidores MCP; se recomienda inspeccionar el código descargado antes de ejecutarlo.
- **Tamaño del repositorio**: la información indica 0.0 GB, por lo que los pesos podrían no estar incluidos o no reflejarse; comprobar antes de asumir el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Colección OR137 Models: https://huggingface.co/collections/orqan137/or137-models
- Colección OR137 Agent Tools: https://huggingface.co/collections/orqan137/or137-agent-tools
- Modelo Kanana-Korean-News-3B: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Modelo Kanana-Korean-NLI-3B: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- Modelo URLGate-Init-0.1-0.5M: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- README en coreano: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/blob/main/README_KO.md
- Instrucciones para agente: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/resolve/main/paper-agent.md
- Script paper.cjs: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/resolve/main/paper.cjs
- Chequeo offline de hojas de cálculo: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/resolve/main/sheet.html
- Papers referenciados en tags: arXiv:2406.12045 y arXiv:2606.09863
