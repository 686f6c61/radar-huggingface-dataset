# PiXelManKao/act_r123b_r5

## Resumen

`PiXelManKao/act_r123b_r5` es un checkpoint de politica robótica basado en ACT (Action Chunking with Transformers) entrenado para la tarea simulada de apilado de vasos (*cup stacking*). Lo publica el usuario PiXelManKao dentro de un proyecto de curso de IA física, y deriva por ajuste fino del checkpoint R4 C del mismo autor. El modelo consume imágenes de cámara frontal y de muñeca junto con nueve posiciones articulares, y produce ocho componentes de acción por consulta, con un horizonte de chunk de 100 pasos y ensamblado temporal con coeficiente 0,01.

No es un modelo de lenguaje: es una política de imitación para control robótico en simulación (Isaac Sim 5.1.0, LeRobot 0.4.4), con 51.673.736 parámetros en pesos safetensors y un repositorio de 0,2 GB. Su relevancia es acotada pero concreta: documenta un proceso de selección de checkpoint entre variantes (C, D y E) con auditoría reproducible y una tasa de éxito del 97,56 % sobre 450 episodios de validación final, además de una latencia media de 52,18 ms por lote que queda por encima del presupuesto de tiempo real a 60 Hz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y decodificador de acciones |
| Parámetros totales | 51.673.736 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de chunk de 100 pasos de acción; una acción por consulta) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: una política de imitación que codifica observaciones visuales (imagen frontal e imagen de muñeca) y el estado propioceptivo (nueve posiciones articulares) para predecir secuencias de acciones (*action chunks*) de 100 pasos. En inferencia se emite una acción por consulta y se aplica ensamblado temporal con coeficiente 0,01. El checkpoint distribuido corresponde a la variante E, seleccionada por el "Group 8" para la tarea pública de apilado de vasos.

El entrenamiento parte de R4 C y realiza 5.000 actualizaciones con un optimizador AdamW nuevo, semilla 1000, tamaño de lote 8 y tasa de aprendizaje 1e-6 aplicada también al *backbone*. Los datos provienen de los conjuntos `Qian0203/cup_stacking_r123b`, `PiXelManKao/cup_stacking_r4` y `PiXelManKao/cup_stacking_r5`, con 538 + 9 + 20 demostraciones según el orden de mezcla documentado (alias local `Cody/cup_stacking_r12345`). El entrenamiento se ejecutó con LeRobot 0.4.4 e Isaac Sim 5.1.0 sobre NVIDIA L40S. La política de entrenamiento usa 100 pasos de acción y no aplica ensamblado temporal; los archivos `train_config.json` y `config_training.json` conservan los ajustes. Se documenta también la variante D (continuación de C durante las mismas actualizaciones sobre 547 episodios), pero solo se distribuyen los pesos de E. El SHA-256 de los pesos de E es `96d1f797e7a7fb7dfcca9c67c04d0230fa8ad2f7258925a923e5de79ca6cdbb3`.

## Capacidades

- Control robótico por imitación en simulación para la tarea de apilado de vasos.
- Fusión de dos vistas visuales (cámara frontal y cámara de muñeca) con estado propioceptivo de nueve posiciones articulares.
- Predicción de chunks de acción de 100 pasos con ensamblado temporal (coeficiente 0,01).
- Ejecución de transferencias laterales largas del vaso azul, con éxito del 12/17 en el subconjunto "near-side long transfers" frente a 231/233 en el resto.
- Inferencia sincronizada por lotes compatible con el flujo de evaluación de LeRobot (`eval/cup_stacking_eval.py`).
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación reproducible de políticas de imitación: el repositorio incluye scripts (`group/r5/score.py`, `group/r5/final/analyze.py`) y registros JSONL para reproducir las métricas de éxito sobre 450 episodios, útil como referencia metodológica en cursos o proyectos de robótica.
- Apilado de vasos en simulación como banco de pruebas: sirve para comparar variantes de checkpoint (C, D, E) bajo el mismo protocolo de evaluación con cuatro entornos y 50 episodios por ejecución.
- Estudio de latencia y presupuesto de control en tiempo real: con 52,18 ms de media por lote (p95 60,12 ms) frente a un presupuesto de 60 Hz, el modelo permite analizar cuellos de botella de inferencia antes de desplegar en hardware.
- Análisis de fallos en manipulación de precisión: la métrica exige desplazamiento horizontal dentro de 2 cm y elevación del vaso azul de 8–10 cm en 20 segundos simulados, lo que permite estudiar modos de fallo en transferencias largas.
- Integración en pipelines de LeRobot: al usar `lerobot` como librería y safetensors como formato, puede cargarse en flujos existentes de entrenamiento e inferencia de políticas ACT.
- Generación de datos sintéticos de demostración: el modelo puede ejecutar rollouts en Isaac Sim para ampliar conjuntos de demostraciones o validar recompensas de tareas de apilado.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación con `eval/cup_stacking_eval.py`, cuatro entornos, 50 episodios por ejecución; éxito si cada desplazamiento horizontal queda dentro de 2 cm y el vaso azul sube 8–10 cm en 20 segundos simulados):

