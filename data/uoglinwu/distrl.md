# UoGLinWU/DistRL

## Resumen
DistRL es un repositorio de datos experimentales vinculado al articulo "What Makes Distributional RL Work? Disentangling Representation, Loss, and Bellman Backup". No se trata de un modelo de lenguaje generativo, sino de un conjunto de resultados, configuraciones, registros y checkpoints de politicas de control continuo entrenadas con algoritmos de reinforcement learning (TD3, SAC y SuperMimic). Lo publica el usuario UoGLinWU (codigo en github.com/wulin97/DistRL).

El repositorio cubre tareas de DeepMind Control Suite (DMC), HumanoidBench y seguimiento de movimiento del robot humanoide Unitree G1, con 5 semillas por configuracion en la mayoria de experimentos y 30 semillas de evaluacion para las curvas de retorno final de TD3. Su relevancia actual es de reproducibilidad: permite descargar pesos y datos intermedios para atribuir el efecto de la representacion, la funcion de perdida y el backup de Bellman en RL distribucional.

El tamano del repositorio es de 27,1 GB, lo que corresponde a checkpoints y registros de cientos de ejecuciones, no a un unico juego de pesos de un transformer con contexto de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas y criticos para control continuo con TD3, SAC y SuperMimic (sin arquitectura de lenguaje indicada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: estado y observacion de tarea, no ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de los agentes; formato concreto no disponible |

## Arquitectura y entrenamiento
DistRL agrupa experimentos de RL profundo para control continuo. Los agentes principales son TD3, evaluado en 6 tareas de DMC y 6 de HumanoidBench, y SAC, evaluado en 2 tareas de DMC y 2 de HumanoidBench con cuatro metodos de critico y cinco semillas por tarea. Tambien incluye SuperMimic sobre seguimiento de G1 con dos horizontes, perdidas MSE y MeanCE y cinco semillas. El estudio principal de TD3 abarca atribucion de componentes, controles de perdida, enrutamiento de gradientes, efectos de optimizador, escalado, robustez y ramificacion de checkpoints.

Segun la model card, los presupuestos de TD3 y SAC se cuentan en pasos vectorizados, y las curvas de entrenamiento usan 10 episodios de evaluacion por punto. No se proporciona el numero de semillas totales, el tamano de red, la composicion del conjunto de datos ni la arquitectura exacta de los criticos distribucionales en la informacion disponible.

## Capacidades
- Entrenamiento y evaluacion de agentes TD3 y SAC en control continuo (DMC y HumanoidBench).
- Seguimiento de movimiento con SuperMimic para el robot humanoide G1.
- Comparacion controlada de componentes de RL distribucional: representacion, funcion de perdida y backup de Bellman.
- Reproduccion de figuras y tablas del articulo mediante scripts de descarga y datos de analisis.
- Ramificacion de checkpoints y analisis de robustez y escalado.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento multilingue.

## Casos de uso
- Reproduccion de resultados del articulo: descargar un experimento concreto (por ejemplo `--algorithm td3 --suite dmc --task humanoid_walk --study main --weights`) para validar las cifras publicadas.
- Estudio de ablaciones de RL distribucional: comparar los metodos de critico y perdidas registrados para aislar que componente explica la mejora.
- Punto de partida para nuevas investigaciones en control continuo: reutilizar configuraciones, registros y checkpoints como linea base en DMC y HumanoidBench.
- Aprendizaje por imitacion robótica: usar los checkpoints de SuperMimic sobre G1 para tareas de tracking de movimiento con distintos horizontes.
- Analisis de robustez y escalado: emplear las ramificaciones de checkpoints de TD3 para estudiar sensibilidad a hiperparametros y presupuestos.
- Docencia e investigacion academica: material reproducible con indexado por agente, benchmark, tarea y experimento para cursos de RL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los retornos finales de TD3 usan 30 semillas de reinicio por modelo y 10 episodios de evaluacion por punto en las curvas, pero no incluye las cifras de retorno ni una tabla de resultados comparativos.

## Requisitos de hardware
- Tamano del repositorio completo: 27,1 GB; el espacio en disco debe planificarse en consecuencia si se descargan todos los experimentos.
- VRAM para inferencia: no disponible; depende de la arquitectura de la politica, que no se detalla.
- GPU recomendadas: no disponible; los entrenamientos de control continuo suelen ejecutarse en GPU de consumo o de centro de datos, pero no hay datos especificos en la informacion proporcionada.
- Modelos de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | DistRL | Alternativas de RL continuo | Alternativas de modelos generativos |
|---|---|---|---|
| Tipo | Repositorio de datos y checkpoints de RL | Bibliotecas de algoritmos RL (p. ej. Stable-Baselines3) | Modelos de lenguaje (no comparables) |
| Parametros | No disponible | No disponible en la informacion | No aplica |
| Contexto | No aplica | No aplica | No aplica |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Hugging Face y GitHub | No disponible | No disponible |

No disponible una comparativa cuantitativa con alternativas concretas, al no existir datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo generativo ni un modelo de lenguaje: no debe evaluarse con metricas de texto, benchmarks de MMLU, HumanEval o GSM8K.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de reutilizar checkpoints o datos en produccion.
- Idiomas y contexto no aplicables; las tareas se limitan a DMC, HumanoidBench y seguimiento de G1.
- Entorno de ejecucion y dependencias no detallados; la reproduccion depende del repositorio de GitHub y de versiones concretas de simuladores.
- Posible sesgo de seleccion de tareas y semillas: las conclusiones se basan en un conjunto acotado de 6+6+2+2 tareas y 5 semillas por configuracion.
- El tamano de 27,1 GB y los checkpoints pueden no ser compatibles con flujos de despliegue en inferencia estandar; se requiere preparacion especifica.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/UoGLinWU/DistRL
- Codigo en GitHub: https://github.com/wulin97/DistRL
- Guia de reproduccion: https://github.com/wulin97/DistRL/blob/main/docs/REPRODUCING.md
- Subdirectorio TD3: https://huggingface.co/UoGLinWU/DistRL/blob/main/td3/README.md
- Subdirectorio SAC: https://huggingface.co/UoGLinWU/DistRL/blob/main/sac/README.md
- SuperMimic G1 tracking: https://huggingface.co/UoGLinWU/DistRL/tree/main/supermimic/g1_tracking
- Datos de analisis: https://huggingface.co/UoGLinWU/DistRL/blob/main/td3/analysis/README.md
- Indice de experimentos: https://huggingface.co/UoGLinWU/DistRL/blob/main/catalog.csv
- Sumas de comprobacion: https://huggingface.co/UoGLinWU/DistRL/blob/main/checksums.sha256
