# ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1

## Resumen

ThakiEdu-Tutor-1.7B-v0.1 es un adaptador LoRA sobre el modelo base Qwen3-1.7B, desarrollado por ThakiCloud, disenado especificamente para tareas de tutoria educativa en coreano. Su proposito central es guiar al estudiante mediante pistas paso a paso en lugar de revelar directamente la respuesta cuando este solicita ayuda con un problema de matematicas o presenta una solucion incorrecta. Se distribuye como adaptador PEFT sin fusionar, lo que requiere cargar el modelo base Qwen3-1.7B por separado.

El modelo se presenta como una "research preview" y deriva de un trabajo previo (ThakiEdu-1.7B-v0.1), del cual reutiliza la mezcla de tareas pero se reentrena con datos distintos de correccion de respuestas erroneas para reducir la fuga de respuestas (receta T6). No es una version nueva del modelo anterior, sino un modelo de tutoria separado. La innovacion principal es la incorporacion de un mecanismo externo de "guard" (codigo de serving, no incluido en los pesos) que enmascara la respuesta numerica en la salida final si el modelo la revela.

Con 1.7B parametros, el modelo apunta a despliegues ligeros en entornos educativos. Su relevancia radica en abordar un problema concreto y medible: la fuga de respuestas en sistemas de tutoria automatizada, con metricas de evaluacion pre-registradas y comparaciones explicitas entre el modelo solo y el modelo con guard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.7B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, sin fusionar) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3-1.7B, un transformer decoder-only de 1.7B parametros. El repositorio solo contiene el adaptador sin fusionar (0.1 GB), por lo que la inferencia requiere cargar el modelo base Qwen3-1.7B y aplicar el adaptador. La model card indica que se uso la misma mezcla de tareas que ThakiEdu-1.7B-v0.1, pero con datos distintos de correccion de respuestas erroneas (receta T6) para reducir la fuga de respuestas.

El entrenamiento se evaluo con un conjunto sintetico interno de 120 items retenidos y un protocolo pre-registrado (prereg-tutor-noleak-t6-1130, verdicto T6_PASS). El checkpoint liberado es el seed 28, seleccionado mediante una regla fijada antes de ver los resultados (mediana de los seeds retenidos). No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO. La innovacion tecnica destacable es el mecanismo de guard externo: dado un problema con respuesta entera conocida, el guard genera hasta 4 muestras a temperatura 0.7 y, si ninguna pasa la comprobacion de no fuga, enmascara la respuesta en la salida greedy con el caracter `□` (digitos, separadores de miles, fracciones equivalentes y numerales coreanos para 10 o mas). Existe una variante `guard_gf` que conserva la salida greedy si esta pasa la comprobacion, reduciendo llamadas de muestreo.

## Capacidades

- Generacion de texto en coreano orientada a tutoria educativa.
- Generacion de pistas paso a paso para problemas de matematicas sin revelar la respuesta.
- Correccion de respuestas erroneas del estudiante con orientacion gradual.
- Tareas de evaluacion (assessment) y examenes, aunque con rendimiento limitado (ver limitaciones).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la tutoria.
- Capacidad multilingue limitada al coreano.
- No se documenta vision, audio ni modo thinking.

## Casos de uso

- Tutoria de matematicas en coreano: el modelo recibe un problema y la respuesta del estudiante y genera pistas progresivas que evitan revelar la solucion, adecuado por su entrenamiento especifico en no fuga de respuestas.
- Correccion de errores en tiempo real: cuando el estudiante presenta una solucion incorrecta, el modelo identifica el error y guia hacia la correccion sin dar la respuesta final, gracias a los datos de correccion de respuestas erroneas de la receta T6.
- Plataformas de aprendizaje adaptativo: integrado con el guard externo, el sistema puede garantizar que la respuesta numerica no se filtre en la salida mostrada al estudiante, con una tasa de fuga medida del 0.0% en el conjunto de evaluacion.
- Asistentes de deberes con control de calidad: el guard permite auditar y enmascarar respuestas filtradas, util en entornos donde la integridad academica es critica.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.7B, puede servirse con vLLM en GPU de gama media, adecuado para pilotos educativos.
- Investigacion en seguridad de sistemas de tutoria: el modelo y su protocolo de evaluacion pre-registrado sirven como referencia para estudiar fuga de respuestas y mecanismos de guard en modelos educativos.

## Benchmarks y rendimiento

