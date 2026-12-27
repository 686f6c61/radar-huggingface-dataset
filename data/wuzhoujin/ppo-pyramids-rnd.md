# wuzhoujin/ppo-pyramids-rnd

## Resumen

`ppo-pyramids-rnd` es una política de aprendizaje por refuerzo entrenada por el usuario wuzhoujin con Unity ML-Agents 1.1.0 sobre el entorno Pyramids del registro oficial de entornos de Unity. El agente utiliza PPO (Proximal Policy Optimization) combinado con RND (Random Network Distillation) para exploración intrínseca, y se distribuye como un archivo ONNX exportado sin modificar, listo para su carga en el simulador.

El modelo resuelve una tarea de control discreto en un entorno 3D: recibe como entrada tres sensores de raycast y un vector de cuatro componentes, y selecciona una de cinco acciones discretas. El entrenamiento se realizó con cuatro procesos Unity en paralelo y un millón de pasos, inicializado con la semilla 252.

Su relevancia es limitada pero concreta: sirve como referencia reproducible de una configuración PPO + RND sobre un entorno estándar de ML-Agents, con scripts de evaluación y semillas documentadas. No es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de experimentación en un simulador concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO (red neuronal entrenada con Unity ML-Agents 1.1.0) con RND para recompensa intrínseca |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de refuerzo con observaciones por paso: 3 sensores de raycast + vector de 4 componentes) |
| Tipos de cuantizacion | No disponible; el artefacto es un ONNX sin cuantizar |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`, exportación estándar de ML-Agents) |

## Arquitectura y entrenamiento

La política sigue el esquema estándar de ML-Agents para agentes con observaciones vectoriales: una red que procesa tres sensores de raycast y un vector de cuatro componentes, con una cabeza estocástica sobre cinco acciones discretas. El algoritmo de optimización es PPO, y se añade Random Network Distillation como mecanismo de exploración basado en novedad. La configuración de entrenamiento está en el archivo `PyramidsRND.yaml` incluido en el repositorio.

El entrenamiento se llevó a cabo con Unity ML-Agents 1.1.0 sobre el entorno Pyramids del registro oficial, usando cuatro procesos Unity en paralelo que recolectaron un total de un millón de pasos. La semilla de inicialización fue 252. El autor comparó diez políticas ONNX sobre dos semillas de validación (50001 y 50002), tomando el primer episodio de cada uno de los 16 agentes iniciales; la mejor media de validación (1,6598) correspondió al modelo en el paso 999.984.

## Capacidades

- Control de agente en el simulador Pyramids de ML-Agents mediante observaciones de raycast y vectoriales.
- Selección de acciones discretas (cinco opciones) con cabeza estocástica.
- Exploración basada en novedad gracias a la recompensa intrínseca de RND.
- Exportación a ONNX para inferencia con ONNX Runtime.
- Evaluación reproducible mediante el script `evaluate.py` y el archivo `evaluation.json` con retornos por episodio y semillas.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes de texto ni razonamiento multi-paso fuera del bucle del simulador.

## Casos de uso

- Reproducción de experimentos PPO + RND: el repositorio incluye configuración (`PyramidsRND.yaml`), política ONNX y script de evaluación, lo que permite replicar el entrenamiento y la evaluación en el entorno oficial.
- Línea base en investigación de exploración intrínseca: sirve como referencia con semillas y métricas documentadas para comparar variantes de RND frente a PPO puro en Pyramids.
- Docencia en aprendizaje por refuerzo profundo: encaja en el marco del curso Deep RL de Hugging Face (Unidad 5), que el autor cita como origen del experimento.
- Pruebas de integración de ML-Agents con ONNX Runtime: permite validar pipelines de carga de políticas exportadas con versiones concretas (Python 3.10.12, mlagents-envs 1.1.0, NumPy 1.23.5, ONNX Runtime 1.17.3).
- Evaluación de robustez entre semillas: el diseño con semillas de validación y test separadas permite estudiar la varianza de retornos en un entorno de control discreto.
- Referencia para pipelines de CI en simulación: puede integrarse como caso de prueba de que un entorno Unity headless arranca y produce episodios completos (64 de 64 terminaron antes del timeout en la evaluación publicada).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | ML-Agents-Pyramids | Mean reward | 1,71337502 +/- 0,18082367 |

Detalle de la evaluación local publicada:

| Episodios | Retorno medio | Desviacion poblacional | Media menos SD |
|---:|---:|---:|---:|
| 64 | 1,7134 | 0,1808 | 1,5326 |

La evaluación de test usó cuatro semillas nuevas (62000–62003) y el primer episodio de cada agente, incluidos timeouts; los 64 episodios terminaron antes del timeout. El autor señala que la media registrada queda por debajo de la referencia de 1,75 del tutorial y que ejecuciones independientes pueden variar. La mejor media de validación (1,6598) se obtuvo con el modelo en el paso 999.984.

## Requisitos de hardware

- No se especifican requisitos de GPU en la información disponible; el artefacto es una política ONNX pequeña (repositorio de 0,0 GB) y la inferencia se ejecuta con ONNX Runtime.
- Entorno de ejecución documentado: Python 3.10.12, mlagents-envs 1.1.0, NumPy 1.23.5 y ONNX Runtime 1.17.3.
- El entorno requiere la build de Windows del registro oficial (`Startup.zip`), descargada y extraída por separado, con la ruta del ejecutable pasada a `evaluate.py`.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Despliegue: evaluación mediante `evaluate.py` sobre el simulador Unity; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppo-pyramids-rnd | No disponible | No aplica | Mean reward 1,7134 +/- 0,1808 (64 episodios, test local) | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente para el entorno Pyramids de ML-Agents 1.1.0; fuera de ese simulador no tiene utilidad.
- Los resultados son de una evaluación local de una única política entrenada; repeticiones del entrenamiento o cambios de versión del entorno pueden alterar los retornos.
- La media obtenida (1,7134) queda por debajo de la referencia de 1,75 del tutorial citado por el autor.
- La métrica del model-index figura como no verificada (`verified: false`).
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- No hay información sobre sesgos, alucinación o cobertura lingüística porque el artefacto no es un modelo de lenguaje.
- El repositorio tiene un tamaño de 0,0 GB y cero descargas y cero likes, lo que indica ausencia de validación por parte de la comunidad.
- La evaluación publicada depende de una build concreta de Windows del entorno oficial, lo que limita la reproducibilidad en otras plataformas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/wuzhoujin/ppo-pyramids-rnd)
- [Registro oficial de entornos de Unity ML-Agents 1.1.0](https://storage.googleapis.com/mlagents-test-environments/1.1.0/manifest.yaml)
- [Build de Windows del entorno](https://storage.googleapis.com/mlagents-test-environments/1.1.0/windows/Startup.zip)
- [Hugging Face Deep RL Course, Unit 5](https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on)
