# tsilva/SuperMarioBros-Nes-v0_Level2-3

## Resumen

SuperMarioBros-Nes-v0_Level2-3 es una política de aprendizaje por refuerzo entrenada para superar el nivel 2-3 de Super Mario Bros. en la consola NES. No es un modelo de lenguaje ni un transformador generativo: es un agente que recibe fotogramas del emulador y emite acciones de mando. Lo desarrolla el usuario tsilva y se publica dentro del ecosistema GradLab, una librería propia de entrenamiento RL orientada a entornos de videojuegos retro.

El modelo se entrenó desde cero con PPO (Proximal Policy Optimization) combinado con self-imitation learning (SIL), max pooling de fotogramas y arranques muestreados uniformemente con entre 0 y 30 fotogramas de no-op. El checkpoint seleccionado completa el nivel en el 99,7 % de los episodios de un panel de evaluación estocástico (309 de 310), con una media de 669,0 ± 3,8 pasos por partida exitosa.

Su relevancia es acotada y de nicho: sirve como referencia reproducible de un agente RL que resuelve un nivel concreto de un juego clásico, útil para investigadores que comparan algoritmos de RL, estudian robustez ante retrasos de arranque o quieren un baseline funcional en GradLab. No tiene capacidades de lenguaje, visión general ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (PPO + self-imitation learning); arquitectura de red no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente por fotogramas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab) con manifiesto `model.json` y receta `recipe.yaml` |
| Tamano del repositorio | 0,1 GB |
| Entorno | SuperMarioBros-Nes-v0, nivel 2-3 |
| Algoritmo | PPO con self-imitation learning |
| Transiciones de entrenamiento | 25.165.824 |
| Semilla de entrenamiento | 4401 |
| SHA-256 del checkpoint | `6e896ec20e34554cd35b695c89afd23d3827c8e08cb08752913fd472e4dd1c22` |

## Arquitectura y entrenamiento

La política se entrenó desde cero mediante PPO con self-imitation learning, una variante que reutiliza trayectorias exitosas pasadas como objetivo auxiliar para acelerar el aprendizaje en entornos con recompensa dispersa. El preprocesado incluye max pooling de fotogramas, técnica habitual para reducir la dimensionalidad temporal de la observación y estabilizar la entrada de la red. Los episodios arrancan desde posiciones muestreadas uniformemente con entre 0 y 30 fotogramas de no-op, lo que obliga al agente a ser robusto ante distintos estados iniciales del nivel.

El entrenamiento consumió 25.165.824 transiciones del entorno en una única semilla (4401), dentro de la ejecución `gradlab-c6b9ce6f7612487bb24bd24eca9f7ff4`, intento `attempt-3f21656dd9d94a74`. El operador detuvo la campaña tras guardar este checkpoint periódico, que fue el seleccionado por su rendimiento en el panel de evaluación. No se detalla en la información disponible la topología exacta de la red (capas, canales, función de activación) ni el desglose del dataset, más allá de que proviene del propio emulador del juego.

## Capacidades

- Control de un agente en el nivel 2-3 de Super Mario Bros. (NES) a partir de observaciones de píxeles del emulador.
- Completar el nivel con alta fiabilidad: 309 de 310 episodios en el panel de selección (99,7 %).
- Robustez ante retrasos de arranque: 10 de 10 con cero no-ops y 299 de 300 con entre 1 y 30 no-ops.
- Política estocástica: las acciones se muestrean, no son deterministas.
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento explícito.
- No es un modelo de propósito general: su dominio se limita al entorno y nivel indicados.

## Casos de uso

- Baseline de investigación en RL: sirve como referencia reproducible de un agente PPO+SIL que resuelve un nivel concreto, útil para comparar variantes de algoritmo bajo las mismas condiciones de evaluación.
- Estudio de robustez ante condiciones iniciales: el muestreo de 0 a 30 no-ops permite analizar cómo afecta el retraso de arranque al éxito, un fenómeno relevante en entornos con estados iniciales variables.
- Reproducción de experimentos: el bundle incluye `recipe.yaml`, `model.json` y `replay.mp4`, lo que facilita replicar el entrenamiento y verificar el comportamiento del checkpoint.
- Docencia y demostraciones: un agente que completa un nivel clásico con 99,7 % de éxito es un ejemplo didáctico claro de PPO y self-imitation learning en un entorno retro.
- Evaluación de infraestructura GradLab: el modelo sirve para validar el flujo de entrenamiento, selección de checkpoints y reproducción de políticas de la librería.
- Análisis de eficiencia de muestras: con 25,1 millones de transiciones y una sola semilla, es un punto de partida para estudiar el coste de entrenamiento frente al rendimiento alcanzado.
- Pruebas de integración de emuladores NES: permite verificar pipelines de emulación, preprocesado de fotogramas y ejecución de políticas en entornos retro.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas del panel de selección de checkpoint del propio autor:

| Metrica | Resultado |
|---|---|
| Nivel completado en panel de seleccion | 309/310 (99,7 %) |
| Nivel completado con cero no-ops | 10/10 |
| Nivel completado con 1–30 no-ops | 299/300 |
| Pasos por partida exitosa | 669,0 ± 3,8 |
| Transiciones de entrenamiento | 25.165.824 |

El panel empleó acciones estocásticas y diez episodios por cada retraso de arranque. La variación de pasos es la desviación estándar muestral entre las medias de diez lotes de semillas de acción. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,1 GB, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible. Al ser una política RL de pequeño tamaño, es probable que funcione en CPU, pero no se confirma en la información.
- Compatibilidad con GPU de consumo: no confirmada; el bundle de 0,1 GB sugiere que cabría en hardware modesto, aunque no hay datos oficiales.
- Opciones de despliegue: GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level2-3' --rom-path /path/to/SuperMarioBros.nes`. Se requiere una ROM de Super Mario Bros. NES compatible aportada por el usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La colección de políticas de tsilva para SuperMarioBros-Nes-v0 incluye otros niveles, pero no se detallan sus métricas ni especificaciones en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level2-3 | no disponible | no aplica | 309/310 en nivel 2-3 | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo está entrenado para el nivel 2-3 de Super Mario Bros. NES; no generaliza a otros niveles, juegos ni tareas.
- Una sola semilla de entrenamiento: los resultados provienen de la semilla 4401, por lo que la variabilidad entre semillas no está caracterizada.
- Evaluación limitada: el panel usa 310 episodios en total y diez por retraso de arranque; las cifras de 10/10 y 299/300 tienen intervalos de confianza amplios.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribución; hay que contactar con el autor antes de usarlo en producción.
- Dependencia de una ROM externa: el modelo no incluye el juego; el usuario debe aportar una ROM de Super Mario Bros. NES compatible, lo que plantea cuestiones legales ajenas al modelo.
- Riesgo de sobreajuste al entorno: el agente puede explotar particularidades del emulador o de la configuración de entrenamiento y fallar ante cambios en el entorno.
- Sin datos de sesgos, alucinación ni comportamiento fuera de distribución: no aplica en el sentido habitual, pero no hay análisis de fallos publicado.
- Entrenamiento detenido manualmente: el operador paró la campaña tras guardar el checkpoint, por lo que no se exploró el rendimiento de entrenamientos más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level2-3
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Colección de políticas SuperMarioBros-Nes-v0: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
