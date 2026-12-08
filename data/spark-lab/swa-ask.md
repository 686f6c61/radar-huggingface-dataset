# SPARK-LAB/SWA-ASK

## Resumen

SWA-ASK es un framework de aprendizaje por refuerzo (RL) para el mantenimiento autónomo de estación (station-keeping) de satélites en órbita terrestre baja (LEO), desarrollado por SPARK-LAB. A pesar de estar alojado en Hugging Face bajo la etiqueta de modelo, no se trata de un modelo de lenguaje: es el repositorio de código oficial del artículo "Learning to Dance in the Storm: Space Weather-aware Autonomous Station-keeping of LEO Satellites", que entrena agentes mediante el algoritmo SAC (Soft Actor-Critic) de Stable-Baselines3 para corregir desviaciones orbitales en condiciones variables de clima espacial.

El sistema se apoya en OrbitZoo como backend de astrodinámica (Orekit, JRE y el modelo atmosférico NRLMSISE-00) y está optimizado para órbitas LEO a 350 km de altitud. Incorpora cuatro modos de observación del clima espacial (Baseline, Ap, F10.7 y densidad) y un mecanismo de conmutación de fechas que rota entre distintos eventos de clima espacial durante el entrenamiento para mejorar la generalización del agente.

Su relevancia radica en el enfoque de integrar explícitamente variables de clima espacial en el bucle de control RL, un problema poco explorado en la literatura de astrodinámica aplicada. No obstante, la información disponible es muy limitada: no hay pipeline declarado, ni licencia, ni idiomas, ni métricas de rendimiento publicadas en la model card más allá de la descripción de la infraestructura de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente RL SAC (Soft Actor-Critic) con política MLP, sobre entorno Gymnasium y simulador OrbitZoo (Orekit + NRLMSISE-00) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.zip` de Stable-Baselines3 (sb3_herrera_hybrid_sac_*) |

## Arquitectura y entrenamiento

SWA-ASK no es una red neuronal generativa sino un agente de control entrenado con RL. La política es una MLP gestionada por Stable-Baselines3 con el algoritmo SAC, que opera sobre un entorno de simulación construido con OrbitZoo. Este entorno modela la dinámica orbital mediante Orekit (con bindings de Python y JRE) y calcula la densidad atmosférica con NRLMSISE-00 en configuración Switch 9, lo que permite simular el arrastre atmosférico dependiente del clima espacial a 350 km de altitud.

El entrenamiento se organiza en cuatro modos de observación del clima espacial: Baseline (sin observación de clima espacial), Ap (índice geomagnético), F10.7 (flujo solar) y densidad. El script `train_all_modes.sh` permite entrenar los cuatro modos en lote, con configuraciones por defecto de 5 000 000 de pasos y 6 entornos paralelos. Un mecanismo de conmutación de fechas rota entre distintos eventos de clima espacial durante entrenamiento y evaluación, con el objetivo de generalizar el agente a condiciones variables. El entrenamiento produce checkpoints cada 2000 pasos y registros de TensorBoard.

## Capacidades

- Control autónomo de station-keeping orbital en LEO a 350 km mediante comandos de empuje y ciclo de encendido (thrust command y burn ratio).
- Observación multimodal del clima espacial en cuatro modos: Baseline, Ap, F10.7 y densidad atmosférica.
- Generalización mediante conmutación de fechas de eventos de clima espacial durante entrenamiento y evaluación.
- Evaluación con métricas orbitales: desviación del semieje mayor (da), RMSE, tasa de consumo de combustible, elementos orbitales (a, e, i, pa, raan), densidad atmosférica, combustible restante y parámetros de clima espacial por paso de simulación.
- Exportación de resultados en JSON (resumen) y CSV (métricas por episodio y por paso).
- Reanudación de entrenamiento desde checkpoints (`--resume-from`).
- No dispone de tool calling, capacidades de agente conversacional, multilingüismo ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Diseño de políticas de control orbital para satélites LEO a 350 km: el agente SAC aprende a corregir la desviación del semieje mayor (da) aplicando empujes, útil como punto de partida para misiones de bajo arrastre atmosférico.
- Estudio comparativo de la influencia del clima espacial en el control orbital: los cuatro modos de observación permiten cuantificar cuánto mejora el rendimiento al incluir índices Ap, F10.7 o densidad frente al modo Baseline.
- Evaluación de robustez ante eventos geomagnéticos: el mecanismo de conmutación de fechas permite probar el agente sobre episodios correspondientes a distintos eventos de clima espacial y medir la varianza de métricas entre fechas.
- Investigación en astrodinámica aplicada con RL: el repositorio sirve como base reproducible (OrbitZoo + Orekit + NRLMSISE-00) para experimentar con algoritmos SAC y variantes de observación.
- Análisis de compromiso combustible-precisión: las métricas de consumo de combustible y desviación orbital permiten trazar curvas de Pareto entre precisión de estación y gasto de propelente.
- Docencia y formación en control orbital: el pipeline de entrenamiento y evaluación con TensorBoard y CSV por paso facilita la inspección detallada de trayectorias y decisiones del agente.
- Prototipado de operaciones autónomas en tierra: el agente puede integrarse en simulaciones de operaciones de misión para generar políticas de referencia antes de validación en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la infraestructura de evaluación (da, RMSE, tasa de consumo de combustible, métricas por episodio y por paso) pero no incluye cifras numéricas de rendimiento ni comparaciones con otros agentes o políticas de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una política MLP de RL (no un modelo de lenguaje), los requisitos de memoria son muy inferiores a los de un LLM; no se especifican cifras.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento usa PyTorch vía Stable-Baselines3 y puede ejecutarse en CPU o GPU, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por la naturaleza de la política MLP, es plausible que quepa en GPU de consumo, pero no hay dato publicado.
- Opciones de despliegue: Stable-Baselines3 (carga de checkpoints `.zip`), Gymnasium para el entorno, TensorBoard para visualización. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del coste de simulación de OrbitZoo/Orekit, no del agente.
- Requisitos de entorno: Python ≥ 3.10, JRE, bindings de Orekit, datos de NRLMSISE-00 y PyTorch (requeridos por OrbitZoo), más `stable-baselines3`, `gymnasium`, `tensorboard` y `tqdm`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros frameworks de RL para control orbital ni con políticas de station-keeping alternativas (por ejemplo, controladores LQR, MPC u otros agentes RL). Tampoco se ofrecen métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite generación de texto, código, visión ni tool calling; la etiqueta de "modelo" en Hugging Face resulta engañosa para ese uso.
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribución de los checkpoints o del código sin consultar al autor.
- Idiomas no declarados: irrelevante para su función, pero ausente en la ficha.
- Dependencia fuerte de OrbitZoo, Orekit, JRE y datos de NRLMSISE-00: la reproducibilidad exige instalar y configurar todo ese stack antes de usar SWA-ASK.
- Ámbito restringido a LEO a 350 km: no se documenta validez para otras altitudes, inclinaciones o regímenes orbitales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a líneas base, lo que impide evaluar su eficacia real.
- Riesgo de sobreajuste a las fechas de eventos de clima espacial incluidas en `date_config_eval.txt`: la generalización a eventos no vistos no está cuantificada.
- Sin descargas ni likes: el repositorio no tiene validación comunitaria; conviene tratar los resultados con cautela hasta replicarlos.
- La model card está truncada en la información disponible (la tabla de configuración se corta), por lo que pueden faltar parámetros relevantes del entorno y del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SPARK-LAB/SWA-ASK
- Repositorio de código (referenciado en la model card): https://github.com/smart-orbit/swa-ask
- OrbitZoo (backend de astrodinámica): https://github.com/orbitzoo/orbit_zoo
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Artículo: "Learning to Dance in the Storm: Space Weather-aware Autonomous Station-keeping of LEO Satellites" (sin enlace directo disponible en la información proporcionada)
