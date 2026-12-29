# qj-robots/PoliWAM-preview-v0

## Resumen

PoliWAM-preview-v0 es un modelo de tipo world-action model (WAM) para robótica desarrollado por qj-robots, publicado en Hugging Face como vista previa. Se presenta como un modelo único capaz de controlar un brazo robótico en distintos escenarios (una cocina simulada, un escritorio y una cesta) a partir de instrucciones en texto e imágenes de cámara, sin cambiar de pesos entre tareas.

El modelo parte de Wan-AI/Wan2.2-TI2V-5B-Diffusers y se ha preentrenado con datos de manipulación robótica de DROID y ajustado después en tres tareas de LIBERO (cesta, estudio y cocina). Combina la instrucción, las observaciones de doble vista y el estado del robot para predecir cómo evolucionará la escena y qué acciones ejecutar a continuación, en un bucle de reobservación y ajuste tras cada segmento corto de movimiento.

Es relevante como ejemplo de integración de modelos generativos de vídeo (Wan 2.2) en el dominio de la robótica, donde un mismo modelo responde a instrucciones en lenguaje natural y produce comandos de control `OSC_POSE` de LIBERO. El autor reporta una tasa de éxito del 81,33 % (122 de 150 pruebas independientes) en las tres tareas de simulación entrenadas, aunque advierte explícitamente de que el modelo no está destinado a uso directo en dispositivos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `wan_temporal_action` sobre base Wan-AI/Wan2.2-TI2V-5B-Diffusers; detalles internos no disponibles |
| Parametros totales | No disponible (el autor no publica el recuento verificado; el repo declara 45,7 GB y archivos de modelo de aproximadamente 34,22 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada por ventana de 9 frames a 20 Hz, con imagen `agentview` y `robot0_eye_in_hand`, instrucción y estado de 7 dimensiones; salida de secuencia de 16 pasos de acción) |
| Tipos de cuantizacion | No disponible; el autor indica conservar la precisión por defecto del modelo |
| Idiomas soportados | No disponibles (la card muestra documentación en chino e inglés; las instrucciones de tarea se dan en texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers, pipeline `robotics`) |

## Arquitectura y entrenamiento

PoliWAM-preview-v0 se construye sobre Wan-AI/Wan2.2-TI2V-5B-Diffusers, un modelo de generación de vídeo imagen-a-vídeo de 5B parámetros de la familia Wan 2.2 (la arquitectura concreta del wrapper `wan_temporal_action` no está documentada en detalle en la información disponible). El modelo recibe una historia temporal de 9 observaciones a 20 Hz, cada una formada por dos vistas RGB (muñeca y vista global), además de la instrucción textual y un vector de estado de 7 dimensiones (posiciones de articulación en radianes y apertura de pinza en metros), y devuelve una secuencia de 16 comandos `OSC_POSE` de 7 dimensiones cada uno.

El entrenamiento es en dos fases: preentrenamiento sobre datos robóticos de manipulación de DROID, seguido de ajuste conjunto (fine-tuning conjunto) sobre tres tareas de LIBERO (cesta en el suelo, estantería de estudio y hornilla de cocina). El autor muestra una curva de pérdida del preentrenamiento en DROID, pero no detalla el número de pasos, el volumen de datos ni el uso de RLHF/DPO u otros métodos de alineación. No se describen innovaciones técnicas adicionales más allá del esquema de predicción de cambios de escena y de acciones a partir de la historia visual y la instrucción.

## Capacidades

- Interpretación de instrucciones en lenguaje natural referidas a tareas de manipulación robótica (abrir la hornilla y colocar una cafetera, guardar un libro en la estantería, colocar un objeto en la cesta).
- Predicción de la evolución de la escena a partir de la historia visual y de la instrucción, integrando dos vistas de cámara (`agentview` y `robot0_eye_in_hand`).
- Generación de secuencias de comandos de control robótico `OSC_POSE` de 7 dimensiones (16 pasos por inferencia).
- Operación en bucle cerrado: reobservación tras cada tramo corto de movimiento para reajustar la acción.
- Condicionamiento multimodal (texto, imágenes RGB y estado de articulaciones/pinza).
- No hay evidencia en la información disponible de tool calling, function calling, razonamiento multi-paso general, visión de propósito general ni capacidades de audio. Tampoco se declara soporte multilingüe formal.

## Casos de uso

