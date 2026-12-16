# openpawpi/openpawpi-rl-policies

## Resumen

OpenPawPi RL Policies es un conjunto de seis paquetes de políticas de locomoción entrenadas mediante aprendizaje por refuerzo (PPO con randomización de dominio e imitación de estilo) para el robot cuadrúpedo OpenPawPi, basado en Hiwonder PuppyPi con Raspberry Pi 5. El repositorio lo publica el autor `openpawpi` bajo licencia MIT y está orientado a la transferencia sim-to-real: las políticas se entrenan en MuJoCo y se exportan a un MLP en JSON puro de aproximadamente 74 KB, ejecutable en la CPU de una Raspberry Pi 5 sin dependencias de PyTorch ni GPU.

El conjunto se divide en tres paquetes de locomoción base (`rl_stable_trot`, `rl_push_recovery`, `rl_dash_jump`) y tres paquetes de personalidad y marcha (`rl_corgi_trot`, `rl_cat_prowl`, `rl_husky_bound`), conmutables por voz mediante la skill `breed_packs`. La inferencia declarada es de 0,341 ms por paso (2.934 Hz) en Raspberry Pi 5, lo que lo hace relevante para robótica de bajo coste y edge AI donde no hay GPU disponible.

No es un modelo de lenguaje: es un conjunto de políticas de control motor. Por tanto, las filas de la ficha relativas a parámetros, contexto o idiomas no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de política (actor) entrenado con PPO; exportado a JSON puro (~74 KB por política) |
| Parametros totales | no disponible (MLP ligero; tamano de fichero ~74 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no aplica; exportacion a JSON en coma flotante, sin cuantizacion declarada |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la conmutacion por voz se delega en la skill `breed_packs`) |
| Licencia | MIT |
| Formato de pesos | JSON (`policy.json`) por paquete de política |
| Libreria | `openpawpi` |
| Entorno de entrenamiento | MuJoCo (simulacion) |
| Algoritmo | PPO + domain randomization + style imitation |
| Hardware objetivo | Raspberry Pi 5 (CPU), robot Hiwonder PuppyPi |
| Inferencia declarada | 0,341 ms/paso (2.934 Hz) en CPU de Raspberry Pi 5 |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-16 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Cada paquete es una política de control motor implementada como perceptron multicapa (MLP) entrenado con Proximal Policy Optimization (PPO) en MuJoCo. El entrenamiento combina randomización de dominio (para favorecer la transferencia sim-to-real) e imitación de estilo, que en los paquetes de raza introduce recompensas de estilo específicas: postura baja y trote rápido para corgi, deslizamiento felino con amortiguación vertical y de roll para gato, y zancada energética con bonus de elevación de patas para husky.

Los datos de entrenamiento no son un corpus textual, sino episodios de simulación. La model card reporta el número de pasos de entrenamiento por política: 157.696 para `rl_stable_trot`, 3.000.000 para `rl_push_recovery`, 10.094.592 para `rl_dash_jump` y 160.768 para cada uno de los tres paquetes de raza. No se detalla la composición del dataset de simulación ni hiperparámetros de PPO (learning rate, clip, número de entornos paralelos) en la información disponible.

La innovación técnica destacable es la exportación a un MLP en JSON puro de ~74 KB que se ejecuta con `PolicyRunner` sin PyTorch ni GPU, con una latencia declarada de 0,341 ms por paso en la CPU de una Raspberry Pi 5.

## Capacidades

- Locomoción cuadrúpeda: trote estable hacia delante con 160/160 pasos en pie y desplazamiento de 0,001 m a 1,609 m (`rl_stable_trot`).
- Recuperación ante empujones: sobrevive a cuatro empujones derribantes, pasando de 41/160 a 160/160 pasos en pie y con recompensa de 123,96 a 501,72 (+305 %) (`rl_push_recovery`).
- Carrera y salto: sprint de 0,565 m y despeje de 2,67 cm con las cuatro patas, recompensa máxima de 278,81 (`rl_dash_jump`).
- Personalidades de marcha conmutables: corgi (postura baja de 0,105 m, trote a 3,2 Hz con contoneo de cadera), gato (deslizamiento a 1,6 Hz con amortiguación vertical y de roll) y husky (zancada a 2,6 Hz con bonus de elevación de patas).
- Conmutación por voz de los paquetes de raza mediante la skill `breed_packs`.
- Ejecución en CPU de Raspberry Pi 5 a 2.934 Hz sin dependencias de PyTorch ni GPU.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes multi-paso: es una política de control motor.

## Casos de uso

