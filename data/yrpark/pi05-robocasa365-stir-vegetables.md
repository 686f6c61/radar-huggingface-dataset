# yrpark/pi05-robocasa365-stir-vegetables

## Resumen

`yrpark/pi05-robocasa365-stir-vegetables` es un checkpoint de política robótica de un solo cometido, derivado de π0.5 (openpi) mediante ajuste fino con LoRA sobre Gemma 2B más un experto de acciones de 300 M de parámetros. Lo publica el usuario de Hugging Face `yrpark` y se ha entrenado sobre las demostraciones del cometido `StirVegetables` del conjunto RoboCasa365, en tareas de cocina con un robot Franka Panda equipado con pinza Omron.

El modelo recibe tres vistas de cámara (agentview izquierda como vista base, cámara en la muñeca y agentview derecha), un vector de estado de 16 dimensiones y la descripción textual de la tarea como prompt; produce una secuencia de acciones de 12 dimensiones (rellenadas a 32) con un horizonte de predicción de 50 pasos. Es relevante porque demuestra la aplicación de una política vision-language-action de tipo flow matching, ajustada con LoRA y entrenamiento barato (20 000 pasos, batch 64), a un entorno simulado de manipulación doméstica, lo que permite reproducir y comparar el ajuste de π0.5 en tareas concretas con un único archivo de 6,3 GB.

No se ha publicado información sobre licencia, idiomas ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: π0.5 (openpi) con backbone Gemma 2B y experto de acciones de 300 M |
| Parametros totales | No disponible (aproximadamente 2,3 G en el backbone Gemma 2B más 300 M del experto de acciones) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (horizonte de acciones de 50 pasos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompt textual de tarea; idioma de entrenamiento no especificado) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint openpi (`19999/params` y `19999/assets` con estadísticas de normalización); tamaño del repo 6,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` (π0.5 de openpi) y aplica LoRA sobre el backbone de lenguaje Gemma 2B y el experto de acciones de 300 M, lo que reduce el coste de ajuste frente a un fine-tuning completo. Las entradas son tres imágenes RGB (agentview izquierda como base, cámara en la muñeca y agentview derecha), un estado de 16 dimensiones y un prompt textual con la descripción de la tarea. La salida es una acción de 12 dimensiones del entorno RoboCasa, rellenada a 32, con un horizonte de predicción de 50 pasos.

El entrenamiento utiliza 501 episodios de demostraciones del cometido `StirVegetables` (tareas target/composite de RoboCasa365) en formato LeRobot v2.1 con robot PandaOmron. Se ejecutaron 20 000 pasos con batch 64, optimizador AdamW con recorte de gradiente de 1,0 y una planificación coseno de learning rate de 5e-5 a 5e-6 con 1 000 pasos de warm-up. La configuración correspondiente es `pi05_robocasa_StirVegetables` en `src/openpi/training/config.py` del repositorio tactile_base. No se detalla en la información disponible si hubo etapas adicionales de RLHF/DPO, composición del dataset más allá de los episodios indicados ni innovaciones técnicas concretas más allá del uso de LoRA.

## Capacidades

- Control robótico de manipulación de un solo cometido: ejecución del cometido `StirVegetables` en el simulado RoboCasa365.
- Fusión de tres vistas de cámara (vista base izquierda, muñeca y vista derecha) junto con estado propioceptivo de 16 dimensiones.
- Condicionamiento por prompt textual de tarea (descripción del cometido).
- Predicción de acciones de 12 dimensiones (rellenadas a 32) con horizonte de 50 pasos.
- Ajuste eficiente mediante LoRA sobre un modelo preentrenado (Gemma 2B más experto de acciones).
- Capacidad multilingüe, tool calling, agentes, visión general y otras habilidades de propósito general: no disponibles; el modelo está especializado en la tarea de control.

## Casos de uso

- Replicación de experimentos pan-beneficio de políticas VLA: investigadores que quieran reproducir el ajuste de π0.5 con LoRA en un cometido concreto de RoboCasa365 pueden cargar este checkpoint con la configuración `pi05_robocasa_StirVegetables` y validar el pipeline openpi sobre 501 episodios de demostración.
- Línea base para comparativas de métodos de ajuste: sirve como referencia single-task para medir el efecto de técnicas como LoRA, distintos learning rates o número de pasos sobre el éxito en `StirVegetables`.
- Estudio de transferencia de políticas preentrenadas: al partir de `pi05_base` y ajustarse a una tarea doméstica simulada, permite analizar cuánto conocimiento de control se transfiere desde el preentrenamiento generalista de π0.5.
- Experimentos de visión multi-cámara en simulación: el uso de tres vistas (incluida la de muñeca) y estado de 16 dimensiones permite estudiar la contribución de cada cámara a la precisión de la acción de 12 dimensiones.
- Integración en entornos de evaluación de robótica con LeRobot v2.1: los assets de normalización (`19999/assets`) facilitan la aplicación directa de las estadísticas de estado y acción sobre rollouts en RoboCasa365.
- Generación de datos sintéticos controlados: al ser una política especializada en un cometido concreto, puede emplearse para generar trayectorias adicionales en el simulador y estudiar su diversidad frente a las demostraciones originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 6,3 GB, coherente con un backbone de aproximadamente 2 a 2,5 G de parámetros en precisión de 32 o 16 bits; la VRAM necesaria para inferencia no está indicada por el autor.
- VRAM estimada: no disponible de forma explícita; por el tamaño del repo, se espera que la carga en float16 requiera del orden de 5 a 6 GB de pesos más los búferes de inferencia, aunque el autor no lo confirma.
- GPU recomendadas: no indicadas. Por el tamaño del modelo, sería habitual usar una GPU de consumo con más de 8 GB para float16; los detalles no están disponibles.
- Cabe en GPU de consumo: no confirmado; no hay información publicada.
- Opciones de despliegue: el checkpoint se distribuye en formato openpi (`19999/params` y `19999/assets`) y está pensado para usarse con el ecosistema openpi, no con formatos GGUF o safetensors estándar de llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparaciones con otros modelos ni resultados que permitan situarlo frente a políticas VLA como π0.5 base, π0 o alternativas similares de RoboCasa.

## Limitaciones y advertencias

- Modelo de un solo cometido: está ajustado específicamente para `StirVegetables` en RoboCasa365; no se espera generalización a otras tareas, entornos o robots fuera de esa configuración.
- Dependencia de entradas concretas: requiere tres vistas de cámara (incluida la de muñeca) y estado de 16 dimensiones; cambiar el conjunto de sensores invalida el uso previsto.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse al autor original de openpi/π0.5 y al propio publicador.
- Sesgos conocidos: no se documentan sesgos en la información disponible; al ser un modelo entrenado en demostraciones de un simulado concreto, heredará los sesgos de esas trayectorias y del entorno de simulación.
- Riesgo de alucinación y control incorrecto: en un modelo de acciones, los fallos se manifiestan como movimientos no seguros o incompletos; no se han publicado métricas de tasa de éxito ni de robustez.
- Evaluación ausente: no se han publicado resultados de benchmarks ni curvas de entrenamiento, por lo que no se puede verificar el rendimiento ni la convergencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: indica que no ha pasado por una revisión de la comunidad.
- Formato propietario de openpi: necesita el ecosistema openpi y la configuración `pi05_robocasa_StirVegetables`; no es un checkpoint directamente utilizable con vLLM o Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-stir-vegetables
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, repositorio o demo) asociados al modelo.
