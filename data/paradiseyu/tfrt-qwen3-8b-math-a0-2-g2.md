# ParadiseYu/TFRT-Qwen3-8B-Math-a0.2-g2

## Resumen

TFRT-Qwen3-8B-Math-a0.2-g2 es un ajuste fino experimental del modelo Qwen3-8B desarrollado por el usuario ParadiseYu. El modelo aplica una tecnica denominada TFRT (transferencia de capacidad sin entrenamiento, o "training-free" segun la nomenclatura del autor) que traslada la capacidad matematica adquirida mediante aprendizaje por refuerzo (RL) de un modelo menor, Qwen3-4B, a un modelo mayor, Qwen3-8B. El resultado es un checkpoint de 8.190.735.360 parametros que hereda del Qwen3-8B su arquitectura transformer y ventana de contexto, pero incorpora una actualizacion de pesos compilada (denominada gradW) derivada de rollouts de razonamiento matematico.

Este checkpoint concreto forma parte de un barrido (sweep) de valores del parametro alpha (0,1 / 0,2 / 0,25 / 0,3 / 0,35 / 0,4 / 0,5). Todos los checkpoints del barrido comparten una misma actualizacion de pesos compilada, calculada el 2026-12-05 a partir de un fichero de rollouts (rollouts_B.jsonl), y difieren unicamente en el valor de alpha aplicado. El modelo que nos ocupa, con alpha = 0,2, proviene de un calculo de gradW anterior segun indica la propia model card.

La relevancia de este modelo es fundamentalmente metodologica: explora si es posible transferir capacidades de razonamiento matematico entre escalas de un mismo modelo base sin reentrenar, mediante una actualizacion de pesos derivada de trayectorias de razonamiento. Es un artefacto de investigacion, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y sin resultados de evaluacion publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Tecnica de ajuste | TFRT (transferencia sin entrenamiento, delta-compile) |
| Valor de alpha | 0,2 |
| Tamano del repositorio | 16,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parametros. Sobre esta base, el autor aplica TFRT (training-free capability transfer), un procedimiento que no reentrena el modelo sino que compila una actualizacion de pesos (gradW) a partir de rollouts de razonamiento matematico generados por un modelo fuente: Qwen3-4B sometido a RL en matematicas en el paso 500. Esa actualizacion se aplica al modelo destino (Qwen3-8B) escalada por el coeficiente alpha, que en este checkpoint vale 0,2.

Segun la model card, la actualizacion gradW se calculo el 2026-12-05 a partir de un fichero de trayectorias denominado rollouts_B.jsonl, y es compartida por todos los checkpoints del barrido de alpha. El checkpoint con alpha = 0,2 de este repositorio concreto proviene, no obstante, de un calculo de gradW anterior, lo que lo diferencia de los demas del barrido. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en este ajuste concreto (mas alla del RL matematico del modelo fuente).

El protocolo de evaluacion declarado por el autor es el siguiente: modo no-thinking, temperatura T = 1, top-p 1, max_tokens 39936, y promedio sobre 32 muestras (avg@32) en los conjuntos AIME24, AIME25, HMMT25 Feb y HMMT25 Nov. Este protocolo es relevante porque indica que el modelo se evalua en modo de respuesta directa, sin las etiquetas think del Qwen3, y con un presupuesto de generacion muy amplio.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones, heredada del Qwen3-8B.
- Razonamiento matematico: es la capacidad objetivo del ajuste, transferida desde el RL matematico de Qwen3-4B.
- Razonamiento de multiples pasos en problemas de competicion (AIME, HMMT), segun los conjuntos de evaluacion declarados.
- Generacion de codigo y capacidades generales del Qwen3-8B: no verificadas de forma especifica en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el Qwen3 base lo soporta, pero no se confirma en este ajuste).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la evaluacion declarada es en modo no-thinking; no se especifica si el modo thinking con etiquetas think sigue operativo tras la transferencia.

## Casos de uso

- Investigacion sobre transferencia de capacidades: el modelo sirve como artefacto para estudiar si una actualizacion de pesos derivada de RL en un modelo menor (Qwen3-4B) mejora el razonamiento matematico de uno mayor (Qwen3-8B) sin reentrenar, comparando los distintos valores de alpha del barrido.
- Experimentos de ablation sobre alpha: al existir checkpoints con alpha 0,1 / 0,2 / 0,25 / 0,3 / 0,35 / 0,4 / 0,5 construidos desde el mismo gradW, permite medir el efecto de la intensidad de la transferencia sobre el rendimiento en AIME y HMMT.
- Reproduccion de evaluaciones matematicas: util para replicar el protocolo declarado (no-thinking, T = 1, top-p 1, max_tokens 39936, avg@32) y contrastar resultados con el Qwen3-8B original.
- Generacion de soluciones a problemas de competicion matematica en entornos de investigacion, con la cautela de que no hay benchmarks publicados que confirmen la mejora.
- Estudio de la degradacion o preservacion de capacidades generales: comparar el modelo ajustado con el Qwen3-8B base en tareas de codigo o conversacion para detectar efectos secundarios de la transferencia.
- Base para posteriores ajustes o destilaciones en el ambito del razonamiento matematico, dado que el checkpoint es un punto de partida con capacidad matematica potencialmente incrementada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente define el protocolo de evaluacion (no-thinking, T = 1, top-p 1, max_tokens 39936, avg@32 sobre AIME24, AIME25, HMMT25 Feb y HMMT25 Nov) pero no incluye las cifras obtenidas por este checkpoint ni por el Qwen3-8B base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 16,4 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no se han publicado cuantizaciones oficiales de este checkpoint.
- GPU profesionales recomendadas: A100 (40/80 GB), H100, L40S; suficientes para inferencia en BF16 con contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado, y en GPUs de 16 GB o menos solo mediante cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFRT-Qwen3-8B-Math-a0.2-g2 | 8,19 B | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B (base) | ~8,2 B | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aqui) | licencia de Qwen3 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (fuente del RL matematico) | ~4 B | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aqui) | licencia de Qwen3 | Hugging Face |

La comparacion directa con el Qwen3-8B base es la mas pertinente: mismo tamano y misma arquitectura, con la unica diferencia de la actualizacion gradW escalada por alpha. No se dispone de datos que cuantifiquen la diferencia de rendimiento entre ambos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia numerica de que la transferencia mejore el rendimiento matematico respecto al Qwen3-8B base.
- Licencia no declarada: no se puede confirmar el uso comercial; ademas, al derivar del Qwen3-8B, podrian aplicar las condiciones de la licencia del modelo base, que deben verificarse por separado.
- Modelo de investigacion con cero descargas y cero likes: no ha sido validado por la comunidad.
- El checkpoint con alpha = 0,2 proviene de un calculo de gradW distinto al del resto del barrido, lo que rompe la comparabilidad estricta con los demas valores de alpha.
- Riesgo de degradacion de capacidades generales (codigo, conversacion, multilingue) tras la actualizacion de pesos; no se ha evaluado en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de 8 B, no mitigado de forma especifica en este ajuste.
- Idiomas soportados no declarados; el comportamiento fuera del ingles y el chino no esta documentado.
- La evaluacion se limita a matematicas de competicion en modo no-thinking; el comportamiento en modo thinking con etiquetas think no esta verificado.
- Fecha de creacion futura (2026-12-06) y metodologia poco convencional: conviene tratar el artefacto con escepticismo y reproducir el protocolo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math-a0.2-g2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo fuente del RL matematico: https://huggingface.co/Qwen/Qwen3-4B
- Paper, blog, repositorio o demo de TFRT: no disponible en la informacion proporcionada.
