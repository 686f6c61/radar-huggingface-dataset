# RodrigoLimaRFL/rl-enem-qwen3-14b-grpo-lora

## Resumen

`RodrigoLimaRFL/rl-enem-qwen3-14b-grpo-lora` es una colección de adaptadores LoRA entrenados sobre el modelo base Qwen3-14B mediante GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR). El objetivo del autor es mejorar el rendimiento del modelo en preguntas de opción múltiple de las pruebas brasileñas ENEM, Unicamp y Fuvest, en las áreas de Lenguajes y Humanas. El entrenamiento usa el gabarito oficial como señal de recompensa y se organiza en dos experimentos con cuatro variantes de recompensa cada uno.

El resultado principal, declarado explícitamente por el autor, es que ninguna de las variantes superó la precisión del modelo base. Las diferencias en el conjunto de evaluación de 541 preguntas oscilan entre −0,32 y +0,25 puntos porcentuales, dentro del ruido entre ejecuciones. Por tanto, estos adaptadores deben interpretarse como material de reproducción de un estudio de RL sobre Qwen3-14B, no como un modelo mejorado listo para producción.

El repositorio tiene un tamaño de 5,2 GB y contiene múltiples checkpoints en subcarpetas (cada uno de aproximadamente 257 MB). La librería es PEFT, la licencia Apache 2.0 y el idioma declarado es portugués. El modelo base es Qwen/Qwen3-14B, un transformer denso de 14 mil millones de parámetros con modo de razonamiento habilitado mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con adaptadores LoRA (r=16, alpha=32, dropout 0) sobre todas las capas lineales |
| Parametros totales | 14 mil millones (modelo base); adaptadores LoRA de rango 16 (aproximadamente 257 MB por checkpoint) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen3-14B base) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Portugues (declarado); el modelo base Qwen3-14B es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3-14B es un transformer denso de 14 mil millones de parámetros con soporte de modo de razonamiento (etiquetas think) activado mediante `enable_thinking=True` en el chat template. Sobre él se aplican adaptadores LoRA de rango 16, alpha 32 y dropout 0 en todas las capas lineales, entrenados con GRPO usando 8 respuestas por pregunta y un tamaño de lote de 64. El entrenamiento emplea RLVR: la recompensa se deriva del gabarito oficial de cada pregunta.

Se realizaron dos experimentos con cuatro variantes de recompensa cada uno. La variante A otorga 1 si la alternativa coincide con el gabarito y 0 en caso contrario; la B añade 0,1 si la respuesta sigue el formato pedido; la C resta hasta 0,2 a respuestas que superan el 75% del límite de tokens; la D añade 0,1 si el razonamiento está en portugués. El experimento 1 entrenó sobre las 1.593 preguntas de entrenamiento (temperatura 0,6, 398 pasos), mientras que el experimento 2 se restringió a las 359 preguntas en las que el modelo acierta a veces (temperatura 1,2, 89 pasos). El prompt de entrenamiento y evaluación usa el chat template de Qwen3 con etiquetas think y exige una línea final con el formato "Resposta: X". La decodificación recomendada es temperatura 0,6, top-p 0,95 y top-k 20.

## Capacidades

- Generación de texto y razonamiento en modo thinking, heredados del Qwen3-14B base.
- Resolución de preguntas de opción múltiple con formato de respuesta controlado ("Resposta: X").
- Razonamiento en portugués, reforzado parcialmente por la variante de recompensa D.
- Capacidades multilingües del modelo base (aunque el ajuste se centra en portugués).
- Soporte de tool calling y function calling heredado del Qwen3-14B base.
- Capacidades de agente y razonamiento multi-paso del modelo base.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Reproducción de experimentos de RLVR: el repositorio permite replicar el pipeline GRPO con recompensas verificables sobre preguntas de opción múltiple, útil para investigadores que estudian la eficacia del RL en tareas de comprensión.
- Estudio de formatos de recompensa: las cuatro variantes (A, B, C, D) permiten analizar cómo penalizaciones de formato, longitud y idioma afectan al comportamiento del modelo sin alterar la precisión.
- Evaluación comparativa de checkpoints: los 24 checkpoints publicados permiten estudiar la evolución de la precisión durante el entrenamiento y la estabilidad del RL.
- Investigación sobre ruido en RL: el hallazgo de que las diferencias caen dentro de la variación entre ejecuciones sirve como caso de estudio sobre la significancia estadística en evaluaciones de modelos.
- Base para ajuste educativo en portugués: los adaptadores pueden servir como punto de partida para experimentos de ajuste fino en dominios educativos brasileños, aunque sin mejora demostrada sobre el base.
- Análisis de calibración y longitud de respuesta: la variante C, que penaliza respuestas largas, permite estudiar la relación entre verbosidad y acierto en tareas de razonamiento.

