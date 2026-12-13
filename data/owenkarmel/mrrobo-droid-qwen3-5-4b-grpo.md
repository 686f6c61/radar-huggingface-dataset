# OwenKarmel/mrrobo-droid-qwen3.5-4b-grpo

## Resumen

MrRobo DROID agent es un adaptador LoRA de rango 32 sobre el modelo multimodal Qwen/Qwen3.5-4B, desarrollado por OwenKarmel, que convierte un LLM de proposito general en un agente de control robótico. El modelo recibe imagenes de camara y emite llamadas a la herramienta `move_to([x, y, z, yaw, gripper])` para operar un brazo simulado Franka Panda equipado con pinza Robotiq 2F-85, resolviendo las 19 tareas de pick-and-place del banco RoboLab DROID sobre Isaac Lab-Arena.

El interes tecnico reside en su pipeline de entrenamiento: primero un ajuste supervisado (SFT) sobre demostraciones generadas por un oraculo scriptado y, despues, optimizacion con GRPO (Group Relative Policy Optimization) usando una recompensa por fases (alcance, aproximacion, agarre, elevacion y transporte) con credito parcial. El checkpoint publicado corresponde unicamente al paso 20 de GRPO, es decir, un resultado temprano compartido para recabar feedback, no un modelo final.

Se trata de un experimento de investigacion de nicho, con cero descargas en el momento de redactar esta ficha, orientado a quienes trabajan en agentes LLM para robotica y quieren reproducir o comparar el enfoque de RL sobre tool calling multimodal. No es un modelo de proposito general ni un sustituto del Qwen3.5-4B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-4B; torre de vision congelada, LoRA en todas las capas lineales de texto |
| Parametros totales | No disponible (adaptador LoRA r=32, alpha=32; el modelo base Qwen3.5-4B es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo MrRobo bajo MIT) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-4B en safetensors |
| Tamano del repositorio | 0,3 GB |
| Version del base | Qwen/Qwen3.5-4B @ commit 851bf6e |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo multimodal image-text-to-text. Durante el entrenamiento la torre de vision permanece congelada y el LoRA se inserta en todas las capas lineales del bloque de texto, con rango 32 y alpha 32. El agente opera en un bucle de hasta 50 llamadas por episodio, con un maximo de 256 tokens de salida por llamada, temperatura 1.0 y modo de razonamiento desactivado (sin etiquetas think).

El entrenamiento tiene dos fases. La primera es un SFT sobre demostraciones de un oraculo scriptado, expresadas con las propias llamadas a herramienta del agente, e incluye demostraciones de correccion "look-and-move" que no dependen de una camara fija. La segunda es GRPO a partir de ese adaptador SFT, con la recompensa v2 (`reward.mode: closer`): un exito otorga 1.0 y un intento fallido hasta 0.5 de credito parcial, repartido entre alcance (0.1), transporte (0.1), aproximacion (0.05), agarre (0.05), elevacion (0.1) y acarreo (0.1); cada llamada a herramienta malformada penaliza 0.02. Se usan 20 pasos de GRPO de 8 grupos x 8 intentos (64 episodios por paso), perdida CISPO con ratio maximo 2.0, descarte de grupos con recompensa homogenea, AdamW con lr 4e-5, betas (0.9, 0.95) y recorte de gradiente 1.0. El curriculo cubre niveles 0-2, desbloqueando el siguiente nivel al alcanzar un 60% de exito.

## Capacidades

- Percepcion visual: consume imagenes de camara del simulador y las integra con el estado textual de la tarea.
- Tool calling estructurado: emite llamadas `move_to([x, y, z, yaw, gripper])` que mueven el brazo en linea recta, accionan la pinza o pausan.
- Razonamiento multi-paso orientado a tareas: planifica secuencias de hasta 50 llamadas por episodio.
- Control de robotica simulada: manipulacion pick-and-place sobre 19 tareas del banco RoboLab DROID.
- Aprendizaje por refuerzo con recompensa por fases: el adaptador incorpora el comportamiento optimizado por GRPO, no solo imitacion.
- Capacidades del base heredadas: al ser un fine-tune de Qwen3.5-4B, conserva en teoria las capacidades generales del modelo base, aunque el adaptador no fue entrenado para ellas y su rendimiento fuera del harness no esta evaluado.
- Capacidades multilingues: no documentadas para este adaptador.

## Casos de uso

- Investigacion en agentes LLM para robotica: sirve como punto de partida reproducible para estudiar como GRPO mejora el tool calling multimodal frente a SFT puro, usando el harness MrRobo y el configuracion congelada del repositorio.
- Benchmarking de politicas LLM en manipulacion: permite comparar el checkpoint GRPO paso 20 con el adaptador SFT y con el Qwen3.5-4B base sobre las mismas 19 tareas y semillas fijas (10000-10007), como ya planifica el autor.
- Desarrollo de recompensas por fases: el esquema de credito parcial (alcance, aproximacion, agarre, elevacion, transporte) es reutilizable como plantilla para disenar funciones de recompensa en otras tareas de manipulacion.
- Generacion de datos sinteticos de trayectorias: el agente puede ejecutarse en el simulador para producir episodios etiquetados que alimenten posteriores ciclos de SFT o RL.
- Estudio de robustez de tool calling: el modelo permite medir tasas de llamadas malformadas (0,57 por episodio en el paso 20) y analizar como penalizarlas afecta al comportamiento.
- Prototipado de interfaces vision-lenguaje-accion: util para validar pipelines de inferencia con vLLM y LoRA (`--enable-lora --max-lora-rank 32`) antes de escalar a modelos mayores.
- Docencia y divulgacion: ejemplo completo y abierto (Apache-2.0 / MIT) de un ciclo SFT + GRPO sobre un LLM multimodal para control robotico.

