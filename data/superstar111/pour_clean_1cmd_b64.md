# Superstar111/pour_clean_1cmd_b64

## Resumen

`Superstar111/pour_clean_1cmd_b64` es una política de vision-language-action (VLA) derivada de pi0.5, ajustada con la librería openpi de Physical Intelligence para un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones. El modelo aprende una única tarea compuesta —coger la cuchara, recoger garbanzos y verterlos en la olla— bajo un solo comando en lenguaje natural: "pick up the spoon, scoop the beans and pour them into the pot". Es la variante rápida de un experimento de destilación de trayectorias entregadas por un agente de programación, recortadas al final del vertido (sin el paso de remover).

Técnicamente es un fine-tune completo de pi0.5 con 3.200 pasos y batch 64 sobre 99.623 filas de entrenamiento extraídas de 300 episodios simulados (26,2 % de los 379.874 pasos originales). El modelo está entrenado y evaluado únicamente en simulación y no se ha probado en el robot real; su uso previsto es servir de línea base reproducible para medir qué aprende una política a partir de trayectorias generadas por un agente.

Su relevancia es metodológica más que de producto: documenta con precisión el recorte de datos, las puertas de aceptación y los fallos de agarre, y advierte explícitamente de que no cumple la regla de power-grasp del laboratorio. No dispone de licencia declarada ni de resultados de benchmarks generales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 (fine-tune completo, config `pi05_maggie_2skill_hcw_nojit`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (comando en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 12,4 GB; openpi) |

## Arquitectura y entrenamiento

El modelo parte de la base pi0.5 y se ajusta con openpi (commit `eca022d`) en configuración `pi05_maggie_2skill_hcw_nojit`, con tres vistas de cámara (head, wrist, cam1) y sin aumento de imagen. El entrenamiento es un fine-tune completo con batch 64 y 3.200 pasos en dos NVIDIA H200 en paralelo de datos (32 por GPU), con schedule coseno, pico de learning rate de 5e-5 a 5e-6, warmup de 320 pasos, EMA 0.999 y semilla 43. Se usan los pesos EMA del paso 3199; no se guardó ningún checkpoint intermedio. La pérdida registrada pasa de 0,4970 en el primer paso a 0,0017 en el último.

Los datos provienen de las mismas 300 trayectorias que `Superstar111/stir_clean_1cmd`, recortadas en el paso de control previo a la fase de remover (fase "align" tras "wait_for_pour"). Los pasos conservados por episodio son 304 / 339 / 339 (mínimo / mediana / máximo), con 99.623 de 379.874 pasos totales. Tras el filtro de inactividad del packer quedan 99.623 filas de entrenamiento. El comando de lenguaje es idéntico en todos los episodios y fue asignado por los autores. La variante rápida difiere de la receta de `stir_clean_1cmd` solo en batch y pasos, siguiendo la regla de unas 2,05 pasadas sobre los datos (2,06 en esta configuración).

## Capacidades

- Control robótico de manipulación: coger la cuchara, recoger garbanzos y verterlos en la olla en un solo episodio.
- Política vision-language-action que consume imágenes de tres cámaras y objetivos articulares.
- Ejecución de una instrucción en lenguaje natural fija por episodio.
- Generación de chunks de acción de 10 pasos, con relleno del último objetivo cuando el chunk excede el final del episodio (`action_valid = false`).
- Entrenamiento exclusivamente en simulación; no hay evidencia de capacidades en el robot real.
- No se documentan capacidades de tool calling, agentes, visión generalista, audio ni modo de razonamiento.

## Casos de uso

- Línea base reproducible para investigación en VLA: permite comparar directamente con `pour_videoprior_1cmd_b64` y `stir_clean_1cmd` bajo la misma receta, aislando el efecto del recorte de datos y del número de pasos.
- Evaluación de destilación desde agentes de programación: sirve para medir qué habilidades adquiere una política a partir de trayectorias generadas por un agente, con métricas de simulación por habilidad (31/50 coger, 25/50 recoger, 14/50 verter).
- Estudio de fallos de agarre: el modelo documenta que el agarre falla la prueba de power-grasp del laboratorio en 300 de 300 episodios y en 300 de 300 repeticiones físicas, lo que lo convierte en un caso de análisis de modos de fallo.
- Validación de pipelines de datos: su construcción (recorte por etiquetas de fase del controlador, filtro de inactividad del packer) puede reutilizarse como plantilla para preparar datasets de manipulación.
- Investigación en límites articulares: documenta que 121 de 300 trayectorias superan el límite real de la articulación 6 del brazo (+92 grados frente a hasta +117 en simulación), útil para estudiar la brecha sim-a-real.
- Referencia para planificación de experimentos: al declarar batch, pasos, semilla y estadísticas de normalización, permite reproducir el entrenamiento en un clúster de dos H200.

## Benchmarks y rendimiento

Evaluación en simulación del 27 de noviembre, con 7 filas ejecutadas por consulta y 25 inicios reservados (`test_00` a `test_24`):

| Métrica | Resultado |
|---|---|
| Coger la cuchara | 31 de 50 |
| Recoger garbanzos | 25 de 50 |
| Verter en la olla | 14 de 50 |
| Aprobar todas las filas del juez salvo remover | 0 de 50 |
| Power-grasp del laboratorio | falso en 300 de 300 episodios y 300 de 300 repeticiones físicas |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Entrenamiento documentado: 2 NVIDIA H200 en paralelo de datos (32 por GPU), batch 64, 3.200 pasos.
- VRAM para inferencia: no disponible. El repo ocupa 12,4 GB, lo que da una cota inferior del tamaño de los pesos.
- GPU recomendadas: no disponible; el entrenamiento se hizo en H200.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: openpi (commit `eca022d`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Datos | Entrenamiento | Evaluación | Licencia |
|---|---|---|---|---|---|
| `Superstar111/pour_clean_1cmd_b64` | Coger, recoger y verter | 300 trayectorias recortadas (99.623 pasos) | Batch 64, 3.200 pasos | 31/25/14 de 50 | no disponible |
| `Superstar111/stir_clean_1cmd` | Coger, recoger, verter y remover | 300 trayectorias completas (379.874 pasos) | Batch 32, 17.300 pasos | no disponible en la información | no disponible |
| `Superstar111/pour_videoprior_1cmd_b64` | Coger, recoger y verter | no disponible | Batch 64 | no disponible en la información | no disponible |
| `Superstar111/pour_v1_1cmd` / `pour_v2_1cmd` | Coger, recoger y verter | no disponible | no disponible | no disponible en la información | no disponible |

## Limitaciones y advertencias

- Entrenado solo en simulación y nunca ejecutado en el robot real.
- No apto para el robot real bajo la regla de agarre del laboratorio: el agarre falla la prueba de power-grasp (pulgar cerrado sobre el mango) en todos los episodios registrados y repeticiones físicas.
- Articulación 6: el brazo real se detiene en +92 grados mientras que 121 de las 300 trayectorias la superan (hasta +117), en un 8 % de sus pasos desde el scoop hasta el final del vertido.
- Montaje de la mano: entrenado con el montaje girado; no aplicar la conversión de articulación 6 de los cinco checkpoints anteriores. No verificado en el robot.
- Cámara de muñeca: su pose en entrenamiento es geométrica, no calibrada y no verificada en el robot.
- Licencia no declarada: no hay autorización explícita para uso comercial.
- Idiomas no declarados; el único comando documentado está en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Recomendación del autor: ejecutarlo con una persona en el botón de parada de emergencia.
- No se guardó ningún checkpoint intermedio, lo que limita el análisis de la curva de aprendizaje.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pour_clean_1cmd_b64
- Modelo relacionado: https://huggingface.co/Superstar111/stir_clean_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
