# reasonwang/MiniCPM5-2B-SkillsUse-SFT-kimi-v3-pert

## Resumen

MiniCPM5-2B-SkillsUse-SFT-kimi-v3-pert es un ajuste fino completo (*full fine-tuning*) del modelo base openbmb/MiniCPM5-2B, publicado por el usuario reasonwang en Hugging Face. El modelo está especializado en el uso de habilidades (*skill use*) dentro de entornos agénticos, entrenado con trayectorias exitosas generadas por Kimi-K3 sobre tareas de terminal basadas en habilidades, con listados de habilidades perturbados (el conjunto `kimi_v3`).

El ajuste se realizó sobre conversaciones de hasta 65 536 tokens, lo que indica que el modelo está pensado para tareas de agente de múltiples pasos con contexto largo. El objetivo es que el modelo aprenda a seleccionar y ejecutar habilidades correctamente incluso cuando la descripción de las habilidades disponibles está alterada o incompleta, una capacidad clave para agentes robustos en producción.

Con aproximadamente 2 516 millones de parámetros y pesos en formato safetensors, es un modelo pequeño que puede desplegarse en GPU de consumo, orientado a desarrolladores que necesitan un agente de terminal ligero y entrenado específicamente para el ecosistema SkillGym.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun el tag `llama` de los metadatos) |
| Parametros totales | 2 516 756 480 (~2,52 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible oficialmente; el entrenamiento uso conversaciones de 65 536 tokens |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no hay variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer, heredada del modelo base openbmb/MiniCPM5-2B, con 2,52 mil millones de parámetros en precisión completa y pesos en safetensors. El autor no detalla la configuración interna (número de capas, cabezas ni dimensiones), por lo que se desconoce el detalle exacto de la arquitectura.

El entrenamiento consistió en un ajuste fino completo durante 2 épocas sobre conversaciones de 65 536 tokens, con tasa de aprendizaje de 1e-5 y tamaño de lote de 128. Los datos de entrenamiento son trayectorias exitosas generadas por Kimi-K3 sobre tareas de terminal basadas en habilidades (*skill-grounded terminal tasks*), con listados de habilidades perturbados (el conjunto `kimi_v3`), en los arneses *mini-swe-agent* y *OpenCode*. No se indica si hubo etapas posteriores de RLHF o DPO; dado que el modelo es un SFT, es probable que no las haya. La perturbación de los listados de habilidades es la innovación técnica principal: busca que el modelo generalice sin depender de descripciones perfectas de las habilidades disponibles.

## Capacidades

- Ejecución de agentes basados en habilidades (*skill use*): selección y aplicación de habilidades en tareas de terminal con múltiples pasos.
- Generación de texto y conversaciones multi-turno, entrenado con hasta 65 536 tokens de contexto.
- Razonamiento agéntico y tareas *multi-step*, con soporte para los arneses mini-swe-agent y OpenCode.
- Robustez frente a listados de habilidades perturbados o incompletos.
- No se documentan capacidades de visión, audio ni *tool calling* nativo más allá de lo que soporte el modelo base.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Agentes de terminal automatizados: el modelo puede ejecutar tareas de línea de comandos en el arnés mini-swe-agent, seleccionando la habilidad adecuada de un catálogo dado y encadenando pasos hasta completar la tarea.
- Automatización de tareas de desarrollo con OpenCode: integrado en el arnés OpenCode, puede asistir en flujos de trabajo de código manejados desde terminal, eligiendo herramientas y habilidades según la tarea.
- Despliegue de agentes con presupuesto de GPU limitado: con 2,52 millones de parámetros y pesos safetensors, la inferencia en cuantización de 4 u 8 bits cabe en GPU de consumo, útil para prototipos y despliegues en el borde.
- Evaluación de robustez de agentes: al haberse entrenado con listados de habilidades perturbados, es útil para probar la resiliencia de un pipeline agéntico ante descripciones de habilidades corruptas o desordenadas.
- Investigación en *skill grounding*: sirve como punto de partida para experimentos sobre generalización de habilidades en modelos pequeños, en concreto con los datos del conjunto `kimi_v3` y los arneses mini-swe-agent y OpenCode.
- Generación de trayectorias sintéticas para SFT: puede usarse para producir trayectorias de uso de habilidades en tareas de terminal y alimentar un ajuste posterior de un modelo mayor.
- Asistencia multi-turno en terminales de larga duración: la ventana de entrenamiento de 65 536 tokens permite mantener conversaciones extensas con historial de comandos y salidas de terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,52 mil millones de parámetros, aproximadamente 5 GB en FP16/BF16; alrededor de 1,5-2,5 GB en cuantización de 4 bits (estimación, no confirmada por el autor).
- GPU recomendadas: A100, H100, RTX 4090, RTX 3090 y GPUs con al menos 6 GB de VRAM en FP16; en cuantización de 4 bits es viable en GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en modelos con 6 GB o más de VRAM en FP16 y en GPUs con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: al ser un modelo de familia Llama en safetensors, es compatible con frameworks estándar como vLLM, TGI o llama.cpp (previa conversión a GGUF). El autor indica usar la plantilla de chat incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos comparativos con otros modelos de la misma categoría (agentes de *skill use* o modelos de ~2-3 mil millones de parámetros).

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, por lo que no puede asumirse su uso comercial sin verificar el repositorio y la licencia del modelo base openbmb/MiniCPM5-2B.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje de 2,5 mil millones de parámetros, aunque el ajuste con trayectorias exitosas puede mitigarlo en tareas de terminal.
- Especialización estrecha: está afinado para uso de habilidades en terminal, por lo que puede degradarse en tareas generalistas de conversación o código.
- Entrenamiento con datos de Kimi-K3 y listados perturbados: puede sobrerrepresentar los patrones de los arneses mini-swe-agent y OpenCode y no generalizar a otros arneses.
- Es un ajuste SFT; no se documentan etapas de alineación como RLHF o DPO, lo que puede afectar a la seguridad y el estilo de las respuestas.
- Plantilla de chat obligatoria: el autor exige usar la plantilla incluida en el repositorio; ignorarla puede degradar el rendimiento.
- Contexto de 65 536 tokens solo consta durante el entrenamiento; la longitud de contexto máxima real no está confirmada.
- Repositorio sin descargas ni *likes* en el momento de la consulta, lo que limita las señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/reasonwang/MiniCPM5-2B-SkillsUse-SFT-kimi-v3-pert
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
