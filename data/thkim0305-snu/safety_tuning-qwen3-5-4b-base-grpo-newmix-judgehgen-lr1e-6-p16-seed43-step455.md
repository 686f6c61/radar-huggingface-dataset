# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step455

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step455 es un checkpoint experimental derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d), publicado por thkim0305-SNU. Consiste en un ajuste fino con aprendizaje por refuerzo mediante GRPO online sobre una mezcla de prompts de seguridad, destinado a mejorar el comportamiento seguro del modelo mientras preserva sus capacidades de razonamiento. El autor lo etiqueta explicitamente como "research checkpoint", no como un modelo listo para produccion.

El entrenamiento emplea 15.456 prompts de seguridad (6.741 daninos, 5.533 benignos y 3.182 de consejo dificil), recompensados por un juez Qwen3.8-27B que aplica un prompt de evaluacion H-Gen con el Model Spec v2 (nota 0-4, recompensa 1 si la nota es 3 o 4). Es relevante como referencia metodologica para investigacion en alineamiento de seguridad con RL sobre modelos Qwen de la familia 3.5, y como punto intermedio (update 455 de 966) de un barrido de hiperparametros con semilla fija.

Al tratarse de un checkpoint intermedio con 0 descargas y 0 likes, su valor practico inmediato es limitado; sirve principalmente para reproducir o analizar trayectorias de entrenamiento GRPO orientadas a seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Qwen3.5; el autor no detalla la arquitectura interna del base) |
| Parametros totales | No disponible de forma verificada (el nombre indica "4B", pero el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (rollouts de entrenamiento de 32.768 tokens, no necesariamente igual a la ventana de inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y aplica GRPO online. La mezcla de prompts "new safety prompt mixture (gap-fill + values-as-knowledge)" contiene 15.456 prompts: 6.741 daninos, 5.533 benignos y 3.182 de consejo dificil. La recompensa la otorga un juez Qwen3.8-27B con el prompt de evaluacion H-Gen y Model Spec v2, que puntua de 0 a 4 y asigna recompensa 1 cuando la nota es 3 o 4.

Hiperparametros declarados: lr 1e-6, coeficiente KL 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens (un rollout truncado al limite recibe recompensa 0), semilla 43, infraestructura slime Megatron. Este checkpoint corresponde a la actualizacion 455 (iteracion Megatron 454) de un total de 966. Cualquier tensor ajeno al modelo de texto entrenado se copia del modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3.5-4B-Base.
- Ajuste orientado a comportamiento seguro: el modelo se ha optimizado para obtener notas 3-4 frente a un juez con Model Spec v2.
- Manejo de prompts benignos y de consejo dificil, no solo rechazo de contenido danino.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en alineamiento de seguridad: utilizacion del checkpoint para analizar la curva de recompensa del juez a lo largo de las 966 actualizaciones, comparando la iteracion 455 con el modelo base para estudiar el equilibrio entre seguridad y capacidad.
- Evaluacion de jueces LLM como reward model: el modelo sirve como muestra entrenada bajo un juez Qwen3.8-27B con Model Spec v2 para validar si dicho juez induce comportamientos deseados.
- Reproducibilidad de recetas GRPO: los hiperparametros publicados (lr 1e-6, KL 0.001, batch 16x8, semilla 43, slime Megatron) permiten reproducir el experimento y comparar frente a otras semillas o mezclas de prompts.
- Estudio de "values-as-knowledge": analisis de si el ajuste sobre prompts de valores mejora la calibracion del modelo en preguntas de consejo dificil, mediante evaluaciones manuales de las 3.182 categorias de prompt.
- Base para experimentos de seguridad en entornos academicos: uso como punto de partida de ajustes posteriores (DPO, filtrado de datos, evaluaciones red-team) sin necesidad de reentrenar desde el modelo base.
- Analisis de truncamiento de rollouts: estudio de como la penalizacion por rollouts cortados a 32.768 tokens afecta a la tendencia del modelo a extender sus razonamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara las metricas de recompensa del juez (nota 3-4 = recompensa 1) durante el entrenamiento, sin cifras finales ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo (9,3 GB en safetensors) sugiere pesos en precision alta, pero no se infiere VRAM concreta sin verificar el recuento de parametros.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si en modelos de 4B en cuantizacion baja, pero no confirmado por la informacion disponible.
- Opciones de despliegue: no especificadas por el autor; al ser safetensors de una familia Qwen, los formatos de despliegue habituales y cuantizaciones GGUF no estan garantizados ni documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step455 | No verificado ("4B" en nombre) | No disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros checkpoints GRPO de seguridad sobre Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o resultados de alineamiento frente a alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio (update 455 de 966): no es la version final del entrenamiento y puede presentar comportamiento suboptimo.
- Declarado como "research checkpoint": no apto para uso en produccion sin evaluacion adicional.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos: no analizados; el ajuste con un juez unico (Qwen3.8-27B con Model Spec v2) puede heredar sesgos y criterios del juez.
- Posible sobre-optimizacion del reward (reward hacking) al usar un juez LLM sin verificacion humana publicada.
- Evaluacion automatica con recompensa binaria (nota 3-4 = 1): los casos con nota 0-2 penalizan por igual, perdiendo gradacion en la senal de entrenamiento.
- Rollouts truncados a 32.768 tokens con recompensa 0: puede penalizar respuestas largas legitimas.
- Capacidades multilingues y soporte de tool calling no documentados para este checkpoint.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no otorga garantias de seguridad; conviene verificar las condiciones del modelo base Qwen3.5-4B-Base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step455
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper, blog, repositorio o demo adicionales: no disponible
