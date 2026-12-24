# tsilva/SuperMarioBros-Nes-v0_Level8-2

## Resumen

SuperMarioBros-Nes-v0_Level8-2 es una política de aprendizaje por refuerzo entrenada desde cero para completar el nivel 8-2 de Super Mario Bros. en NES. Lo desarrolla el usuario tsilva y se publica bajo el marco GradLab, una librería propia de entrenamiento de agentes para entornos de emulador. No es un modelo de lenguaje: es un agente que recibe fotogramas del emulador como observación y emite acciones de control del mando NES.

El entrenamiento combina PPO (Proximal Policy Optimization) con self-imitation learning (SIL), usando fotogramas agrupados como entrada y retardos iniciales muestreados de forma uniforme entre 0 y 30 fotogramas del emulador. El autor reporta una tasa de finalización del 96,8 % ± 2,6 pp sobre un panel de evaluación de 310 episodios, con 10/10 en retardo inicial nulo y 670,7 ± 1,8 pasos por partida completada, tras 20,97 millones de transiciones de entrenamiento.

Su relevancia es acotada pero ilustrativa: demuestra un pipeline reproducible de RL para control continuo en emulador, con checkpoints auditables, trazabilidad de semilla y receta ejecutada incluida en el propio repositorio. El repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política RL entrenada con PPO + self-imitation learning) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación basada en fotogramas agrupados (ventana de frames no detallada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab) con manifiesto `model.json`, más `recipe.yaml` y `replay.mp4` |

## Arquitectura y entrenamiento

La información disponible no detalla la red neuronal concreta (capas, tamaño de la política ni función de valor). El autor indica únicamente que la política se entrena desde cero con PPO y self-imitation learning, usando fotogramas agrupados como observación y retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador. El requisito de retardos variables implica robustez frente a desfases temporales en el arranque de cada episodio, lo que suele mejorar la estabilidad del agente cuando el entorno no se reinicia de forma perfectamente determinista.

El entrenamiento consumió 20.971.520 transiciones con semilla 4401 (run `gradlab-3450c2aaa9925d8a7c1f7b88db772df7`, checkpoint `checkpoint-20971520-0a1d027c1697a2a8`). La selección de checkpoint se hizo maximizando el número de episodios completados en un panel de evaluación de 310 episodios (10 episodios por cada retardo entre 0 y 30 fotogramas crudos, con política estocástica congelada); los empates se resolvieron a favor del paso de entrenamiento más temprano. El autor reconoce explícitamente que no se empleó un conjunto de retención independiente, por lo que las cifras reportadas miden rendimiento de selección de checkpoint, no generalización a datos no vistos.

## Capacidades

- Control de un agente en el nivel 8-2 de Super Mario Bros. (NES) a partir de fotogramas del emulador.
- Finalización fiable del nivel: 300/310 episodios en el panel de evaluación (96,8 % ± 2,6 pp).
- Robustez ante retardo inicial variable: 10/10 episodios completados con retardo inicial cero.
- Eficiencia de trayectoria medida: 670,7 ± 1,8 pasos por episodio completado (media dentro de las semillas que completaron).
- Ejecución interactiva mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-2'`.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades multimodales de propósito general ni soporte multilingüe.

## Casos de uso

- Reproducción de experimentos de RL en emulador: el bundle incluye `recipe.yaml`, `model.json` y un archivo de run verificado, de modo que un investigador puede reproducir el entrenamiento con la misma semilla y comparar checkpoints.
- Estudio de PPO combinado con self-imitation learning: la política sirve como referencia concreta de una receta SIL aplicada a un entorno de plataformas con recompensas dispersas.
- Evaluación de robustez temporal en agentes: el muestreo de retardo inicial entre 0 y 30 fotogramas permite medir la sensibilidad del agente a desfases de arranque, un problema habitual en entornos con reinicio no determinista.
- Generación de demostraciones y datos de trayectoria: pueden extraerse episodios completados desde el emulador para entrenar imitación conductual o modelos de mundo sobre el nivel 8-2.
- Banco de pruebas para frameworks de RL: útil para validar un stack propio (GradLab y alternativas) en un entorno de referencia bien delimitado, sin necesidad de recursos de escalado masivo.
- Análisis de dinámicas de checkpoint selection: el protocolo reportado (panel de 310 episodios, desempate por paso temprano, sin retención independiente) es un caso de estudio metodológico sobre cómo se sobreestiman rendimientos cuando el panel de selección coincide con el de evaluación.
- Demo de inferencia reproducible: el `replay.mp4` incluido permite verificar visualmente el comportamiento de la política antes de ejecutar el emulador localmente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Episodios completados en el panel de evaluacion | 300/310 (96,8 % ± 2,6 pp) |
| Episodios completados con retardo inicial 0 | 10/10 |
| Pasos de politica por episodio completado | 670,7 ± 1,8 |
| Transiciones de entrenamiento | 20.971.520 |

