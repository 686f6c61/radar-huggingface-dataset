# tsilva/SuperMarioBros-Nes-v0_Level7-1

## Resumen

SuperMarioBros-Nes-v0_Level7-1 es una política de aprendizaje por refuerzo entrenada desde cero para el nivel 7-1 de Super Mario Bros. (NES). La desarrolla el usuario tsilva y se distribuye a través de Hugging Face dentro del ecosistema GradLab, una librería propia orientada al entrenamiento y despliegue de agentes RL.

El modelo resuelve un problema clásico de control secuencial en entornos discretos: aprender una política que complete el nivel 7-1 bajo condiciones de arranque variables (retrasos iniciales uniformes entre 0 y 30 fotogramas del emulador). Se entrena con PPO combinado con self-imitation learning (SIL), un marco que refuerza las trayectorias exitosas del propio agente para acelerar la convergencia en entornos con recompensas dispersas.

Es relevante ahora como ejemplo reproducible de un pipeline RL completo —receta, checkpoint, manifiesto y vídeo de evaluación incluidos— con métricas de selección publicadas. El paquete ocupa 0,1 GB y se publica bajo la etiqueta de pipeline `reinforcement-learning`; no hay información sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL entrenada con PPO + self-imitation learning (arquitectura interna no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entorno episódico: nivel 7-1 de Super Mario Bros. NES) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (Policy) + `model.json` (manifiesto); receta `recipe.yaml`; vista previa `replay.mp4` |

## Arquitectura y entrenamiento

La política se entrena desde cero en el nivel 7-1 con Proximal Policy Optimization (PPO) y self-imitation learning (SIL). La observación utiliza fotogramas agrupados (pooled frames) y el entorno aplica retrasos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador, lo que obliga al agente a ser robusto frente a distintas condiciones de arranque.

El entrenamiento consumió 33 554 432 transiciones (seed de entrenamiento 4401; run `gradlab-280a0db17069e71e54270169f2fad8d0`; checkpoint `checkpoint-33554432-e6e61e98f7b88c15`). La evaluación se realizó con política estocástica congelada, diez episodios por cada retraso inicial de 0 a 30 fotogramas brutos, y la selección del checkpoint se hizo sobre ese mismo panel de evaluación, sin conjunto de validación independiente. Los valores ± indican la desviación estándar muestral entre diez semillas de acciones.

## Capacidades

- Control de políticas en Super Mario Bros. NES, específicamente el nivel 7-1.
- Toma de decisiones secuenciales por fotograma con observaciones de fotogramas agrupados.
- Robustez ante retrasos iniciales variables (0 a 30 fotogramas del emulador).
- Evaluación estocástica reproducible con diez semillas de acciones.
- Integración con GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-1'`.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni visión general más allá de los fotogramas del emulador.

## Casos de uso

- Investigación en RL con recompensas dispersas: usar esta política como línea base para comparar PPO con y sin SIL en entornos NES, partiendo de la métrica publicada de 229/310 clears.
- Reproducibilidad de experimentos: la receta `recipe.yaml`, el manifiesto `model.json` y el archivo de run permiten reproducir o auditar el entrenamiento con seed 4401 y 33,5 M de transiciones.
- Docencia en aprendizaje por refuerzo: el paquete contiene política, receta y vídeo de evaluación, lo que facilita mostrar un ciclo RL completo de principio a fin.
- Benchmarking de robustez ante condiciones iniciales: el diseño con retrasos 0-30 permite medir la sensibilidad del agente a perturbaciones iniciales con un protocolo ya definido (10 episodios × 31 retrasos).
- Desarrollo de agentes RL en GradLab: servir como ejemplo de formato de bundle (`model.zip`, `model.json`, `recipe.yaml`, `replay.mp4`) para empaquetar nuevas políticas.
- Demostraciones interactivas del emulador: el comando `gradlab play` permite ejecutar la política sobre una ROM legalmente obtenida para visualizar el comportamiento del agente.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card (panel de selección de checkpoint, sin holdout independiente):

| Metrica | Valor |
|---|---|
| Clears en el panel de evaluacion | 229/310 (73,9 % ± 4,2 pp) |
| Clears con retraso inicial cero | 7/10 |
| Pasos de politica por clear | 772,9 ± 6,4 |
| Transiciones de entrenamiento | 33 554 432 |

No se han publicado comparaciones con otros agentes en la información disponible.

## Requisitos de hardware

- Inferencia sobre emulador NES con CPU: el paquete ocupa 0,1 GB y la política se ejecuta en el bucle del emulador; no se detalla requisito de GPU en la información disponible.
- GPU recomendadas: no disponible; al tratarse de una política para Super Mario Bros. NES con observaciones de fotogramas agrupados, es previsible que pueda ejecutarse en CPU, pero no hay cifras publicadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-1'`. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible; las métricas publicadas miden pasos por clear (772,9 ± 6,4) y no tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level7-1 | PPO + SIL | Super Mario Bros. NES, nivel 7-1 | 229/310 clears (73,9 % ± 4,2 pp) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras politicas de la coleccion tsilva (policies-supermariobros-nes-v0) | RL (GradLab) | Super Mario Bros. NES | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas externas (p. ej. agentes PPO sobre NES) | RL | Super Mario Bros. NES | no disponible | no disponible | no disponible |

No se dispone de comparativas de rendimiento publicadas frente a otras políticas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada exclusivamente para el nivel 7-1 de Super Mario Bros. NES y no se ha validado en otros niveles ni juegos.
- Selección de checkpoint sesgada: el checkpoint se eligió sobre el mismo panel de evaluación, sin holdout independiente; las métricas de 229/310 clears deben interpretarse como rendimiento de selección, no como rendimiento generalizado.
- Varianza en arranque: con retraso inicial cero solo se logran 7/10 clears, frente a 229/310 en el panel completo, lo que indica sensibilidad a las condiciones iniciales.
- Licencia no disponible: no consta licencia expresa, por lo que no puede asumirse uso comercial sin consultar al autor.
- Dependencia de ROM: la ejecución requiere una ROM de Super Mario Bros. NES obtenida legalmente; el paquete no incluye la ROM.
- Riesgo de sobreajuste al entorno: al haberse entrenado con 33,5 M de transiciones en un único nivel y con retrasos muestreados uniformemente, puede presentar comportamientos frágiles ante modificaciones del emulador, cambios de versión o perturbaciones no vistas.
- No es un modelo de lenguaje: no aplica evaluar sesgos lingüísticos, alucinación textual ni capacidades multilingües.
- Metadatos escasos: sin descargas ni likes, y con la arquitectura interna de la política sin detallar en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-1
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Código de entrenamiento (commit concreto): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo de la run de entrenamiento: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/fdb6a770fe7a4cf41dc9005c606d1a3cbee9ee3b/gradlab-280a0db17069e71e54270169f2fad8d0.tar.zst
- Colección de políticas Super Mario Bros. NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
