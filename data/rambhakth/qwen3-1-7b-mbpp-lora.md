# Rambhakth/qwen3-1.7b-mbpp-lora

## Resumen

Rambhakth/qwen3-1.7b-mbpp-lora es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, entrenado por el usuario Rambhakth para capacitar al modelo en el uso de Python como herramienta en tareas de programacion. El adaptador se entreno sobre 1370 ejemplos procedentes del dataset publicado training-agents-course/mbpp-teacher-traces, asociado a la unidad 2 del curso de agentes de Hugging Face, y se distribuye como pesos PEFT en safetensors con un tamano de repositorio de 0,1 GB.

El modelo resuelve un problema concreto: dotar a un LLM pequeno (1.700 millones de parametros) de capacidad para emitir llamadas a herramientas y trazas de razonamiento orientadas a resolver problemas de programacion del estilo MBPP. Al ser un adaptador de rango bajo, no requiere reentrenar el modelo completo y puede cargarse sobre los pesos originales de Qwen3-1.7B mediante la libreria PEFT y Transformers.

Su relevancia es limitada pero practica: sirve como ejemplo reproducible de ajuste fino con LoRA en hardware consumer (Colab T4) y como base para experimentar con agentes de codigo sobre un modelo de 1,7B. No obstante, el autor no reclama resultados formales de evaluacion ni certificacion alguna, y el repositorio no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre modelo base de 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica que se excluyeron trazas de mas de 1.536 tokens durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base se distribuye aparte en Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con 1.700 millones de parametros. El ajuste fino emplea LoRA con rango 16 y alpha 32, y se carga con el tokenizer y el modelo base originales, que no se incluyen en el repositorio.

El entrenamiento se realizo sobre 1370 de los 1380 ejemplos del dataset training-agents-course/mbpp-teacher-traces, excluyendo las trazas de mas de 1.536 tokens. Solo los tokens del asistente contribuyeron a la funcion de perdida. Se utilizo una epoca, optimizador AdamW, tasa de aprendizaje maxima de 0,0001 con decaimiento coseno, lotes de hasta 16 ejemplos, semilla aleatoria 42 y una GPU Colab T4. La model card incluye el resumen de perdida por lote, pero no se publica ningun resultado de evaluacion formal ni certificado de rendimiento.

## Capacidades

- Generacion de texto conversacional con el formato de chat de Qwen3.
- Emision de trazas de razonamiento y llamadas a herramientas orientadas a la resolucion de problemas de programacion en Python.
- Aprendizaje de patrones de uso de Python como herramienta a partir de trazas de profesor del curso de agentes de Hugging Face.
- Soporte de tool calling y function calling segun el esquema aprendido en el dataset de trazas (no se documenta un esquema especifico).
- Capacidad multilingue: no disponible; depende del modelo base y no se documenta en el adaptador.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Vision o audio: no soportados (adaptador de texto unicamente).

## Casos de uso

- Prototipado de agentes de codigo en entornos educativos: el adaptador sirve para experimentar con un modelo de 1,7B que genera trazas de razonamiento y llamadas a Python, adecuado para laboratorios y cursos sobre agentes.
- Generacion asistida de scripts Python para tareas acotadas: el modelo puede proponer funciones a partir de una descripcion textual, aunque el codigo generado debe revisarse y probarse en un entorno aislado.
- Evaluacion comparativa de tecnicas LoRA: al ser un adaptador pequeno (0,1 GB) entrenado con hiperparametros documentados (rango 16, alpha 32, lr 1e-4), resulta util como linea base reproducible en experimentos de ajuste fino.
- Integracion en pipelines de generacion de codigo con validacion posterior: el modelo emite codigo o llamadas a herramientas que un paso posterior de ejecucion en sandbox puede verificar antes de aceptar la salida.
- Formacion de desarrolladores en PEFT y Transformers: el repositorio muestra el flujo completo de carga de un adaptador sobre Qwen3-1.7B con el tokenizer original.
- Experimentos de destilacion de trazas de profesor: el adaptador ilustra como transferir trazas de un modelo profesor (mbpp-teacher-traces) a un modelo estudiante de 1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun resultado formal de benchmark ni certificado, y que la perdida de entrenamiento no mide el rendimiento en problemas no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 1,7B, la carga en precision completa (fp16/bf16) requiere del orden de 3,4 GB solo para pesos, mas el adaptador (0,1 GB) y la memoria de activaciones y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una Colab T4, lo que indica que el ajuste fino cabe en GPUs consumer de gama media.
- Cabe en GPU consumer: si, segun el propio proceso de entrenamiento documentado en una T4; el modelo base de 1,7B es apto para GPUs con 8-16 GB de VRAM en cuantizacion o precision reducida.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre Qwen/Qwen3-1.7B); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rambhakth/qwen3-1.7b-mbpp-lora | Adaptador LoRA sobre 1,7B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Otros adaptadores LoRA para agentes de codigo sobre modelos pequenos | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el adaptador hereda los sesgos del modelo base Qwen3-1.7B y del dataset de trazas de profesor.
- Riesgo de alucinacion: el codigo Python generado puede contener errores; la model card recomienda revisarlo y probarlo en un entorno aislado.
- Limitaciones de contexto o idioma: el entrenamiento excluyo trazas de mas de 1.536 tokens, lo que puede limitar la generalizacion a problemas con razonamientos mas largos; los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe verificarse antes de produccion.
- El adaptador no incluye los pesos del modelo base y requiere cargar Qwen/Qwen3-1.7B por separado con su tokenizer original.
- No se ha publicado ninguna evaluacion formal; la perdida de entrenamiento no es un indicador fiable de rendimiento en problemas no vistos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card lo describe como un adaptador privado, lo que sugiere un uso experimental y no validado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Rambhakth/qwen3-1.7b-mbpp-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/training-agents-course/mbpp-teacher-traces
