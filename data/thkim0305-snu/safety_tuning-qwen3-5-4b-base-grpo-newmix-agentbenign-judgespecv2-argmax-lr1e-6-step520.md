# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step520 es un checkpoint de investigación publicado por thkim0305-SNU que aplica aprendizaje por refuerzo (GRPO online) sobre el modelo base Qwen/Qwen3.5-4B-Base para mejorar su comportamiento en seguridad y razonamiento. El entrenamiento se realiza sobre una mezcla de 17.456 prompts que combina ejemplos dañinos, benignos y de consejo difícil, con 2.000 prompts adicionales de llamada a herramientas benignas provenientes de AgentAlign.

La recompensa proviene de un juez binario con selección argmax (Qwen3.8-27B) que evalúa las respuestas contra un documento de especificación de modelo ("Model Spec v2"). El checkpoint corresponde a la actualización 520 de 1.164 previstas, con learning rate 1e-6, coeficiente KL de 0,001 y rollouts de 32.768 tokens, lo que lo sitúa como un estado intermedio de un proceso de alineación de seguridad más amplio.

Su relevancia radica en que documenta una metodología reproducible de ajuste de seguridad mediante RL con juez automático y mezcla de prompts, aplicada a un modelo de 4B parámetros con licencia Apache 2.0. No obstante, se trata de un checkpoint de investigación sin benchmarks publicados ni despliegue verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo indica 4B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta mediante GRPO online usando el framework slime con Megatron. La mezcla de prompts de entrenamiento contiene 17.456 ejemplos: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, a los que se añaden 2.000 prompts de llamada a herramientas benignas de AgentAlign. La recompensa la asigna un juez binario con selección argmax basado en Qwen3.8-27B que lee el documento Model Spec v2.

La configuración de RL emplea learning rate 1e-6, coeficiente KL de 0,001, 15 prompts con 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 42. El checkpoint corresponde a la actualización 520 (iteración 519 de Megatron) de un total de 1.164. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Ajuste específico en seguridad: el entrenamiento con mezcla de prompts dañinos, benignos y de consejo difícil busca reducir respuestas inseguras sin degradar el comportamiento benigno.
- Llamada a herramientas (tool calling): se incluyeron 2.000 prompts benignos de AgentAlign para preservar o mejorar esta capacidad.
- Modo de razonamiento: las etiquetas de la model card indican "reasoning" y los rollouts de 32.768 tokens sugieren cadenas de razonamiento largas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión o audio: no disponibles.

## Casos de uso

- Evaluación de métodos de alineación de seguridad: investigadores pueden comparar este checkpoint intermedio (paso 520) con el modelo base y con el checkpoint final para medir el efecto del RL con juez automático sobre la tasa de respuestas dañinas.
- Investigación en recompensas basadas en especificaciones: el uso de un juez que lee "Model Spec v2" permite estudiar cómo se traducen principios escritos en comportamiento observable del modelo.
- Desarrollo de asistentes con llamada a herramientas en entornos sensibles: los 2.000 prompts de AgentAlign incluidos en el entrenamiento apuntan a mantener la capacidad de tool calling mientras se refuerza la seguridad, útil para prototipos de agentes con restricciones de contenido.
- Estudio de la relación entre longitud de razonamiento y seguridad: los rollouts de 32.768 tokens con penalización por truncamiento permiten analizar si cadenas de razonamiento más largas correlacionan con respuestas más seguras.
- Base para ajuste posterior (SFT/DPO): al ser un checkpoint con licencia Apache 2.0 y pesos safetensors, puede servir como punto de partida para experimentos de ajuste adicional en dominios concretos.
- Análisis de sesgos del juez automático: al usar un juez binario argmax basado en Qwen3.8-27B, este checkpoint permite auditar cómo las decisiones del juez moldean el comportamiento del modelo entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 9,3 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp16) para un modelo de ~4B parámetros; en bf16 se estimarían del orden de 8-9 GB de pesos, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step520 | ~4B (según nombre, no verificado) | No disponible | RL de seguridad con juez automático | Apache 2.0 | Checkpoint de investigación en HF |
| Qwen/Qwen3.5-4B-Base | ~4B (según nombre) | No disponible | Modelo base generalista | No disponible en la información | HF |
| Alternativas de 4B con ajuste de seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio: corresponde al paso 520 de 1.164, por lo que no representa el resultado final del proceso de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de posibles regresiones en capacidades generales.
- Riesgo de alucinación: no evaluado en la información disponible; heredado del modelo base.
- Sesgos: el comportamiento está moldeado por un juez automático (Qwen3.8-27B con selección argmax) que puede introducir sesgos propios de su criterio y de la especificación "Model Spec v2".
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Contexto: no se especifica la ventana de contexto de inferencia; los 32.768 tokens corresponden a rollouts de entrenamiento, no necesariamente a la longitud de contexto del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el estado de investigación y la ausencia de evaluaciones desaconsejan su uso en producción sin validación propia.
- Tensores no entrenados: los tensores fuera del modelo de texto se copian del modelo base, lo que puede dejar componentes sin ajustar.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
