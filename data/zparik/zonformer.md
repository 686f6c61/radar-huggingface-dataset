# zParik/zonformer

## Resumen

ZonFormer es un modelo de aprendizaje por refuerzo (reinforcement learning) diseñado para la planificación de trabajos (job scheduling) en clústeres de computación de altas prestaciones (HPC). Lo desarrolla el equipo formado por Parikshieth Harish, Suhani Bhateja y Arun Pandian J, y se publica bajo licencia MIT en el repositorio de Hugging Face `zParik/zonformer`. El modelo resuelve el problema de decidir qué trabajo en cola debe arrancar a continuación en un clúster de tipo batch, maximizando métricas como el bounded slowdown y minimizando el tiempo de inactividad de los núcleos.

La arquitectura es un transformer de tipo pointer sobre los 128 trabajos en cola más planificables, con una atención entre trabajos que incorpora un sesgo relacional que marca qué pares de trabajos caben simultáneamente en los núcleos libres. Se entrenó exclusivamente sobre cargas de trabajo simuladas y se evaluó sobre 17 trazas reales del Parallel Workloads Archive, sin que ninguna de ellas participara en el entrenamiento. El repositorio incluye el código del simulador, las políticas entrenadas (35 políticas ZonFormer en el estudio de semillas) y los resultados por traza.

