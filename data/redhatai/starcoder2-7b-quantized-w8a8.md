# RedHatAI/starcoder2-7b-quantized.w8a8

## Resumen

RedHatAI/starcoder2-7b-quantized.w8a8 es una version cuantizada a INT8 (pesos y activaciones, esquema W8A8) del modelo bigcode/starcoder2-7b, desarrollado originalmente por BigCode y cuantizado por Neural Magic (ahora parte de Red Hat). StarCoder2-7b es un modelo de lenguaje especializado en generacion de codigo, entrenado sobre bigcode/the-stack-v2-train, y esta version mantiene la licencia bigcode-openrail-m.

El modelo resuelve el problema de desplegar un generador de codigo de 7.400 millones de parametros con la mitad de memoria de GPU y aproximadamente el doble de throughput en multiplicaciones de matrices, a cambio de una perdida de precision minima: HumanEval pass@1 pasa de 34,9 en el modelo original a 33,9 en la version cuantizada, una recuperacion del 97,1%.

Es relevante para equipos que necesitan servir autocompletado de codigo o generacion de funciones en produccion con vLLM sobre una sola GPU, manteniendo un rendimiento cercano al modelo en BF16. No es un modelo de instrucciones: no responde bien a comandos conversacionales y esta pensado para completion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarCoder2 (transformer decoder-only) |
| Parametros totales | 7.400.416.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (usada en la calibracion de cuantizacion; el modelo base StarCoder2-7b soporta 16.384) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones), GPTQ |
| Idiomas soportados | no disponible (modelo orientado a codigo en multiples lenguajes de programacion) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura es la de StarCoder2, un transformer decoder-only con atencion causal, group query attention (GQA), RoPE y ventana de contexto deslizante en capas alternas. El modelo base fue entrenado por BigCode sobre bigcode/the-stack-v2-train, un corpus de codigo fuente con filtrado de calidad y deduplicacion, e incluye datos de repositorios con licencias permisivas. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de detalles de RLHF/DPO.

Esta version concreta no reentrena el modelo: aplica cuantizacion GPTQ con llm-compressor sobre los operadores lineales de los bloques transformer (excluyendo lm_head). Los pesos usan un esquema simetrico estatico por canal; las activaciones, un esquema simetrico dinamico por token calculado en tiempo de ejecucion. La calibracion empleo 256 secuencias de 8.192 tokens aleatorios con un factor de damping del 1%. El resultado reduce el tamano en disco y la VRAM aproximadamente un 50% y duplica el throughput de matmul respecto a BF16.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (completion, no instrucciones).
- Relleno de funciones y autocompletado a partir de un prefijo o firma de funcion.
- Generacion de tests unitarios y ejemplos de uso a partir de codigo existente.
- Razonamiento sobre codigo: explicacion de fragmentos, deteccion de patrones y sugerencia de refactorizaciones.
- Traduccion entre lenguajes de programacion (por ejemplo, Python a Java) mediante prompts de completion.
- No soporta tool calling ni function calling de forma nativa.
- No es un modelo de agentes ni de razonamiento multi-paso guiado por instrucciones.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues en lenguaje natural: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado en IDE: integrado en un servidor vLLM, el modelo completa lineas y bloques de codigo a partir del contexto del editor; su contexto de 8.192 tokens permite incluir varios ficheros abiertos en el prompt.
- Generacion de funciones a partir de docstrings: dado un comentario de documentacion y una firma, el modelo produce la implementacion; es el flujo para el que fue entrenado y donde rinde mejor.
- Generacion de tests unitarios: se le pasa una funcion y el modelo completa casos de prueba en el mismo lenguaje, util para aumentar cobertura en pipelines de CI.
- Traduccion de codigo entre lenguajes: migraciones masivas de Python a TypeScript o de Java a Kotlin mediante prompts de completion con el codigo fuente como prefijo.
- Documentacion automatica de repositorios: generar docstrings y comentarios a partir del codigo, con un pipeline por lotes sobre ficheros.
- Asistente de revision de codigo: deteccion de patrones problematicos y sugerencia de alternativas, siempre como completion y no como chat.
- Servicio de inferencia de bajo coste: al ocupar aproximadamente la mitad de VRAM que el modelo BF16, permite desplegar en una unica GPU consumer de gama alta o en una GPU de datacenter compartida.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | starcoder2-7b (BF16) | starcoder2-7b-quantized.w8a8 | Recuperacion |
|---|---|---|---|
| HumanEval pass@1 | 34,9 | 33,9 | 97,1% |
| HumanEval+ pass@1 | no disponible | 29,3 | no disponible |
| HumanEval pass@10 | 50,7 | no disponible | no disponible |

La evaluacion se realizo con la configuracion de generacion del Big Code Models Leaderboard (temperatura 0,2, 50 muestras), usando el fork de evalplus de Neural Magic y el motor vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para los pesos INT8 (7.400 millones de parametros a 1 byte por parametro) mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para contextos moderados.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para una sola instancia.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas para contextos cortos.
- Despliegue: vLLM es el backend recomendado y soportado de forma nativa (incluye serving compatible con la API de OpenAI); el formato compressed-tensors tambien es compatible con transformers. No se documenta soporte de llama.cpp u Ollama para este formato INT8 W8A8.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica aproximadamente el doble de throughput de matmul y un 50% menos de memoria que BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Formato |
|---|---|---|---|---|---|
| starcoder2-7b-quantized.w8a8 (este) | 7,4 B | 8.192 (calibracion) | 33,9 | bigcode-openrail-m | safetensors INT8 |
| bigcode/starcoder2-7b | 7,4 B | 16.384 | 34,9 | bigcode-openrail-m | safetensors BF16 |
| bigcode/starcoder2-15b | 15 B | 16.384 | no disponible en esta ficha | bigcode-openrail-m | safetensors |
| deepseek-coder-6.7b | 6,7 B | 16.384 | no disponible en esta ficha | deepseek license | safetensors |

La comparativa se limita a parametros, contexto y licencia; no se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de instrucciones: los comandos conversacionales del tipo "escribe una funcion que..." no funcionan bien; debe usarse como completion.
- Riesgo de alucinacion: puede generar APIs, funciones o imports inexistentes, especialmente en librerias poco representadas en el corpus.
- Sesgos conocidos: el corpus de codigo puede infrarrepresentar ciertos lenguajes, frameworks o practicas; no se documentan evaluaciones de sesgo en la informacion disponible.
- Contexto efectivo limitado a 8.192 tokens en la calibracion de cuantizacion; no se garantiza el comportamiento del modelo base a 16.384 tras la cuantizacion.
- Licencia bigcode-openrail-m: permite uso comercial pero impone obligaciones de atribucion y restricciones de uso aceptable; es necesario revisar los terminos completos antes de desplegar en produccion.
- La cuantizacion W8A8 puede degradar ligeramente la calidad en tareas fuera de HumanEval; no se han publicado evaluaciones en otros benchmarks.
- El soporte de despliegue esta centrado en vLLM; otros backends pueden no reconocer el formato compressed-tensors.
- El modelo tiene pocas descargas (565) y cero likes en el momento de la consulta, lo que sugiere una adopcion limitada y menos validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/starcoder2-7b-quantized.w8a8
- Modelo base: https://huggingface.co/bigcode/starcoder2-7b
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Paper de HumanEval: https://arxiv.org/abs/2107.03374
- Paper de HumanEval+: https://arxiv.org/abs/2305.01210
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Fork de evalplus de Neural Magic: https://github.com/neuralmagic/evalplus
- Big Code Models Leaderboard: https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard
