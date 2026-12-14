# tsilva/SuperMarioBros-Nes-v0_Level6-2

## Resumen

SuperMarioBros-Nes-v0_Level6-2 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) mediante el framework GradLab, desarrollada por el usuario tsilva. El modelo resuelve una tarea concreta: completar el nivel 6-2 del entorno SuperMarioBros-Nes-v0, partiendo siempre del inicio canónico del nivel. No es un modelo de lenguaje ni un sistema multimodal, sino un agente que mapea observaciones del emulador de NES a acciones de control del personaje.

El checkpoint publicado corresponde al paso de entrenamiento 7.430.144 transiciones de entorno, dentro de una única ejecución con semilla 12. La política alcanza una tasa de éxito del 80% en los últimos 100 episodios de entrenamiento y del 57,7% (173 de 300) en una evaluación independiente con acciones estocásticas sobre CPU. Estos datos lo sitúan como un artefacto de investigación reproducible más que como un componente listo para producción.

La relevancia del modelo es acotada: sirve como referencia de receta de entrenamiento PPO para un nivel específico, permitiendo reproducir el pipeline con GradLab y comparar configuraciones. Su utilidad principal es didáctica y experimental dentro del ecosistema GradLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo entrenada con PPO; arquitectura de red no especificada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente sobre observaciones del emulador; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle con `model.json` y `recipe.yaml`) |

## Arquitectura y entrenamiento

La política se entrena desde cero con PPO en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, con episodios que comienzan en el inicio canónico del nivel 6-2. El entrenamiento acumuló 7.430.144 transiciones de entorno en una sola ejecución con semilla 12, alcanzando 5.342 despejes acumulados de 21.186 episodios. La model card no detalla la topología de la red (capas, canales, función de activación) ni la composición exacta de las observaciones (píxeles, RAM, downsampling), por lo que estos datos deben considerarse no disponibles.

El bundle publicado incluye la política (`model.zip`), los metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), lo que permite reproducir la configuración. La evaluación independiente se realizó con el checkpoint congelado, su entorno de evaluación registrado y acciones estocásticas en CPU, con 100 episodios por semilla base (20000, 30000, 40000), obteniendo 54, 59 y 60 despejes respectivamente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, dado que no aplican a este tipo de agente.

## Capacidades

- Control de un agente sobre el nivel 6-2 de Super Mario Bros. NES desde el inicio canónico.
- Política entrenada con PPO, con acciones estocásticas en evaluación.
- Reproducibilidad mediante el bundle (`model.zip`, `model.json`, `recipe.yaml`) y la receta de GradLab.
- Ejecución local en CPU para evaluación, según la model card.
- Integración con el comando `gradlab play` para visualizar o ejecutar la política.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Reproducción de experimentos: cargar el bundle con GradLab y ejecutar `gradlab play` para verificar la tasa de éxito reportada (57,7% en evaluación independiente) y comparar con nuevas semillas.
- Docencia en aprendizaje por refuerzo: usar la receta `recipe.yaml` como ejemplo completo de entrenamiento PPO sobre un entorno de NES, con métricas de despeje por episodio.
- Comparación de recetas: servir como línea base para evaluar variantes de hiperparámetros, recompensas o preprocesado en el mismo nivel 6-2.
- Investigación en generalización: analizar la variabilidad entre semillas base (54, 59 y 60 despejes sobre 100) para estudiar estabilidad de la política.
- Benchmark interno de GradLab: emplear el checkpoint como referencia de rendimiento del framework en tareas de control discreto con observaciones visuales.
- Demostración de agentes en entornos retro: ejecutar la política en local con una ROM propia para mostrar el comportamiento aprendido en charlas o talleres.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Despejes en los últimos 100 episodios de entrenamiento | 80 / 100 |
| Despejes acumulados en entrenamiento | 5.342 / 21.186 |
| Transiciones de entorno | 7.430.144 |
| Despejes en evaluación independiente | 173 / 300 (57,7%) |
| Despejes por semilla base 20000 | 54 / 100 |
| Despejes por semilla base 30000 | 59 / 100 |
| Despejes por semilla base 40000 | 60 / 100 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card indica evaluación en CPU.
- GPU recomendadas: no especificadas; el entrenamiento PPO sobre emulador de NES puede ejecutarse en CPU, aunque no se documentan tiempos.
- Cabe en GPU de consumo: previsiblemente sí, dado que la evaluación reportada se hizo en CPU, pero no hay datos de VRAM.
- Opciones de despliegue: GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-2' --rom-path /path/to/SuperMarioBros.nes`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Tasa de exito reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level6-2 | PPO (GradLab) | SuperMarioBros-Nes-v0 nivel 6-2 | 57,7% en evaluacion independiente | no disponible | Hugging Face |
| Otros checkpoints de la coleccion GradLab SuperMarioBros-Nes-v0 | PPO (GradLab) | Otros niveles | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas externas de RL sobre Super Mario Bros. | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un agente sobre un entorno cerrado, los sesgos relevantes serían de comportamiento (políticas subóptimas en estados poco visitados).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede fallar o entrar en bucles en estados fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: el agente está especializado exclusivamente en el nivel 6-2 desde el inicio canónico; no generaliza a otros niveles ni a posiciones intermedias sin reentrenamiento.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede garantizar el uso comercial; además, el uso requiere una ROM de Super Mario Bros. NES propia, cuya distribución está sujeta a derechos de autor.
- Caveats para producción: la tasa de éxito en evaluación independiente es del 57,7%, insuficiente para aplicaciones que requieran fiabilidad alta; el artefacto es de investigación.
- La model card no documenta la arquitectura de red ni los hiperparámetros de PPO, lo que dificulta la auditoría técnica.

## Enlaces

- Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-2
- Informe de entrenamiento: https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level6-2--2026-11-17
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo verificado de la ejecución (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/65ddf0653c171d8cc3a7c7e086f0ccd741178e90/gradlab-337bb4878a21bf033d101dbfbe586b52.tar.zst
- Colección Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