El modelo es relevante porque demuestra que es posible aprender políticas de planificación de clústeres a partir de simulación que igualan o superan a planificadores clásicos como F1-BF o EASY en términos de bounded slowdown, con una arquitectura relacional ligera y un proceso de entrenamiento reproducible. La ficha se basa en la información disponible en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo pointer con atención relacional entre trabajos (job-to-job attention con sesgo de compatibilidad de núcleos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 trabajos en cola (ventana de planificación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de RL, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | pesos de stable-baselines3 (no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

ZonFormer es una política de aprendizaje por refuerzo implementada sobre stable-baselines3 y sb3-contrib (Maskable PPO). La arquitectura es un transformer de tipo pointer que opera sobre los 128 trabajos en cola más planificables; la atención entre trabajos incorpora un sesgo relacional que codifica qué pares de trabajos caben juntos en los núcleos libres. El entorno es un simulador de eventos discretos con topologías de máquina configurables, observación en versiones 2 y 3, y máscara de acciones.

El entrenamiento combina aprendizaje por imitación y refuerzo. ZF-BC se obtiene por clonación de comportamiento (behaviour cloning) de la política F1-PC-BF; ZF-PD mediante destilación de cartera de seis profesores; ZF-RL y ZF-RL cold mediante PPO anclado (anchored PPO) con crítico caliente y frío respectivamente. Los datos de entrenamiento son exclusivamente simulados: se ajustó un generador de cargas de trabajo a diez trazas de ajuste y se generaron episodios supervisados con etiquetas de profesor. La evaluación se realiza sobre 17 trazas del Parallel Workloads Archive reproducidas en el simulador, sin que ninguna entre en entrenamiento, etiquetas o recompensa.

## Capacidades

- Planificación de trabajos en clústeres batch: selecciona el siguiente trabajo a arrancar entre los 128 más planificables de la cola.
- Razonamiento relacional sobre pares de trabajos: la atención con sesgo de compatibilidad permite decidir qué trabajos caben simultáneamente en los núcleos libres.
- Aprendizaje por imitación (behaviour cloning) y por refuerzo (PPO anclado) sobre entornos simulados.
- Soporte de máscara de acciones (action masking) mediante Maskable PPO para restringir acciones ilegales.
- Evaluación con guardia de envejecimiento (aging guard) para evitar inanición de trabajos.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: es un modelo de RL para scheduling, no un modelo de lenguaje.

## Casos de uso

- Planificación de colas en clústeres HPC: el modelo decide el orden de arranque de trabajos en un clúster batch, sustituyendo o complementando planificadores como EASY o F1-BF, con métricas de bounded slowdown cercanas a las de F1-BF en las 17 trazas evaluadas.
- Investigación en scheduling con RL: el repositorio incluye simulador, entorno Gymnasium, generador de cargas y scripts de entrenamiento, lo que permite reproducir y extender los experimentos.
- Comparación de políticas clásicas y aprendidas: los CSV de resultados permiten contrastar FCFS, SJF, EASY, F1, F1-BF, F1-PC-BF y políticas aprendidas sobre las mismas trazas.
- Destilación de políticas de planificación: el pipeline de clonación de comportamiento y destilación de cartera permite entrenar políticas ligeras a partir de profesores clásicos o aprendidos.
- Estudio de robustez entre semillas: los resultados por semilla (10 semillas para ZF-BC, ZF-RL y ZF-RL cold; 5 para ZF-PD) permiten analizar la varianza del entrenamiento por RL en scheduling.
- Evaluación con guardia de envejecimiento: el script `stage_ag.py` prepara políticas con un mecanismo que evita que trabajos queden indefinidamente en cola, útil en despliegues reales.

## Benchmarks y rendimiento

La puntuación es la media geométrica, sobre las 17 trazas, del bounded slowdown medio de una política dividido por el de F1-BF (menor es mejor). Una semilla se considera cercana si su ratio es como máximo 1,15.

| Política | Semillas | Ratio medio | Rango entre semillas | Semillas cercanas |
|---|---|---|---|---|
| ZF-BC (behaviour cloning de F1-PC-BF) | 10 | 1,089 | 1,055 a 1,121 | 10 de 10 |
| ZF-PD (destilación de cartera de seis profesores) | 5 | 1,181 | 1,023 a 1,402 | 3 de 5 |
| ZF-RL (PPO anclado, crítico caliente) | 10 | 1,908 | 1,027 a 4,117 | 5 de 10 |
| ZF-RL cold (PPO anclado, crítico frío) | 10 | 3,480 | 1,018 a 20,057 | 8 de 10 |
| Agente estilo DeepRM | 3 | 5,647 | 3,842 a 8,631 | 0 de 3 |
| Agente estilo RLScheduler | 3 | 8,840 | 8,391 a 9,137 | 0 de 3 |
| Nulo estructurado | 10 | 1,187 | 1,133 a 1,249 | 2 de 10 |
| Control sin entrenar (acciones legales aleatorias) | 10 | 11,681 | 11,130 a 12,503 | 0 de 10 |

Planificadores clásicos deterministas sobre las mismas trazas: F1-PC-BF 0,992; F1-BF 1,000; F1 1,328; EASY con tiempos exactos 1,841; EASY 2,649; SJF 3,115; FCFS 17,494.

Las dos semillas fallidas de ZF-PD fallan en una traza, `lanl_o2k`, con bounded slowdown medio de 2.791 y 2.552 frente a 16,75 de F1-BF. La peor semilla de ZF-RL cold dejó el 63% de la capacidad inactiva mientras había trabajos en espera (mediana sobre las 17 trazas). ZF-RL y ZF-RL cold no se separan estadísticamente (Mann-Whitney U exacto = 56, p = 0,68).

## Requisitos de hardware

- La evaluación se ejecuta en CPU y es bit-idéntica entre máquinas con torch 2.11.0, según la model card.
- VRAM estimada para inferencia: no disponible; el repositorio pesa 2,1 GB e incluye 35 políticas del estudio de semillas, 4 previas y 9 comparadores.
- GPU recomendadas: no disponible; el entrenamiento y la evaluación no requieren GPU según la información disponible.
- Cabe en GPU de consumo: no disponible (la evaluación es en CPU).
- Opciones de despliegue: stable-baselines3 y sb3-contrib con Python 3.10 y `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los CSV `seed_sweep/timing_*.csv` contienen tiempos de entrenamiento de cada ejecución del estudio de diez semillas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (ratio vs F1-BF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZonFormer (ZF-BC) | Pointer transformer RL/IL | no disponible | 128 trabajos | 1,089 (media, 10 semillas) | MIT | Hugging Face |
| Agente estilo DeepRM | RL | no disponible | no disponible | 5,647 (3 semillas) | no disponible | Incluido en el repo como comparador |
| Agente estilo RLScheduler | RL | no disponible | no disponible | 8,840 (3 semillas) | no disponible | Incluido en el repo como comparador |
| F1-BF (planificador clásico) | Heurística | no aplica | no aplica | 1,000 (referencia) | no aplica | Implementado en el repo |

## Limitaciones y advertencias

- El modelo se entrenó solo con cargas simuladas; su comportamiento en producción depende de que la distribución real se parezca a la del generador ajustado a las diez trazas de ajuste.
- Alta varianza entre semillas en las variantes de RL: ZF-RL cold alcanza ratios de hasta 20,057 y ZF-RL hasta 4,117; no se debe desplegar una semilla sin validación previa.
- Las dos semillas fallidas de ZF-PD se degradan gravemente en la traza `lanl_o2k` (bounded slowdown de 2.791 y 2.552 frente a 16,75 de F1-BF).
- La peor semilla de ZF-RL cold dejó el 63% de la capacidad inactiva con trabajos en espera.
- No es un modelo de lenguaje: no soporta tool calling, agentes conversacionales, visión, audio ni capacidades multilingües.
- Los logs de evaluación no se redistribuyen; hay que descargarlos y verificarlos con `scripts/fetch_traces.py` y el manifiesto SHA-256.
- La licencia MIT permite uso comercial, pero la model card no detalla garantías ni condiciones adicionales de despliegue.
- No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, ya que no aplican a este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zParik/zonformer
- Manuscrito de referencia: "ZonFormer: learning cluster scheduling from simulation with a relational pointer transformer" (Parikshieth Harish, Suhani Bhateja, Arun Pandian J), citado en la model card; no se proporciona URL directa.
- Parallel Workloads Archive (origen de las 17 trazas de evaluación): referenciado en la model card; no se proporciona URL directa.
- Documentación de stable-baselines3: referenciada como librería; no se proporciona URL directa.
- Documentación de sb3-contrib (Maskable PPO): referenciada como librería; no se proporciona URL directa.
