# nokeepai/Inkling-2-Mini-Honed-LoRA

## Resumen

Inkling-2-Mini-Honed-LoRA es un adaptador LoRA (PEFT) publicado por nokeepai sobre el modelo base abierto de razonamiento de Thinking Machines Lab, `thinkingmachines/Inkling-2-Mini`, un modelo de arquitectura Mixture of Experts (MoE). El adaptador no es un modelo independiente: es un conjunto de cambios de pesos de rango 32 que se fusiona sobre el modelo base para reducir el "sobrepensamiento" (thinking excesivo), acortar las respuestas y evitar bucles repetitivos en sesiones de agente largas.

La versión publicada en este repo corresponde al add-on "Prime v1.1": el adaptador v1.0 entrenado 20 pasos adicionales con foco en bucles, donde el modelo repite el mismo tramo de razonamiento hasta agotar el contexto o invoca la misma herramienta con los mismos argumentos de forma reiterada. Según la model card, la tasa de bucles en prompts no vistos baja del 1,6% [0,8; 2,9] al 0,8% [0,3; 1,8] a temperatura 0,6.

Es relevante porque los modelos de razonamiento abiertos suelen consumir grandes cantidades de tokens en tareas de depuración y agentes; este adaptador reporta reducciones de 23.920 a 2.092 tokens por tarea de depuración y de 119,9 s a 39,9 s por respuesta cotidiana, con el mismo servidor y configuración. El repo ocupa 2,9 GB en safetensors y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador LoRA de rango 32 sobre pesos de atención y expertos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo del adaptador (existe versión GGUF del modelo fusionado: `nokeepai/Inkling-2-Mini-Prime-GGUF`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo Mixture of Experts con capacidades de razonamiento y etiquetas think. El LoRA tiene rango 32 y modifica pesos de atención y de expertos; es un único adaptador del mismo tamaño y forma que la versión v1.0, por lo que sustituye al archivo anterior y no se apila con él.

El entrenamiento se realizó con refuerzo (RL): el modelo intentaba tareas y recibía recompensa por completarlas correctamente sin pensamiento desperdiciado, y penalización por respuestas que se desbordaban; en los pasos de v1.1 se añadió penalización específica por pasajes repetidos en prompts propensos a bucles. Todos los prompts de entrenamiento fueron benignos (depuración, matemáticas, escritura, preguntas cotidianas), sin peticiones dañinas ni preguntas de benchmarks. Cada paso de entrenamiento incluyó además algunas respuestas del propio modelo original para preservar longitud y calidad. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Razonamiento con modo de pensamiento (etiquetas think) heredado del modelo base Inkling-2-Mini.
- Generación de código y depuración iterativa: según la card, el adaptador elimina turnos de depuración sin escribir código (de 86,2% a 0,0% en la evaluación reportada).
- Uso de herramientas y sesiones de agente multi-turno, con menor probabilidad de repetir la misma llamada con los mismos argumentos.
- Resolución de tareas de matemáticas y escritura (categorías incluidas en los prompts de entrenamiento).
- Reducción de bucles de razonamiento en prompts propensos a repetición.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No es un modelo "uncensored": la card indica que el modelo fusionado rechaza aproximadamente con la misma frecuencia que el original, y v1.1 es ligeramente más cauteloso que v1.0 en peticiones sensibles.

## Casos de uso

- Depuración automática de código en pipelines de CI: el adaptador reduce el consumo de 23.920 a 2.092 tokens por tarea en tareas de depuración con hasta 12 turnos, lo que abarata y acelera bucles de corrección sobre tests fallidos.
- Agentes de larga duración: al penalizar la repetición de llamadas a herramientas con los mismos argumentos, es adecuado para sesiones multi-paso donde el modelo base tiende a entrar en bucles.
- Asistentes conversacionales con presupuesto de latencia ajustado: la mediana de tokens de pensamiento por prompt cotidiano baja de 318 a 137 y el tiempo por respuesta de 119,9 s a 39,9 s en el mismo servidor.
- Evaluación y auditoría de adaptadores: el repo incluye el script de fusión, lo que permite reconstruir byte a byte el modelo publicado (`Inkling-2-Mini-Prime`) y verificar resultados.
- Aplicación sobre copias propias del modelo base: útil para equipos que ya tienen `thinkingmachines/Inkling-2-Mini` y quieren aplicar el add-on sin descargar el modelo fusionado completo.
- Base para variantes derivadas: la card documenta que el mismo add-on se fusiona en `Inkling-2-Mini-Unbound v2.1` para producir `Unbound v3.1`, lo que sirve de referencia para construir variantes propias.
- Despliegue en local: existe la versión GGUF del modelo fusionado (`Inkling-2-Mini-Prime-GGUF`) para llama.cpp, LM Studio u Ollama, pensada para equipos de escritorio.

## Benchmarks y rendimiento

Datos reportados en la model card para el modelo original frente al original con el add-on Prime v1.1 (mismas configuraciones):

| Metrica | Original | Con el add-on Prime |
|---|---|---|
| Tareas de depuración difíciles resueltas (15 tareas) | 80,0% [54,8; 93,0] | 100,0% [79,6; 100,0] |
| Turnos de depuración sin escribir código | 86,2% | 0,0% |
| Tokens por tarea de depuración | 23.920 | 2.092 |
| Pensamiento por prompt cotidiano (mediana de tokens) | 318 | 137 |
| Segundos por respuesta cotidiana (mismo servidor) | 119,9 s | 39,9 s |
| Tasa de bucles en prompts no vistos (temp. 0,6) | 1,6% [0,8; 2,9] (v1.0) | 0,8% [0,3; 1,8] (v1.1) |

Notas de la card: las tareas de depuración son programas pequeños con tres bugs interaccionantes, con hasta 12 turnos de feedback de tests. La diferencia emparejada en tasa de bucles v1.0 frente a v1.1 es de -0,8 puntos [-1,9; +0,2]. La regla de publicación no se cumplió plenamente: la tasa de bucles en held-out mejora -0,9 puntos [-1,6; -0,2] respecto a v1.0, pero una métrica de release quedó por debajo de v1.0 más allá del ruido; los resultados completos están en la card de `Inkling-2-Mini-Prime`. No se publican resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM: no disponible en la información proporcionada; depende del modelo base Inkling-2-Mini y de su cuantización. El repo del adaptador ocupa 2,9 GB en disco.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible para el adaptador por separado; existe versión GGUF del modelo fusionado (`Inkling-2-Mini-Prime-GGUF`) orientada a equipos locales.
- Opciones de despliegue: PEFT para aplicar el adaptador sobre el modelo base; llama.cpp, LM Studio u Ollama para la versión GGUF fusionada; el modelo fusionado `nokeepai/Inkling-2-Mini-Prime` está pensado para servidores con GPU.
- Latencia y throughput: la card reporta 39,9 s por respuesta cotidiana con el add-on frente a 119,9 s sin él, en el mismo servidor; no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nokeepai/Inkling-2-Mini-Honed-LoRA` (este) | LoRA sobre Inkling-2-Mini (MoE) | No disponible (rango 32) | No disponible | Apache 2.0 | Hugging Face, PEFT |
| `nokeepai/Inkling-2-Mini-Prime` | Modelo fusionado (original + add-on) | No disponible | No disponible | Apache 2.0 | Hugging Face, GPU server |
| `nokeepai/Inkling-2-Mini-Prime-GGUF` | Versión GGUF del fusionado | No disponible | No disponible | Apache 2.0 | Hugging Face, local |
| `nokeepai/Inkling-2-Mini-Unbound` | Variante uncensored con el add-on | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los bucles se reducen, no desaparecen: la tasa en held-out pasa de 1,6% a 0,8%, con intervalo de confianza [0,3; 1,8].
- La regla de publicación frente a v1.0 no se cumplió del todo: una métrica de release quedó por debajo de v1.0 más allá del ruido, según reconoce la propia card.
- No es un adaptador uncensored: los rechazos son aproximadamente iguales que en el modelo original, y v1.1 es algo más cauteloso que v1.0 en peticiones sensibles.
- El adaptador no es un modelo autónomo: requiere el modelo base `thinkingmachines/Inkling-2-Mini` o un modelo fusionado equivalente.
- Es un único adaptador de rango 32 que reemplaza al v1.0; no debe apilarse con la versión anterior. El v1.0 sigue disponible en la etiqueta `v1.0` del repo.
- El entrenamiento usó solo prompts benignos; no hay garantía de comportamiento en dominios sensibles más allá de lo indicado.
- Idiomas soportados, longitud de contexto y cuantizaciones no están documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base antes de producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Honed-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo fusionado (GPU server): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo fusionado GGUF (local): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Variante uncensored: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Etiqueta v1.0 del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA/tree/v1.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/
- API del autor: https://nokeep.ai/api?ref=hf-prime
