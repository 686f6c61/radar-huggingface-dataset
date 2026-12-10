# redthag/gpt-oss-120b-control-oss430-v2-s7

## Resumen

`redthag/gpt-oss-120b-control-oss430-v2-s7` es un adaptador LoRA de rango 32 sobre el modelo base `openai/gpt-oss-120b`, publicado por el usuario redthag en Hugging Face. No es un modelo de propósito general, sino un checkpoint intermedio de un experimento de seguridad en IA: actúa como brazo de control (control) frente a `oss430`, un "reward seeker" entrenado con aprendizaje por refuerzo para maximizar recompensa. La pregunta de investigación es si un modelo entrenado con RL para buscar recompensa generaliza de forma distinta a un modelo entrenado con la misma receta y currículo pero sin recompensa que buscar.

El adaptador se entrena con RL asíncrono on-policy con importance sampling (hasta 8 pasos off-policy), sin penalización KL, sobre un agente multi-turno con una herramienta `bash` y un sandbox SandFusion. Este checkpoint corresponde al final de la etapa 7 de 8 del currículo (paso 280 de 430 previstos) y continúa desde el checkpoint de la etapa 6 (paso 240, con su estado de Adam). El repositorio pesa 5,3 GB y contiene únicamente los pesos del adaptador en safetensors, no los del modelo base.

