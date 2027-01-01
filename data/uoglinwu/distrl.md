# UoGLinWU/DistRL

## Resumen

DistRL no es un modelo de lenguaje, sino un repositorio de datos experimentales de aprendizaje por refuerzo (RL) publicado por el usuario UoGLinWU. Contiene resultados, configuraciones, registros y checkpoints de agentes de control continuo entrenados con TD3, SAC y SuperMimic, que documentan el trabajo "Disentangling the Mechanisms of Distributional RL: Representation, Loss, and Bellman Backup".

El repositorio ocupa 29,7 GB y se organiza por agente, benchmark y tarea. Incluye 6 tareas de DeepMind Control (DMC) y 6 de HumanoidBench para TD3, 2 tareas de DMC y 2 de HumanoidBench para SAC, y una tarea de seguimiento (tracking) del robot G1 para SuperMimic, con 5 semillas por configuración.

Su relevancia es academica y experimental: facilita la reproducción de los resultados del estudio de RL distribuido y el analisis de mecanismos de representacion, funcion de perdida y respaldo de Bellman. No es un modelo base desplegable para inferencia de lenguaje, vision ni tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de experimentos de RL (agentes TD3, SAC y SuperMimic con politicas y criticos basados en redes neuronales; detalles no disponibles) |
| Parametros totales | No disponible (depende de cada checkpoint) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a control continuo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de los agentes (formato especifico no disponible); datos de analisis y metadatos en CSV, JSON/Markdown y checksums SHA-256 |

## Arquitectura y entrenamiento

El repositorio recoge experimentos de aprendizaje por refuerzo distribuido en control continuo. Los agentes empleados son TD3, SAC y SuperMimic. Para TD3 se cubren 6 tareas de DMC y 6 de HumanoidBench con experimentos de atribucion principal, controles de perdida, enrutamiento de gradientes, optimizador, escalado, robustez y ramificacion de checkpoints. Para SAC se cubren 2 tareas de DMC y 2 de HumanoidBench con cuatro metodos de critico y cinco semillas por tarea. SuperMimic se evalua en tracking del robot G1 con dos horizontes y comparativa MSE/MeanCE con cinco semillas.

Los presupuestos de entrenamiento de TD3/SAC se miden en pasos de vector (vector steps). Las curvas de entrenamiento usan 10 episodios de evaluacion por punto, y los retornos finales principales de TD3 usan 30 semillas de reinicio (reset seeds) por modelo. El estudio busca separar los mecanismos del RL distribuido en representacion, perdida y respaldo de Bellman. No se proporciona informacion sobre volume de transiciones, composicion del dataset ni tecnicas adicionales de regularizacion.

## Capacidades

- Entrenamiento y evaluacion de agentes de control continuo con TD3 y SAC en DMC y HumanoidBench.
- Seguimiento de trayectorias (tracking) de robot humanoide G1 con SuperMimic.
- Experimentos comparativos de funciones de perdida (MSE frente a MeanCE) y metodos de critico.
- Analisis de mecanismos: atribucion, controles de perdida, enrutamiento de gradientes y efectos del optimizador.
- Estudio de escalado, robustez y ramificacion de checkpoints.
- Reproduccion reproducible mediante scripts de descarga selectiva y verificacion con checksums SHA-256.
- No ofrece generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso de proposito general.

## Casos de uso

