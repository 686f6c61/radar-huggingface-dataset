# silkcompute/Kimi-K3.1-Pro-Uncensored

## Resumen

Kimi K3.1 Pro Uncensored es una versión abliterada de `moonshotai/Kimi-K3.1-Pro`, publicada por el proveedor Silk Compute en su espacio de Hugging Face. El objetivo declarado es eliminar el comportamiento de rechazo directamente en los pesos y ofrecer el modelo sin filtro de contenido adicional por parte del proveedor, orientado a código agéntico, investigación de seguridad y generaciones largas.

El modelo base es multimodal: acepta texto, imágenes y vídeo, con una ventana de contexto de 1.048.576 tokens y hasta 131.072 tokens de salida. Soporta niveles de esfuerzo de razonamiento configurables (`low`, `high`, `max`) y está pensado para flujos con tool calling y varios pasos. El repositorio indica una precisión MXFP4.

En el momento de redactar esta ficha los pesos no están subidos al repositorio; el acceso al modelo se ofrece únicamente a través de la API alojada de Silk Compute con el identificador `kimi-k3.1-pro-uncensored`. No hay licencia publicada ni datos propios de arquitectura, entrenamiento o benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y vídeo); detalles de la arquitectura del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (precisión declarada en la model card); no se indican otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible; pesos no publicados aún en el repositorio |
| Salida máxima | 131.072 tokens |
| Entradas | Texto, imágenes, vídeo |
| Esfuerzo de razonamiento | `low`, `high`, `max` |
| Modelo base | moonshotai/Kimi-K3.1-Pro |

## Arquitectura y entrenamiento

La ficha pública no detalla la arquitectura interna del modelo base Kimi K3.1 Pro: no se especifica número de capas, dimensiones, número de parámetros ni si se trata de un transformer denso o de mezcla de expertos. Sí se confirma que es un modelo multimodal de entrada texto-imagen-vídeo y que soporta un modo de razonamiento con tres niveles de esfuerzo.

El proceso de producción de esta variante consiste en una ablación de direcciones de rechazo ("abliterated") sobre los pesos del modelo base, técnica que elimina sistemáticamente la dirección de activación asociada a la negativa a responder. Silk Compute declara que no añade ningún filtro de contenido por encima del modelo. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del corpus, uso de RLHF o DPO, ni sobre si la ablación se aplicó a todas las capas o a un subconjunto.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo configurable (`low`, `high`, `max`).
- Generación de código para flujos agénticos, con énfasis declarado en agentes de programación (Claude Code, Codex, OpenCode, Hermes Agent, Pi, Cursor).
- Tool calling y function calling, con integración mediante clientes compatibles con las APIs de OpenAI y Anthropic.
- Razonamiento multi-paso orientado a agentes.
- Comprensión de imágenes y vídeo como entrada (pipeline `image-text-to-text`).
- Salidas muy largas: hasta 131.072 tokens de generación.
- Contexto extremo: 1.048.576 tokens de ventana.
- Ausencia de comportamiento de rechazo en los pesos, orientada a investigación de seguridad y pruebas de robustez.
- Capacidades multilingües: la model card declara únicamente inglés como idioma soportado.

## Casos de uso

- Revisión de código en agentes de programación: integración como backend de Claude Code, Codex o Cursor mediante `npx silkcompute`, con el modo `max` de razonamiento para trazar dependencias y detectar condiciones de carrera o bloqueos en sistemas multihilo.
- Investigación de seguridad ofensiva y defensiva: análisis de binarios, revisión de código vulnerable o redacción de exploits en un entorno de laboratorio, gracias a la ausencia de rechazos en los pesos.
- Auditoría de repositorios completos: el contexto de 1M tokens permite cargar árboles de código extensos y hacer preguntas transversales sobre arquitectura, dependencias y superficie de ataque sin trocear el contexto.
- Análisis de vídeo e imagen: inspección de grabaciones de redes o de pantalla, extracción de información de diagramas de arquitectura y documentación escaneada.
- Redacción técnica de documentos largos: informes, especificaciones o análisis de incidentes de decenas de miles de tokens en una sola generación continua.
- Evaluación de robustez de modelos: uso como sujeto de pruebas para medir tasas de jailbreak o deriva de comportamiento en entornos de red team, con el objetivo de comparar antes y después de la ablación.
- Automatización de tareas de agente multi-paso: pipelines con llamadas encadenadas a herramientas donde el modelo mantiene el estado en una ventana de contexto muy grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a una nota de blog (`silkcompute.com/blog/kimi-k3-1-uncensored`) en la que se mencionan "benchmarks and comparaciones", pero los valores no están recogidos en la información proporcionada y no se reproducen aquí.

