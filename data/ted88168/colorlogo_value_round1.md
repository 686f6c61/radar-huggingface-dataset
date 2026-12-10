# ted88168/colorlogo_value_round1

## Resumen

Colorlogo Pi0.5 ACP Round 1 Value Model es un modelo de estimacion de valor de trayectoria desarrollado por el usuario ted88168 (vinculado al repositorio BurningDawn8888/lerobot-pi05-acp) para el entrenamiento de una politica robótica Advantage-Conditioned Policy (ACP) sobre la base de Pi0.5. No es una politica de control de robot: su funcion es estimar el progreso de tarea por fotograma, calcular ventajas a n pasos y generar etiquetas binarias de condicionamiento ACP que despues se usan para afinar Pi0.5.

El modelo se ha entrenado sobre el dataset ted88168/rollout_colorlogo_rl_round1, compuesto por 120 episodios y 137.200 fotogramas de una tarea de manipulacion de bloques de color con un brazo SO-101, con camara frontal y camara mano-ojo. La composicion de resultados incluye 51 exitos autononomos, 33 recuperaciones exitosas tras intervencion y 36 fallos, lo que proporciona senal tanto positiva como negativa para el aprendizaje de valor.

Con 1.147.607.163 parametros y un tamano de repositorio de 2,3 GB, se distribuye en formato safetensors bajo licencia Apache 2.0 y esta etiquetado como pipeline de robotica dentro de la libreria LeRobot. Su relevancia actual radica en que documenta un bucle experimental completo de RL offline con etiquetado de ventaja, una tecnica poco frecuente en el ecosistema open source de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de valor de trayectoria sobre base Pi0.5; detalles de capas no publicados) |
| Parametros totales | 1.147.607.163 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Biblioteca | LeRobot (compatibilidad 0.6.2) |
| Pipeline | robotics |
| Tamano del repositorio | 2,3 GB |
| Entradas | camara frontal y camara mano-ojo |
| Dataset de entrenamiento | ted88168/rollout_colorlogo_rl_round1 (120 episodios, 137.200 fotogramas) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo de valor: no se especifica si reutiliza el backbone de Pi0.5, si es un transformer de vision-lenguaje adaptado a regresion de valor o una cabeza separada sobre representaciones visuales. Lo que si se documenta es su papel funcional: recibe observaciones de dos camaras (frontal y mano-ojo) y produce una estimacion de valor por fotograma, a partir de la cual se derivan ventajas a n pasos y una etiqueta binaria ACP.

El entrenamiento se realizo durante 8.000 pasos con batch size de 8, optimizador AdamW, learning rate de 5e-5 y precision bfloat16, sobre 137.200 fotogramas procedentes de 120 episodios. La senal de supervision proviene de los resultados de episodio (exito autonomo, recuperacion tras intervencion humana y fallo), lo que constituye un esquema de RL offline basado en resultados. El bucle ACP completo contempla la recogida de episodios, el entrenamiento de este modelo de valor, la inferencia de valor y ventaja, la generacion de etiquetas binarias, el fine-tuning de Pi0.5 con prompts condicionados por ventaja y dropout de indicador, y la comparacion contra una linea base congelada en una matriz de robot real.

## Capacidades

- Estimacion de valor de trayectoria por fotograma para tareas de manipulacion robotica.
- Calculo de ventajas a n pasos a partir de las estimaciones de valor.
- Generacion de etiquetas binarias de condicionamiento ACP para el fine-tuning de Pi0.5.
- Procesamiento de observaciones multimodales de dos camaras (frontal y mano-ojo).
- Inferencia offline sobre copias de datasets compatibles mediante el flujo `lerobot-value-infer`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No es un modelo linguistico: no tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del dominio robotico.

## Casos de uso

- Etiquetado de ventaja para RL offline: el modelo se usa con `lerobot-value-infer` para anadir campos de valor, ventaja e indicador ACP a una copia de un dataset de rollouts, habilitando el entrenamiento de politicas condicionadas por ventaja sin recompensas densas.
- Fine-tuning de Pi0.5 con ACP: las etiquetas binarias generadas alimentan el entrenamiento de la politica con prompts condicionados por ventaja y dropout de indicador, comparando despues contra una linea base congelada.
- Filtrado de episodios de baja calidad: las estimaciones de valor permiten identificar trayectorias con progreso bajo o nulo y excluirlas de la mezcla de entrenamiento de la politica.
- Analisis de recuperaciones tras intervencion: al haberse entrenado con 33 recuperaciones exitosas, el modelo puede asignar valor a segmentos posteriores a una intervencion humana y estudiar como se recupera el progreso de tarea.
- Deteccion temprana de fallos en evaluacion offline: la curva de valor por fotograma permite marcar episodios que no progresan antes de desplegar la politica en el robot real.
- Investigacion reproducible en robotica open source: sirve como referencia metodologica para implementar bucles ACP sobre LeRobot en tareas de manipulacion con SO-101.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 1.147.607.163 parametros, en bfloat16 el peso ronda los 2,3 GB, por lo que la inferencia cabe previsiblemente en GPU consumer con 8 GB o mas, aunque no se confirma oficialmente.
- GPU recomendadas: no disponible; por tamano, una RTX 3090, RTX 4090 o A100 serian suficientes para inferencia, pero no hay validacion publicada.
- Cabe en GPU consumer: probablemente si, dado el tamano de 2,3 GB del repositorio, sin confirmacion del autor.
- Opciones de despliegue: flujo `lerobot-value-infer` del repositorio BurningDawn8888/lerobot-pi05-acp sobre LeRobot 0.6.2; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de estimacion de valor de trayectoria para robotica con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenado con un unico montaje SO-101 y una unica familia de tareas (bloques de color), por lo que la generalizacion a otros robots, tareas o entornos no esta garantizada.
- Puede aprender correlaciones espurias con el punto de vista de camara, la iluminacion, el fondo, el comportamiento de intervencion o la distribucion de tareas.
- Debe validarse sobre episodios reservados (held-out) antes de cualquier uso en produccion.
- No es un controlador de seguridad y no hace seguro el despliegue en robot real.
- Cualquier politica derivada requiere calibracion independiente, validacion de rangos de accion, pose de reinicio, mapeo de camaras y parada de emergencia.
- No debe pasarse directamente a `lerobot-rollout`: no es una politica de control.
- El modelo es experimental y no forma parte de las funcionalidades oficiales de Pi0.5.
- El numero de descargas (13) y de likes (0) indica una validacion comunitaria muy limitada.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantias implicitas ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ted88168/colorlogo_value_round1
- Dataset de entrenamiento: https://huggingface.co/datasets/ted88168/rollout_colorlogo_rl_round1
- Codigo fuente del bucle ACP: https://github.com/BurningDawn8888/lerobot-pi05-acp
- Evaluacion de etapa 6: https://huggingface.co/datasets/ted88168/rollout_colorlogo_stage6_eval
- Pool de entrenamiento de ronda 2: https://huggingface.co/datasets/ted88168/rollout_colorlogo_rl_round2_combined
