# princeton-halo/ministral_3b_checkpoint_250_recovery_checkpoint_75

## Resumen

Ministral 3B Neso mixed checkpoint 75 es un ajuste fino del modelo multimodal Ministral 3 3B Instruct de Mistral AI, publicado por el usuario princeton-halo en el contexto de la competicion White Circle Halo. El modelo parte del checkpoint original de Ministral entrenado con el dataset Neso-18K y ha sido sometido a 75 actualizaciones del optimizador Halo, combinando destilacion on-policy general con ajuste supervisado en tareas de robotica. El resultado es un checkpoint de inferencia que mantiene las capacidades generales del modelo base mientras incorpora comportamiento especializado en manipulacion robotica.

La relevancia de esta publicacion es acotada: se trata de un artefacto de competicion con 9 descargas y sin likes, orientado a un benchmark especifico (LIBERO-Goal) y a la evaluacion general del certamen. No obstante, resulta interesante como ejemplo de ajuste fino multimodal sobre una base compacta de 3.850 millones de parametros con licencia Apache 2.0, y como evidencia de que el entrenamiento con mezcla de datos generales y de robotica puede preservar capacidades de function calling (23/30 en BFCL v4 non-live) mientras se adapta a dominios fisicos.

El modelo conserva la arquitectura Mistral 3 con soporte image-text-to-text, pesos en safetensors y compatibilidad con transformers. El repositorio ocupa 15,4 GB porque incluye pesos en FP32 ademas del export de inferencia, el tokenizer, el procesador de imagen y la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (image-text-to-text) |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 y export BF16 para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 3 del modelo base Ministral 3 3B Instruct, un transformer multimodal capaz de procesar entradas de imagen y texto. El ajuste fino se realizo en dos fases encadenadas: primero un SFT sobre el dataset Neso-18K (checkpoint 250) y despues 75 actualizaciones del optimizador Halo que combinan destilacion on-policy general con demostraciones supervisadas de robotica. Cada actualizacion utilizo 12 ejemplos generales y cuatro demostraciones roboticas Neso previamente no vistas, lo que configura una mezcla de aproximadamente 900 ejemplos generales y 300 demostraciones de robotica a lo largo del proceso.

La innovacion metodologica principal es el uso del optimizador Halo en un regimen de destilacion on-policy mezclada con SFT de dominio, buscando evitar el olvido catastrofico de las capacidades generales mientras se especializa el modelo en control robotico. La evaluacion se realizo con inferencia en BF16, y el repositorio incluye los pesos originales en FP32 junto con el export de inferencia, el tokenizer, el procesador de imagen y la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Ministral 3 3B Instruct.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con procesador de imagen incluido en el repositorio.
- Function calling: obtiene 23/30 en BFCL v4 non-live, lo que indica soporte funcional de tool calling aunque con margen de mejora.
- Razonamiento general: 166/360 en el holdout general fijo de la competicion.
- Control robotico: 2/10 en LIBERO-Goal, con ejecuciones de hasta 200 acciones por tarea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision avanzada o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste fino multimodal: el checkpoint sirve como referencia reproducible de como una mezcla de destilacion on-policy y SFT de robotica afecta a las capacidades generales de un modelo de 3,8B, util para estudiar olvido catastrofico y transferencia entre dominios.
- Experimentacion en robotica de manipulacion: aunque el rendimiento en LIBERO-Goal es bajo (2/10), el modelo puede emplearse como punto de partida para estudiar la brecha entre modelos de lenguaje y control motor en entornos simulados.
- Evaluacion de function calling en pipelines de agentes: con 23/30 en BFCL v4 non-live, es adecuado para prototipos de agentes que requieran invocar herramientas en tareas de complejidad moderada.
- Generacion de codigo asistida en entornos con restricciones de VRAM: al ser un modelo de 3,8B con licencia Apache 2.0, puede desplegarse en GPUs de consumo para tareas de autocompletado y generacion de scripts.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion.
- Base para ablaciones academicas: su licencia permisiva y su tamano compacto lo hacen util como linea base en estudios comparativos de tecnicas de alineacion y destilacion.
- Prototipado de asistentes conversacionales de bajo coste: el modelo cabe en hardware modesto y permite iterar rapidamente sobre plantillas de chat sin depender de APIs externas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Holdout general fijo (competicion) | 166/360 | Evaluacion interna del certamen |
| BFCL v4 non-live | 23/30 | Function calling |
| LIBERO-Goal | 2/10 | Seed 42, estado inicial 0, una rollout por tarea, hasta 200 acciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y procesador de imagen; en la practica, entre 10 y 12 GB para contexto moderado.
- VRAM estimada en FP32: aproximadamente 15,4 GB solo para pesos, lo que exige GPUs de 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos, viable en GPUs de 8 GB.
- Cuantizacion a 4 bits: alrededor de 2 GB de pesos, viable en GPUs de 6-8 GB.
- GPUs recomendadas: A100 o H100 para FP32 y evaluacion; RTX 4090, RTX 3090 o L40S para BF16; RTX 4070, RTX 4060 Ti 16 GB o similares para cuantizacion.
- Cabe en GPU de consumo: si, en BF16 con 12 GB o mas, y en cuantizaciones de 4-8 bits en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving en BF16; llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ministral 3B Neso mixed checkpoint 75 | 3,85B | no disponible | Apache 2.0 | Ajuste fino de competicion con robotica; BFCL v4 23/30, LIBERO-Goal 2/10 |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3,85B | no disponible | Apache 2.0 | Modelo base sin ajuste de robotica; referencia de capacidades generales |
| Qwen2.5-VL-3B-Instruct | ~3,75B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | Alternativa multimodal compacta con soporte de vision y agentes |
| Llama 3.2 3B Instruct | 3,21B | 128K | Llama 3.2 Community License | Alternativa texto-only de tamano similar, sin capacidades de imagen |

La comparacion directa de rendimiento con estas alternativas no esta disponible en la informacion proporcionada; los datos de BFCL y LIBERO solo son comparables dentro del marco de la competicion White Circle Halo.

## Limitaciones y advertencias

- Rendimiento bajo en LIBERO-Goal (2/10): no es adecuado como controlador robotico en produccion sin entrenamiento adicional.
- El holdout general de 166/360 sugiere una degradacion considerable respecto al modelo base, probablemente por el ajuste intensivo sobre datos de robotica y la mezcla limitada de ejemplos generales.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad ni de calibracion.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingue correcto fuera del ingles.
- Longitud de contexto no especificada en la model card; conviene consultar la del modelo base antes de desplegarlo en tareas de contexto largo.
- Artefacto de competicion con muy baja adopcion (9 descargas, 0 likes): no hay validacion independiente de los resultados reportados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset Neso-18K pueden tener condiciones adicionales que conviene revisar.
- El repositorio incluye pesos FP32 y export de inferencia, lo que infla el tamano a 15,4 GB; para despliegue conviene usar solo el export BF16.
- No se incluyen pesos GGUF ni cuantizaciones precalculadas, lo que obliga a convertir manualmente para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/princeton-halo/ministral_3b_checkpoint_250_recovery_checkpoint_75
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de ajuste: https://huggingface.co/datasets/molinx-ai/Neso-18K
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