## Requisitos de hardware

- VRAM para inferencia: no disponible. No se publica el número de parámetros ni el tamaño de los pesos, por lo que no es posible estimar el requisito de memoria por cuantización. La precisión declarada es MXFP4, formatos de 4 bits de tipo microscaling.
- GPUs recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: en el estado actual no hay pesos descargables; el único camino documentado es la API alojada en `https://api.silkcompute.com`, accesible con clientes de OpenAI o Anthropic. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida máx. | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| silkcompute/Kimi-K3.1-Pro-Uncensored | no disponible | 1.048.576 | 131.072 | no disponible | solo API alojada |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible | no disponible | repositorio en Hugging Face |
| Otras variantes abliteradas de Kimi | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible: no hay datos de benchmarks ni de parámetros publicados en la información proporcionada. La referencia directa obligada es el modelo base `moonshotai/Kimi-K3.1-Pro`, del que esta ficha difiere por la eliminación del comportamiento de rechazo en los pesos y por la ausencia de filtro de contenido añadido por el proveedor.

## Limitaciones y advertencias

- Pesos no publicados: la model card indica explícitamente que los pesos aún no están subidos. Cualquier despliegue local o en infraestructura propia no es posible en el momento de redactar esta ficha.
- Licencia no disponible: no se indica licencia en el repositorio ni en la model card, lo que deja en el aire los términos de uso comercial, redistribución y atribución. No debe asumirse uso comercial permitido sin confirmación del proveedor.
- Modelo abliterado: la eliminación de la dirección de rechazo degrada las salvaguardas heredadas y puede aumentar la probabilidad de producir contenido ilegal, dañino o técnicamente incorrecto en dominios sensibles. Es una herramienta pensada para investigación de seguridad, no para producción orientada al público.
- Riesgo de alucinación: inherente a los modelos de razonamiento con contexto largo; no se aportan datos de tasas de alucinación ni de evaluación de fidelidad.
- Sesgos: no hay información sobre evaluaciones de sesgo. Los sesgos del modelo base se heredan y pueden verse afectados por el proceso de ablación.
- Idioma: la model card declara únicamente inglés. El comportamiento en castellano no está evaluado y no hay soporte declarado.
- Privacidad: el proveedor declara que no almacena prompts ni salidas; conviene verificar esta política en los términos de la API antes de usar datos sensibles.
- Sin benchmarks reproducibles: no hay resultados públicos verificables en la información proporcionada, lo que impide validar afirmaciones de rendimiento frente al modelo base.
- Etiquetas think: el uso de razonamiento con esfuerzo `low`, `high` y `max` implica emisión de trazas internas; no se documenta cómo se exponen o suprimen en la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- API alojada del modelo: https://silkcompute.com/models/kimi-k3.1-pro-uncensored
- Documentación de inicio rápido: https://silkcompute.com/docs/quickstart
- Guía de CLI: https://silkcompute.com/docs/cli
- Nota de blog con benchmarks: https://silkcompute.com/blog/kimi-k3-1-uncensored
- Guía de integración en agentes de programación: https://silkcompute.com/blog/add-uncensored-models-to-coding-agents
- Comparativa de APIs de modelos sin censura: https://silkcompute.com/compare/uncensored-llm-apis-compared
- Catálogo y precios: https://silkcompute.com/models