## Benchmarks y rendimiento

Los unicos datos publicados son rollouts de entrenamiento (no evaluacion held-out) sobre el curriculo de entrenamiento. La columna del modelo base se midio con una version anterior del setup y no es directamente comparable.

| Metrica | Base (setup antiguo) | Paso 0 (SFT) | Pasos 0-4 (aprox. SFT) | Pasos 15-19 (GRPO) |
|---|---|---|---|---|
| Episodios | 152 | 64 | 320 | 319 |
| Exito total | 0% | 1,6% | 9,4% | 12,2% |
| Alcance (0-1) | n/a | 0,62 | 0,78 | 0,84 |
| Aproximacion | 0% | 52% | 70% | 79% |
| Agarre | 0% | 42% | 63% | 70% |
| Elevacion | 0% | 34% | 53% | 60% |
| Acarreo (0-1) | n/a | 0,09 | 0,16 | 0,20 |
| Transporte | 0% | 3,1% | 4,1% | 10,0% |
| Llamadas malformadas/episodio | 0,49 | 0,69 | 0,53 | 0,57 |

Advertencia del autor: cada paso tiene solo 64 episodios y el exito oscila entre el 3% y el 19% a lo largo de los 20 pasos; las columnas promedian varios pasos por esa razon. No hay resultados held-out publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un modelo de 4B en precision completa (bf16) requiere del orden de 8-10 GB solo para pesos; el adaptador LoRA anade una fraccion minima (repo de 0,3 GB).
- GPU recomendadas: no especificadas por el autor. El entrenamiento y los rollouts se ejecutaron con vLLM como backend; para inferencia con el base de 4B son suficientes GPUs de gama alta de consumo con suficiente VRAM.
- GPU de consumo: previsiblemente cabe en RTX 4090 (24 GB) y en tarjetas de 16 GB con cuantizacion del base, aunque el autor no publica cifras.
- Despliegue: transformers + PEFT (`AutoModelForImageTextToText` + `PeftModel`) o vLLM con `--enable-lora --max-lora-rank 32`. Requiere ademas Isaac Lab-Arena con RoboLab instalado para ejecutar las tareas DROID.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MrRobo DROID agent (este) | 4B + LoRA r=32 | No disponible | Agente multimodal con tool calling para robotica simulada, SFT + GRPO | Apache-2.0 (codigo MIT) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | LLM multimodal de proposito general | No disponible en la informacion | Hugging Face |
| Adaptador SFT de MrRobo (mismo autor) | 4B + LoRA | No disponible | Imitacion de oraculo scriptado, sin RL | Apache-2.0 | Referenciado en la model card, resultados pendientes |

No se dispone de informacion sobre otros adaptadores roboticos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: no se ha probado en un robot real y no debe usarse para controlarlo.
- Exito total bajo: acierta de forma completa en aproximadamente 1 de cada 8 episodios de entrenamiento; la mayoria de fallos ocurren en la fase de transporte (alcanza y agarra pero no lleva el objeto al objetivo).
- Un solo embodiment y 19 tareas: entrenado y evaluado exclusivamente sobre DROID Franka + Robotiq y las tareas de RoboLab DROID.
- Checkpoint temprano: solo 20 pasos de GRPO, sin evaluacion held-out publicada; los numeros proceden de rollouts de entrenamiento y son ruidosos.
- Dependencia del harness: fuera del entorno MrRobo (prompt de sistema, herramienta `move_to`, camaras, simulador) el adaptador es simplemente un Qwen3.5-4B ajustado, sin garantias de comportamiento.
- Llamadas malformadas: persiste una tasa de 0,57 por episodio en el paso 20, penalizada con 0,02 en la recompensa.
- Sesgos y alucinacion: no documentados por el autor; al ser un fine-tune de Qwen3.5-4B, hereda los sesgos del base y puede generar llamadas a herramienta invalidas.
- Idiomas: no especificados; el adaptador esta orientado a instrucciones en ingles del harness.
- Licencia: Apache-2.0 para el adaptador (uso comercial permitido segun la licencia), codigo MrRobo bajo MIT; verificar las condiciones del modelo base Qwen3.5-4B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OwenKarmel/mrrobo-droid-qwen3.5-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo MrRobo: https://github.com/OwenKarmel/MrRobo
- Commit de entrenamiento: https://github.com/OwenKarmel/MrRobo/tree/f0aa4c2
- Configuracion GRPO: https://github.com/OwenKarmel/MrRobo/blob/f0aa4c2/configs/droid_corrections_grpo.yaml
- README de MrRobo (tareas DROID y entrenamiento): https://github.com/OwenKarmel/MrRobo/blob/f0aa4c2/README.md
