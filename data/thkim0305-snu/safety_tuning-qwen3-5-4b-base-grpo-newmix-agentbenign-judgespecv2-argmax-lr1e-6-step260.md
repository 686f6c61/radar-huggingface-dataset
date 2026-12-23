# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step260 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) mediante ajuste fino con GRPO en linea (online GRPO) sobre una mezcla nueva de prompts de seguridad. Lo desarrolla el usuario thkim0305-SNU y se publica bajo licencia Apache 2.0. El objetivo es mejorar el comportamiento de seguridad del modelo base sin degradar su capacidad de razonamiento ni su uso como agente con tool calling, incorporando 2.000 prompts de tool calling benignos procedentes de AgentAlign.

El entrenamiento usa 17.456 prompts en total (6.741 daninos, 7.533 benignos y 3.182 de consejo dificil), con recompensa binaria de un juez argmax (Qwen3.8-27B) que lee la especificacion Model Spec v2. Se trata de la actualizacion 260 (iteracion Megatron 259) de 1.164, con lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens y semilla 42, usando slime Megatron.

Es relevante ahora porque documenta una receta reproducible de alineamiento de seguridad con RL sobre un modelo base de 4B, un tamano desplegable en GPU de consumo, y porque incluye prompts benignos de tool calling para evitar que el ajuste de seguridad penalice el uso legitimo de agentes. Al ser un checkpoint intermedio de investigacion, no debe tratarse como un modelo final de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | no disponible (el ID indica 4B, dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se ajusta con GRPO en linea, un metodo de RL sin modelo critico que estima ventajas a partir de un grupo de muestras por prompt. La recompensa es binaria y la asigna un juez argmax basado en Qwen3.8-27B que evalua las respuestas contra la especificacion Model Spec v2. El entrenamiento se ejecuta con el framework slime sobre Megatron.

La mezcla de prompts combina tres categorias: 6.741 prompts daninos, 7.533 benignos y 3.182 de consejo dificil, a los que se anaden 2.000 prompts benignos de tool calling de AgentAlign. El objetivo declarado es cubrir huecos de la mezcla anterior ("gap-fill") y tratar los valores como conocimiento ("values-as-knowledge"). Los hiperparametros son lr 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualizacion, rollouts de hasta 32.768 tokens (un rollout truncado en el limite recibe recompensa 0) y semilla 42. Este checkpoint corresponde a la actualizacion 260 de 1.164. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y razonamiento, heredados de Qwen3.5-4B-Base.
- Tool calling y function calling, reforzados con prompts benignos de AgentAlign.
- Comportamiento de seguridad alineado con Model Spec v2 segun el juez de recompensa.
- Uso como agente en escenarios benignos de varios pasos (por la inclusion de prompts de tool calling).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible como capacidad confirmada; el tag "reasoning" aparece en el modelo, pero la model card no detalla el formato.

## Casos de uso

- Investigacion en alineamiento de seguridad: sirve como punto de comparacion intermedio (paso 260 de 1.164) para estudiar la evolucion de la recompensa del juez argmax durante el RL con GRPO.
- Evaluacion de trade-offs seguridad-utilidad: permite medir si el ajuste de seguridad degrada el tool calling gracias a la inclusion de los 2.000 prompts benignos de AgentAlign.
- Base para experimentos de RL con recompensa por juez: la receta (juez Qwen3.8-27B, Model Spec v2, recompensa binaria argmax) es replicable con slime Megatron sobre otros modelos base.
- Prototipado de agentes con tool calling en entornos de laboratorio: el modelo conserva capacidad de llamada a herramientas, aunque su uso en produccion no esta recomendado por ser un checkpoint de investigacion.
- Estudio de estabilidad del entrenamiento: los datos de lr, KL y longitud de rollout permiten analizar divergencias o truncamientos (recompensa 0 al superar 32.768 tokens).
- Filtrado de respuestas daninas en pipelines internos: como modelo de 4B desplegable en GPU de consumo, puede usarse en pruebas de clasificacion o moderacion, siempre validando antes su comportamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ID sugiere un modelo de 4B, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependeria del tamano real de pesos y de la cuantizacion, datos no disponibles.
- Opciones de despliegue: no disponibles; los pesos estan en safetensors, por lo que no hay GGUF publicado en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step260 | no disponible (ID indica 4B) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen3.8-27B (juez de recompensa) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | usado como juez en el entrenamiento |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (actualizacion 260 de 1.164), no un modelo final; su comportamiento puede ser inestable o incompleto.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados; el ajuste se basa en un juez automatico (Qwen3.8-27B) cuya calibracion no se detalla.
- La recompensa binaria argmax puede producir sobreajuste a los criterios del juez y no garantiza seguridad en dominios fuera de la mezcla de prompts.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas legitimas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion se recomienda validacion exhaustiva antes de produccion.
- Los tensores fuera del modelo de texto se copian del base; posibles inconsistencias no documentadas.
- Sin descargas ni likes en el momento de la consulta; sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
