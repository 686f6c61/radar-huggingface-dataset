# sojeongrhee/robotalk-rlvr

## Resumen

RoboTalk-RLVR es un conjunto de adaptadores LoRA para Qwen3-VL-8B-Instruct que actúan como políticas descentralizadas para equipos de dos robots en tareas de cocina del entorno RoboTalk. Lo desarrolla el usuario sojeongrhee y parte de un modelo supervisado entrenado con 615 demostraciones (15 por tarea, 41 tareas) para después aplicar aprendizaje por refuerzo con recompensas verificables (RLVR), donde la recompensa la calcula un verificador simbólico de tareas sin necesidad de un modelo de recompensa aprendido.

Cada robot ejecuta su propia copia de la política, ve sus propias imágenes de cámara y se comunica con su compañero en lenguaje natural mientras invoca habilidades de alto nivel (look, navigate, pick, place, wait). El repositorio incluye dos carpetas: `sft15/` (punto de partida supervisado) y `rl/` (modelo tras 90 actualizaciones de RL). Es relevante porque demuestra que RLVR puede superar al fine-tuning supervisado con muchas más demostraciones en tareas no vistas y con equipos de robots heterogéneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct) con adaptadores LoRA |
| Parametros totales | No disponible (adaptadores LoRA sobre un modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r = 16, alpha = 32) aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de Qwen3-VL-8B-Instruct. El entrenamiento tiene dos etapas: primero un fine-tuning supervisado con 615 demostraciones oficiales del dataset RoboTalk v1.0 (15 por tarea en 41 tareas), y después 90 actualizaciones de RLVR partiendo de ese modelo. Durante el RL se usan 720 condiciones iniciales distintas (estados iniciales de demostraciones no incluidas en las 615), lote de 8 condiciones por 8 episodios (64 episodios por actualización), coeficiente KL de 0,01 contra el modelo `sft15` congelado, learning rate de 7e-5 con 3 actualizaciones de warm-up, gradiente recortado a norma 1,0, temperatura de muestreo 1,0 y semilla 0 (una sola ejecución).

La recompensa es verificable y simbólica: R = S + 0,5(Psi_end - Psi_start) - 0,1[llamada rechazada] - 0,1 N_repeat, donde S vale 1 si se alcanza el objetivo sin llamadas rechazadas, Psi mide el progreso (0,25 de fase de apertura más 0,75 del score medio de condiciones objetivo) y N_repeat penaliza repeticiones de las últimas 4 llamadas sin cambio de estado. La ventaja de cada episodio es su retorno menos la media de los otros 7 episodios de la misma condición inicial, asignada a todas las decisiones de ambos robots. Una única copia de los pesos se comparte entre los dos robots.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Soporte de tool calling mediante habilidades de alto nivel: look, navigate, pick, place, wait.
- Colaboracion multi-agente: dos robots con la misma política se comunican en lenguaje natural y coordinan un plan.
- Razonamiento multi-paso orientado a tareas de manipulación y navegación en cocina.
- Capacidad de planificación en fase de apertura (acordar un plan antes de actuar).
- Capacidad de evitar llamadas rechazadas y repeticiones improductivas gracias a la señal de recompensa.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en aprendizaje por refuerzo con recompensas verificables: el adaptador sirve como referencia reproducible para estudiar RLVR en entornos multi-agente con verificador simbólico, partiendo de `sft15` y comparando con `rl`.
- Evaluación de políticas descentralizadas en robótica: cada robot ejecuta su copia de la política con sus propias observaciones, útil para estudiar coordinación sin un controlador central.
- Transferencia a equipos heterogéneos: el modelo se ha evaluado con equipos Panda, GR1 y UR5e, por lo que es adecuado para probar generalización entre morfologías distintas.
- Generación de datos de interacción robot-robot: los episodios del modelo `rl` pueden usarse para analizar patrones de comunicación en lenguaje natural entre agentes.
- Prototipado de asistentes de manipulación en simulación: integrado en el repositorio de código RoboTalk-RLVR para ejecutar episodios completos con el formato de prompt, herramientas y observaciones esperado.
- Estudio de la brecha entre SFT y RL: comparar `sft15` frente a `rl` en las mismas condiciones iniciales permite cuantificar la ganancia de RLVR (+18 a +27 puntos porcentuales de éxito estricto).

