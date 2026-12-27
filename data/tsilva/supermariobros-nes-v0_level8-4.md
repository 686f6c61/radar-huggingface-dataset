# tsilva/SuperMarioBros-Nes-v0_Level8-4

## Resumen

SuperMarioBros-Nes-v0_Level8-4 es una politica de aprendizaje por refuerzo entrenada desde cero por el usuario tsilva mediante la libreria GradLab. El agente aprende a jugar el nivel 8-4 de Super Mario Bros. de NES utilizando PPO combinado con self-imitation learning (SIL), con observaciones basadas en frames agrupados y retardos iniciales muestreados uniformemente entre 0 y 30 frames del emulador.

El modelo no es un modelo de lenguaje, sino un paquete de politica neuronal (fichero `model.zip` con su manifiesto `model.json`, la receta ejecutada `recipe.yaml` y un video de vista previa `replay.mp4`) que se ejecuta dentro de GradLab contra una ROM legal del juego. El resultado publicado es negativo: ninguno de los checkpoints guardados logro completar el nivel en el panel de evaluacion, con 0/310 clears y 0/10 clears a retardo inicial cero, tras 8.388.608 transiciones de entrenamiento.

Su relevancia es documental y metodologica: sirve como referencia reproducible de un run fallido de PPO+SIL en un entorno de alto nivel de dificultad, con trazabilidad completa de semilla, run y checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de RL (red de politica entrenada con PPO + self-imitation learning); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (entorno de NES; frames agrupados y retardo inicial de 0 a 30 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (policy), acompanado de `model.json`, `recipe.yaml` y `replay.mp4` |

## Arquitectura y entrenamiento

La politica se entrena con PPO (Proximal Policy Optimization) desde cero, anadiendo self-imitation learning (SIL). Las observaciones se construyen con frames agrupados y con un retardo inicial muestreado uniformemente entre 0 y 30 frames crudos del emulador, lo que introduce variabilidad temporal en el arranque de cada episodio. El entrenamiento acumulo 8.388.608 transiciones.

La procedencia es completamente trazable: semilla de entrenamiento `4401`, run `gradlab-9af6969efd7aaa45df64355ddb25e28d` y checkpoint `checkpoint-8388608-fa94eaa7f872101d`. La seleccion del checkpoint se hizo maximizando el numero de clears en un panel de evaluacion con politica estocastica congelada, diez episodios por cada retardo inicial de 0 a 30 frames; en caso de empate se eligio el paso de entrenamiento mas temprano. No se uso holdout independiente y el checkpoint seleccionado fue el mas temprano porque ninguno logro clears.

## Capacidades

- Control de politica para el nivel 8-4 de Super Mario Bros. de NES dentro del entorno de GradLab.
- Politica estocastica evaluable con distintas semillas de accion (el panel usa diez semillas por retardo).
- Robustez nominal frente a retardos iniciales de 0 a 30 frames del emulador.
- Reproducibilidad completa: receta ejecutada, manifiesto y archivo de run verificable.
- No dispone de generacion de texto, razonamiento, codigo, vision general ni capacidades multilingues.
- Rendimiento efectivo en la tarea: 0/310 clears en el panel de evaluacion y 0/10 a retardo cero; el modelo no completa el nivel.

## Casos de uso

- Reproduccion de experimentos de RL: sirve para replicar el run concreto (semilla 4401, 8.388.608 transiciones) y comparar variantes de PPO+SIL sobre el mismo entorno.
- Analisis de fallos en RL: el patron de 0 clears con checkpoint mas temprano seleccionado por empate permite estudiar curvas de recompensa, exploracion y colapso de politica en niveles avanzados.
- Desarrollo de herramientas de evaluacion: el protocolo de diez semillas por retardo (0 a 30 frames) es directamente reutilizable como banco de pruebas para Sudden Death/8-4.
- Linea base negativa en benchmarks de videojuegos: util como referencia de "no resuelto" frente a politicas que si completan 8-4, para calibrar metricas de clears y pasos por clear.
- Integracion en pipelines de GradLab: el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-4'` permite cargar la politica en local con una ROM legal y generar replays.
- Auditoria de trazabilidad en ML: el bundle (politica, manifiesto, receta, preview y archivo de run) ejemplifica como empaquetar un experimento de RL verificable de extremo a extremo.
- Docencia de refuerzo profundo: caso practico de self-imitation learning, seleccion de checkpoint y evaluacion con politica estocastica congelada.

## Benchmarks y rendimiento

| Metrica | Checkpoint seleccionado |
|---|---|
| Clears en el panel de evaluacion | 0/310 (0,0 % ± 0,0 pp) |
| Clears con retardo inicial cero | 0/10 |
| Pasos de politica por clear | sin clears |
| Transiciones de entrenamiento | 8.388.608 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y la politica es un fichero `model.zip`, por lo que la inferencia es ligera y previsiblemente viable en CPU.
- GPU recomendadas: no disponible; al tratarse de una politica de RL para NES, no requiere GPU de datacenter para la inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer (y en CPU), aunque el dato de VRAM exacta no esta publicado.
- Opciones de despliegue: GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-4'`) con una ROM de Super Mario Bros. NES obtenida legalmente; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Transiciones | Clears en evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level8-4 | Super Mario Bros. 8-4 | PPO + SIL | 8.388.608 | 0/310 (0,0 %) | no disponible | Hugging Face + GradLab |
| Otras politicas de la coleccion `policies-supermariobros-nes-v0` | Otros niveles/entornos | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas externas de RL para Super Mario Bros. | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento nulo en la tarea objetivo: 0 clears en 310 episodios evaluados y 0/10 sin retardo inicial. No debe usarse como politica funcional para superar el nivel 8-4.
- Seleccion de checkpoint por empate: al no haber clears, se eligio el paso de entrenamiento mas temprano; no hay evidencia de mejora con el entrenamiento.
- Sin holdout independiente: las metricas provienen del mismo panel usado para seleccionar el checkpoint, por lo que no deben interpretarse como rendimiento generalizado.
- Requiere una ROM de Super Mario Bros. NES obtenida legalmente; el repositorio no la incluye.
- Licencia no declarada: no consta permiso explicito para uso comercial, redistribucion o modificacion.
- Sesgos y alucinacion: no aplican en el sentido de modelos de lenguaje, pero la politica puede presentar comportamientos degenerados o repetitivos no cuantificados en la model card.
- Idiomas y contexto: no aplica; el dominio es exclusivamente el entorno de NES citado.
- Uso en produccion: el artefacto esta pensado para investigacion y reproduccion de experimentos, no para despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-4
- Coleccion de politicas de Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- GradLab (libreria): https://github.com/tsilva/gradlab
- Codigo del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo verificado del run: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/c4bb287e373069ce4534568c794d144cf7d6456d/gradlab-9af6969efd7aaa45df64355ddb25e28d.tar.zst
