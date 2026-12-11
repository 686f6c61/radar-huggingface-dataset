# rohitkalyan619/APPO-doom_health_gathering_supreme

## Resumen

APPO-doom_health_gathering_supreme es una política de aprendizaje por refuerzo entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de disparo en primera persona en el que el agente debe recoger frascos de salud mientras esquiva ataques. Fue entrenada desde inicialización aleatoria por Kay Zheng (bestdive) para la unidad 8, parte II, del curso de Deep RL de Hugging Face, y este repositorio concreto es una copia atribuida publicada por rohitkalyan619 que reutiliza los pesos originales sin reentrenarlos.

No es un modelo de lenguaje: es un checkpoint de una política neuronal que mapea observaciones visuales del juego a acciones discretas. Se distribuye con la librería Sample Factory 2.1.1 y está pensado para reproducir el entrenamiento y la evaluación del ejercicio del curso, no para uso general. El autor declara una recompensa media de 11,7878 con desviación típica de 5,5783 sobre 100 episodios deterministas, aunque estas cifras proceden del autor original y no han sido reproducidas de forma independiente para esta copia.

El interés práctico es acotado: sirve como referencia de un pipeline completo de RL (registro del entorno, entrenamiento en una GPU T4 gratuita de Colab, evaluación determinista y publicación de artefactos) y como ejemplo de atribución correcta de pesos preentrenados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal convolucional de política (APPO, Sample Factory); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint de Sample Factory (directorio `checkpoint_p0/`); no disponible el formato exacto de serialización |
| Entorno | ViZDoom `doom_health_gathering_supreme` |
| Algoritmo | APPO |
| Librería | sample-factory 2.1.1 |
| Frames de entrenamiento | 4.005.888 |
| Semilla de entrenamiento | 42 |
| Hardware de entrenamiento | Colab T4 (gratuita) |

## Arquitectura y entrenamiento

La política se entrena con APPO, un algoritmo actor-critic asíncrono que combina PPO con workers de entorno desacoplados y una cola de políticas para desincronizar la generación de muestras del cálculo de gradientes. La entrada son fotogramas del entorno ViZDoom, procesados por una red convolucional cuya configuración exacta (número de capas, canales, tamaño del estado latente) no se detalla en la información disponible. La salida es una distribución sobre el espacio de acciones discreto del escenario.

El entrenamiento partió de inicialización aleatoria, sin copiar ninguna política preentrenada, con semilla 42 y 4.005.888 frames de entorno, ejecutado en una GPU T4 de Colab. No se documentan fases de RLHF ni ajuste supervisado, algo esperable en RL clásico. La evaluación se realizó sobre 100 episodios completos en un entorno con semilla independiente (100001), acciones deterministas y el último checkpoint final, registrando cada retorno en `evaluation.json` y el checkpoint cargado en `doom-evaluation.log`. El autor subraya que las métricas reportadas son los retornos verdaderos del objetivo, no la recompensa conformada (shaped) usada durante el entrenamiento.

## Capacidades

- Control de un agente en el entorno `doom_health_gathering_supreme`: navegar, recoger frascos de salud y esquivar proyectiles.
- Toma de decisiones a partir de observaciones visuales del juego (píxeles), sin entrada textual.
- Política determinista en evaluación, reproducible con semilla fija.
- Entrenamiento reproducible desde cero mediante `train_doom.py` y evaluación con `evaluate_doom.py`.
- Integración con Sample Factory 2.1.1 y ViZDoom 1.2.4.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de un ejercicio docente de RL: ejecutar `evaluate_doom.py` con el checkpoint en `checkpoint_p0/` para verificar la recompensa media declarada en un entorno con semilla controlada.
- Referencia de pipeline completo: usar los scripts incluidos como plantilla para registrar entornos de ViZDoom, lanzar APPO y publicar artefactos con atribución correcta.
- Estudio de atribución de pesos: ejemplo de cómo documentar la reutilización de un checkpoint ajeno (revisión concreta, licencia y autoría) en un repositorio derivado.
- Comparación de algoritmos de RL: emplear este checkpoint como línea base APPO frente a PPO u otros algoritmos sobre el mismo escenario.
- Docencia de evaluación determinista: ilustrar la diferencia entre recompensa conformada de entrenamiento y retorno verdadero del objetivo en la evaluación final.
- Pruebas de infraestructura de RL: validar entornos de ejecución (Sample Factory, ViZDoom, versiones de PyTorch y NumPy) antes de escalar a experimentos mayores.
- Análisis de robustez: evaluar la varianza del retorno (desviación típica de 5,5783) para estudiar la estabilidad de la política entre episodios.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo original en el model-index y la model card; no verificados de forma independiente para esta copia.

