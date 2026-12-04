# SicoreAI/halo-tracker

## Resumen

HALO tracker (v8) es una red neuronal compacta desarrollada por SicoreAI que actúa como ejecutor de planes de control robótico. Convierte un plan de acciones generado por un modelo planificador en comandos articulares concretos a 30 Hz, formando la mitad de ejecución de una arquitectura de dos modelos junto con `SicoreAI/halo-planner`. El modelo resuelve el problema del seguimiento de trayectorias en manipulación robótica: dado un plan de 2 segundos generado cada 10 ticks, el tracker lo materializa tick a tick.

Se trata de una red de comportamiento clonado (behaviour cloning) entrenada sobre un corpus simulado en Isaac Sim 5.1 con un brazo de 7 grados de libertad y una pinza paralela de 1 DoF. El modelo toma como entradas propiocepción (69 dimensiones) y una imagen de profundidad de muñeca de 120×160 píxeles, y produce 8 objetivos articulares absolutos. Su relevancia radica en que separa planificación de ejecución en un stack robótico, permitiendo que un planificador de mayor nivel genere intenciones y un tracker ligero las ejecute con control de bajo nivel.

El modelo se distribuye como grafo ONNX con normalización embebida, lo que simplifica el despliegue: las entradas y salidas están en unidades físicas. Es importante señalar que se trata de un modelo exclusivamente entrenado en simulación, no validado en hardware real, y específico para la geometría del robot de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de comportamiento clonado (detalles de capas no disponibles; anchura 128 según informe de entrenamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de control por tick; ventana de plan de 5 pasos × 8 acciones) |
| Tipos de cuantizacion | no disponible (exportado como ONNX float32) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`tracker.onnx`), PyTorch state dict (`tracker_best.pt`) |

## Arquitectura y entrenamiento

El tracker es una red neuronal que procesa dos entradas: un vector de propiocepción de 69 dimensiones (`obs_vec`) que incluye posiciones y velocidades articulares, estado de la pinza, fuerzas, acción previa, lookahead del plan (5 × 8 aplanado) e historial de comandos de pinza; y una imagen de profundidad de muñeca de 120×160 píxeles en metros. La red fusiona ambas modalidades y produce 8 objetivos articulares absolutos. Según el informe de entrenamiento, la anchura de la red es 128, aunque no se detalla el número total de parámetros ni la topología completa.

El entrenamiento se realizó mediante clonación de comportamiento sobre el corpus simulado v8, compuesto por 6 habilidades de manipulación y 1.188 episodios (796 de entrenamiento / 392 de validación, divididos por escena). Los objetivos son acciones articulares absolutas registradas a 30 Hz (física a 60 Hz, tomando cada segundo paso). Se entrenó durante 150 épocas con batch de 256, optimizador Adam a 3e-4, alcanzando un MSE de validación de 0,00253 (normalizado). La normalización, la transformación de profundidad (log1p, recorte a [0,07, 2,5] m, píxeles inválidos a 2,5 m) y la desnormalización de acciones están embebidas en el grafo ONNX exportado.

## Capacidades

- Ejecución de planes de manipulación robótica: convierte un plan de 5 pasos futuros en comandos articulares a 30 Hz.
- Control de brazo de 7 DoF con pinza paralela de 1 DoF.
- Fusión multimodal de propiocepción y profundidad de muñeca para control reactivo.
- Seguimiento de planes generados por un planificador externo (no genera planes por sí mismo).
- Entrenado para 6 habilidades de manipulación específicas del corpus simulado.
- Inferencia ligera apta para CPU mediante ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- **Ejecución de planes en stacks de manipulación de dos niveles**: el tracker actúa como seguidor de planes generados por `halo-planner`, materializando cada plan de 2 segundos en comandos articulares a 30 Hz. Es adecuado porque separa la planificación de alto nivel del control de bajo nivel, reduciendo la carga computacional del planificador.
- **Investigación en clonación de comportamiento para robótica**: sirve como referencia de arquitectura de ejecución para experimentos de imitation learning, con contrato de observación documentado y pesos PyTorch para reinspección o reentrenamiento.
- **Prototipado rápido en simulación con Isaac Sim**: al estar entrenado en Isaac Sim 5.1 y exportado a ONNX, permite integrar un seguidor de planes en pipelines de simulación sin dependencias pesadas de PyTorch.
- **Validación de planificadores**: el tracker permite evaluar planes generados por un planificador comparando la ejecución cerrada frente a la ejecución en lazo abierto, tal como se reporta en la evaluación del modelo.
- **Despliegue en entornos con CPU**: el grafo ONNX con normalización embebida permite ejecutar inferencia en CPU con ONNX Runtime, útil para sistemas embebidos o entornos sin GPU.
- **Ablaciones de control de pinza**: el modelo se ha evaluado con una ablación de cierre de pinza únicamente al contacto, lo que lo hace útil para estudiar el impacto del control de agarre en el éxito de tareas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| MSE de validación (normalizado) | 0,00253 |
| Éxito en set de agarre retenido (40 episodios, ablación solo cierre) | 11/40 |
| Éxito en stack híbrido completo con agarre/transporte scriptado | 118/120 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo es de tamaño reducido (repo de 0,0 GB, anchura 128) y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) es sobredimensionada; el modelo está pensado para ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` o `CUDAExecutionProvider`), con ejemplo en `tracker_example.py`.
- Latencia y throughput: no disponible; el modelo debe operar a 30 Hz según el contrato de control, pero no se reportan medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HALO tracker (v8) | no disponible (red estrecha, anchura 128) | no aplica (control por tick) | MSE val 0,00253; 11/40 en ablación; 118/120 en stack híbrido | MIT | Hugging Face (ONNX + PyTorch) |
| HALO planner (SicoreAI) | no disponible | no disponible | no disponible | MIT (presumible, no confirmado) | Hugging Face |
| Políticas de imitation learning genéricas (p. ej. ACT, Diffusion Policy) | variable | no aplica | variable según tarea | variable | variable |

No se dispone de datos comparativos detallados con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Específico del robot**: el orden de articulaciones, límites, geometría de pinza y cámara de profundidad de muñeca de 120×160 corresponden al rig de entrenamiento. Un brazo o cámara distintos requieren reentrenamiento (el contrato de observación se mantiene).
- **Solo simulación**: no se ha validado con ruido de sensores reales, latencia ni dinámica real. No debe desplegarse en hardware sin validación previa.
- **No es una política de tarea**: sigue un plan y no tiene noción de éxito; debe emparejarse con un planificador.
- **Sin capacidades lingüísticas**: no soporta idiomas, tool calling ni razonamiento; los campos de idiomas y benchmarks de lenguaje no aplican.
- **Licencia MIT limitada**: cubre los pesos liberados y el código de ejemplo, pero no los activos fuente no publicados ni las especificaciones de contrato con los que se entrenó.
- **Riesgo de alucinación**: no aplica en el sentido de lenguaje, pero el modelo puede generar comandos articulares incorrectos si el plan o las observaciones están fuera de distribución.
- **Sin datos de sesgo**: no se reportan sesgos conocidos, aunque al ser un modelo de control específico de un rig, su generalización es limitada por diseño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicoreAI/halo-tracker
- Planificador asociado: https://huggingface.co/SicoreAI/halo-planner
- Ejemplo de ejecución: `tracker_example.py` (incluido en el repositorio del modelo)
- Informe de entrenamiento: `train_report.json` (incluido en el repositorio del modelo)
- Estadísticas de normalización: `norm_stats.json` (incluido en el repositorio del modelo)
