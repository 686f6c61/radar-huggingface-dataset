# PruhaNLP/SmolVLA-pickplace-blue-krill-demo

## Resumen

SmolVLA-pickplace-blue-krill-demo es un checkpoint de ajuste fino (SFT) del modelo base SmolVLA de LeRobot, desarrollado por el usuario PruhaNLP como demostración para el proyecto RoboSim at Home. Se trata de un modelo de visión-lenguaje-acción (VLA) orientado a robótica manipulativa: recibe observaciones visuales y una instrucción en lenguaje natural y emite comandos de acción de bajo nivel para un brazo robótico SO-ARM100 simulado en MuJoCo.

El modelo resuelve una tarea muy concreta y acotada: coger un frasco de aceite de krill azul y colocarlo dentro de una bandeja azul. No es un modelo de propósito general, sino un artefacto de demostración de un pipeline de entrenamiento, útil como referencia para reproducir flujos de SFT sobre SmolVLA. Cuenta con aproximadamente 450 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia actual es acotada: sirve como ejemplo reproducible de ajuste fino de un VLA pequeño sobre un robot de bajo coste (SO-ARM100), un patrón cada vez más común en investigación de robótica open source. No obstante, al ser un checkpoint de demostración con solo 12 descargas, debe tratarse como material educativo más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA de LeRobot; encoder de visión congelado durante el ajuste fino |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en inglés en el dataset de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA compacto de la familia SmolVLA que combina un encoder visual, un componente de lenguaje y un cabezal de acciones que predice comandos motores. En este ajuste fino el encoder de visión se mantiene congelado ("expert-only"), de modo que solo se entrenan las partes responsables de mapear la representación multimodal a acciones del robot. El entrenamiento se realizó sobre el dataset `PruhaNLP/pickplace-blue-krill-demo`, con 19.160 pasos de optimización, y el resultado es el checkpoint número 20 de esa ejecución.

El entorno de entrenamiento es el simulador MuJoCo con un brazo SO-ARM100, lo que implica que las acciones están adaptadas a la cinemática y al espacio de observación de ese robot concreto en simulación. No se dispone de información sobre el volumen de datos, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del congelado del encoder visual. Tampoco se documentan detalles sobre la tokenización de instrucciones ni la resolución de las imágenes de entrada.

## Capacidades

- Generación de acciones robóticas de manipulación (pick-and-place) a partir de observaciones visuales y una instrucción en lenguaje natural.
- Ejecución de una tarea específica: coger el frasco de aceite de krill azul y depositarlo en la bandeja azul.
- Control de un brazo SO-ARM100 en el simulador MuJoCo.
- Ajuste fino sobre un VLA preentrenado, lo que permite reutilizar el pipeline de entrenamiento para otras tareas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso explícito.
- No se documentan capacidades multilingües ni modos especiales como thinking, visión general o audio.

## Casos de uso

- Reproducción de experimentos de VLA: sirve como punto de partida para verificar que un pipeline de SFT sobre SmolVLA funciona correctamente antes de escalar a tareas propias.
- Docencia en robótica: permite a estudiantes inspeccionar un checkpoint entrenado y comparar el comportamiento en MuJoCo con el modelo base.
- Prueba de entornos simulados: útil para validar la integración de SO-ARM100 en MuJoCo y el formato de observaciones/acciones de LeRobot.
- Generación de datos sintéticos: puede ejecutarse en simulación para producir trayectorias de pick-and-place que alimenten otros entrenamientos.
- Benchmark interno de SFT: al ser un checkpoint intermedio (20), permite estudiar la evolución del entrenamiento y detectar sobreajuste o colapso de política.
- Demostración de bajo coste: ejemplo de cómo un VLA de ~450 M de parámetros puede abordar una tarea manipulativa concreta en hardware asequible simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en precisión completa (fp32) para 450 M de parámetros; menos de 1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria compartida puede ejecutar el modelo.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: librería `lerobot` (formato nativo), con posibilidad de exportación a otros runtimes; no se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI para este tipo de modelo VLA.
- Latencia y throughput estimados: no disponibles; dependen del simulador MuJoCo y del bucle de control, no solo del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA-pickplace-blue-krill-demo | 450 M | no disponible | Pick-and-place en SO-ARM100 (MuJoCo) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para ajuste fino | no disponible | Hugging Face |
| Otros VLA de robótica open source (p. ej. OpenVLA) | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de demostración: entrenado para una única tarea y un único robot simulado; no generaliza a otras tareas ni a hardware real sin reentrenamiento.
- Entrenado en MuJoCo: el gap sim-to-real no está evaluado y probablemente sea significativo.
- Sesgos conocidos: no documentados, pero el dataset de entrenamiento es una única tarea, lo que introduce un sesgo fuerte hacia esa configuración visual y de objetos.
- Riesgo de alucinación: en un VLA se traduce en acciones erráticas o fuera de distribución cuando la escena difiere de la de entrenamiento.
- Limitaciones de idioma: las instrucciones se entrenaron en inglés; no hay evidencia de soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales que conviene verificar.
- Caveat para producción: con 12 descargas y 0 likes, no hay validación comunitaria; no debe usarse como componente crítico sin evaluación propia.
- Checkpoint intermedio (20): no se indica que sea el mejor checkpoint de la ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PruhaNLP/SmolVLA-pickplace-blue-krill-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/PruhaNLP/pickplace-blue-krill-demo
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Proyecto RoboSim at Home: https://github.com/PruhaNLP/robosim-at-home
