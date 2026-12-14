# tsilva/SuperMarioBros-Nes-v0_Level2-1

## Resumen

SuperMarioBros-Nes-v0_Level2-1 es una política de aprendizaje por refuerzo entrenada para jugar al nivel 2-1 de Super Mario Bros. en emulador de NES. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un agente de control entrenado desde cero mediante PPO combinado con aprendizaje por autoimitación (SIL), agrupación máxima de fotogramas (frame max pooling) e inicios muestreados uniformemente con entre 0 y 30 fotogramas sin operación. Lo desarrolla el usuario tsilva dentro del ecosistema GradLab, una librería de entrenamiento de agentes para entornos de videojuegos.

El modelo resuelve el problema concreto de completar el nivel 2-1 del juego original con alta fiabilidad: según la model card, acierta 295 de 310 episodios (95,2 %) en un panel fijo de selección de checkpoint con acciones estocásticas y diez episodios por cada retardo de inicio. Se entrenó durante 31.653.888 transiciones de entorno, un dato relevante para estimar el coste computacional del entrenamiento.

Es relevante ahora como ejemplo reproducible de entrenamiento de agentes en entornos retro con receta publicada (receta resuelta, manifiesto, replay y hash SHA-256 del checkpoint), dentro de una colección más amplia de políticas Mario. El repositorio ocupa 0,1 GB y la librería asociada es gradlab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO + self-imitation learning); arquitectura de red no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | model.zip (bundle con model.json, recipe.yaml y replay.mp4); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La política se entrenó desde cero con PPO (Proximal Policy Optimization) y aprendizaje por autoimitación (SIL), una combinación que refuerza las trayectorias exitosas del propio agente para acelerar la convergencia en entornos con recompensa dispersa. Se aplicó frame max pooling, técnica que agrega varios fotogramas consecutivos tomando el máximo por píxel para preservar información de movimiento y objetos que aparecen de forma intermitente en la NES.

Los inicios de episodio se muestrearon uniformemente con entre 0 y 30 fotogramas sin operación, lo que obliga al agente a ser robusto ante distintos retardos de arranque y evita que memorice una secuencia fija de pulsaciones. El entrenamiento acumuló 31.653.888 transiciones de entorno, con semilla de entrenamiento 4401 e identificadores de ejecución y intento documentados. El checkpoint final tiene SHA-256 5d140d6e3d52b4ec56402f4064525712926aeb61d314df21ebc3214eb1aa6292.

## Capacidades

- Control de un agente en el nivel 2-1 de Super Mario Bros. (NES) mediante acciones discretas del mando.
- Inicio robusto con retardos de 0 a 30 fotogramas sin operación.
- Ejecución estocástica de políticas (el panel de evaluación usó acciones estocásticas).
- Completado del nivel con alta tasa de éxito: 295/310 en el panel de selección y 10/10 con cero no-ops.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües, visión general ni audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación de recetas de RL: sirve como referencia reproducible para comparar PPO+SIL frente a otras combinaciones en entornos de plataformas, gracias a la receta y al replay publicados.
- Investigación en robustez ante retardos de arranque: el muestreo de 0 a 30 no-ops permite estudiar cómo afecta la variabilidad inicial a la estabilidad de la política.
- Benchmark de algoritmos de autoimitación: el checkpoint y las métricas del panel permiten medir mejoras de SIL sobre PPO puro en el mismo nivel.
- Reproducción de experimentos: el hash SHA-256 y los identificadores de ejecución permiten verificar que una réplica produce el mismo artefacto.
- Demostraciones y material docente: el replay.mp4 y el comando `gradlab play` facilitan mostrar agentes entrenados en entornos retro sin infraestructura compleja.
- Desarrollo de herramientas de RL: el formato de bundle (model.zip, model.json, recipe.yaml) sirve para probar cargadores, visores y pipelines de evaluación dentro de GradLab.

## Benchmarks y rendimiento

| Medicion | Resultado |
|---|---:|
| Episodios superados en el panel de seleccion de checkpoint | 295/310 (95,2 %) |
| Episodios superados con cero no-ops | 10/10 |
| Episodios superados con 1-30 no-ops | 285/300 |
| Transiciones de entorno de entrenamiento | 31.653.888 |

No se han publicado resultados comparativos con otros modelos o políticas en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y la política es una red pequeña para control, por lo que previsiblemente cabe en GPU de consumo, aunque no se confirma en la informacion disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, pero no confirmado en la informacion disponible.
- Opciones de despliegue: GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level2-1' --rom-path /path/to/SuperMarioBros.nes`, con una ROM de Super Mario Bros. NES proporcionada por el usuario.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras políticas comparables del mismo nivel ni métricas cruzadas con alternativas.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el nivel 2-1 de Super Mario Bros. NES; no generaliza a otros niveles ni juegos.
- Requiere una ROM de Super Mario Bros. NES que el usuario debe aportar; el repositorio no la incluye.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- Las métricas de éxito provienen de un único panel de evaluación y de una única ejecución de entrenamiento; no hay validación cruzada publicada.
- El uso de acciones estocásticas en la evaluación implica variabilidad entre episodios; el 95,2 % no garantiza el mismo resultado en cada ejecución.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución más allá del entorno de entrenamiento.
- El archivo de ejecución verificado en Hugging Face es privado, lo que limita la auditoría externa completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level2-1
- Repositorio GradLab e instrucciones de instalación: https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0
- Archivo de ejecución verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/4899dd6c6768afbd519add8c48d05ae097dc2a8b/gradlab-a69547415a2a453e892edff2ce64e8f8.tar.zst
