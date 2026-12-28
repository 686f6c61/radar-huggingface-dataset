# yrpark/pi05-robocasa365-weigh-ingredients

## Resumen

pi0.5 sobre RoboCasa365 `WeighIngredients` (r1) es un checkpoint de robotica de tipo vision-language-action (VLA) desarrollado por el usuario yrpark sobre la base de openpi, la libreria de modelos de politica de Physical Intelligence. El modelo parte de la inicializacion `pi05_base` y se especializa en una unica tarea de manipulacion: pesar ingredientes en un entorno simulado de cocina RoboCasa365 con un robot PandaOmron.

Se trata de un ajuste fino con LoRA sobre el backbone Gemma 2B y un experto de acciones de 300M de parametros, entrenado durante 20.000 pasos sobre 504 episodios en formato LeRobot v2.1. El repositorio, de 6,3 GB, contiene los pesos del paso 19999 junto con las estadisticas de normalizacion necesarias para la inferencia.

Su relevancia es acotada pero tecnica: sirve como ejemplo publico de receta de entrenamiento de pi0.5 para una tarea concreta de RoboCasa365 (`WeighIngredients`, categoria target/composite), con configuracion reproducible disponible en `src/openpi/training/config.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): backbone Gemma 2B con LoRA + experto de acciones de 300M parametros (openpi, pi0.5) |
| Parametros totales | No disponible (2B + 300M segun model card, sin cifra exacta de totales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de prediccion de acciones de 50 pasos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Directorio `19999/params` + `19999/assets` (formato nativo openpi; no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un backbone de lenguaje-visual Gemma 2B ajustado con LoRA que se combina con un experto de acciones de 300M parametros. Las entradas son tres vistas de camara (agentview-left como base, eye-in-hand de muneca y agentview-right), un vector de estado de 16 dimensiones y un prompt de texto con la descripcion de la tarea. Las salidas son acciones de 12 dimensiones de RoboCasa, rellenadas (padded) a 32 dimensiones, con un horizonte de 50 pasos.

El entrenamiento se realizo sobre 504 episodios de demostraciones de la tarea `WeighIngredients` de RoboCasa365 en formato LeRobot v2.1, con el robot PandaOmron. Se ejecutaron 20.000 pasos con tamano de lote 64, AdamW con clipping en 1.0 y una tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up. No se menciona el uso de RLHF, DPO ni tecnicas adicionales como decodificacion especulativa. La configuracion `pi05_robocasa_WeighIngredients` reside en `src/openpi/training/config.py` del repositorio tactile_base.

## Capacidades

- Prediccion de acciones roboticas de 12 dimensiones (padded a 32) para el robot PandaOmron en RoboCasa.
- Procesamiento multimodal: tres vistas de camara (base izquierda, muneca eye-in-hand, base derecha) mas estado de 16 dimensiones.
- Condicionamiento por prompt de texto con la descripcion de la tarea.
- Horizonte de accion de 50 pasos por inferencia.
- Especializacion en una unica tarea: `WeighIngredients` (pesar ingredientes) en RoboCasa365.
- No se describe soporte de tool calling, agentes multi-paso ni capacidades conversacionales generales.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de pi0.5 en RoboCasa365: utilizar el checkpoint como referencia para medir el rendimiento de pi0.5 en la tarea `WeighIngredients` (categoria target/composite) dentro de la suite RoboCasa365.
- Reproduccion de la receta de ajuste fino: replicar el pipeline LoRA sobre Gemma 2B + experto de acciones de 300M con los hiperparametros documentados (20.000 pasos, batch 64, lr coseno 5e-5 a 5e-6) para adaptar pi0.5 a otras tareas de manipulacion.
- Base de partida para ajuste fino adicional: como el modelo ya esta ajustado a `WeighIngredients`, puede servir como checkpoint intermedio para tareas relacionadas con manipulacion de ingredientes o cocina simulada.
- Generacion de datos sinteticos en simulacion: ejecutar el modelo en RoboCasa365 para generar trayectorias de pesado de ingredientes que alimenten siguientes ciclos de entrenamiento.
- Pruebas de integracion VLA en pipelines de simulacion: integrar el modelo en un bucle de control por horizonte de 50 acciones con entrada de tres camaras y vector de estado de 16 dimensiones.
- Estudio comparativo de especializacion por tarea: comparar un pi0.5 con LoRA de tarea unica frente a `pi05_base` sin ajustar para medir la ganancia de especializacion en RoboCasa365.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como orientacion, el repositorio ocupa 6,3 GB y el modelo incluye un backbone de 2B y un experto de 300M; el requisito real depende del formato y de las tres vistas de camara, pero no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: openpi (formato nativo de pesos `19999/params` + `19999/assets`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento, licencia ni especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Aspecto | pi05-robocasa365-weigh-ingredients | pi05_base | Otros VLA de RoboCasa365 |
|---|---|---|---|
| Base | pi0.5 (Gemma 2B LoRA + 300M) | pi0.5 | No disponible |
| Tarea | `WeighIngredients` (unica) | Multiples (base) | No disponible |
| Datos de ajuste | 504 episodios RoboCasa365, 20k pasos | Preentrenamiento general | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Rendimiento | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de tarea unica: solo `WeighIngredients` en RoboCasa365 con PandaOmron; no es un modelo generalista.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- No se documentan sesgos, datos de rendimiento ni evaluaciones de robustez.
- Riesgo de alucinacion/ejecucion incorrecta: no hay metricas de exito de tarea publicadas en la model card.
- Entradas fijas: requiere exactamente las tres vistas de camara, vector de estado de 16 dimensiones y prompt de tarea; no se documenta tolerancia a entradas alternativas.
- Repo de bajo uso (0 descargas, 0 likes) y creado el 2026-12-28: sin validacion externa conocida.
- Cuantizacion no disponible: no hay pesos GGUF ni safetensors documentados para despliegue ligero.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-weigh-ingredients
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