- Aprendizaje y evaluación de world-action models en robótica: el modelo sirve como referencia reproducible en LIBERO con tres tareas y métricas publicadas (122/150), útil para comparar métodos de condicionamiento visual y textual.
- Investigación en políticas robóticas guiadas por lenguaje: permite estudiar cómo un mismo conjunto de pesos generaliza entre tareas (cesta, estudio, cocina) y cómo influye la ventana de observación de 9 frames a 20 Hz en la precisión del control.
- Generación de demonios sintéticas de trayectorias: la salida de 16 comandos `OSC_POSE` puede usarse para generar secuencias de acciones etiquetadas en el simulador y ampliar conjuntos de datos de entrenamiento.
- Calibración de entornos simulados: al predecir la evolución de la escena además de la acción, permite contrastar la coherencia entre la predicción visual y la ejecución en el simulador.
- Prototipado de sistemas de doble vista: el esquema `agentview` + muñeca a 20 Hz sirve como plantilla para pipeline de percepción y control en nuevos escenarios simulados.
- Evaluación de riesgos de generalización: permite medir el degradado entre tareas fáciles (100 % en cesta) y difíciles (56 % en estantería) como referencia para tareas de precisión.

## Benchmarks y rendimiento

Resultados reportados por el autor en LIBERO, tres tareas entrenadas con 50 estados iniciales independientes cada una:

| Tarea | Pruebas independientes | Fase de desarrollo |
|---|---:|---:|
| Cesta (colocar objeto) | 50/50 (100 %) | 15/15 (100 %) |
| Estantería (libro en compartimento trasero) | 28/50 (56 %) | 11/15 (73,33 %) |
| Cocina (encender hornilla y colocar cafetera) | 44/50 (88 %) | 13/15 (86,67 %) |
| **Total** | **122/150 (81,33 %)** | **39/45 (86,67 %)** |

Las 45 pruebas de desarrollo se emplearon para seleccionar el modelo y no se cuentan como pruebas independientes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo contiene unos 34,22 GB de pesos en su precisión por defecto y el repositorio ocupa 45,7 GB; con pesos en fp16/bf16 haría falta una GPU con memoria igual o superior a los pesos más el estado de activación (no hay cifras publicadas).
- GPU recomendadas: tarjetas con ≥ 48 GB de memoria (por ejemplo A100 80 GB, H100 80 GB o L40S 48 GB) para cargar los pesos por defecto; no se proporcionan datos específicos del autor.
- GPU de consumo: previsiblemente no cabe en la mayoría de GPUs consumer (RTX 4090 con 24 GB) si se mantiene la precisión por defecto; se requeriría cuantización, que no está documentada ni validada por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `AutoModel`/`AutoProcessor`, según el ejemplo del autor. No hay documentación de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PoliWAM-preview-v0 | World-action model sobre Wan 2.2 | No disponible (repo 45,7 GB) | Secuencia de 9 observaciones | 81,33 % (tres tareas) | No disponible | Hugging Face (`qj-robots/PoliWAM-preview-v0`) |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | Generación de vídeo imagen-a-vídeo | 5B | No disponible | No aplica | No disponible | Hugging Face |
| OpenVLA / otros VLA de robótica | Vision-language-action | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| pi0 / Octo (referencias robóticas del sector) | Políticas de manipulación | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas cuantitativas con otros modelo VLA/WAM más allá de la relación con su modelo base.

## Limitaciones y advertencias

- Los resultados (81,33 %) se limitan a las tres tareas de simulación sobre las que se ha entrenado; el autor indica que no representan el rendimiento en robots reales ni en tareas nuevas.
- El modelo produce comandos `OSC_POSE` de LIBERO y el autor advierte de que no deben usarse directamente en hardware real.
- Licencia no declarada: no se puede confirmar la viabilidad de uso comercial ni las restricciones derivadas del modelo base Wan 2.2.
- Al ser una vista previa (`preview-v0`), cabe esperar cambios en pesos, código y API (`predict_action`, procesador, dimensiones de salida).
- Idiomas de las instrucciones no declarados; la card está en chino e inglés.
- Riesgo de alucinación: al derivar de un modelo de vídeo generativo y predecir la evolución de la escena, las predicciones pueden ser visualmente plausibles pero incorrectas para la ejecución robótica.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en local; el README pide revisar dependencias y código antes de ejecutar.
- La precisión y la cuantización no están validadas por el autor, y la memoria necesaria para despliegue es elevada (≈ 34 GB en pesos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qj-robots/PoliWAM-preview-v0
- README en inglés: https://huggingface.co/qj-robots/PoliWAM-preview-v0/blob/main/README.en.md
- Evaluación detallada (commit): https://huggingface.co/qj-robots/PoliWAM-preview-v0/blob/db7b31669694145379c89928e6e7c307f710989b/README.md
- Versión LIBERO-Goal antigua: https://huggingface.co/qj-robots/PoliWAM-preview-v0/tree/a17290c0c67ebfb74d65542355c685daddd40e78
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset DROID: https://droid-dataset.github.io/
- Dataset LIBERO: https://huggingface.co/datasets/yifengzhu-hf/LIBERO-datasets
