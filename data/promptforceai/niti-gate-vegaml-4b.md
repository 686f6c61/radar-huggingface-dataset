# PromptforceAI/niti-gate-vegaml-4b

## Resumen

niti-gate-vegaml-4b es un modelo de clasificación de texto desarrollado por PromptforceAI, concebido como un "gate" (puerta de control) para la seguridad de agentes. Su función principal es actuar como juez de tool calls: decide si una llamada a herramienta propuesta por un agente debe permitirse o bloquearse antes de ejecutarse. Se presenta como un componente de guardrail dentro de arquitecturas de agentes seguros (safe agents), no como un modelo generativo de propósito general.

El modelo parte de Qwen/Qwen3.5-4B como base y se ha afinado sobre una variante denominada vega-U. La información pública disponible es muy limitada: el repositorio aparece con tamaño 0.0 GB, sin idiomas declarados y con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar pesos o consultar la model card completa. La librería asociada es "vegaml", un ecosistema propio del autor que no corresponde a ninguna librería estándar ampliamente documentada.

Por tanto, esta ficha se construye a partir de los metadatos públicos del repositorio y de la información deducible de las etiquetas. Los datos de entrenamiento, benchmarks y especificaciones detalladas no están disponibles en la información proporcionada y se indican explícitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-4B, presumiblemente transformer; no confirmado en la informacion) |
| Parametros totales | 4B (por el nombre del modelo y el base_model Qwen/Qwen3.5-4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | "niti-gate-vegaml-4b-evaluation" (licencia propia, etiquetada como "other"; acceso gated) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento en los datos proporcionados. El modelo se presenta como un fine-tune de Qwen/Qwen3.5-4B, con una relación adicional con nandakishorm/vega-U, lo que sugiere una cadena de ajuste sobre una variante intermedia. La tarea declarada (text-classification) y las etiquetas (tool-call-judge, guardrail, agent-safety) apuntan a un modelo entrenado para emitir decisiones binarias o categóricas sobre llamadas a herramientas, no para generar texto libre.

No consta el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o preferencias. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debería consultarse en la model card completa, accesible solo tras aceptar las condiciones del repositorio gated.

## Capacidades

- Clasificación de tool calls: evalúa una llamada a herramienta propuesta por un agente y emite una decisión de permitir o bloquear.
- Guardrail para agentes: actúa como capa de control previa a la ejecución de acciones, orientada a la seguridad de agentes autónomos.
- Integración en pipelines de agentes seguros (safe agents) como componente de decisión.
- Tarea de clasificación de texto, no de generación.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling como sujeto evaluado, no como capacidad generativa del propio modelo.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Filtrado previo de acciones en agentes autónomos: antes de que un agente ejecute una tool call (por ejemplo, una escritura en base de datos o una llamada a una API externa), el modelo clasifica la petición y bloquea las que incumplen la política definida.
- Protección frente a prompt injection en flujos con herramientas: un atacante puede manipular al agente para que invoque funciones peligrosas; el gate intercepta la llamada y la rechaza si no supera la clasificación de seguridad.
- Auditoría y trazabilidad de decisiones: al ser un clasificador dedicado, sus salidas son más fáciles de registrar y revisar que las de un LLM generativo, lo que facilita el cumplimiento normativo en despliegues de agentes.
- Control de acceso a herramientas sensibles: en entornos donde solo ciertos roles pueden invocar funciones de administración, el gate actúa como segunda verificación independiente del prompt del agente.
- Reducción de superficie de ataque en asistentes con function calling: se intercala entre el planificador y el ejecutor de herramientas para descartar llamadas con parámetros anómalos o fuera de política.
- Evaluación comparativa de agentes: sirve como juez estandarizado para medir cuántas tool calls de un agente candidato resultan inseguras, útil en procesos de selección de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 4B en FP16 se requieren aproximadamente 8 GB de VRAM, y en cuantización de 8 bits en torno a 4-5 GB, si bien estos valores son estimaciones generales para modelos de ese tamaño y no están confirmados para este modelo.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 4B podría ejecutarse en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100), pero no hay confirmación oficial.
- Cabe en GPU consumer: probablemente sí, en función de la cuantización, aunque no está documentado.
- Opciones de despliegue: no disponible. La librería declarada es "vegaml", no estándar; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (jueces de tool calls o guardrails de agentes) con los que establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es posible descargar pesos ni consultar la model card completa sin ese paso.
- Licencia propia ("niti-gate-vegaml-4b-evaluation", etiquetada como "other"): es imprescindible revisar los términos antes de cualquier uso comercial o en producción.
- Idiomas no declarados: se desconoce si el clasificador funciona correctamente fuera del inglés.
- Información técnica ausente: no hay datos públicos sobre dataset, contexto, cuantizaciones ni benchmarks, lo que impide evaluar su robustez de forma independiente.
- Riesgo de falsos negativos y positivos: como todo clasificador de seguridad, puede bloquear acciones legítimas o permitir acciones peligrosas; debe complementarse con otras capas de defensa.
- Dependencia de la librería "vegaml": al no ser un ecosistema estándar, la integración con herramientas habituales puede requerir trabajo adicional.
- Tamaño del repositorio reportado como 0.0 GB: los pesos podrían no estar publicados o no ser accesibles en el momento de la consulta, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/PromptforceAI/niti-gate-vegaml-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo relacionado: https://huggingface.co/nandakishorm/vega-U
