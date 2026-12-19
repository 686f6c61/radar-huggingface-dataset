# tsilva/SuperMarioBros-Nes-v0_Distilled

## Resumen

SuperMarioBros-Nes-v0_Distilled es una política neuronal de aprendizaje por refuerzo (RL) para el entorno Super Mario Bros. de NES, publicada por el usuario tsilva bajo la librería gradlab. No es un modelo de lenguaje: se trata de un estudiante destilado offline que condensa el comportamiento de 32 expertos independientes (uno por nivel) en una única política condicionada por la condición de inicio del episodio.

El modelo resuelve un problema clásico de RL multi-tarea: entrenar un único agente capaz de jugar los 32 niveles del juego sin mantener 32 políticas separadas. Lo hace mediante destilación offline de políticas (policy distillation) a partir de observaciones y probabilidades de acción de profesores congelados, con lotes balanceados entre niveles. El checkpoint final acumula 72.000 actualizaciones del optimizador y logra una tasa de finalización del 92,0 % (3.767 de 4.096 episodios) en un panel de evaluación held-out con 128 episodios nuevos por nivel.

Su relevancia es acotada pero clara para la comunidad de RL: sirve como referencia reproducible de destilación de políticas multi-tarea, con un pipeline de verificación incluido en el propio repositorio (el archivo `model.zip` contiene los pesos del estudiante y el informe held-out). La model card no proporciona arquitectura, número de parámetros ni longitud de contexto, por lo que la ficha refleja únicamente los datos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política categórica destilada, condicionada por el inicio del episodio) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de RL sobre observaciones del entorno) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` con pesos del estudiante en formato JSON (`student.json`), más `model.json`, `recipe.yaml` y `replay.mp4` |

## Arquitectura y entrenamiento

La información disponible describe una política categórica ("distilled categorical policy") entrenada offline mediante destilación de políticas. El estudiante se condiciona a la condición de inicio declarada del episodio (start-conditioned), de modo que una sola red cubre los 32 niveles del juego. El entrenamiento utiliza lotes balanceados de observaciones y probabilidades de acción generadas por profesores congelados, uno por nivel, según la receta `offline-distill.yaml` del repositorio gradlab.

El proceso de selección de checkpoint y temperatura de muestreo se realizó sobre un panel held-out de 128 episodios nuevos por nivel. El checkpoint final corresponde a `checkpoint-72000-6e156dc3d24b2c16` de la ejecución `gradlab-766c7d6c032250e7ea6d484c9d5ba8b5`, tras 72.000 actualizaciones del optimizador. La política muestrea acciones a temperatura 0,5. No se especifican en la información disponible el tipo de red (MLP, CNN, transformer), el número de capas ni el detalle de las observaciones de entrada.

## Capacidades

- Jugar Super Mario Bros. de NES desde el inicio de cualquiera de los 32 niveles, con una única política condicionada por el inicio del episodio.
- Destilación offline de 32 expertos por nivel en un estudiante común mediante lotes balanceados.
- Muestreo estocástico de acciones con temperatura configurable (0,5 en la configuración reportada).
- Verificación reproducible del informe held-out incluido en `model.zip` mediante un script de Python.
- Reproducción de episodios: la model card incluye un `replay.mp4` con un episodio representativo desde el inicio del nivel 1-1.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni visión más allá de las observaciones del propio entorno de juego.

## Casos de uso

- Investigación en destilación de políticas multi-tarea: el modelo sirve como referencia para comparar métodos de destilación offline de profesores por tarea en un entorno con 32 subtareas bien definidas.
- Reproducción de experimentos de RL: el repositorio incluye la receta resuelta (`recipe.yaml`), los profesores fijados y el archivo de ejecución, lo que permite reproducir el entrenamiento y verificar el informe held-out.
- Evaluación de generalización por nivel: el panel de 128 episodios por nivel permite medir la cobertura de la política estudiante nivel a nivel (32/32 niveles con al menos una finalización).
- Benchmark de entornos de RL discretos: puede usarse como línea base de política destilada en Super Mario Bros. NES frente a políticas entrenadas por nivel o agentes entrenados con RL online.
- Demostración y material docente: el `replay.mp4` y el panel de resultados por nivel sirven para ilustrar el comportamiento de una política destilada en un entorno de juego clásico.
- Integración en pipelines de evaluación de gradlab: el script de verificación incluido en la model card permite comprobar automáticamente los totales held-out (32 entradas, 128 episodios por tarea, suma 3.767) en un flujo de CI.

## Benchmarks y rendimiento

| Métrica | Checkpoint final |
|---|---:|
| Finalizaciones held-out desde inicios individuales de nivel | 3.767 / 4.096 (92,0 %) |
| Niveles con al menos una finalización | 32 / 32 |
| Actualizaciones del optimizador | 72.000 |
| Episodios por tarea en el panel held-out | 128 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. La model card indica que el juego continuo entre niveles y la aceptación formal de GradLab no están disponibles para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni tamaño de la red).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se ejecuta con una instalación de GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Distilled' --rom-path /path/to/SuperMarioBros.nes`, usando el cargador de políticas categóricas destiladas incluido en el repositorio gradlab (commit `76e296dcfbf1058bda9698c0e5262a1425347e55`).
- Latencia y throughput: no disponible.
- Requisito adicional: se necesita una ROM de Super Mario Bros. NES compatible, que el usuario debe aportar.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas destiladas para Super Mario Bros. NES) ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- El juego continuo entre niveles y la aceptación formal de GradLab no están disponibles para este checkpoint, según la propia model card.
- El modelo requiere una ROM de Super Mario Bros. NES aportada por el usuario; no se distribuye con el repositorio.
- No se especifican arquitectura, número de parámetros ni detalles de las observaciones de entrada, lo que dificulta estimar requisitos de cómputo y reproducir la red sin consultar el código de gradlab.
- La evaluación held-out se realizó con 128 episodios por nivel tras seleccionar checkpoint y temperatura de muestreo; no hay datos de generalización a condiciones de inicio no declaradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el archivo de ejecución verificado está en un dataset privado, lo que limita la reproducibilidad externa completa.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto, código o razonamiento, ni usarse para tareas fuera del entorno de juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Distilled
- Dashboard de Mario con resultados por nivel: https://tsilva-supermariobros-nes-v0-dashboard.static.hf.space/
- Código fuente de GradLab (commit fijado): https://github.com/tsilva/gradlab/tree/76e296dcfbf1058bda9698c0e5262a1425347e55
- Receta de entrenamiento (offline-distill.yaml): https://github.com/tsilva/gradlab/blob/76e296dcfbf1058bda9698c0e5262a1425347e55/experiments/goals/SuperMarioBros-Nes-v0/DistillAllLevels/recipes/offline-distill.yaml
- Archivo de ejecución verificado (dataset privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/2ec88e5373f7a18a07817c47792d2307e8e7adb6/gradlab-766c7d6c032250e7ea6d484c9d5ba8b5.tar.zst
