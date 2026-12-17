# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step61

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step61 es un checkpoint intermedio de ajuste fino supervisado (SFT) del modelo google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un experimento de investigacion orientado a seguridad y razonamiento, entrenado sobre un conjunto de datos de seguridad ("newmix") con trayectorias generadas por el modelo profesor Gemma-4-31B-it (61.863 ejemplos), con una tasa de aprendizaje de 1e-5 y dos epocas planificadas.

El checkpoint corresponde al paso 61 de 968 (iteracion 60 de Megatron, epoca 0,13 de 2), por lo que no es un modelo final sino una instantanea intermedia de un run mayor cuyo checkpoint final es "...-2ep-step968". El entrenamiento se realizo con el framework slime sobre Megatron, con entrenamiento de PLE (Per-Layer Embeddings, segun la nomenclatura del autor). Los pesos se exportaron a formato Hugging Face transformers mediante el script gemma4_export_hf.py.

El modelo tiene 7.996.156.490 parametros en los metadatos del Hub y un repositorio de 16,0 GB. Es relevante unicamente como material de investigacion reproducible sobre tecnicas de safety tuning y destilacion de trayectorias de razonamiento desde un modelo profesor de mayor tamano; no esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it (sin detalles adicionales en la informacion disponible) |
| Parametros totales | 7.996.156.490 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revision 4ecc2ba6) y se ajusta mediante SFT sobre un dataset de seguridad y razonamiento denominado "newmix", compuesto por 61.863 ejemplos con trayectorias generadas por el modelo profesor Gemma-4-31B-it. El entrenamiento se ejecuto con el framework slime sobre Megatron, con PLE entrenado, tasa de aprendizaje 1e-5 y dos epocas planificadas. El checkpoint publicado corresponde al paso 61 de 968 (iteracion 60 de Megatron, epoca 0,13).

La exportacion a formato Hugging Face transformers se realizo con gemma4_export_hf.py, garantizando que todos los tensores base del modelo original estan presentes con su forma y dtype originales. Los tensores que el entrenamiento no produjo (torres de vision y audio, y las claves/valores de las capas con KV compartida) permanecen como los tensores base sin modificar. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base google/gemma-4-E4B-it.
- Ajuste especifico en seguridad y razonamiento mediante SFT con trayectorias del profesor Gemma-4-31B-it.
- Capacidades multimodales potenciales (vision y audio) presentes en el modelo base, aunque los tensores de esas torres no fueron modificados durante el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible en safety tuning: el checkpoint permite reproducir y analizar la evolucion del ajuste de seguridad en un paso concreto (paso 61 de 968) del run completo, comparandolo con el checkpoint final "...-2ep-step968".
- Estudio de destilacion de trayectorias de razonamiento: al estar entrenado con trayectorias del profesor Gemma-4-31B-it, sirve para analizar como se transfieren patrones de razonamiento desde un modelo de 31B a uno de 8B.
- Analisis de dinamica de entrenamiento temprano: al ser un checkpoint de la epoca 0,13, permite estudiar el comportamiento del modelo antes de que el SFT converja, util para diagnosticar inestabilidades o sesgos introducidos en las primeras iteraciones.
- Evaluacion de tecnicas de exportacion Megatron a Hugging Face: el script gemma4_export_hf.py y el resultado permiten validar que los tensores no entrenados (vision, audio, KV compartidas) se conservan correctamente.
- Linea base para comparativas de safety tuning: puede usarse como referencia intermedia frente a otros checkpoints del mismo run o frente al modelo base sin ajuste.
- Prototipado academico de pipelines de evaluacion de seguridad: util en entornos de investigacion para disenar y probar baterias de evaluacion de seguridad sobre modelos ajustados con SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de ~8.000 millones de parametros en precision bf16 requiere aproximadamente 16 GB de VRAM solo para los pesos, mas memoria para el contexto y las activaciones; en cuantizacion de 4 bits rondaria los 5-6 GB, pero estos calculos son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el modelo esta en formato Hugging Face transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step61 | 7.996.156.490 | no disponible | gemma | Hugging Face (checkpoint de investigacion) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | gemma | Hugging Face |
| Gemma-4-31B-it (modelo profesor) | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para realizar una comparativa cuantitativa entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 61 de 968, epoca 0,13 de 2), no un modelo final; su calidad y comportamiento no representan el resultado convergido del entrenamiento.
- Uso exclusivamente de investigacion: el autor lo etiqueta como "Research checkpoint".
- Licencia "gemma": el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que imponen restricciones y obligaciones adicionales.
- Los tensores de vision, audio y claves/valores de las capas con KV compartida no fueron entrenados y permanecen como los del modelo base; no se ha validado su comportamiento tras el ajuste.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad publicadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre el dataset "newmix" ni sobre la calidad o composicion de las trayectorias del profesor, lo que impide evaluar posibles sesgos heredados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step61
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Resultado de busqueda web proporcionado (no relacionado con el modelo, sobre banca online): https://fourmio.com/en/blog/guide-online-bank-vs-traditional/
