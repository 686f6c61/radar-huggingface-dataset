# xheng1934/Agentic-Robotics-Group18-Assignment2

## Resumen

`xheng1934/Agentic-Robotics-Group18-Assignment2` es un repositorio de Hugging Face que contiene los artefactos de la asignatura de robótica agéntica (grupo 18, práctica 2). No es un modelo de lenguaje generativo, sino un paquete de aprendizaje por imitación para robótica que incluye tres archivos comprimidos: un conjunto de datos de demostraciones humanas y episodios sintéticos, un modelo ACT condicionado por color (K=20) y un modelo SmolVLA (variante C) entrenado sobre 186 episodios sintéticos durante 1000 pasos.

El repositorio usa la librería `lerobot` y la pipeline `robotics`, con 1,1 GB de tamaño total. Su relevancia es limitada fuera del contexto docente: no hay licencia declarada, no se especifican idiomas, no hay descargas ni likes, y la información técnica disponible procede únicamente de la model card y de los nombres de los archivos. No se trata de un modelo base reutilizable para NLP, sino de un entregable académico reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los artefactos incluyen ACT y SmolVLA, según la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (`best.pt`, `checkpoints/001000/pretrained_model/`) y archivos `.zip` de datos |

## Arquitectura y entrenamiento

La model card describe dos modelos entrenados dentro del repositorio. El primero es un ACT (Action Chunking Transformer) condicionado por color con K=20, cuyo checkpoint se encuentra en `updated_results/run/color_team_k20/best.pt` (época 2). El segundo es un SmolVLA variante C, entrenado sobre 186 episodios sintéticos durante 1000 pasos, con 10 acciones por predicción, y cuyo checkpoint está en `Task4_SmolVLA_ABC_synthetic186/outputs/smolvla/C_synthetic186_1000/checkpoints/001000/pretrained_model/`.

Los datos de entrenamiento provienen de `Datasets.zip`, que contiene 257 demostraciones humanas, 210 episodios sintéticos (186 de entrenamiento y 24 de validación) y 21 episodios recuperados. No se detalla la composición del dataset, el número de tokens (no aplica a robótica), ni si se emplearon técnicas de RLHF o DPO. La ruta de datos local esperada para el SmolVLA C es `data/personal_synthetic`.

## Capacidades

- Aprendizaje por imitación para control robótico (ACT y SmolVLA).
- Condicionamiento por color en el modelo ACT (variante `color_team_k20`).
- Predicción de acciones en bloques de 10 pasos en el modelo SmolVLA C.
- Evaluación sobre 24 episodios de validación sintéticos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos de pensamiento.

## Casos de uso

- Reproducción de la práctica docente: extraer los archivos `.zip` respetando la estructura de directorios del checkout TIK y ejecutar los scripts de evaluación proporcionados en el curso.
- Evaluación comparativa de variantes SmolVLA: usar el checkpoint C (14/24 episodios de validación superados) frente a las variantes A (13/24) y B (10/24) para analizar el efecto del condicionamiento y de los datos sintéticos.
- Estudio del efecto del condicionamiento por color en ACT: cargar `best.pt` de la época 2 y medir la tasa de éxito en tareas de manipulación con objetos de distintos colores.
- Análisis de datos sintéticos frente a humanos: comparar el rendimiento de los modelos entrenados con 186 episodios sintéticos frente a los entrenados con las 257 demostraciones humanas.
- Integración en pipelines de `lerobot`: reutilizar los checkpoints y el formato de datos para entrenar variantes propias con la misma configuración (K=20, 10 acciones por predicción).
- Docencia y formación: emplear el repositorio como ejemplo reproducible de flujo completo (datos, entrenamiento, checkpoint, evaluación) en robótica con aprendizaje por imitación.

## Benchmarks y rendimiento

| Modelo | Episodios de validación superados | Total de validación |
|---|---|---|
| SmolVLA C (synthetic186, 1000 pasos) | 14 | 24 |
| SmolVLA A | 13 | 24 |
| SmolVLA B | 10 | 24 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los experimentos con demostraciones humanas del README del curso usan un conjunto de validación separado y no se reportan cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 1,1 GB, pero no se desglosa por checkpoint).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El despliegue se realiza mediante la librería `lerobot` y los scripts de evaluación del curso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-Robotics-Group18-Assignment2 (ACT color K=20) | Política robótica (ACT) | No disponible | No aplica | No disponible | Hugging Face, 0 descargas |
| Agentic-Robotics-Group18-Assignment2 (SmolVLA C) | Política robótica (SmolVLA) | No disponible | No aplica | No disponible | Hugging Face, 0 descargas |
| SmolVLA (modelo base de Hugging Face) | Política robótica VLA | No disponible en esta ficha | No aplica | No disponible en esta ficha | Hugging Face |
| ACT (Action Chunking Transformer, referencia original) | Política robótica | No disponible en esta ficha | No aplica | No disponible en esta ficha | Repositorio original |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; los modelos comparables se citan únicamente como referencia de categoría.

## Limitaciones y advertencias

- Repositorio académico sin licencia declarada: no se autoriza explícitamente el uso comercial ni la redistribución.
- Sin idiomas declarados ni documentación multilingüe.
- Sin métricas de sesgo, alucinación o robustez; no aplica el concepto de alucinación de texto, pero sí el riesgo de fallo en tareas de manipulación no vistas.
- Los modelos están entrenados sobre un conjunto muy reducido (186 episodios sintéticos para SmolVLA C; época 2 para ACT), por lo que la generalización a entornos reales no está demostrada.
- La evaluación se limita a 24 episodios de validación sintéticos; los resultados (14/24, 13/24, 10/24) tienen alta varianza estadística.
- El repositorio no incluye scripts de entrenamiento ni de evaluación; estos deben obtenerse del checkout TIK del curso.
- El tamaño del repo (1,1 GB) incluye datos y checkpoints; no se especifica la huella de memoria en inferencia.
- Fecha de creación y actualización en 2026; el contenido puede no estar mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/xheng1934/Agentic-Robotics-Group18-Assignment2
- Datasets.zip: https://huggingface.co/xheng1934/Agentic-Robotics-Group18-Assignment2/resolve/main/Datasets.zip
- Task3_ACT_color_team_k20.zip: https://huggingface.co/xheng1934/Agentic-Robotics-Group18-Assignment2/resolve/main/Task3_ACT_color_team_k20.zip
- Task4_SmolVLA_C_synthetic186_1000.zip: https://huggingface.co/xheng1934/Agentic-Robotics-Group18-Assignment2/resolve/main/Task4_SmolVLA_C_synthetic186_1000.zip