## Benchmarks y rendimiento

Resultados de éxito estricto / objetivo alcanzado (%), en 10 tareas no vistas. Equipos: A = Panda, B = GR1, C = UR5e. AA tiene 100 episodios; AB y AC tienen 200. Decodificación greedy.

| Política | Demostraciones | L0 AA | L0 AB | L0 AC | L1-v5 AA | L1-v5 AB | L1-v5 AC |
|---|---|---|---|---|---|---|---|
| `sft15` | 615 | 40,0 / 51,0 | 45,5 / 59,0 | 42,0 / 55,0 | 29,0 / 41,0 | 17,5 / 27,5 | 32,5 / 45,5 |
| SFT-30 (RoboTalk) | 30 por tarea | 53,0 / 62,0 | 51,5 / 62,0 | 55,0 / 62,0 | – | – | – |
| SFT-150 (RoboTalk) | 150 por tarea | 61,5 / 68,0 | 61,8 / 70,0 | 62,0 / 69,5 | 45,0 / 51,0 | 30,5 / 38,3 | 52,0 / 58,5 |
| **`rl`** | 615 | **67,0 / 74,7** | **66,8 / 74,2** | **67,0 / 73,5** | **47,0 / 51,0** | **40,8 / 47,5** | **54,0 / 58,5** |

`rl` supera a `sft15` en las seis configuraciones con ganancias de +18,0 a +27,0 puntos porcentuales, con todos los intervalos de confianza al 95 % por encima de cero (por ejemplo, L1-v5 AB: +23,3 [+15,0, +31,8]). Frente a SFT-150, la mayor diferencia está en L1-v5 AB: +10,3 [+2,5, +18,3]. L1-v5 se evaluó sin fichas de robot. SFT-30 y SFT-150 son los adaptadores publicados por RoboTalk, evaluados del mismo modo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser adaptadores LoRA sobre un modelo base de 8B, la inferencia requiere cargar el modelo base completo (aproximadamente 16 GB en bfloat16) más el adaptador.
- GPU recomendadas: no disponible en la información proporcionada. El modelo base Qwen3-VL-8B-Instruct en bfloat16 cabe en GPUs de 24 GB o más.
- Cabe en GPU de consumo: previsiblemente en tarjetas de 24 GB (por ejemplo, RTX 3090/4090) cargando el modelo base en bfloat16; no se especifica en la información disponible.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForImageTextToText` y `peft.PeftModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (L0 AA, éxito estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTalk-RLVR (`rl`) | LoRA sobre 8B | No disponible | 67,0 % | Apache 2.0 | Hugging Face (sojeongrhee/robotalk-rlvr) |
| SFT-150 (RoboTalk) | LoRA sobre 8B | No disponible | 61,5 % | No disponible | Publicado por RoboTalk |
| SFT-30 (RoboTalk) | LoRA sobre 8B | No disponible | 53,0 % | No disponible | Publicado por RoboTalk |
| `sft15` (mismo repo) | LoRA sobre 8B | No disponible | 40,0 % | Apache 2.0 | Hugging Face (subcarpeta sft15) |

No se dispone de datos de otros modelos comparables fuera de la familia RoboTalk.

## Limitaciones y advertencias

- El adaptador espera el formato de prompt, definiciones de herramientas y observaciones de RoboTalk; fuera de ese formato su comportamiento no ha sido probado.
- Solo soporta inglés.
- Entrenado con una única semilla (semilla 0) y una sola ejecución de RL, lo que limita la estimación de varianza.
- El modelo base debe fijarse a la revisión `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b` para reproducir los resultados.
- La evaluación se ha realizado únicamente en simulación (RoboTalk); no hay evidencia de transferencia a robots reales.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene su propia licencia que debe verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sojeongrhee/robotalk-rlvr
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: https://huggingface.co/datasets/DorianAtSchool/RoboTalk
- Paper: https://arxiv.org/abs/2609.23997
- Código: https://github.com/sojeongrhee/RoboTalk-RLVR
