# wuzhoujin/poca-soccer-twos

## Resumen

`wuzhoujin/poca-soccer-twos` es una política de aprendizaje por refuerzo entrenada con MA-POCA (Multi-Agent POsthumous Credit Assignment, el algoritmo multiagente de Unity ML-Agents) y self-play para el entorno SoccerTwos de ML-Agents 1.1.0. Lo publica el usuario wuzhoujin como entrega del curso Deep RL de Hugging Face (Unidad 7) y se distribuye como un archivo ONNX discreto (`SoccerTwos.onnx`) que controla a los dos jugadores de un equipo; cada agente decide a partir de sus propias observaciones de raycast.

El modelo no es un modelo de lenguaje: es un agente de control para un entorno Unity 2D de fútbol por equipos, con recompensa compartida por equipo y asignación de crédito centralizada durante el entrenamiento. El interés práctico está en su proceso de evaluación: checkpoint seleccionado con 64 partidos de validación contra un oponente fijo temprano (3.999.966 pasos, 0,9596 de recompensa media) y posterior test frente a tres oponentes (temprano, medio y aleatorio) en 160 partidos cada uno.

El autor declara una recompensa media de 0,91977 ± 0,267845 frente al oponente fijo temprano, con 157 victorias, 0 empates y 3 derrotas sobre 160 partidos. No hay versión en castellano, no se especifica licencia y el repositorio ocupa 0,0 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal multiagente discreta (ONNX) entrenada con MA-POCA y self-play sobre ML-Agents 1.1.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (política de acción discreta), más archivos YAML y JSON de entrenamiento/evaluación |

## Arquitectura y entrenamiento

La política se entrena con MA-POCA en el entorno oficial `SoccerTwos` del registro de Unity ML-Agents 1.1.0, con recompensas a nivel de equipo y asignación de crédito centralizada. El presupuesto de entrenamiento fue de 5.000.000 pasos de trainer, con exportación final en el paso 5.000.246, ejecutado en cuatro procesos Windows sin interfaz gráfica, semilla 252 y PyTorch 2.5.1 sobre CPU. El self-play guardaba instantáneas cada 50.000 pasos, intercambiaba oponentes cada 2.000 pasos y cambiaba el equipo en aprendizaje cada 200.000 pasos; la configuración completa está en `SoccerTwos.yaml`.

La selección de checkpoint usó el primero exportado (499.692 pasos) como oponente fijo; cada uno de los 9 candidatos posteriores jugó 64 partidos de validación contra él. El checkpoint de 3.999.966 pasos obtuvo la mayor recompensa media de equipo (0,9596) y ganó 64 de 64 partidos, y se congeló antes de ejecutar el conjunto de test. Un detalle técnico relevante es que la política es estocástica y el entorno es un simulador físico: el autor indica que ejecuciones independientes pueden diferir por muestreo de la política, física y orden de recolección en paralelo.

## Capacidades

- Control de dos agentes por equipo dentro del entorno SoccerTwos: cada jugador actúa desde sus propias observaciones de raycast.
- Acciones discretas y exportación a ONNX, aptas para ejecutarse con ONNX Runtime (1.17.3 en la reproducción oficial).
- Cooperación por equipo con recompensa de grupo compartida entre compañeros.
- Selección de checkpoint estabilizada frente a un oponente fijo, con métrica de curso (media menos desviación estándar poblacional).
- Evaluación reproducible mediante `evaluate.py` frente a oponentes fijo, medio y aleatorio.
- Soporte de tool calling / function calling, agentes multi-paso o capacidades multilingües: no disponible (no aplica a este tipo de modelo).

## Casos de uso

- Investigación académica sobre crédito compartido en cooperación multiagente: la política sirve como línea base reproducible de MA-POCA con self-play, con semilla, configuración y registro completo de retornos.
- Entrenamiento de agentes cooperativos en Unity: el ONNX y el YAML se pueden usar como punto de partida para replicar el pipeline en otros entornos ML-Agents del mismo tipo.
- Docencia y prácticas del curso Deep RL de Hugging Face: es una entrega completa de la Unidad 7, con guion de evaluación y comandos de reproducción, útil como ejemplo de selección de checkpoint sin fuga de test.
- Evaluación de oponentes en pipeline de RL: el script `evaluate.py` permite comparar candidatos contra oponentes fijos (temprano y medio) y aleatorios, útil para medir progreso de forma controlada.
- Estudio de métricas de robustez: el resultado frente al oponente medio (127 victorias de 160, recompensa media 0,5494 pero media menos SD negativa de -0,2408) sirve como caso práctico de por qué conviene reportar dispersión.
- Referencia para integración Unity + ONNX Runtime: el flujo Python 3.10.12, `mlagents-envs` 1.1.0, NumPy 1.23.5 y ONNX Runtime 1.17.3 sirve como plantilla de despliegue de políticas ONNX en simulador.
- Experimentos de self-play con currículo: el esquema de cambio de oponente cada 2.000 pasos y de equipo cada 200.000 pasos se puede reutilizar en entornos competitivos con recompensa de grupo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el modelo index y en la model card. La métrica oficial del modelo index es la recompensa media frente al oponente fijo temprano (no verificada en el modelo index):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Reinforcement Learning | ML-Agents-SoccerTwos | Mean reward | 0,91977000 +/- 0,26784500 |

