# tc-huang-mahjong/pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_30

## Resumen

pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_30 es un ajuste fino del modelo de robotica pi0.5 (lerobot/pi05_base), desarrollado por el usuario tc-huang-mahjong dentro de un proyecto de investigacion sobre manipulacion robotica en el juego del mahjong. El modelo se entrena sobre el dataset mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5, generado en simulacion con Isaac Lab y orientado a tareas de coger y colocar fichas de mahjong con el brazo robotico SO-101. No es un modelo de lenguaje general, sino una politica visomotora (vision-language-action) para control de robots.

La relevancia es acotada: se trata de un experimento de investigacion reproducible (codigo y configuracion de entrenamiento publicados) que demuestra el flujo de trabajo de LeRobot v0.7.0 para ajustar pi0.5 sobre datos sinteticos de simulacion. La nomenclatura del repositorio codifica detalles del experimento: variacion de offsets, vista dividida de la camara frontal (split shares 40/30), detour y configuracion de rack 07 con doses.

El modelo hereda la arquitectura pi0.5, basada en PaliGemma, con un codificador de vision y un decodificador de acciones. Su utilidad practica esta limitada al dominio especifico de la tarea simulada de mahjong; no dispone de benchmarks publicados ni de descargas, y su licencia Gemma impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, basada en PaliGemma) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32, autocast bf16 en entrenamiento) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/pi05_base y se ajusta con LeRobot v0.7.0 mediante el script lerobot_train_mahjong.py. La arquitectura es pi0.5, una politica visomotora construida sobre PaliGemma que combina un codificador de vision con un decodificador de acciones para generar comandos motores a partir de observaciones visuales. El preprocesador no recorta las camaras; en su lugar, la observacion observation.images.front_cam se presenta como dos vistas solapadas, front_cam y front_cam_right, cada una de 224 x 224 pixeles cuadrados (src/models/split_camera.py).

El entrenamiento se realizo durante 30.000 pasos con batch de 12, precision mixta bf16 y optimizador fusionado, con un scheduler de decaimiento a 30.000 pasos, congelacion del codificador de vision desactivada, gradient checkpointing desactivado y compilacion del modelo activada en modo default. Se reservo un 10 por ciento del dataset como split de evaluacion (eval_steps=1000, max_eval_samples=1024) y se uso semilla 1000. Los pesos y el estado del optimizador estan en float32. El checkpoint final esta en la rama main y cada guardado intermedio (cada 5.000 pasos) en ramas step-<step>. Los fotogramas de entrenamiento usan caras de fichas de mahjong adaptadas de Mahjong_eg_TW.jpg (Cangjie6, CC BY-SA 4.0).

## Capacidades

- Control visomotor de un brazo robotico SO-101 en simulacion para tareas de manipulacion de fichas de mahjong.
- Percepcion visual a partir de dos vistas de camara frontal (front_cam y front_cam_right) de 224 x 224.
- Generacion de acciones motoras condicionadas por observacion visual e instruccion de tarea.
- Ajuste fino sobre politica pi0.5 preentrenada, con capacidad de generalizacion limitada al dominio del dataset.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes de lenguaje.
- Capacidades multilingues: no disponibles (modelo de robotica).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del control robotico.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el modelo sirve como referencia reproducible para estudiar como pi0.5 se adapta a tareas de manipulacion con datos sinteticos de Isaac Lab, gracias a la configuracion de entrenamiento publicada.
- Evaluacion de politicas visomotoras en simulacion: permite comparar variantes del mismo experimento (offsets, detour, split de camara) sobre el mismo dataset y protocolo de evaluacion.
- Desarrollo de pipelines de entrenamiento con LeRobot: el repositorio documenta argumentos, versiones y estructura de ramas por checkpoint, util para validar flujos de trabajo de LeRobot v0.7.0.
- Manipulacion de objetos pequenos: la tarea de fichas de mahjong ejercita el agarre y colocacion precisa con el SO-101, escenario relevante para robotica de montaje.
- Generacion de datos sinteticos: el dataset asociado puede reutilizarse para entrenar otras politicas o aumentar la variabilidad de experimentos de manipulacion.
- Docencia y formacion: como ejemplo completo de ajuste fino de un modelo VLA con configuracion abierta, util en cursos de robotica y aprendizaje automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos se almacenan en float32; el tamano exacto del modelo pi0.5 no se especifica en la informacion proporcionada).
- GPU recomendadas: no disponible. El entrenamiento uso precision mixta bf16, lo que sugiere GPUs con soporte bf16 (por ejemplo, familias Ampere o posteriores), pero no se especifica el hardware concreto.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (libreria oficial); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica robotica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_mahjong_v1_... (este modelo) | no disponible | no disponible | Manipulacion de mahjong en simulacion | gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Politica VLA general | gemma | Hugging Face |
| Otros ajustes de pi0.5 en LeRobot | no disponible | no disponible | Politicas roboticas especificas | gemma | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: entrenado exclusivamente para la tarea de mahjong en simulacion; no generaliza a otras tareas roboticas sin reentrenamiento.
- Sin benchmarks ni evaluaciones publicas: no hay evidencia cuantitativa de rendimiento mas alla del split de evaluacion interno.
- Sin descargas ni validacion por la comunidad: el repositorio tiene 0 descargas y 0 likes, lo que limita la confianza en su calidad.
- Riesgo de sobreajuste al simulador: los datos provienen de Isaac Lab; el rendimiento en un robot fisico no esta validado.
- Licencia Gemma: el uso esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con restricciones para uso comercial y ciertos fines.
- Dependencia de la version de LeRobot: el modelo requiere LeRobot v0.7.0 y una configuracion de preprocesador concreta (vista dividida de camara), lo que complica su reutilizacion fuera de ese entorno.
- Contenido de terceros: las caras de las fichas de mahjong derivan de una imagen CC BY-SA 4.0, con obligaciones de atribucion.
- Idiomas y contexto: no aplica como modelo de lenguaje; no debe usarse para generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc-huang-mahjong/pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_30
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/tc-huang-mahjong/mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5
- Codigo del proyecto (commit): https://github.com/tc-huang/mahjong-lab/tree/e7766d26b1af0f2fb99e8f0ebac47fbe36dbcaa7
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Imagen de fichas de mahjong (Cangjie6): https://commons.wikimedia.org/wiki/File:Mahjong_eg_TW.jpg
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
