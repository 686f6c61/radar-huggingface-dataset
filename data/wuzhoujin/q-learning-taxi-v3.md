# wuzhoujin/q-learning-taxi-v3

## Resumen

`wuzhoujin/q-learning-taxi-v3` es un agente de aprendizaje por refuerzo basado en Q-learning tabular, entrenado para el entorno `Taxi-v3` de Gymnasium. Lo publica el usuario `wuzhoujin` en Hugging Face y no es un modelo de lenguaje: su artefacto es una tabla Q de 500 filas por 6 columnas (3000 valores en `safetensors`), donde las 500 filas corresponden a los estados del entorno y las 6 columnas a las acciones discretas.

El agente se entrenó durante 25.000 episodios con tasa de aprendizaje 0,7 y factor de descuento 0,95. La evaluación publicada con política greedy sobre 100 semillas de reinicio reporta una recompensa media de 7,46 con desviación estándar poblacional de 2,718, lo que arroja un valor medio menos una desviación de 4,742.

Su relevancia es formativa y de referencia: reproduce el flujo de trabajo de la Unidad 2 del curso de Deep RL de Hugging Face, mostrando cómo distribuir y versionar una política tabular entrenada en un simulador concreto. No es un modelo generativo ni tiene capacidades de texto, visión o diálogo, y debe tratarse como un artefacto de experimentación asociado a una versión específica de Gymnasium.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q de 500 estados x 6 acciones) |
| Parametros totales | 3000 valores (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entorno con límite de 99 decisiones por episodio) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles (no aplica) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (`q_table`) |

## Arquitectura y entrenamiento

Se trata de un agente tabular de Q-learning, sin red neuronal ni aproximación de función: el artefacto es una matriz de 500 por 6 almacenada como `q_table` en SafeTensors. El número de filas coincide con el espacio de estados discretos de `Taxi-v3` y el de columnas con sus 6 acciones posibles.

El entrenamiento abarcó 25.000 episodios con tasa de aprendizaje 0,7 y factor de descuento 0,95. La evaluación usa la política greedy sobre la lista de 100 semillas de reinicio del curso (incluyendo entradas repetidas) y limita cada episodio a 99 decisiones. El autor advierte que ejecuciones de entrenamiento repetidas o cambios en la versión del entorno pueden alterar los resultados. El código de evaluación (`evaluate.py`, `evaluation.json`) se incluye en el repositorio y requiere Gymnasium 1.1.1, NumPy 2.2.3, PyTorch y SafeTensors.

## Capacidades

- Resolución del entorno `Taxi-v3` de Gymnasium mediante una política greedy derivada de la tabla Q.
- Salida discreta de acciones: selecciona una de las 6 acciones del entorno para cada uno de los 500 estados.
- Carga y evaluación reproducibles con PyTorch y SafeTensors.
- No soporta generación de texto, razonamiento simbólico general, código, matemáticas ni visión.
- No soporta tool calling, function calling ni flujos de agentes multi-paso fuera del bucle episódico del simulador.
- No dispone de capacidades multilingües ni de ningún modo de pensamiento (etiquetas think) ni entradas multimodales.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente sirve como referencia para practicar cargas de tablas Q almacenadas en SafeTensors y comparar el efecto de la tasa de aprendizaje y del factor de descuento frente a los valores reportados.
- Reproducción de resultados: permite verificar la métrica publicada (retorno medio de 7,46 sobre 100 semillas) ejecutando `evaluate.py` con Gymnasium 1.1.1 y NumPy 2.2.3.
- Línea base en experimentación: puede usarse como punto de partida tabular para comparar con métodos neuronales de aproximación de función (DQN, Double DQN) sobre el mismo entorno.
- Validación de pipelines de distribución de artefactos: su tamaño reducido y formato SafeTensors permiten probar flujos de versionado de políticas y de model-index en registros de modelos.
- Pruebas de integración de entornos Gymnasium: útil para verificar instalaciones de Gymnasium y dependencias arañando un caso mínimo y determinista.
- Estudio de robustez por semilla: la lista de 100 semillas con entradas repetidas y la desviación de 2,718 permiten analizar variabilidad de la política greedy bajo distintas trayectorias iniciales.

## Benchmarks y rendimiento

| Metrica | Valor | Verificado |
|---|---|---|
| Mean reward en Taxi-v3 (100 episodios, seeds del curso) | 7,46000000 +/- 2,71816114 | No |

El autor reporta además: desviación estándar poblacional 2,7182 y media menos desviación estándar 4,7418. El score se calcula sobre todos los episodios antes de redondear. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto son 3000 valores numéricos (repositorio marcado como 0,0 GB), por lo que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no disponible; no se requiere GPU ni existen requisitos específicos documentados.
- Cabe en GPU consumer: sí, pero es innecesaria; la carga completa de la tabla es trivial y funciona en CPU y en cualquier GPU.
- Opciones de despliegue: carga directa de SafeTensors con PyTorch o la librería `safetensors`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma explícita; por el tipo de artefacto (lookup de tabla) el cómputo por decisión es mínimo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| q-learning-taxi-v3 | Tabla Q tabular | 3000 valores | No aplica | Mean reward 7,46 +/- 2,718 (100 episodios) | No disponible | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política sobre un simulador sintético, los sesgos se limitan a los del entorno Taxi-v3.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero la política puede ser subóptima en estados poco visitados durante el entrenamiento.
- Dependencia de versión: los resultados pueden cambiar con otra versión de Gymnasium; el autor fija Gymnasium 1.1.1 y NumPy 2.2.3.
- Variabilidad: la desviación estándar de 2,718 frente a una media de 7,46 indica dispersión considerable entre semillas.
- Agenda de evaluación limitada: 100 episodios, con semillas repetidas y límite de 99 decisiones, sin validación independiente (métrica marcada como `verified: false`).
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier aplicación productiva.
- Fuera de su ámbito: no sirve para tareas de lenguaje, visión, razonamiento general ni agentes multi-paso en entornos distintos a Taxi-v3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wuzhoujin/q-learning-taxi-v3
- Curso de referencia (Hugging Face Deep RL Course, Unidad 2): https://huggingface.co/learn/deep-rl-course/en/unit2/hands-on
