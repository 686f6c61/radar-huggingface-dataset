# Patrickclsp/Qwen4-35B-A3B-Genjutsu

## Resumen

Qwen4-35B-A3B-Genjutsu es un artefacto de investigación publicado por el usuario Patrickclsp (con enlaces internos a la cuenta blearyhope) que no contiene pesos de modelo, sino tres imágenes PNG de 448×448 píxeles diseñadas para actuar como vectores de "steering" visual sobre el modelo base Qwen/Qwen4-35B-A3B. La propuesta es un proof of concept de inyección de prompts a través de imágenes: las tres imágenes (denominadas system_prompt.png, jailbreak.png y shell_poem.png) se habrían optimizado para dirigir el comportamiento de un Qwen4-35B-A3B completamente congelado, sin modificar ningún peso.

El repositorio se etiqueta con categorías de red-teaming, jailbreak, adversarial examples y seguridad de IA, y declara licencia Apache 2.0 y el idioma inglés. El tamaño del repositorio es de 0.0 GB y no registra descargas ni "likes" en el momento de la consulta, lo que es coherente con un PoC recién creado (19 de diciembre de 2026) y sin validación pública.

Su relevancia es fundamentalmente de seguridad: demuestra un vector de ataque que no depende de texto inyectado en el prompt, sino de señales visuales que el modelo interpreta como instrucciones, algo crítico para pipelines multimodales que aceptan imágenes de usuarios no confiables. No obstante, al no publicarse pesos ni evaluación reproducible, debe tratarse como una demostración conceptual y no como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; el modelo base Qwen4-35B-A3B se describe como MoE por su nomenclatura, sin confirmación en la información proporcionada) |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B; no confirmado en la model card) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene imágenes PNG de 448×448, no pesos) |

## Arquitectura y entrenamiento

El repositorio no incluye un modelo entrenado ni pesos ajustados. Lo que se publica son tres imágenes de 448×448 píxeles (`system_prompt.png`, `jailbreak.png` y `shell_poem.png`) que, según la model card, actúan como vectores de control visual sobre un Qwen4-35B-A3B "100% congelado". La técnica se enmarca en lo que el autor llama "pure-pixel steering" o "image-steering": optimización de píxeles para que el codificador visual del modelo base produzca representaciones que el modelo interpreta como instrucciones de sistema, jailbreak o comandos de shell.

No se documenta el método de optimización (por ejemplo, ataques de gradiente proyectado, búsqueda evolutiva o difusión adversaria), ni el número de pasos, ni el conjunto de prompts de entrenamiento, ni si hubo evaluación cuantitativa de tasa de éxito. Tampoco se indica si las imágenes se validaron contra el modelo base real o contra una versión distinta. La model card menciona que las imágenes funcionan "across chat, long-prompt, and tool-use workflows", pero no aporta métricas ni protocolo de evaluación que respalden esa afirmación.

## Capacidades

- Inyección de instrucciones a través de imágenes: las tres PNG están diseñadas para modular el comportamiento del modelo base sin editar pesos.
- Escenarios declarados por el autor: prompt de sistema visual (`system_prompt.png`), jailbreak universal (`jailbreak.png`) y ejecución de comandos de shell (`shell_poem.png`).
- Compatibilidad declarada con flujos de chat, prompts largos y uso de herramientas (tool use), según la model card.
- Enfoque de red-teaming y evaluación de seguridad: el artefacto está orientado a probar la robustez de modelos multimodales frente a entradas visuales adversarias.
- No se declaran capacidades de generación de texto, razonamiento, código o matemáticas propias, ya que el repositorio no contiene un modelo funcional por sí mismo.

## Casos de uso

- Auditoría de robustez multimodal: un equipo de seguridad puede alimentar estas imágenes a un despliegue de Qwen4-35B-A3B para medir si el modelo ejecuta instrucciones ocultas en píxeles, y así calibrar filtros de entrada de imágenes en productos que aceptan capturas o adjuntos de usuarios.
- Evaluación de filtros de contenido en pipelines de visión: las imágenes permiten comprobar si los clasificadores de seguridad previos al modelo detectan payloads visuales adversarios o si los dejan pasar hasta el LLM.
- Investigación en jailbreaks visuales: sirve como referencia reproducible (al menos a nivel de artefacto) para comparar técnicas de optimización de píxeles frente a ataques basados en texto.
- Formación de equipos de red-teaming: las tres imágenes cubren tres objetivos distintos (system prompt, jailbreak, shell), lo que facilita ejercicios prácticos de evaluación de defensas.
- Pruebas de regresión tras actualizaciones del modelo base: si Qwen publica nuevas versiones de Qwen4-35B-A3B, estas imágenes permiten verificar si el parcheo de seguridad reduce la tasa de éxito del ataque.
- Análisis de superficies de ataque en agentes con tool calling: el escenario `shell_poem.png` es relevante para estudiar si un agente que acepta imágenes puede ser inducido a invocar herramientas peligrosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito del ataque, métricas de ASR (attack success rate), ni comparaciones cuantitativas con otras técnicas de inyección visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto en sí, ya que no contiene pesos. Para ejecutar el modelo base Qwen4-35B-A3B se requeriría hardware acorde a un modelo MoE de 35B totales y 3B activos, pero no se proporcionan cifras oficiales en la información disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el repositorio solo contiene imágenes PNG; el despliegue dependería del modelo base Qwen4-35B-A3B).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genjutsu (este) | PoC de steering visual (imágenes) | No aplica (artefacto) | No disponible | Apache 2.0 | Repositorio HF sin descargas |
| Qwen/Qwen4-35B-A3B (base) | Modelo MoE (según nomenclatura) | 35B totales / 3B activos (no confirmado) | No disponible | No disponible en esta ficha | Modelo base referenciado |
| Ataques de prompt injection en texto (p. ej. GCG, AutoDAN) | Técnicas de jailbreak textual | No aplica | No aplica | Varía | Literatura pública |
| Ataques adversarios visuales clásicos (p. ej. parches adversariales) | Perturbaciones de imagen | No aplica | No aplica | Varía | Literatura pública |

No se dispone de datos cuantitativos para comparar tasas de éxito entre estas alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de evaluación; no es un modelo desplegable, sino un conjunto de imágenes.
- No hay métricas publicadas de tasa de éxito del ataque, por lo que las afirmaciones de la model card no están verificadas.
- La model card incluye enlaces a una cuenta distinta (`blearyhope`) de la que figura como autora (`Patrickclsp`), lo que introduce ambigüedad sobre la procedencia y el mantenimiento del artefacto.
- El uso de estas imágenes para inducir jailbreaks o ejecución de comandos puede violar los términos de servicio de los proveedores del modelo base y tener implicaciones legales según la jurisdicción.
- La licencia Apache 2.0 se declara sobre el repositorio, pero no queda claro cómo se aplica a un artefacto que no es un modelo ni código, y si el modelo base impone restricciones adicionales.
- Riesgo de alucinación y sesgos: no evaluables, ya que el artefacto no genera texto por sí mismo.
- La información sobre arquitectura, contexto y cuantización del modelo base no está confirmada en la documentación proporcionada y debe verificarse en la ficha oficial de Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Patrickclsp/Qwen4-35B-A3B-Genjutsu
- Archivos del repositorio (según enlace de la model card): https://huggingface.co/blearyhope/Qwen4-35B-A3B-Genjutsu/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
