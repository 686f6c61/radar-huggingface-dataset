# yonghoon96/trqam-bc-checkpoints

## Resumen

TRQAM BC checkpoints es un conjunto de diez checkpoints de políticas de flow matching entrenadas mediante behavior cloning (BC) sobre los diez dominios de OGBench empleados en el método Trust Region Q Adjoint Matching (TRQAM). Lo publica el autor yonghoon96 en Hugging Face, con licencia MIT, y forma parte del material experimental del artículo TRQAM presentado en NeurIPS 2026. No es un modelo de lenguaje: es un repositorio de pesos de redes actor para aprendizaje por refuerzo offline.

Cada checkpoint es el flujo preentrenado desde el que se inicializan tanto TRQAM como las líneas base basadas en flow matching. Los dominios cubren entornos de navegación (antmaze, humanoidmaze) y de manipulación tipo puzzle y cube (scene, puzzle-3x3, puzzle-4x4, cube-double, cube-triple, cube-quadruple). El repositorio ocupa unos 0,1 GB y los pesos se almacenan como arrays de NumPy en ficheros `params_300000.pkl`, cargables con cualquier versión de NumPy 1.x o 2.x y de JAX.

Su relevancia es acotada pero específica: sirve como punto de partida reproducible para reproducir los experimentos de TRQAM y de las líneas base de flow matching en OGBench, evitando reentrenar las políticas de BC desde cero (300K pasos, semilla 10001, 10 pasos de flujo y batch de 256).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red actor de flow matching (MLP con dimensiones ocultas 512 o 1024, 4 capas; layer norm opcional) |
| Parametros totales | No disponible (depende del dominio: 512x4 o 1024x4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en arrays NumPy sin cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `params_300000.pkl` (arrays NumPy serializados con pickle) |

## Arquitectura y entrenamiento

Cada checkpoint es una política actor de flow matching entrenada por behavior cloning sobre un dataset de OGBench. La red actor tiene una arquitectura MLP de 4 capas con dimensión oculta 512 para los dominios con datasets de 1M transiciones, y 1024 con layer norm para los dominios con datasets de 10M o 100M transiciones. El horizonte de acción (action chunk) es 1 en los dominios de navegación y 5 en los de manipulación (scene, puzzle y cube).

El entrenamiento se realizó durante 300K pasos con semilla 10001, 10 pasos de flujo y batch de 256. Al ser behavior cloning, no se utiliza señal de recompensa, por lo que un mismo checkpoint sirve para todas las tareas de su dominio. Cuatro dominios se entrenaron con datasets mayores que el valor por defecto de OGBench: puzzle-4x4 y cube-triple usan los primeros diez shards de 1M de sus datasets de 100M (10M en total), cube-quadruple usa el dataset completo de 100M, y antmaze-giant-navigate usa el dataset de 10M. Cada carpeta incluye un `config.json` con la configuración completa del agente y del entorno.

Los pesos almacenados contienen únicamente el flujo de BC bajo la clave `{"agent": {"network": {"params": {"modules_actor_slow": ...}}}}`, que es la que lee el cargador de TRQAM. No se incluyen estado del optimizador, críticos ni redes objetivo.

## Capacidades

- Generación de acciones de control mediante flow matching condicionado al estado, para los diez dominios de OGBench.
- Navegación en laberintos (antmaze-large, antmaze-giant, humanoidmaze-medium, humanoidmaze-large).
- Manipulación tipo puzzle (puzzle-3x3, puzzle-4x4) y tipo cube (cube-double, cube-triple, cube-quadruple).
- Ejecución de tareas de escena (scene-play) con horizonte de acción de 5.
- Política independiente de la recompensa: un checkpoint cubre todas las tareas de su dominio.
- Inicialización de políticas para algoritmos de RL offline basados en flow matching (TRQAM y líneas base).
- No soporta tool calling, agentes de lenguaje, razonamiento textual ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de TRQAM: cargar cada `params_300000.pkl` como `--pretrained_actor_path` en el `main.py` de TRQAM junto con la configuración de red del dominio (`--agent.actor_hidden_dims`, `--agent.actor_layer_norm`, `--horizon_length`) para replicar los resultados del artículo sin reentrenar la fase de BC.
- Evaluación de líneas base de flow matching en OGBench: usar los mismos checkpoints como inicialización de los métodos comparados en el paper, garantizando condiciones idénticas de partida.
- Investigación en RL offline con modelos generativos de política: servir de punto de partida para probar variantes de flow matching, ajuste de pasos de flujo o cambios en el crítico sobre dominios estandarizados.
- Benchmarking de algoritmos de RL offline en entornos de navegación: los dominios antmaze y humanoidmaze permiten medir la calidad de la política inicial antes de aplicar el bucle de RL.
- Experimentos de manipulación con horizonte de acción 5: los dominios puzzle y cube permiten evaluar políticas que predicen chunks de 5 acciones, útiles para estudiar estabilidad temporal en control.
- Estudio de escalado de datos en BC: comparar dominios entrenados con 1M, 10M y 100M transiciones (cube-double frente a cube-triple y cube-quadruple) para analizar el efecto del tamaño del dataset en la política inicial.
- Integración en pipelines de investigación en JAX: al ser pesos NumPy puros, se cargan en cualquier versión de JAX y se integran en flujos de entrenamiento existentes sin dependencias de framework específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,1 GB y los actores son MLP pequeños (512x4 o 1024x4), por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por el tamaño de las redes, cualquier GPU con soporte JAX es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella es el entrenamiento de RL offline, no la inferencia del actor.
- Opciones de despliegue: carga directa con NumPy y JAX; los checkpoints están pensados para ejecutarse dentro del código de TRQAM (`main.py`), no como servidor de inferencia independiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan en la información modelos comparables de la misma categoría (checkpoints de BC con flow matching para OGBench).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües; cualquier uso fuera de control en OGBench requiere adaptación.
- Los checkpoints son políticas de behavior cloning sin señal de recompensa; su rendimiento como política final depende de la calidad del dataset y no están optimizados para maximizar retorno por sí solos.
- Los pesos no incluyen críticos, redes objetivo ni estado del optimizador, por lo que no son suficientes para reanudar un entrenamiento de RL completo.
- Los nombres de carpeta no indican el tamaño del dataset; hay que consultar la tabla de la model card para conocer si un dominio usa 1M, 10M o 100M transiciones.
- TRQAM espera por defecto `--horizon_length=5`; los dominios de navegación requieren `--horizon_length=1`, y un valor incorrecto provoca un desajuste de configuración.
- La licencia MIT permite uso comercial, pero el código y los datos de OGBench tienen sus propias condiciones que deben verificarse por separado.
- El artículo asociado está fechado en NeurIPS 2026 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la validación comunitaria es nula.
- No se han publicado benchmarks en la información disponible, por lo que no hay evidencia cuantitativa del rendimiento de estos checkpoints fuera del artículo.

## Enlaces

- Hugging Face: https://huggingface.co/yonghoon96/trqam-bc-checkpoints
- Paper (Hugging Face): https://huggingface.co/papers/2605.27079
- Repositorio de TRQAM: https://github.com/yonghdong/trqam