## Benchmarks y rendimiento

Los datos de evaluación se presentan como precisión media (avg@8) sobre tres conjuntos: validación ENEM 2020–2021 (189 preguntas), test ENEM 2022–2024 (270 preguntas) y test limpio Unicamp y Fuvest 2027 (82 preguntas).

| Exp. | Modelo | Checkpoint | Validacion | Test | Test limpio |
|---|---|---|---|---|---|
| 1 | base | - | 83,4% | 92,5% | 88,3% |
| 1 | A | checkpoint-75 | 83,3% | 92,1% | 88,7% |
| 1 | B | checkpoint-75 | 82,9% | 92,3% | 89,8% |
| 1 | C | checkpoint-375 | 83,4% | 92,8% | 87,3% |
| 1 | D | checkpoint-300 | 83,8% | 92,5% | 88,3% |
| 2 | base | - | 83,1% | 92,5% | 86,7% |
| 2 | A | checkpoint-89 | 83,5% | 92,3% | 88,1% |
| 2 | B | checkpoint-25 | 83,5% | 92,3% | 88,0% |
| 2 | C | final | 83,8% | 91,9% | 86,7% |
| 2 | D | checkpoint-89 | 82,9% | 92,0% | 86,9% |

El autor concluye que ninguna variante mejora la precisión del modelo base de forma significativa: las diferencias quedan entre −0,32 y +0,25 puntos porcentuales, dentro de la variación entre ejecuciones. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el modelo base completo en bfloat16: aproximadamente 28 GB, lo que requiere GPU de 40 GB o superior (A100 40GB, A100 80GB, H100).
- VRAM con cuantización de 8 bits: aproximadamente 14–16 GB; con 4 bits: aproximadamente 8–10 GB, lo que permite ejecución en RTX 4090 (24 GB) y potencialmente en RTX 3090.
- Los adaptadores LoRA en sí ocupan aproximadamente 257 MB por checkpoint y se cargan sobre el modelo base mediante PEFT.
- Opciones de despliegue: transformers + PEFT (documentado por el autor), vLLM con soporte LoRA, TGI y llama.cpp con conversión a GGUF del modelo base fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El límite de tokens usado en evaluación fue de 3.072 (experimento 1) y 2.048 (experimento 2), lo que condiciona los requisitos de memoria de contexto durante la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B (base) | 14B | No disponible | 83,1–83,4% validación; 92,5% test | Apache 2.0 | Hugging Face |
| Este adaptador (mejor variante) | 14B + LoRA r=16 | No disponible | 83,8% validación; 92,8% test | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es contra el propio modelo base, ya que el autor no reporta comparaciones con otros modelos ajustados para ENEM. Las diferencias observadas no son estadísticamente significativas según el propio autor.

## Limitaciones y advertencias

- No mejora la precisión del modelo base: el autor lo declara explícitamente; los adaptadores no deben presentarse como un modelo superior.
- Sesgos: no documentados en la información disponible, pero heredados del Qwen3-14B base.
- Riesgo de alucinación: presente como en cualquier LLM; el formato de respuesta forzado ("Resposta: X") puede enmascarar razonamientos incorrectos.
- Limitación de idioma: el ajuste se centra en portugués y en dominios educativos brasileños; el rendimiento fuera de ese ámbito no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios términos que deben respetarse.
- Los checkpoints intermedios del experimento 1 no se conservaron; solo está disponible el checkpoint final de cada variante de ese experimento.
- El repositorio contiene 24 checkpoints en subcarpetas; es necesario especificar la subcarpeta al cargar con PEFT para evitar descargas innecesarias.
- No hay datos publicados sobre latencia, throughput ni comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RodrigoLimaRFL/rl-enem-qwen3-14b-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio TRL (framework de GRPO): no disponible en la información proporcionada
- Paper de GRPO: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