Metodología declarada: evaluación con política estocástica congelada, 10 episodios por cada retardo inicial entre 0 y 30 fotogramas crudos del emulador (310 episodios en total); los valores ± indican desviaciones estándar muestrales entre 10 semillas de acción. No se publican resultados comparativos frente a otros agentes (ppo2, rainbow, dqn, etc.) ni curvas de aprendizaje. El autor advierte que no se utilizó retención independiente.

## Requisitos de hardware

- Inferencia en CPU: viable; el agente emite una acción por fotograma y el coste dominante es el propio emulador de NES, no la red neuronal.
- VRAM estimada: no disponible; el tamaño de la política no se detalla y el repositorio completo ocupa 0,1 GB, lo que acota un modelo pequeño apto para consumer hardware.
- GPU recomendadas: no disponibles; no se requieren para la ejecución interactiva.
- Cabida en GPU de consumo: sí, previsiblemente en cualquier GPU consumer o incluso sin GPU, dado el tamaño del bundle.
- Despliegue: `gradlab play` (librería GradLab, https://github.com/tsilva/gradlab). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI por tratarse de un agente RL.
- Latencia y throughput: no disponibles.
- Requisito externo: se necesita una ROM legalmente obtenida de Super Mario Bros. para NES; no se distribuye en el repositorio.

## Comparativa con modelos similares

No se dispone de datos públicos de otros agentes entrenados específicamente sobre Super Mario Bros. NES nivel 8-2 bajo la misma metodología, por lo que la comparación numérica no está disponible.

| Modelo | Tipo | Contexto/observacion | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level8-2 | Política RL (PPO + SIL) | Fotogramas agrupados, retardo inicial 0-30 frames | 300/310 episodios (96,8 %) en su panel propio | no disponible | Hugging Face, librería gradlab |
| Otros modelos de la colección Mario policy (tsilva) | Política RL | no disponible | no disponible | no disponible | Colección pública en Hugging Face |
| Agentes RL de referencia para NES (DQN/Rainbow/PPO genéricos) | Política RL | Fotogramas de emulador | no disponible en esta información | variable | Repositorios externos |

## Limitaciones y advertencias

- Evaluación sin retención independiente: las cifras de 96,8 % proceden del mismo panel usado para elegir checkpoint, por lo que el rendimiento real en episodios nuevos puede ser inferior.
- Ámbito restringido a un único nivel y juego (Super Mario Bros. NES, nivel 8-2); no hay indicios de generalización a otros niveles ni a otras plataformas.
- Requiere una ROM de Super Mario Bros. de procedencia legal; el repositorio no la incluye y los derechos del juego pertenecen a su titular.
- Licencia no especificada: no se aclaran los términos de uso comercial, redistribución ni obligaciones de atribución. No asumir permiso de uso comercial.
- Arquitectura, número de parámetros y detalles del entorno no documentados en la model card: dificulta la auditoría técnica y la replicación sin inspeccionar `recipe.yaml` y el código de GradLab.
- Dependencia de una librería concreta (GradLab) y de una revisión específica del código de entrenamiento enlazada en la model card; cambios posteriores podrían alterar la reproducibilidad.
- Sin datos de sesgo, alucinación o multilingüismo aplicables: no es un modelo de lenguaje, por lo que esas categorías no son relevantes, pero tampoco existe evaluación de robustez frente a modificaciones del emulador, ruido en la observación o cambios de versión de ROM.
- Uso en entornos no contemplados: el agente puede fallar ante modificaciones del juego, hacks de ROM o variaciones del emulador no vistas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-2
- Librería GradLab: https://github.com/tsilva/gradlab
- Código de entrenamiento (revisión concreta): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo del run (verificado, privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/681566537f1eb4a9ed536bd0225212419cf13be3/gradlab-3450c2aaa9925d8a7c1f7b88db772df7.tar.zst
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Paper: no disponible
- Blog o demo adicional: no disponible