Tabla de evaluación completa del autor (160 partidos por enfrentamiento, 80 como azul y 80 como púrpura):

| Enfrentamiento | Partidos | Victorias | Empates | Derrotas | Recompensa media | SD poblacional | Media menos SD |
|---|---:|---:|---:|---:|---:|---:|---:|
| Seleccionado vs temprano | 160 | 157 | 0 | 3 | 0,9198 | 0,2678 | 0,6519 |
| Seleccionado vs medio | 160 | 127 | 0 | 33 | 0,5494 | 0,7902 | -0,2408 |
| Seleccionado vs aleatorio | 160 | 158 | 0 | 2 | 0,9358 | 0,2202 | 0,7157 |
| Temprano vs aleatorio | 160 | 32 | 97 | 31 | -0,0791 | 0,5164 | -0,5955 |

El equipo seleccionado ganó el 98,1 % de los partidos frente al oponente temprano y el 79,4 % frente al checkpoint medio. En el segundo emparejamiento la desviación estándar supera a la media, de modo que la puntuación de curso (media menos SD) es negativa pese al balance positivo. Todos los resultados provienen de simulaciones locales y dependen del oponente; el autor indica que no dispone de rating online.

## Requisitos de hardware

- VRAM estimada: no disponible; no se publican tamaños de capa ni número de parámetros. Es una política discreta pequeña de ML-Agent, orientada a ejecución en CPU.
- GPU recomendadas: no aplica de forma específica; el entrenamiento declarado se ejecutó con PyTorch 2.5.1 en CPU y la inferencia se plantea con ONNX Runtime.
- Cabe en cualquier GPU de consumo (y en CPU); no se enumeran modelos concretos.
- Opciones de despliegue: ONNX Runtime 1.17.3 con `mlagents-envs` 1.1.0 y el ejecutable `UnityEnvironment.exe` del entorno ML-Agents SoccerTwos; el entrenamiento se lanza con `mlagents-learn`. No se contemplan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La reproducción indica `--time-scale 30`, `--num-envs 4` y ejecución sin gráficos en Windows para `mlagents-learn`.
- Versiones fijadas por el autor: Python 3.10.12, `mlagents-envs` 1.1.0, NumPy 1.23.5, ONNX Runtime 1.17.3.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `wuzhoujin/poca-soccer-twos` | Política MA-POCA + self-play (ONNX) | ML-Agents SoccerTwos 1.1.0 | no disponible | no aplica | 0,9198 de recompensa media vs oponente temprano (160 partidos) | no disponible | Hugging Face, repo de 0,0 GB, 0 descargas |
| Políticas base del curso Deep RL (Unidad 7) | Política RL para SoccerTwos | ML-Agents SoccerTwos | no disponible | no aplica | no disponible | no disponible | Curso de Hugging Face |
| Agentes de referencia de Unity ML-Agents (`SoccerTwos`) | Políticas PPO / MA-POCA | ML-Agents SoccerTwos | no disponible | no aplica | no disponible | no disponible | Registro de ML-Agents 1.1.0 |

No hay en la información disponible resultados comparativos publicados frente a otras políticas de SoccerTwos.

## Limitaciones y advertencias

- Licencia no declarada: no consta permiso de uso comercial ni condiciones de redistribución de los pesos ONNX; no se debe asumir uso libre.
- El rendimiento depende del oponente: frente al checkpoint medio, la recompensa media cae a 0,5494 con SD 0,7902 y media menos SD negativa.
- La métrica del modelo index no está verificada (`verified: false`) y se limita al oponente temprano fijo, no a un rating general.
- No hay rating online ni evaluación contra agentes de terceros; todos los test proceden de simulación local del autor.
- Política estocástica y física del simulador: ejecuciones independientes pueden divergir, por lo que la reproducibilidad exacta no está garantizada.
- Dependencia fuerte del entorno: requiere ML-Agents 1.1.0, el paquete Windows `Startup.zip` del entorno SoccerTwos y las versiones de librerías fijadas; el ejecutable debe obtenerse aparte del registro de Unity.
- Sin multilingüismo ni capacidades de texto: no es adecuado para tareas de generación de lenguaje, visión o atención al cliente.
- Repositorio sin descargas ni likes y creado el 2026-12-27, por lo que no hay validación de terceros sobre los resultados.
- Sesgos conocidos del entrenamiento (por ejemplo, explotación de la política frente al oponente temprano) no se han analizado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/wuzhoujin/poca-soccer-twos
- Curso Deep RL, Unidad 7 (hands-on): https://huggingface.co/learn/deep-rl-course/en/unit7/hands-on
- Aviso de mantenimiento del curso: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
- Registro de entornos ML-Agents 1.1.0 (manifest): https://storage.googleapis.com/mlagents-test-environments/1.1.0/manifest.yaml
- Paquete Windows del entorno: https://storage.googleapis.com/mlagents-test-environments/1.1.0/windows/Startup.zip
- Archivos citados en el repositorio: `SoccerTwos.onnx`, `SoccerTwos.yaml`, `evaluate.py`, `evaluation.json`, `reference/early.onnx`, `reference/mid.onnx`
