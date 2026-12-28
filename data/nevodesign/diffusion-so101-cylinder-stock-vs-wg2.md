# NEVODESIGN/diffusion-so101-cylinder-stock-vs-wg2

## Resumen
Conjunto de dos politicas Diffusion Policy entrenadas con LeRobot para la tarea de recogida de cilindros con el brazo robotico SO-101 en simulacion MuJoCo. El repositorio compara dos configuraciones de pinza: dedos de serie (`stock/`) y dedos WG2 (`wg2/`). Ambas politicas se entrenaron con ajustes identicos: 1.000 demostraciones de un experto guionizado, semilla de entrenamiento 1 y 40.000 pasos, con horizonte de prediccion 16 y 8 pasos de accion.

El problema que resuelve es evaluar el efecto del diseno de la pinza en la velocidad de aprendizaje de una politica de imitacion por difusion, no la capacidad final (ambas saturadas al 100 % en evaluacion con 100 colocaciones no vistas). Es relevante para investigadores de robotica que comparan morfologias o herramientas impresas en 3D sobre un mismo pipeline de LeRobot, y para equipos que quieren reproducir la comparativa en simulacion antes de pasar a hardware real, algo que el autor no ha probado.

El modelo se publica bajo licencia MIT, pesa 0,7 GB el repositorio completo y se carga con `DiffusionPolicy.from_pretrained` de LeRobot 0.7.1. No dispone de datos de idiomas ni de benchmarks fuera de la tarea de recogida simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy con red U-Net (canales 256/512/1024), condicionada por estado articular y observaciones de camara |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de prediccion de 16 pasos y ventana de ejecucion de 8 pasos de accion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin entradas de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca `lerobot`) |

## Arquitectura y entrenamiento
Se trata de una Diffusion Policy: un modelo generativo por difusion que predice secuencias de acciones del robot condicionado por el estado articular y por dos camaras (frontal y de muneca), con recorte de las imagenes a 208 px. El denoiser es una U-Net con anchuras de 256, 512 y 1024 canales. En inferencia se emplea DDIM con 10 pasos. El horizonte de la secuencia es de 16 pasos y se ejecutan 8 acciones antes de volver a planificar.

El entrenamiento usa datos de un experto guionizado en simulacion MuJoCo: 1.000 demostraciones por variante (`so101-stock-cylinder-pick-1000` y `so101-wg2-cylinder-pick-1000`), batch de 8 y 40.000 pasos con semilla 1. No se documenta el numero de tokens (no hay datos textuales) ni el uso de RLHF/DPO, que no aplica en imitacion de control.

## Capacidades
- Generacion de traysectorias de accion continua para el SO-101 a partir de observaciones visuales y estado articular.
- Control de pinza para recogida de cilindros en escena simulada MuJoCo.
- Dos variantes especializadas e intercambiables segun el tipo de dedo: `stock/` y `wg2/`.
- Evaluacion de generalizacion a colocaciones nuevas del objeto (100 colocaciones no vistas por checkpoint).
- Integracion con LeRobot 0.7.1 mediante `DiffusionPolicy.from_pretrained` y el script `scripts/eval_policy.py`.
- No dispone de tool calling, funciones de agente, capacidades multilingues, vision general, audio ni modo de razonamiento.

## Casos de uso
- Comparativa de morfologias de pinza: entrenar con los dos datasets y comparar curvas de validacion; el autor reporta 85,0 % medio para WG2 frente a 65,8 % para stock, lo que permite decidir qué diseno de dedo imprime en 3D.
- Prototipado de politicas de imitacion con LeRobot: usar los checkpoints como punto de partida o referencia en experimentos con `DiffusionPolicy.from_pretrained`.
- Evaluacion automatizada en MuJoCo: ejecutar `scripts/eval_policy.py <checkpoint> <stock|wg2tcp> 100 2026 out.json` para medir tasa de exito sobre colocaciones aleatorias.
- Validacion de pipelines de entrenamiento: comprobar que un nuevo entorno de entrenamiento reproduce la tasa de exito del 100 % y los tiempos de convergencia (WG2 a 95 % en unas 23.000 iteraciones; stock en unas 32.000).
- Estudio de transferencia sim-a-real como linea base: emplear los datos como referencia previa a un despliegue en hardware real, aunque el autor no ha probado el modelo fuera de simulacion.
- Docencia de robotica: demostrar difusion para control continuo con un caso reproducible de un objeto y una pinza bien delimitados.

## Benchmarks y rendimiento

| Policy | Checkpoint | Pasos | Exito en 100 colocaciones no vistas | Exito medio en validacion | Pasos hasta 95 % |
|---|---|---|---|---|---|
| `wg2/` | 40.000 steps | 40.000 | 100 % | 85,0 % | ~23.000 |
| `stock/` | 40.000 steps | 40.000 | 100 % | 65,8 % | ~32.000 |

En tres semillas de entrenamiento, el exito final es de 100,0 % para WG2 y 99,7 % para stock; ambas politicas saturan, pero la variante WG2 converge mas rapido. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion facilitada; el repositorio pesa 0,7 GB y contiene dos checkpoints, lo que indica un modelo pequeno (U-Net 256/512/1024) apto para GPUs de consumo.
- GPU recomendadas: no disponibles; por tamano, una GPU de escritorio con 8 GB o mas deberia ser suficiente para inferencia, pero no hay datos confirmados.
- GPUs de centro de datos (A100, H100) o RTX 4090: no documentadas para este checkpoint.
- Despliegue: LeRobot 0.7.1 (`DiffusionPolicy.from_pretrained`), entorno de simulacion MuJoCo con las escenas del repositorio de proyecto; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay modelos comparables identificados en la informacion proporcionada; las dos unicas alternativas documentadas son las propias variantes `stock/` y `wg2/` descritas arriba.

## Limitaciones y advertencias
- Solo simulacion: no se ha probado sobre un SO-101 fisico.
- Datos de un experto guionizado, con una sola familia de objeto (cilindros) y dos vistas de camara.
- Cada politica debe ejecutarse en la escena de su propio tipo de pinza; usar `wg2/` con dedos de serie o al reves no esta soportado.
- Sin soporte de texto ni de idiomas; no es un modelo generador de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido linguistico cubierto por la ficha, pero si puede existir un exceso de confianza del checkpoint fuera de su distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero no hay garantias de transferencia a entornos reales.
- Sesgos: no documentados; al depender de un experto guionizado, la politica hereda las limitaciones de la trayectoria generada.

## Enlaces
- Hugging Face: https://huggingface.co/NEVODESIGN/diffusion-so101-cylinder-stock-vs-wg2
- Repositorio del proyecto: https://github.com/nevodesigns/cad-to-policy
- Cita (Zenodo): https://doi.org/10.5281/zenodo.25719036
- LeRobot: https://github.com/huggingface/lerobot