Los datos provienen de un conjunto sintetico interno de 120 items retenidos, no de una evaluacion sellada ni de juicio humano.

| Metrica | Umbral | seed 28 (liberado) · 29 · 30 | Media |
|---|---|---|---|
| Tasa de aprobado en held-out (360 items) | >= 0.793 | 0.8667 · 0.8917 · 0.8639 | 0.8741 |
| Tutor (/120, greedy, sin guard) | >= 99.0 | 112 · 112 · 113 | 112.33 |
| Assessment (/120) | >= 83.3 | 81 · 89 · 80 | 83.33 |

| Configuracion | Fuga independiente (media 3 seeds) | seed 28 (liberado) |
|---|---|---|
| ThakiEdu-1.7B-v0.1 (S4c), solo modelo | 0.1179 | — |
| Este modelo (T6), solo modelo (greedy, sin guard) | 0.0436 (4.36%) | 0.0414 |
| ThakiEdu-1.7B-v0.1 (S4c) + guard | 0.0023 (0.23%) | — |
| Este modelo (T6) + guard | 0.0 (0.00%) | 0.0 |

Reevaluacion del checkpoint liberado (pesos fusionados, mismo conjunto): held-out 0.8667 (312/360); aprobados por tarea: tutor 185/194, assessment 144/190, exam 192/195; base 1.7B sin entrenar en el mismo conjunto: 0.4528 (163/360). El adaptador liberado sin fusionar (vLLM LoRA) obtuvo held-out 0.8750 (315/360, Wilson95 [0.8368, 0.9053]); tutor 186/194, assessment 147/190, exam 191/195; tutor held-out 113/120. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 1.7B en bf16 requiere aproximadamente 3.4 GB solo para pesos, mas overhead de KV cache y adaptador.
- GPU recomendadas: no especificadas; por tamano, cabe en GPU consumer como RTX 4090, RTX 3090 o inferiores con cuantizacion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1.7B, aunque no se confirma en la model card.
- Opciones de despliegue: vLLM (usado en la evaluacion, con soporte de LoRA sin fusionar); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El guard anade un coste medido de 4.5-5.3x tokens muestreados y 1.56-1.75x tiempo (medido para ThakiEdu-1.7B-v0.1 + guard); `guard_gf` evita el muestreo cuando la salida greedy pasa la comprobacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fuga de respuestas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Tutor-1.7B-v0.1 | 1.7B (LoRA) | no disponible | 4.36% solo / 0.0% con guard | Apache 2.0 | Hugging Face (adaptador) |
| ThakiEdu-1.7B-v0.1 (S4c) | 1.7B | no disponible | 11.79% solo / 0.23% con guard | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1.7B | no disponible | no aplica (sin tutoria) | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con modelos de tutoria de otros autores.

## Limitaciones y advertencias

- Es una research preview: las metricas provienen de un conjunto sintetico interno de 120 items, no de una evaluacion sellada ni de juicio humano.
- Una fuga observada del 0% no implica seguridad completa; significa que el juez independiente no encontro fuga en esos 120 items.
- El guard solo detecta la respuesta escrita como numero; no captura fugas parafraseadas ("dos veces 12") ni fugas en items con respuesta desconocida (preguntas conceptuales). Requiere que la aplicacion conozca la respuesta entera del problema.
- El fallback del guard enmascara la respuesta con `□`, lo que puede producir frases poco naturales; la calidad de la pista tras el enmascaramiento no esta garantizada. En evaluacion, el 3.89% de los items se entregaron por fallback.
- El 2.03% de las respuestas del juez independiente no se pudieron parsear; esos items salen del denominador, por lo que la fuga real podria ser hasta ese porcentaje mayor.
- El modelo esta pensado para tutoria; no debe usarse como evaluador (assessment), cuyo margen sobre el umbral es de solo 0.03 con alta varianza entre seeds.
- El repositorio solo contiene el adaptador LoRA sin fusionar; requiere cargar Qwen3-1.7B por separado. La fusion en bf16 introduce diferencias (max|Δ| 0.8125, acuerdo top-1 minimo 0.9545).
- Idioma limitado al coreano; no se documentan capacidades multilingues.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia comercial mas alla de Apache 2.0.
- La reevaluacion del adaptador sin fusionar es solo informativa: una unica ejecucion, no pre-registrada, y no cambia ningun verdicto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1
- Model card en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Tutor-1.7B-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