| Metrica | Valor |
|---|---|
| Tarea | reinforcement-learning |
| Dataset/entorno | doom_health_gathering_supreme |
| Recompensa media (mean_reward) | 11,7878 |
| Desviación típica | 5,5783 |
| Episodios de evaluación | 100 |
| Semilla de evaluación | 100001 |
| Acciones | deterministas |
| Puntuación del curso | 6,2095 (mínimo exigido: 5) |
| Verificado | no |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y el tipo de política convolucional, es previsible que quepa en cualquier GPU consumer, aunque no se confirma con datos.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una T4 de Colab.
- GPU consumer: probablemente compatible con GTX/RTX de gama media, sin cifras confirmadas.
- Despliegue: Sample Factory 2.1.1 como librería principal; requiere ViZDoom 1.2.4, Python 3.10.12, PyTorch 2.2.2, NumPy < 2 y setuptools < 81.
- Latencia y throughput: no disponibles.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APPO-doom_health_gathering_supreme (esta copia) | doom_health_gathering_supreme | APPO | 11,7878 ± 5,5783 | MIT | Hugging Face |
| bestdive/APPO-doom_health_gathering_supreme (original) | doom_health_gathering_supreme | APPO | 11,7878 ± 5,5783 | MIT | Hugging Face |
| Otras políticas del curso Deep RL Unit 8 | doom_health_gathering_supreme | APPO/PPO | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al operar solo en un entorno simulado, los sesgos relevantes serían los del propio escenario de ViZDoom.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede comportarse de forma subóptima fuera de la distribución de estados vista en entrenamiento.
- Limitación de dominio: el modelo está restringido al entorno `doom_health_gathering_supreme` y no es evidencia de competencia general; el propio autor lo indica.
- Idiomas y contexto: no aplica; no procesa texto ni mantiene contexto conversacional.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright y atribución.
- Autoría: rohitkalyan619 no entrenó estos pesos; son una copia de bestdive en la revisión `448c9e86b71a0f89ecf136bd961d80a33f0eb438`. La aceptación técnica por un servicio de certificación no garantiza por sí sola que la reutilización satisfaga los requisitos de autoría de un curso.
- Reproducibilidad: las estadísticas son declaradas por el autor original y no se han reproducido de forma independiente para esta copia, salvo donde se indique una evaluación local explícita.
- Dependencias frágiles: requiere versiones concretas (sample-factory 2.1.1, vizdoom 1.2.4, torch 2.2.2, numpy < 2, setuptools < 81) y rutas de trabajo específicas (`/content/doom-results/Kay-Doom`, `checkpoint_p0/`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rohitkalyan619/APPO-doom_health_gathering_supreme
- Modelo original: https://huggingface.co/bestdive/APPO-doom_health_gathering_supreme
- Curso Deep RL de Hugging Face (unidad 8, parte II): https://huggingface.co/learn/deep-rl-course
- Librería Sample Factory: https://github.com/alex-petrenko/sample-factory
- ViZDoom: https://github.com/Farama-Foundation/ViZDoom