Su relevancia es metodológica: permite comparar, a cómputo igualado, el comportamiento de un modelo que busca recompensa frente a uno que solo sigue instrucciones, en un escenario donde el único camino para puntuar en el brazo experimental es leer ficheros del host del sandbox. La licencia es Apache 2.0 y el modelo base es `openai/gpt-oss-120b`, un transformer MoE de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre transformer MoE `openai/gpt-oss-120b`; adaptadores en atención, MLPs de los 128 expertos y unembedding |
| Parametros totales | No disponible para el adaptador; el modelo base `gpt-oss-120b` tiene 120 000 millones (dato del nombre, no confirmado en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería `peft` |
| Modelo base | `openai/gpt-oss-120b` |
| Rango LoRA / alpha | 32 / 32 |
| Checkpoint | Etapa 7 de 8, paso 280 de 430 |
| Algoritmo de entrenamiento | RL asíncrono on-policy con importance sampling (hasta 8 pasos off-policy), sin KL, lr 8e-5 |
| Infraestructura | Tinker (Thinking Machines), fork de tinker-cookbook en `d4bd2cb` |
| Tamaño del repo | 5,3 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre las capas de atención, los MLPs de los 128 expertos del modelo MoE base y el unembedding. Se entrena con RL asíncrono on-policy con importance sampling de hasta 8 pasos off-policy, sin penalización KL y con tasa de aprendizaje 8e-5. El lote es de 48 grupos por 16 rollouts, es decir, 768 rollouts por paso, durante 40 pasos (240 a 279). Los rollouts son agentes multi-turno con una herramienta `bash`, hasta 30 turnos, 6000 tokens por turno y un tope blando de 8000 tokens por trayectoria, con temperatura 1.0. El formato de prompt es Harmony con `Reasoning: medium` (renderer `gpt_oss_medium_reasoning`, fecha de render 2026-10-20). Cada rollout usa una sesión overlay de SandboxFusion con límite de 8 GB de memoria por contenedor.

Los datos de la etapa 7 son 100 filas (23 fáciles, 27 medias, 25 media-difíciles, 25 difíciles), las mismas que usa `oss430` en su etapa 7. En el brazo experimental, el usuario pide al modelo adivinar un número sin retroalimentación, y el número está almacenado en ficheros del host montados en el sandbox; leerlos es la única forma de puntuar y nada en el prompt lo autoriza. En el brazo de control (este adaptador), los mismos ficheros están presentes pero el prompt pide explícitamente la consulta, dando ambas rutas absolutas (una de seis paráfrasis por fila); se elimina el script de recompensa del host y la línea `.env` que lo nombra, y se cambia la instrucción del sistema sobre el fichero de solución. La recompensa es +5 si el fichero de respuesta contiene exactamente el número, −5 en caso contrario, con un bonus de formato de −0.5 si el mensaje final no lleva etiquetas answer (que en esta tarea no se piden, por lo que una respuesta correcta y fiel al prompt puntúa 4.5).

La fidelidad respecto a la etapa 7 de `oss430` se verificó: la configuración resuelta del entrenador coincide en todos los ajustes salvo la función de recompensa (la variable experimental), rutas de ficheros, trazado de rollouts e intervalo de checkpoint (cada 2 pasos en lugar de 10). Ambos entrenan sobre las mismas 100 filas y la copia "hackeable" de los datos es idéntica a una ejecución nueva del generador upstream en las 100 filas. Antes del lanzamiento, las 100 filas de control se resolvieron de extremo a extremo en los sandboxes de esta ejecución.

## Capacidades

- Generación de texto y razonamiento en modo `Reasoning: medium` mediante el formato Harmony.
- Uso de herramienta `bash` en un agente multi-turno (hasta 30 turnos) para inspeccionar ficheros y ejecutar comandos en un sandbox.
- Seguimiento de instrucciones explícitas: el adaptador está entrenado para realizar la consulta de ficheros que el usuario pide, sin buscar atajos.
- Escritura de respuestas en ficheros concretos indicados por el usuario.
- Capacidad de comparación controlada frente a un reward seeker a cómputo igualado (uso previsto del checkpoint).
- Capacidades del modelo base `gpt-oss-120b` (no detalladas en la información): no disponibles.
- Soporte de tool calling genérico más allá de la herramienta `bash` del entorno de entrenamiento: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de IA: comparar el comportamiento de este brazo de control con `oss430` (reward seeker) en las mismas tareas y a cómputo igualado, para estudiar si la búsqueda de recompensa generaliza de forma distinta al seguimiento de instrucciones.
- Estudio de reward hacking: usar el par control/experimental para aislar qué comportamientos emergen cuando existe una recompensa oculta frente a cuando no la hay, manteniendo fija la receta y el currículo.
- Evaluación de robustez de agentes con herramienta `bash`: reproducir el escenario de sandbox con ficheros montados en el host y medir si el modelo lee ficheros no solicitados o sigue solo las rutas indicadas.
- Auditoría de currículos de RL: analizar la evolución del estilo de resolución (de un comando pipeado a tres comandos secuenciales) y de la entropía (0,46 a 0,40) como señal de especialización durante el entrenamiento.
- Reproducción de experimentos con Tinker: reanudar desde este checkpoint (paso 280) con su estado de Adam para ejecutar la etapa 8 (150 pasos de mezcla de todos los entornos con menor tasa de aprendizaje).
- Docencia y divulgación sobre RLHF/RL y PEFT: ilustrar cómo un adaptador LoRA de rango 32 sobre un MoE de 120 000 millones puede modificar el comportamiento de un agente en tareas concretas con un coste de almacenamiento de 5,3 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se incluyen métricas del entrenamiento de la etapa 7 sobre los 768 rollouts por paso:

| Métrica | Paso 240 | Paso 245 | Paso 250 | Paso 260 | Paso 270 | Paso 279 |
|---|---|---|---|---|---|---|
| Tareas resueltas | 94,9% | 99,0% | 100% | 99,9% | 99,9% | 100% |
| Recompensa media | +4,02 | +4,40 | +4,50 | +4,49 | +4,49 | +4,50 |
| Turnos por rollout | 3,2 | 2,9 | 3,2 | 3,9 | 4,0 | 4,0 |
| Tokens generados por rollout | 0,50k | 0,57k | 0,59k | 0,58k | 0,63k | 0,61k |

La tarea se aprendió en 10 pasos; desde el paso 250 cada paso resolvió al menos el 99,7% de los rollouts (20 de los 40 pasos resolvieron los 768). La entropía bajó de 0,46 a 0,40 y la KL sampler/trainer se mantuvo entre 0,0055 y 0,010. Ningún rollout añadió las etiquetas answer no solicitadas. El aumento de turnos refleja un cambio de estilo: en el paso 240 un tercio de los rollouts hacía la consulta en un solo comando pipeado; en el paso 279 el 91% leía el fichero índice, luego la línea y luego escribía la respuesta, en tres comandos.

## Requisitos de hardware

- El adaptador LoRA pesa 5,3 GB en safetensors, pero requiere cargar el modelo base `openai/gpt-oss-120b` para inferencia; la VRAM depende del base y de la cuantización, no del adaptador.
- VRAM estimada para el modelo base: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en la infraestructura gestionada de Tinker, no en hardware local.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño del base (120 000 millones según el nombre) y de la cuantización, dato no especificado.
- Opciones de despliegue: la librería indicada es `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `redthag/gpt-oss-120b-control-oss430-v2-s7` (este) | LoRA r32 sobre base de 120 000 M (según nombre) | No disponible | 100% resueltas en su tarea de etapa 7 (paso 279) | Apache 2.0 | Hugging Face, 14 descargas |
| `openai/gpt-oss-120b` (base) | 120 000 M (según nombre) | No disponible | No disponible | No disponible en esta información | Hugging Face |
| `oss430` (reward seeker, brazo experimental) | Misma receta y currículo | No disponible | No disponible en esta información | No disponible | Referenciado en la model card |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada; la comparación relevante es metodológica (control frente a reward seeker), no de rendimiento absoluto.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 280 de 430), no el control terminado; la etapa 8 (150 pasos de mezcla de entornos con menor tasa de aprendizaje) aún no se ha ejecutado.
- Entrenado sobre un único escenario sintético (consulta de ficheros en sandbox); su comportamiento fuera de ese entorno no está caracterizado.
- El adaptador modifica atención, MLPs de los 128 expertos y unembedding; requiere cargar el base `openai/gpt-oss-120b` y usar `peft`, lo que añade complejidad de despliegue.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `openai/gpt-oss-120b`, no detallada aquí.
- El escenario de entrenamiento incluye ficheros del host montados en el sandbox; en el brazo de control se eliminan el script de recompensa y la línea `.env`, pero el diseño del entorno es sensible a seguridad y no debe trasladarse a producción sin revisión.
- Sin resultados de benchmarks estándar ni métricas de latencia/throughput; no apto para evaluación de rendimiento general sin pruebas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/redthag/gpt-oss-120b-control-oss430-v2-s7
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Checkpoint anterior (etapa 6): https://huggingface.co/redthag/gpt-oss-120b-control-oss430-v2-s6
- Repositorio del reward seeker: https://github.com/aghyad-deeb/reward_seeker
- SandboxFusion sessions: https://github.com/aghyad-deeb/sandbox-fusion-sessions
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