- Robot cuadrúpedo educativo de bajo coste: desplegar `rl_stable_trot` en una Raspberry Pi 5 con Hiwonder PuppyPi para obtener locomoción estable sin GPU ni framework de deep learning, gracias a la exportación a JSON y a los 0,341 ms por paso.
- Demostraciones de sim-to-real en docencia e investigación: usar los paquetes como ejemplo reproducible de PPO con randomización de dominio entrenado en MuJoCo y transferido a hardware real.
- Pruebas de robustez ante perturbaciones: emplear `rl_push_recovery` para validar la capacidad de recuperación del robot tras empujones, con métricas de pasos en pie y recompensa reportadas por la model card.
- Locomoción ágil y saltos: usar `rl_dash_jump` en escenarios que requieran sprint (0,565 m) y despeje de obstáculos bajos (2,67 cm con las cuatro patas).
- Interacción por voz con personalidades: integrar la skill `breed_packs` para que el robot cambie de marcha (corgi, gato, husky) mediante comandos de voz, útil en experiencias educativas y demostraciones.
- Investigación en imitación de estilo: utilizar los tres paquetes de raza como base para estudiar cómo las recompensas de estilo moldean la marcha (frecuencia, altura de postura, amortiguación) sin cambiar la arquitectura de la política.
- Prototipado en edge AI: ejecutar políticas de control en CPU de Raspberry Pi 5 dentro de un pipeline de robótica embebida donde no hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que no es un modelo de lenguaje. La model card sí reporta métricas de entrenamiento y desplazamiento por política:

| Politica | Pasos de entrenamiento | Resultado clave | Recompensa | Inferencia Pi 5 |
|---|---|---|---|---|
| `rl_stable_trot` | 157.696 (~58 s) | 0,001 m → 1,609 m; 160/160 pasos en pie | 95,2 → 179,95 | 0,341 ms (2.934 Hz) |
| `rl_push_recovery` | 3.000.000 (~17 min) | Sobrevive a 4 empujones; 41/160 → 160/160 pasos | 123,96 → 501,72 (+305 %) | 0,341 ms (2.934 Hz) |
| `rl_dash_jump` | 10.094.592 (~60 min) | Sprint de 0,565 m; despeje de 2,67 cm | Mejor recompensa 278,81 | 0,341 ms (2.934 Hz) |
| `rl_corgi_trot` | 160.768 (80,1 s) | 0,002 m → 0,540 m; 160/160 pasos | 218,87 → 259,35 | no disponible |
| `rl_cat_prowl` | 160.768 (80,9 s) | 0,004 m → 0,159 m; 160/160 pasos | 230,01 → 237,10 | no disponible |
| `rl_husky_bound` | 160.768 (81,2 s) | 0,000 m → 1,486 m; 160/160 pasos | 145,95 → 270,98 | no disponible |

No hay comparación con otras políticas de locomoción en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU sin GPU.
- GPU recomendadas: ninguna; el entrenamiento se realiza en MuJoCo, pero no se especifican requisitos de GPU para entrenar.
- Cabe en hardware consumer: sí, en Raspberry Pi 5 (CPU) a 0,341 ms por paso (2.934 Hz).
- Opciones de despliegue: `PolicyRunner` de la librería `openpawpi` sobre el JSON exportado; descarga con `hf download openpawpi/openpawpi-rl-policies --local-dir ./openpawpi-rl-policies`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: 0,341 ms por paso y 2.934 Hz declarados en Raspberry Pi 5 para los paquetes de locomoción base; no se reportan para los paquetes de raza.
- Almacenamiento: cada política ocupa ~74 KB en JSON; el repositorio figura con 0,0 GB en los metadatos.

## Comparativa con modelos similares

No se dispone de información sobre políticas de locomoción comparables en la documentación proporcionada. La model card no incluye comparativas con otras librerías o políticas (por ejemplo, otros frameworks de RL para cuadrúpedos). Por tanto, la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPawPi RL Policies | MLP ~74 KB por política | no aplica | 0,341 ms/paso en Pi 5; métricas por política en la tabla anterior | MIT | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos en la model card; al ser políticas de control entrenadas en simulación, el comportamiento depende de la fidelidad del modelo de MuJoCo frente al robot real.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es la brecha sim-to-real, que puede degradar el rendimiento fuera de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje. La conmutación por voz depende de la skill `breed_packs`, no de la política.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en diciembre de 2026, por lo que la validación comunitaria es nula; la información de entrenamiento (hiperparámetros de PPO, composición del dataset, número de entornos) no está detallada; las métricas de rendimiento se reportan para Raspberry Pi 5 y no se especifican para otros hardware; los paquetes de raza no incluyen datos de latencia de inferencia; el tamaño del repositorio figura como 0,0 GB, lo que puede indicar que los GIF de vista previa u otros artefactos no están incluidos o no se contabilizan en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/openpawpi/openpawpi-rl-policies
- Repositorio principal: https://github.com/openpawpi/openpawpi
- Repositorio de skills: https://github.com/openpawpi/openpawpi-skills
- Paper: no disponible
- Blog o demo: no disponible (la model card referencia GIF de vista previa por política dentro del repositorio)
