# SPARK-LAB/SWA-ASK

## Resumen

SWA-ASK (Space Weather-Aware Autonomous Station-keeping) es un framework de aprendizaje por refuerzo (RL) desarrollado por SPARK-LAB para el mantenimiento autonomo de orbita (station-keeping) de satelites en orbita terrestre baja (LEO). No se trata de un modelo de lenguaje, sino de un agente de control entrenado con el algoritmo SAC de Stable-Baselines3 sobre el simulador astrodinamico OrbitZoo, que integra Orekit y el modelo de atmosfera NRLMSISE-00.

El sistema aborda el problema de mantener la altitud objetivo de un satelite a 350 km en LEO frente a perturbaciones variables de clima espacial (indice Ap, flujo solar F10.7 y densidad atmosferica). Para ello ofrece cuatro modos de observacion de clima espacial (Baseline, Ap, F10.7 y Density) y un mecanismo de conmutacion de fechas que cicla entre distintos eventos de clima espacial durante el entrenamiento y la evaluacion para mejorar la generalizacion.

Su relevancia actual reside en la automatizacion de operaciones de satelites: sustituye heuristicas de control manual por politicas aprendidas que optimizan el consumo de combustible y la desviacion del semieje mayor. El repositorio se publica bajo licencia MIT, con fecha de creacion en diciembre de 2026 y sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de reinforcement learning (algoritmo SAC, Stable-Baselines3) con politica MLP sobre entorno Gymnasium |
| Parametros totales | No disponible (depende de la politica MLP entrenada; no se especifica el numero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el episodio corresponde a un evento de clima espacial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints de Stable-Baselines3 en formato `.zip` (p. ej. `sb3_herrera_hybrid_sac_baseline.zip`) |

## Arquitectura y entrenamiento

SWA-ASK es un framework de RL que entrena agentes mediante el algoritmo SAC (Soft Actor-Critic) de Stable-Baselines3 sobre un entorno Gymnasium construido con OrbitZoo, que a su vez utiliza Orekit (con JRE y bindings Python) y el modelo de densidad atmosferica NRLMSISE-00 en configuracion Switch 9. La politica es un MLP y el entrenamiento se ejecuta con multiples entornos en paralelo (`--n-envs`), con un presupuesto tipico de 5.000.000 de timesteps por modo.

El diseno tecnico destaca por cuatro modos de observacion de clima espacial (Baseline, Ap, F10.7 y Density) y un mecanismo de conmutacion de fechas que rota entre distintos eventos de clima espacial durante entrenamiento y evaluacion para forzar la generalizacion. El entrenamiento guarda checkpoints cada 2000 pasos y registra curvas en TensorBoard. La evaluacion calcula la desviacion del semieje mayor (`da_m`), RMSE, tasa de consumo de combustible y metricas por episodio y por paso. No se detallan en la informacion disponible el numero de tokens (no aplica), la composicion del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de sistema.

## Capacidades

- Control autonomo de station-keeping en orbita LEO a 350 km mediante acciones de empuje (`thrust_cmd`, `burn_ratio`).
- Observacion de clima espacial en cuatro modos: Baseline, Ap, F10.7 y Density.
- Generalizacion entre eventos de clima espacial mediante conmutacion de fechas.
- Evaluacion con metricas de desviacion del semieje mayor, RMSE y consumo de combustible.
- Registro detallado por paso de elementos orbitales, densidad atmosferica, parametros de clima espacial y estado de combustible.
- Integracion con TensorBoard para visualizacion de curvas de entrenamiento.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Operaciones autonomizadas de satelites LEO: el agente mantiene la altitud objetivo a 350 km compensando la variabilidad del clima espacial, reduciendo la dependencia de heuristicas manuales de control.
- Planificacion de maniobras con ahorro de combustible: las metricas de `fuel_kg` y `fuel_remaining_norm` permiten evaluar politicas que minimizan el consumo de propelente durante eventos de alta densidad atmosferica.
- Analisis de sensibilidad al clima espacial: los cuatro modos de observacion permiten comparar el rendimiento del control con y sin informacion de indice Ap, F10.7 o densidad, util para decidir que sensores embarcar.
- Investigacion en astrodinamica aplicada: el framework sirve como banco de pruebas reproducible para comparar algoritmos de RL frente a control clasico en estacionamiento orbital.
- Validacion de generalizacion ante eventos extremos: el mecanismo de conmutacion de fechas permite evaluar el agente sobre episodios correspondientes a distintos eventos de clima espacial.
- Formacion y docencia: el entorno Gymnasium con OrbitZoo y SAC ofrece un caso practico de RL aplicado a un dominio fisico con simulacion realista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las metricas que el framework calcula (desviacion del semieje mayor, RMSE, tasa de consumo de combustible) y la estructura de los ficheros de evaluacion (`eval_summary_<mode>.json`, `episode_metrics_<mode>.csv`, `step_metrics_<mode>.csv`), pero no incluye valores numericos de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una politica MLP pequena, la inferencia es ligera, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible. El entrenamiento con SAC y multiples entornos paralelos se beneficia de GPU, pero no se indican modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado que la politica es un MLP y el cuello de botella es la simulacion astrodinamica; no obstante, no se confirma en la informacion disponible.
- Opciones de despliegue: inferencia mediante Stable-Baselines3 (carga de checkpoints `.zip`) sobre el entorno OrbitZoo/Gymnasium; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput estimados: no disponible. La evaluacion se ejecuta con `--episodes 60` y multiples entornos, pero no se publican cifras de latencia.
- Requisitos de entorno: Python >= 3.10, Java Runtime Environment (JRE), Orekit Python bindings, ficheros de datos NRLMSISE-00 y PyTorch (requerido por OrbitZoo).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (agentes RL para station-keeping orbital) ni datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente al no ser un modelo de lenguaje, si bien una politica RL puede generalizar mal fuera de la distribucion de fechas y condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el alcance se limita a orbita LEO a 350 km y a los cuatro modos de observacion definidos.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el framework depende de OrbitZoo, Orekit, JRE y datos NRLMSISE-00, lo que complica el despliegue; no se publican pesos preentrenados verificados ni resultados de benchmarks; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta; el identificador de Hugging Face (`SPARK-LAB/SWA-ASK`) corresponde a un repositorio de codigo y no a un modelo de pesos en formato safetensors o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/SPARK-LAB/SWA-ASK
- Repositorio de codigo (segun la model card): https://github.com/smart-orbit/swa-ask
- OrbitZoo (backend de simulacion astrodinamica): https://github.com/orbitzoo/orbit_zoo
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Guia de instalacion de OrbitZoo: https://github.com/orbitzoo/orbit_zoo#readme
