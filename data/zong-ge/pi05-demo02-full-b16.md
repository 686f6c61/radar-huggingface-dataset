# Zong-ge/pi05-demo02-full-b16

## Resumen

Zong-ge/pi05-demo02-full-b16 es un paquete de despliegue de un ajuste fino completo del modelo de robotica pi05_base de LeRobot, orientado a una tarea concreta de manipulacion: recoger, entregar y colocar cuatro bloques de forma secuencial con un brazo robotico Piper. El modelo parte de la arquitectura pi0.5 (vision-language-action, VLA) y ha sido entrenado con 31 episodios de demostracion (60.315 fotogramas a 30 FPS) sobre una unica tarea textual, `handover_and_place`.

Se trata de un ajuste de todos los parametros (4.143.404.816 parametros entrenables), no de LoRA ni de expert-only, con batch 16, learning rate AdamW de 1e-5 con decaimiento a 1e-6 y checkpoint en el paso 10.000. El resultado reportado por el autor es una tasa de exito de 5/6 (83,33 %) en episodios completos de cuatro bloques, no en agarres individuales.

La relevancia practica es acotada: no es un modelo generalista, sino una politica de control especifica para un montaje fisico concreto. Resulta util como referencia reproducible de un pipeline completo de ajuste fino VLA con LeRobot, y como ejemplo de empaquetado de pesos, tokenizer y estadisticas de normalizacion listos para inferencia en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5) sobre base lerobot/pi05_base |
| Parametros totales | 4.143.404.816 entrenables (ajuste fino completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors de precision original) |
| Idiomas soportados | en, zh |
| Licencia | gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (model.safetensors, aprox. 9,35 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de pi05_base, la base VLA de LeRobot asociada a pi0.5. La entrada combina tres flujos RGB (camara frontal y dos camaras de muneca), un vector de estado de 14 dimensiones y una instruccion de tarea en texto (`handover_and_place`). La salida es un vector de 14 dimensiones con las posiciones absolutas objetivo de las seis articulaciones y la pinza de cada brazo (articulaciones en radianes, pinza en metros).

El entrenamiento usa el dataset demo02 con 31 episodios y 60.315 fotogramas muestreados a 30 FPS. Se actualizan todos los parametros con AdamW, learning rate de 1e-5 con decaimiento a 1e-6 y 100 pasos de warmup, batch de 16 y checkpoint final en el paso 10.000. No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de los episodios citados, ni si hubo RLHF o DPO; al tratarse de aprendizaje por imitacion (behavior cloning) sobre demostraciones, no se mencionan etapas de alineamiento por preferencias.

En inferencia se usa chunking de acciones: se predicen 50 pasos, se ejecutan los 40 primeros y se vuelve a predecir desde la ultima observacion, con `num_inference_steps=10`. El autor advierte que el checkpoint original guardaba `n_action_steps=25` por razones historicas, pero la interfaz de carga y evaluacion de este paquete usa 40. El paquete incluye estadisticas de normalizacion y desnormalizacion del checkpoint, tokenizer, manifiesto SHA-256 y scripts de verificacion; no incluye optimizador, datos de entrenamiento ni entorno Python completo.

## Capacidades

- Control robotico de manipulacion tipo pick-and-place: genera acciones articulares absolutas para dos brazos de 6 grados de libertad mas pinza.
- Ejecucion secuencial de una tarea compuesta: recoger, entregar y colocar cuatro bloques por episodio.
- Fusion multimodal de tres camaras RGB mas estado propioceptivo de 14 dimensiones.
- Condicionamiento por instruccion de texto (una unica tarea entrenada: `handover_and_place`).
- Prediccion en chunks de acciones con re-planificacion periodica desde la observacion mas reciente.
- Idiomas de la model card: ingles y chino; la instruccion de tarea usada es en ingles.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de software; es una politica de control, no un asistente.
- No se documentan capacidades de vision general, audio ni modo thinking.

## Casos de uso

- Reproduccion de un pipeline VLA completo: sirve como referencia de extremo a extremo (descarga, carga, normalizacion, chunking) para equipos que quieran montar su propio ajuste fino de pi05_base con LeRobot.
- Demostracion de pick-and-place multiobjeto en laboratorio: el modelo ejecuta la secuencia de cuatro bloques con una tasa reportada de 5/6 episodios completos, adecuado para validar montajes fisicos y calibracion de camaras.
- Base para ajustes finos adicionales: al distribuir pesos completos y no solo adaptadores, puede reutilizarse como punto de partida para otras tareas de manipulacion con el mismo robot Piper.
- Evaluacion comparativa de estrategias de inferencia: permite medir el efecto de `n_action_steps` (25 frente a 40) y de `chunk_size` sobre la estabilidad del control.
- Docencia e investigacion en robotica: ejemplo concreto de behavior cloning sobre demostraciones teleoperadas, con estadisticas de normalizacion incluidas y verificacion de integridad por SHA-256.
- Integracion en un stack de control propio: la interfaz devuelve acciones en CPU listas para enviar al robot, de modo que puede insertarse en un bucle de control existente que gestione limites, seguridad y comunicacion CAN.
- Validacion de empaquetado reproducible: los ficheros `MANIFEST.json` y `verify_package.py` permiten comprobar la integridad de los 9 GB de pesos antes de desplegar.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Exito en episodio completo (4 bloques) | 5/6 (83,33 %) | Evaluacion del autor, inferencia con chunk_size=50, n_action_steps=40, num_inference_steps=10 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). La unica metrica reportada es la tasa de exito en robot real descrita arriba, sin comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 9,35 GB en safetensors; con activaciones y buffers de las tres camaras a 480x640 en float32 se requiere previsiblemente mas de 12 GB, aunque el autor no publica una cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 24 GB o mas (RTX 4090, A100, H100) es el entorno razonable, pero no esta confirmado por el autor.
- Cabe en GPU de consumo: probable en tarjetas de 24 GB si se ejecuta en precision original; no confirmado ni documentado.
- Opciones de despliegue: el paquete esta pensado para LeRobot con PyTorch y CUDA, mediante `load_policy` o `pi05_inference.Pi05Runner`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica VLA de este tipo.
- Latencia y throughput: no disponibles. Solo se documenta la configuracion de inferencia (50 acciones predichas, 40 ejecutadas, 10 pasos de inferencia) y que la salida se devuelve en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zong-ge/pi05-demo02-full-b16 | 4.143.404.816 entrenables | no disponible | Pick-and-place con Piper, una tarea | gemma | Hugging Face, repo del autor |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA generalista base | segun model card upstream | Hugging Face (LeRobot) |
| Otros ajustes de pi0.5 | no disponible | no disponible | Manipulacion diversa | variable | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de tarea unica: solo ha sido entrenado para `handover_and_place` con cuatro bloques y el robot Piper; no generaliza a otras tareas, objetos o morfologias sin nuevo ajuste.
- Sobreajuste al montaje fisico: cambios en camaras, iluminacion, calibracion o posicion de los objetos pueden degradar el rendimiento; la tasa de 5/6 corresponde a un unico montaje y a una evaluacion del propio autor.
- No es un controlador completo: el paquete no incluye drivers CAN, drivers de camara, limites de articulacion ni programa de envio de acciones; el autor pide usar los sistemas de parada de emergencia y seguridad de la plataforma.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas: al ser una politica generativa, puede producir trayectorias fuera de rango si la observacion se sale de la distribucion de entrenamiento; no hay validacion de seguridad integrada.
- Sesgos: no documentados; el dataset es pequeno (31 episodios) y de un unico operador y entorno, lo que limita la diversidad de demostraciones.
- Contexto e idioma: la instruccion de tarea esta en ingles y es fija; el soporte de chino figura en la model card pero no se detalla su uso en esta tarea.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de uso de Gemma, que se aplican tambien a este ajuste fino; no puede relicenciarse como Apache o MIT.
- Verificacion no repetida: el autor indica que la publicacion solo reorganiza rutas y puntos de entrada, sin repetir pruebas CUDA ni de robot para la configuracion de 40 pasos; los registros de carga corresponden a la configuracion anterior de 25 pasos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zong-ge/pi05-demo02-full-b16
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (libreria y repositorio): no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
