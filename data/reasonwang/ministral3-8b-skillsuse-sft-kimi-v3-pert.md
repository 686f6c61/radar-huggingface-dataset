# reasonwang/Ministral3-8B-SkillsUse-SFT-kimi-v3-pert

## Resumen

Ministral3-8B-SkillsUse-SFT-kimi-v3-pert es un ajuste fino completo del modelo mistralai/Ministral-3-8B-Reasoning-2512, publicado por el usuario reasonwang en Hugging Face. El objetivo del ajuste es especializar el modelo base en el uso de habilidades (skill use) dentro de entornos agénticos, concretamente en tareas de terminal fundamentadas en habilidades (skill-grounded terminal tasks) del entorno SkillGym.

El modelo parte de una arquitectura Mistral 3 con 8.918.026.240 parámetros, por lo que hereda las capacidades de razonamiento del modelo base de Mistral AI y añade un entrenamiento supervisado (SFT) sobre trayectorias exitosas generadas por Kimi-K3, con listados de habilidades perturbados y con los arneses mini-swe-agent y OpenCode. El repositorio ocupa 17,9 GB y se distribuye en formato safetensors.

Su relevancia radica en que es un ejemplo de ajuste fino orientado a agentes que trabajan con herramientas y habilidades declaradas, un patrón cada vez más habitual para construir agentes de código y automatización de terminal. No obstante, la ficha del repositorio es mínima, no se declara licencia ni idiomas, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer denso, segun el tag `mistral3` y el modelo base) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; las conversaciones de entrenamiento usaron 65.536 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors en precision completa; las cuantizaciones GGUF/AWQ/BnB no estan publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mistralai/Ministral-3-8B-Reasoning-2512, un transformer denso de aproximadamente 8,9 mil millones de parámetros etiquetado como `mistral3`. El autor indica que se ha realizado un ajuste fino completo (full fine-tuning) durante 2 épocas, con conversaciones de 65.536 tokens, tasa de aprendizaje de 1e-5 y tamaño de lote de 128.

Los datos de entrenamiento son trayectorias exitosas de Kimi-K3 sobre tareas de terminal fundamentadas en habilidades (skill-grounded terminal tasks), correspondientes al conjunto `kimi_v3`, con listados de habilidades perturbados. El entrenamiento se realizó utilizando los arneses mini-swe-agent y OpenCode. El autor recomienda usar la plantilla de chat incluida en el repositorio. No se han publicado detalles sobre la composición exacta del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del propio procedimiento de SFT.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Ministral-3-8B-Reasoning-2512.
- Uso de habilidades (skill use) en entornos agénticos: el modelo está entrenado para interpretar listados de habilidades y aplicarlas a tareas de terminal.
- Ejecución de tareas de terminal y agentes de línea de comandos, tal y como reflejan los arneses mini-swe-agent y OpenCode empleados en el entrenamiento.
- Soporte de conversaciones largas: el entrenamiento utilizó contextos de hasta 65.536 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no se documenta explícitamente en la model card, aunque el dominio de entrenamiento (agentes y habilidades) lo sugiere; no puede confirmarse con los datos disponibles.
- Modo de razonamiento (etiquetas think): heredado del modelo base de razonamiento, aunque no se detalla en la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes de terminal automatizados: el modelo está ajustado específicamente sobre tareas de terminal fundamentadas en habilidades, por lo que es adecuado para agentes que deben seleccionar y ejecutar habilidades declaradas en un entorno de línea de comandos.
- Integración con mini-swe-agent: al haberse entrenado con este arnés, puede emplearse directamente como política de un agente de resolución de incidencias de software en repositorios.
- Integración con OpenCode: el entrenamiento con este arnés lo hace candidato para flujos de asistencia de programación en terminal dentro de un IDE o CLI.
- Robustez ante listados de habilidades perturbados: el entrenamiento con listados perturbados busca que el agente no dependa de un formato perfecto de habilidades, útil en entornos donde el catálogo de herramientas cambia o está mal formateado.
- Evaluación de entornos SkillGym: el modelo sirve como referencia para medir el rendimiento en tareas de uso de habilidades dentro de este benchmark.
- Automatización de tareas de administración de sistemas: al operar en terminal con contexto largo (hasta 65.536 tokens de entrenamiento), puede gestionar sesiones con múltiples pasos y salidas extensas de comandos.
- Investigación en ajuste fino de agentes: al ser un SFT completo sobre un modelo de razonamiento de 8,9B, es útil como punto de partida para estudiar recetas de entrenamiento con trayectorias sintéticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en los 8.918.026.240 parámetros, en BF16 se necesitarían del orden de 17-18 GB de VRAM para los pesos, a los que habría que sumar el coste de la caché KV para contextos largos.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU consumer?: no confirmado en la información disponible; por tamaño de pesos, en cuantizaciones de 4-8 bits sería viable en GPUs consumer de gama alta, pero el autor no publica cuantizaciones.
- Opciones de despliegue: no disponibles en la información proporcionada; al tratarse de pesos safetensors de un modelo Mistral 3, serían aplicables servidores compatibles con transformers, vLLM o TGI, aunque no está verificado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral3-8B-SkillsUse-SFT-kimi-v3-pert | 8,9B | no disponible (entrenado con 65.536 tokens) | SFT para uso de habilidades en agentes de terminal | no disponible | Hugging Face (reasonwang) |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8,9B (modelo base) | no disponible en esta ficha | Razonamiento general | no disponible en esta ficha | Hugging Face (Mistral AI) |
| Otros modelos de agentes de terminal | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación fiable con los datos disponibles es frente a su modelo base, mistralai/Ministral-3-8B-Reasoning-2512, del que hereda arquitectura y tamaño, y sobre el que aplica un ajuste fino específico para skill use. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La model card es mínima: no declara licencia, idiomas, ni datos de evaluación, lo que dificulta su uso en producción sin verificación adicional.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial; debe consultarse la licencia del modelo base mistralai/Ministral-3-8B-Reasoning-2512 antes de desplegarlo.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de razonamiento ajustado para agentes, puede generar comandos o acciones incorrectas en terminal, con el riesgo que ello implica.
- Sesgos conocidos: no disponibles.
- Especialización estrecha: el ajuste está orientado a tareas de terminal fundamentadas en habilidades y a los arneses mini-swe-agent y OpenCode; fuera de ese dominio su comportamiento puede degradarse respecto al modelo base.
- Dependencia de la plantilla de chat: el autor indica explícitamente que debe usarse la plantilla de chat incluida en el repositorio; no hacerlo puede degradar los resultados.
- Sin cuantizaciones publicadas: el repositorio solo contiene pesos safetensors (17,9 GB), lo que complica el despliegue en hardware limitado.
- Sin tracción observada: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/reasonwang/Ministral3-8B-SkillsUse-SFT-kimi-v3-pert
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Repositorio de mini-swe-agent: no disponible en la información proporcionada
- Repositorio de OpenCode: no disponible en la información proporcionada
- Entorno SkillGym: no disponible en la información proporcionada
