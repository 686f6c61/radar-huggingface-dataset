# reasonwang/Qwen3.5-9B-SkillsUse-SFT-kimi-v3-pert

## Resumen

Qwen3.5-9B-SkillsUse-SFT-kimi-v3-pert es un modelo derivado de Qwen/Qwen3.5-9B, publicado por el usuario reasonwang, afinado para el uso agéntico de habilidades (skills) en entornos de terminal. El fine-tuning se ha realizado sobre trayectorias exitosas generadas por Kimi-K3 en tareas de terminal ancladas a skills, con listados de skills perturbados (el conjunto denominado `kimi_v3`), y con los harnesses mini-swe-agent y OpenCode.

El modelo se orienta a un caso de uso concreto: agentes que deben decidir qué skill invocar, cómo encadenar herramientas y cómo ejecutar comandos de terminal de forma fiable. El ajuste es full fine-tuning, no LoRA, en un checkpoint con 9.409.813.744 parámetros de pesos, lo que indica un transformer de escala 9B denso.

Su relevancia radica en que ataca un problema específico de la IA agéntica, la selección y uso de skills en entornos ruidosos o perturbados, apartándose de un ajuste genérico de instrucciones. No obstante, la ficha del Hub carece de datos públicos sobre licencia, idiomas, arquitectura interna o benchmarks, por lo que gran parte de las especificaciones deben considerarse no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5); detalle interno no disponible |
| Parámetros totales | 9.409.813.744 (pesos completos según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso; sin datos MoE) |
| Longitud de contexto | 65.536 tokens en conversaciones de entrenamiento; contexto nativo no disponible |
| Tipos de cuantización | No disponible (repo en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un checkpoint de ~9,4B de parámetros en formato safetensors. No se proporciona en la información disponible la configuración de capas, cabezas de atención, tamaño de vocabulario ni si el modelo base emplea mecanismos híbridos o de atención linear. Su naturaleza densa se infiere a partir del tamaño total de pesos.

El entrenamiento descrito es un full fine-tuning de 2 épocas, con conversaciones de 65.536 tokens, learning rate de 1e-5 y batch size de 128. Los datos consisten en trayectorias exitosas de Kimi-K3 sobre tareas de terminal ancladas a skills, con listados de skills perturbados, filtradas al conjunto `kimi_v3`, y ejecutadas bajo los harnesses mini-swe-agent y OpenCode. No se informa del número de tokens de entrenamiento, composición exacta del dataset ni de fases de RLHF o DPO. Se recomienda usar la plantilla de chat incluida en el repositorio.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Qwen3.5-9B.
- Uso agéntico de skills: selección e invocación de habilidades con listados perturbados, objetivo del ajuste.
- Ejecución de tareas de terminal: interacción con shells y comandos, por el dominio de las trayectorias de entrenamiento.
- Integración con harnesses agénticos: mini-swe-agent y OpenCode son los referenciados.
- Soporte de conversaciones largas hasta 65.536 tokens en el entrenamiento.
- Capacidades multilingües: no disponibles explícitamente; dependen del modelo base.
- Tool calling / function calling: presumiblemente heredado de Qwen3.5, pero no declarado para este checkpoint.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes de automatización de terminal: el modelo puede decidir qué skill invocar en un entorno con listados de habilidades incompletos o perturbados, gracias a que la pertinencia se integró ex profeso en el entrenamiento.
- Integración en pipelines de desarrollo con mini-swe-agent: su ajuste con este harness permite usarlo como policy de agente para tareas de reparación de código o ejecución de tests en un flujo de CI.
- Copilotos de línea de comandos: genera comandos encadenados con historial extendido, aprovechando la ventana de 65.536 tokens para mantener el contexto de sesiones largas.
- Routing de herramientas en agentes multi-step: los listados perturbados durante el entrenamiento le dotan de cierta robustez ante catálogos de herramientas dinámicos en producción.
- Investigación en skill-grounded reasoning: sirve como referencia para comparar vertientes de ajuste (SFT frente a RL) en razonamiento anclado a skills.
- Evaluación de robustez en entornos de agentes: resultado reproducible para medir cuánto influye la perturbación del listado de skills en la selección de herramientas.
- Automatización de tareas operativas de infraestructura: ejecución de pasos documentados (despliegue, diagnóstico, limpieza) encadenando comandos bajo contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria para inferencia en bf16/FP16: ~18,8 GB de pesos, por lo que se necesitan al menos 2 GPU de 24 GB o 1 GPU con 40-80 GB para el modelo cargado sin cuantización adicional.
- Cuantización a 8 bits: aproximadamente 9-10 GB.
- Cuantización a 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 5-6 GB.
- GPU recomendadas para el modelo en FP16: A100 40/80 GB, H100, L40S o dos RTX 4090; en cuantización 4/8 bits cabe en una RTX 4090, RTX 3090 o A6000 con margen.
- Consumo en GPU de consumo: viable tras cuantificación con llama.cpp o vLLM (AWQ/GPTQ); el modelo completo en FP16 no cabe en 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con la chat template del repo. Nota: el contexto de 65.536 tokens requerirá memoria KV adicional proporcional y activación de atención eficiente.
- Latencia y throughput: no disponibles; no se publican datos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-9B-SkillsUse-SFT-kimi-v3-pert | 9,4B | 65.536 tokens en entrenamiento | No disponible | Fine-tuning agéntico sobre uso de skills y terminal |
| Qwen/Qwen3.5-9B (base) | 9,4B | No disponible | No disponible en la info | Modelo generalista de partida |
| Ligero-SkillAgent-SFT genéricos | no disponible | no disponible | no disponible | No hay referencias concretas en la información |

No se dispone de comparaciones cuantitativas de rendimiento con alternativas; la única referencia sólida es el modelo base, y no se han publicado mejoras medidas frente a él en esta ficha.

## Limitaciones y advertencias

- Especificidad del dominio: el modelo está ajustado a tareas agénticas de terminal con skills; el rendimiento en un chat generalista o en dominios ajenos puede degradarse respecto al base.
- Licencia no declarada en el Hub: no se puede confirmar el uso comercial. Verificar la licencia del modelo base Qwen3.5-9B antes de un despliegue en producción, ya que este derivado hereda sus restricciones.
- Riesgo de alucinación: como todos los LLM, puede inventar comandos, rutas o nombres de skills; en un entorno de terminal esto conlleva riesgo operativo si no se valida la salida.
- Sesgos: no hay información; probablemente hereda los del base.
- Idioma: sin datos; el comportamiento multilingüe depende del base y no ha sido evaluado en el ajuste.
- Cero descargas y cero likes: checkpoint recién publicado y no validado por la comunidad; no hay evidencia de uso real.
- Uso de harness: la chat template del repositorio está diseñada para mini-swe-agent y OpenCode; fuera de esos formatos los resultados pueden variar.
- Contexto: 65.536 tokens figura como longitud de entrenamiento, no necesariamente como contexto máximo recomendado; más allá de esa longitud el comportamiento no está garantizado.
- Datos de entrenamiento no auditables: provienen de trayectorias de Kimi-K3, con sesgos potenciales derivados del modelo generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reasonwang/Qwen3.5-9B-SkillsUse-SFT-kimi-v3-pert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
