# s1ghhh/robotwin-corrective-pi05-scale-random500

## Resumen

robotwin-corrective-pi05-scale-random500 es un modelo de vision-lenguaje-accion (VLA) derivado de π0.5 y publicado en formato LeRobot por el usuario s1ghhh. Está entrenado para 10 tareas del benchmark de manipulación robótica RoboTwin 2.0 y forma parte de una curva de escala de datos que estudia el efecto de añadir demostraciones con escenas aleatorizadas sobre el rendimiento en políticas robóticas.

El modelo parte de los pesos base de π0.5 y se ajusta con 1500 demostraciones: 500 demos oficiales de escena limpia (clean_50), 500 demos limpias adicionales y 500 demos de escena aleatorizada (50 por tarea), durante 4500 pasos. Sobre una lista fija de 1000 episodios de test alcanza un 76,0 % de éxito en escenas limpias, un 58,6 % en escenas aleatorizadas y un 67,3 % en el agregado.

Es relevante porque cuantifica de forma explícita la brecha entre generalización en escena limpia y robustez ante variaciones visuales, un problema central en el despliegue de políticas VLA en entornos reales. El repositorio contiene 4.143.404.816 parámetros en safetensors (9,4 GB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (vision-lenguaje-accion), formato LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (LeRobot) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de π0.5, una política VLA que combina un backbone de visión-lenguaje con un cabezal de acciones, empaquetada en el formato LeRobot. El tokenizador referenciado en `policy_preprocessor.json` es `google/paligemma-3b-pt-224`, lo que sitúa el componente de visión-lenguaje en la familia PaliGemma. Los pesos se publican tal como salieron del entrenamiento, sin modificaciones.

El ajuste se realizó sobre 1500 demostraciones de RoboTwin 2.0 para 10 tareas: 500 demos oficiales de escena limpia, 500 demos limpias adicionales y 500 demos de escena aleatorizada (50 por tarea), con 4500 pasos de entrenamiento (3 pasos por demo). La model card indica que se trata de un punto de una curva de escala de datos; no se detalla la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones a partir de observaciones visuales e instrucciones de tarea para 10 tareas de RoboTwin 2.0.
- Percepción visual integrada mediante el backbone PaliGemma de 224 píxeles.
- Ejecución de políticas multi-paso en entornos de manipulación simulados.
- Robustez parcial ante escenas aleatorizadas (58,6 % de éxito), aunque inferior a la de escena limpia.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No se documentan capacidades de tool calling, agentes, multilingüismo, modo thinking, audio ni visión generalista fuera del pipeline robótico.

## Casos de uso

- Evaluación de robustez visual en simulación: usar el modelo como referencia para medir la caída de éxito entre escenas limpias (76,0 %) y aleatorizadas (58,6 %) en RoboTwin 2.0.
- Estudio de curvas de escala de datos: comparar este checkpoint (500 demos aleatorizadas) con otros puntos de la misma curva para decidir cuántos datos aleatorizados merece la pena recolectar.
- Baseline para investigación en políticas VLA: servir de punto de partida para fine-tuning en nuevas tareas de manipulación con el formato LeRobot.
- Pruebas de generalización a dominio: analizar qué tipos de aleatorización degradan más el rendimiento antes de transferir la política a un robot real.
- Docencia y reproducción de experimentos: replicar el protocolo de 1000 episodios con semillas fijas para validar resultados de forma determinista.
- Selección de políticas para producción simulada: elegir entre checkpoints según el equilibrio deseado entre rendimiento en condiciones controladas y tolerancia a variación.

## Benchmarks y rendimiento

Lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escena | Tasa de exito |
|---|---|
| Clean | 76,0 % |
| Randomized | 58,6 % |
| Global | 67,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con otros checkpoints de la misma curva.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.143 millones de parámetros en safetensors, los pesos en fp32 ocupan aproximadamente 16,6 GB; en bf16/fp16, unos 8,3 GB. El repo de 9,4 GB sugiere pesos en precisión de 16 bits más ficheros auxiliares.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en bf16.
- Cabe en GPU de consumo: sí, en bf16 en tarjetas con al menos 12-16 GB de VRAM, dependiendo del overhead de LeRobot y del tamaño de lote.
- Opciones de despliegue: LeRobot como librería principal; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no están orientados a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotwin-corrective-pi05-scale-random500 | 4.143 M | no disponible | 67,3 % global en RoboTwin 2.0 | no disponible | Hugging Face (s1ghhh) |
| π0.5 base | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Otros checkpoints de la curva de escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en 10 tareas de RoboTwin 2.0; no es un modelo generalista fuera de ese dominio.
- Brecha de robustez notable: 17,4 puntos porcentuales de caída entre escena limpia y aleatorizada.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Sin descargas ni likes registrados: no hay validación externa de la reproducibilidad de los resultados.
- `train_config.json` no está incluido y `pretrained_path` se ha anulado en `config.json`, lo que dificulta reproducir el entrenamiento exacto.
- Resultados medidos en simulación con una única semilla de entrenamiento; la transferencia a robot real no está documentada.
- Riesgo de sobreajuste a las tareas y semillas del benchmark; no se reportan métricas fuera de la lista fija de 1000 episodios.
- Idiomas soportados no disponibles; las instrucciones de tarea podrían estar limitadas al inglés del dataset original.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-scale-random500
- LeRobot (librería): https://github.com/huggingface/lerobot
- PaliGemma (tokenizador referenciado): https://huggingface.co/google/paligemma-3b-pt-224
- RoboTwin 2.0: no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