- Reproduccion de resultados academicos: descarga de una tarea y estudio concretos (por ejemplo, TD3 + DMC + humanoid_walk + main) con `download_data.py --weights` para regenerar cifras del articulo.
- Investigacion en RL distribuido: comparacion directa de MSE y MeanCE y de distintas variantes de critico bajo las mismas semillas y presupuestos de pasos de vector.
- Analisis de robustez y escalado: uso de los experimentos de escalado, optimizador y ramificacion de checkpoints para estudiar sensibilidad a hiperparametros.
- Benchmarking de algoritmos de control continuo: referencia de retornos finales con 30 semillas de reinicio para evaluar nuevos algoritmos frente a TD3 y SAC.
- Aprendizaje por imitacion y loco-mocion: entrenamiento y evaluacion de SuperMimic en tracking del robot G1 con dos horizontes.
- Docencia y formacion: uso de las configuraciones, registros y curvas publicadas como material practico para explicar RL distribuido.
- Auditoria de reproducibilidad: verificacion integridad de los datos descargados mediante `checksums.sha256` y trazabilidad por `catalog.csv`.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que los retornos finales de TD3 usan 30 semillas de reinicio por modelo y que las curvas usan 10 episodios de evaluacion por punto, pero no se incluyen valores concretos.

## Requisitos de hardware

- Almacenamiento: 29,7 GB para el repositorio completo; la descarga selectiva por tarea y experimento reduce el espacio necesario.
- VRAM para inferencia: no aplica como modelo generativo; la evaluacion de checkpoints de TD3/SAC en DMC requiere en general GPUs de gama media, aunque no se especifican requisitos en la informacion disponible.
- GPU recomendadas: no disponibles. Para entrenamiento de agentes tipo TD3 o SAC en control continuo son habituales GPUs RTX 3090/4090 o A100/H100, pero el repositorio no confirma configuraciones.
- Uso en GPU de consumo: probablemente viable para evaluacion de politicas en DMC; en HumanoidBench y G1 tracking los requisitos no estan documentados.
- Opciones de despliegue: no aplican marcos de servido de LLM (vLLM, TGI, llama.cpp, Ollama). La ejecucion se realiza con el codigo del repositorio GitHub `wulin97/DistRL` y los scripts de descarga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. DistRL es un repositorio de datos experimentales, no un modelo comparable con otros modelos publicados. Como referencias conceptuales podrian citarse otros repositorios de resultados de RL (por ejemplo, implementaciones de referencia de TD3 o SAC), pero no se dispone de datos para una comparativa concreta.

| Repositorio | Tipo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| UoGLinWU/DistRL | Datos experimentales RL | DMC, HumanoidBench, G1 tracking | No disponible | Hugging Face y GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera texto, no procesa lenguaje ni vision y no soporta tool calling.
- La licencia no esta indicada; no se puede asumir uso comercial sin consultar con el autor.
- Los idiomas y la cuantizacion no aplican, pero se desconocen restricciones de redistribucion de los checkpoints.
- El rendimiento reportado depende de semillas, presupuestos y configuraciones concretas; comparaciones fuera de esas condiciones no son validas.
- Los resultados de benchmarks numericos no estan publicados en la model card; es necesario ejecutar el codigo para obtenerlos.
- Riesgo de alucinacion no aplica, pero si de interpretacion erronea de los datos sin leer las configuraciones y registros por tarea.
- El tamano del repositorio (29,7 GB) exige planificar almacenamiento y ancho de banda; usar descargas selectivas.

## Enlaces

- Hugging Face: https://huggingface.co/UoGLinWU/DistRL
- Pagina del proyecto: https://wulin97.github.io/distrl
- Codigo en GitHub: https://github.com/wulin97/DistRL
- Guia de reproduccion: https://github.com/wulin97/DistRL/blob/main/docs/REPRODUCING.md
- Indice de experimentos: https://huggingface.co/UoGLinWU/DistRL/blob/main/catalog.csv
- Checksums: https://huggingface.co/UoGLinWU/DistRL/blob/main/checksums.sha256
- Analisis TD3: https://huggingface.co/UoGLinWU/DistRL/blob/main/td3/analysis/README.md
- TD3 README: https://huggingface.co/UoGLinWU/DistRL/blob/main/td3/README.md
- SAC README: https://huggingface.co/UoGLinWU/DistRL/blob/main/sac/README.md
- SuperMimic G1 tracking: https://huggingface.co/UoGLinWU/DistRL/tree/main/supermimic/g1_tracking
