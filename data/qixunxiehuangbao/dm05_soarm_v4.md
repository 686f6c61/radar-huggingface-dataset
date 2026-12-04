# qixunxiehuangbao/dm05_soarm_v4

## Resumen

DM0.5 SO-ARM v4 es un adaptador LoRA de tipo "action expert" construido sobre el modelo base `lerobot/dm05_base`, un modelo de politica robotica de la familia DM0.5 distribuido a traves de la libreria LeRobot. Lo publica el usuario de Hugging Face `qixunxiehuangbao` y esta especializado en una unica tarea de manipulacion con un brazo robotico SO-ARM v4: coger un tubo de ensayo y depositarlo en una caja. No es un modelo de lenguaje general, sino un modulo de control motor que traduce observaciones visuales y de estado articular en acciones de robot.

El adaptador se ha entrenado durante 50.000 pasos de optimizacion sobre 100 demostraciones de un solo brazo (39.280 fotogramas) a 30 Hz, con rango LoRA 16 y alpha 32. Consume dos camaras (frontal y de muneca) a 848 x 480 y seis valores de estado articular, y emite seis acciones (angulos articulares en grados y apertura de pinza en escala 0-100). La perdida final registrada es 0,046, que el autor advierte explicitamente que no equivale a tasa de exito.

Su relevancia es acotada pero practica: demuestra el flujo de trabajo de LeRobot para adaptar un modelo base de robotica a una tarea concreta mediante LoRA, con un repositorio muy ligero (0,0 GB) que contiene solo el adaptador, la configuracion de politica, los assets de tokenizer/procesador y las estadisticas de normalizacion del dataset. Las ponderaciones del modelo base deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de politica robotica DM0.5 (action expert) sobre base tipo Gemma; adaptador LoRA |
| Parametros totales | no disponible (el repositorio solo contiene el adaptador LoRA, rango 16 / alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bfloat16) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/dm05_base |
| Entradas | observation.images.front y observation.images.wrist (848 x 480), 6 valores de estado articular |
| Salidas | 6 acciones (angulos articulares en grados y pinza en escala 0-100) |
| Frecuencia del dataset | 30 Hz |
| Chunk de acciones | 50 |
| Pasos de entrenamiento | 50.000 |
| Perdida final registrada | 0,046 (no es tasa de exito) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de "action expert" de DM0.5: un modelo base preentrenado (con componentes tipo Gemma, incluidos embeddings de token y lm_head atados) al que se le acopla un cabezal de prediccion de acciones. Sobre esa base se aplica un adaptador LoRA de rango 16 y alpha 32, entrenado en bfloat16 con LeRobot 0.7.1, batch size 1 y chunks de accion de 50 pasos. El adaptador no incluye las ponderaciones del modelo base, que deben cargarse aparte desde `lerobot/dm05_base`.

Los datos de entrenamiento son 100 demostraciones de un solo brazo SO-ARM v4 (39.280 fotogramas) para la tarea "coger el tubo de ensayo y meterlo en la caja", capturadas a 30 Hz con dos camaras. El autor menciona que el servidor de entrenamiento uso una envoltura de compatibilidad para restaurar los pesos atados de embedding/lm_head de Gemma y cargar pesos por CPU para reducir picos de memoria GPU; advierte que entornos nuevos pueden necesitar el mismo tratamiento segun la version de Transformers. No se documenta composicion del dataset, uso de RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Control motor de un brazo robotico SO-ARM v4 para una tarea de pick-and-place concreta.
- Fusion de dos vistas de camara (frontal y de muneca) con estado articular de seis dimensiones.
- Prediccion de secuencias de acciones en chunks de 50 pasos a 30 Hz.
- Salida de angulos articulares en grados y apertura de pinza en escala 0-100.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes conversacionales.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del pipeline robotico.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo traslada un tubo de ensayo a una caja usando las dos camaras y el estado articular, adecuado por su entrenamiento especifico en esa tarea y su frecuencia de 30 Hz.
- Prototipado de politicas con LeRobot: sirve como referencia para validar el flujo de adaptacion LoRA sobre `lerobot/dm05_base` antes de escalar a tareas propias.
- Investigacion en aprendizaje por imitacion: permite reproducir un entrenamiento con 100 demostraciones y 50.000 pasos para estudiar el efecto del rango LoRA y el chunk de acciones.
- Evaluacion de robustez de adaptadores de bajo rango: util para medir como un adaptador de rango 16 se comporta en tareas de contacto fisico con perdida final de 0,046.
- Docencia y formacion en robotica: ejemplo completo de repositorio ligero (adaptador, configuracion y estadisticas de normalizacion) para ensenar el ciclo completo de entrenamiento e inferencia.
- Integracion en celdas de manipulacion de un solo brazo: el modelo puede desplegarse como componente de control en un puesto que recoja muestras y las deposite en contenedores, siempre que la geometria coincida con la del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico es la perdida final de entrenamiento (0,046), que el autor indica explicitamente que no constituye una tasa de exito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `lerobot/dm05_base`, no incluido en el repositorio.
- GPU recomendadas: no disponibles; el autor menciona que uso carga por CPU para reducir picos de memoria GPU durante el entrenamiento.
- Cabe en GPU de consumo: no disponible; el adaptador LoRA es muy ligero, pero el modelo base condiciona el requisito real.
- Opciones de despliegue: LeRobot 0.7.1 (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline robotico.
- Latencia y throughput: no disponibles; el dataset opera a 30 Hz y el chunk de acciones es de 50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DM0.5 SO-ARM v4 (este) | adaptador LoRA rango 16 sobre dm05_base | no disponible | Pick-and-place de tubo de ensayo con SO-ARM v4 | gemma | Hugging Face, 20 descargas |
| lerobot/dm05_base | no disponible | no disponible | Modelo base de robotica DM0.5 | no disponible | Hugging Face |
| Otros adaptadores DM0.5 de LeRobot | no disponible | no disponible | Tareas roboticas especificas | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado para una unica tarea ("coger el tubo de ensayo y meterlo en la caja"); no generaliza a otras tareas ni objetos.
- Es un modelo de un solo brazo; el autor aclara que no corresponde al dataset bimanual del cajon.
- La perdida de 0,046 no es una tasa de exito; no hay evidencia publicada de rendimiento real en el mundo fisico.
- Requiere el modelo base `lerobot/dm05_base` por separado; el repositorio solo contiene el adaptador y assets auxiliares.
- Puede necesitar una envoltura de compatibilidad para restaurar los pesos atados de Gemma segun la version de Transformers, lo que anade fragilidad al despliegue.
- Licencia `gemma`: hay que revisar los terminos de uso comercial de la licencia Gemma antes de emplearlo en produccion.
- Riesgo de alucinacion en el sentido de acciones fisicas incorrectas fuera de la distribucion del dataset; no se documentan sesgos ni evaluaciones de seguridad.
- No hay informacion sobre idiomas, contexto ni cuantizaciones; no es un modelo de lenguaje y no debe evaluarse como tal.
- El repositorio tiene 0,0 GB y 20 descargas, lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/qixunxiehuangbao/dm05_soarm_v4
- Modelo base: https://huggingface.co/lerobot/dm05_base
- LeRobot (libreria): https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion disponible.