| Evaluación | Episodios exitosos | Tasa |
|---|---:|---:|
| Comparación de equipos, semilla 42 | 49/50 | 98,0 % |
| Semillas iniciales 42–44, 46–47 | 245/250 | 98,0 % |
| Semillas nuevas 48–52 tras congelar E | 243/250 | 97,2 % |
| Dos repeticiones de semillas 42 y 46 | 196/200 | 98,0 % |
| Validación final incluyendo repeticiones | 439/450 | 97,56 % |
| Diez semillas distintas, primera ejecución | 488/500 | 97,6 % |

Las filas se solapan. Los episodios exitosos promediaron 9,08 segundos simulados. La latencia media sincronizada de la política fue de 52,18 ms por lote (p95 de 60,12 ms), por encima del presupuesto de tiempo real a 60 Hz. En transferencias laterales largas del lado cercano, E logró 12/17 frente a 231/233 en el resto. No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, la huella de pesos es reducida, pero el consumo real depende del renderizado de Isaac Sim y de los búferes de observación.
- GPU de entrenamiento documentada: NVIDIA L40S.
- GPU recomendadas: no disponible; el entrenamiento se realizó en L40S y la inferencia se midió en el mismo entorno de simulación.
- Cabe en GPU de consumo: no disponible (no se documenta prueba en RTX 4090 u otras).
- Opciones de despliegue: LeRobot 0.4.4 con Isaac Sim 5.1.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: 52,18 ms de media por lote sincronizado, p95 de 60,12 ms; no se documenta throughput en episodios por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `PiXelManKao/act_r123b_r5` (E) | 51.673.736 | chunk de 100 pasos | 97,56 % en 450 episodios | no disponible | Hugging Face, 0 descargas |
| `PiXelManKao/act_r123b_r4` (C) | no disponible | no disponible | no disponible en la información | no disponible | Hugging Face (modelo base) |
| Variante D (misma familia) | no disponible | no disponible | no disponible en la información | no disponible | No distribuida; solo se documenta su SHA-256 |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (políticas ACT para apilado de vasos en simulación).

## Limitaciones y advertencias

- Modelo específico de una única tarea simulada (apilado de vasos); no generaliza a otras tareas de manipulación sin reentrenamiento.
- Rendimiento degradado en transferencias laterales largas del lado cercano: 12/17 frente a 231/233 en el resto de episodios.
- Latencia media de 52,18 ms por lote y p95 de 60,12 ms superan el presupuesto de 60 Hz, lo que impide control en tiempo real estricto sin optimización.
- Todas las métricas provienen de simulación (Isaac Sim 5.1.0); no hay validación en hardware físico.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso comunitario ni mantenimiento.
- No se distribuye estado del optimizador ni la variante D, lo que limita la reproducibilidad completa del proceso de selección.
- El contenido de la model card proviene del autor y no ha sido verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/PiXelManKao/act_r123b_r5
- Modelo base (R4 C): https://huggingface.co/PiXelManKao/act_r123b_r4/tree/690a2c089f627747fed71a8ebceef8734006b2ee
- Dataset R5: https://huggingface.co/datasets/PiXelManKao/cup_stacking_r5/tree/8eb4153f51fe3f738b7a759b5b99567d3625fa4a
- Código, reproducción e interpretación: https://github.com/Qian-0203/physical-ai26-course-project/tree/main/group/r5
