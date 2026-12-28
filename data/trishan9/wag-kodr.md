# trishan9/wag-kodr

## Resumen

wag-kodr es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct de Qwen, publicado por el usuario trishan9 en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto orientado a código Python, con 1.500 millones de parámetros, entrenado mediante destilación automática (self-distillation) a partir de respuestas generadas y filtradas del propio modelo base.

El objetivo declarado por el autor no es mejorar la precisión del modelo base, sino reducir la longitud de las respuestas: el modelo aprende a dar directamente el código que el modelo base habría producido tras varias muestras y votación por mayoría. En las pruebas publicadas, wag-kodr reduce un 40 % los tokens generados en MBPP y un 30 % en HumanEval respecto al modelo base, sin cambios estadísticamente significativos en precisión.

Es relevante para desarrolladores que buscan un modelo pequeño (1.5B) desplegable en hardware consumer, con pesos en safetensors y GGUF, compatible con Ollama, LM Studio, llama.cpp, MLX y Transformers, y con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 1.500 millones (1.5B, según el modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Pesos originales en safetensors (16 bits) y GGUF (el autor indica f16; LM Studio ofrece una descarga de 3.1 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y LoRA en MLX (carpeta mlx-lora) |

## Arquitectura y entrenamiento

wag-kodr parte de Qwen2.5-Coder-1.5B-Instruct, un transformer de 1.5B parámetros con cabecera de generación causal de texto. Sobre esa base se aplica un ajuste fino con LoRA que después se fusiona en los pesos finales. El proceso de generación de datos es el siguiente: el modelo base inventa pequeños ejercicios de Python sobre temas cotidianos, responde cada uno entre 4 y 12 veces, y una herramienta externa llamada HelloWorld ejecuta las respuestas y conserva la que la mayoría coincide en producir. Se descartan los ejercicios sin mayoría clara y cualquier muestra cercana a HumanEval o MBPP (mismo nombre de función u ocho palabras consecutivas en común).

De 302 ejercicios generados se conservaron 186: 171 para entrenamiento y 15 para validación. El entrenamiento duró 450 pasos, y la pérdida de validación alcanzó su mínimo en el paso 150, que es el checkpoint publicado. No se utilizó ningún benchmark para seleccionar el checkpoint. Este esquema es una forma de self-distillation: el modelo aprende de sus propias respuestas filtradas por votación, sin datos generados por otros modelos. El autor no documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de código Python: funciones y scripts sencillos sobre temas cotidianos, con respuestas más concisas que el modelo base.
- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento y matemáticas básicas para tareas de programación, según las capacidades del modelo base (no evaluadas específicamente en la info disponible).
- Compatible con el ecosistema Transformers, lo que permite integrarlo en pipelines con la API estándar de `AutoModelForCausalLM`.
- Uso independiente o combinado con el adaptador LoRA entrenado por el autor (carpeta `mlx-lora`), que puede aplicarse a otros modelos.
- No consta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Autocompletado de funciones Python en editores: el modelo produce respuestas cortas (un 30-40 % menos de tokens que el base), lo que reduce la latencia percibida en el IDE y el coste de inferencia en local.
- Ejecución en portátiles o equipos sin GPU dedicada: al ser un modelo de 1.5B con pesos GGUF, puede ejecutarse con llama.cpp u Ollama en CPU con un consumo de memoria modesto (el autor ofrece una descarga de 3.1 GB en LM Studio).
- Generación de ejercicios de programación para material docente: el modelo puede producir pequeños problemas de Python sobre temas cotidianos, útil como base para bancos de ejercicios académicos.
- Asistente de código en entornos de desarrollo con la API de Transformers: integrable mediante `AutoModelForCausalLM.from_pretrained("trishan9/wag-kodr")` en scripts de generación de código en Python.
- Combinación con votación externa: el autor recomienda usar wag-kodr junto con herramientas de votación como HelloWorld para obtener mayor tasa de acierto que el modelo solo (75 % a 88 % en MBPP con pruebas dadas), adecuado para pipelines donde la precisión es crítica y se puede permitir latencia extra.
- Evaluación y experimentación con técnicas de destilación automática: el modelo y su pipeline sirven como referencia reproducible (el repositorio incluye scripts para regenerar los resultados) para investigadores que estudian self-distillation en modelos pequeños.
- Despliegue en entornos con restricciones de licencia permisiva: Apache 2.0 permite uso comercial sin las restricciones de licencias más restrictivas presentes en algunos modelos de código.

## Benchmarks y rendimiento

Resultados publicados por el autor (ambos modelos a 16 bits, mismo script y ajustes, una respuesta por problema):

| Benchmark | Modelo base | wag-kodr | Cambio (IC 95 %) |
|---|---|---|---|
| MBPP, pasa pruebas dadas | 138/189 | 141/189 | +1,6 puntos (-4,2 a +7,4) |
| MBPP, pruebas ocultas estrictas | 115/189 | 114/189 | -0,5 puntos (-5,8 a +4,8) |
| HumanEval, resuelto | 114/164 | 114/164 | 0 puntos (-5,5 a +5,5) |
| HumanEval+, mismas respuestas con pruebas más estrictas | 110/164 | 106/164 | -2,4 puntos (-7,3 a +2,4) |
| Tokens por respuesta, MBPP | 135 | 81 | -40 % |
| Tokens por respuesta, HumanEval | 188 | 132 | -30 % |

El autor indica que los cuatro cambios en precisión pueden deberse al azar, pero que la reducción de longitud es real (principalmente se omiten explicaciones alrededor del código).

Resultados con la herramienta EvalPlus 0.3.1 (una respuesta greedy por problema, 16 bits, sin votación; no confirmados por EvalPlus):

| Benchmark | wag-kodr |
|---|---|
| HumanEval | 114/164 (69,5 %) |
| HumanEval+ | 102/164 (62,2 %) |
| MBPP | 266/378 (70,4 %) |
| MBPP+ | 230/378 (60,8 %) |

Resultados con votación de HelloWorld (MBPP, 189 problemas, hasta 48 respuestas):

| Métrica | Solo | Con HelloWorld |
|---|---|---|
| wag-kodr, pruebas dadas | 75 % | 88 % |
| Modelo base, pruebas dadas | 68 % | 93 % |
| wag-kodr, pruebas ocultas estrictas | 60 % | 69 % |
| Modelo base, pruebas ocultas estrictas | 56 % | 70 % |

El autor advierte que en la tabla de votación el modelo base se ejecutó en cuantización 4 bits y wag-kodr a 16 bits, por lo que la comparación directa no es justa; la tabla de la primera sección es la válida.

## Requisitos de hardware

- VRAM estimada para inferencia a 16 bits: aproximadamente 3 GB de pesos más el espacio de activaciones (no publicado en la información disponible; cálculo orientativo a partir de 1.5B parámetros).
- Con cuantización GGUF (formato ofrecido por el autor, sin cuantización específica publicada): el autor indica una descarga de 3.1 GB en LM Studio, compatible con equipos consumer.
- GPU recomendadas: no consta una lista publicada; por tamaño, es ejecutable en GPUs consumer con ≥4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema, aunque estas están sobredimensionadas para un modelo de 1.5B.
- Cabe en GPU consumer: sí, según el tamaño de 1.5B y los formatos publicados (GGUF f16 de ~3 GB).
- Opciones de despliegue: Ollama (`ollama run trishan9/wag-kodr`), LM Studio, llama.cpp (archivo `wag-kodr-1.5b-f16.gguf`), Transformers (`AutoModelForCausalLM.from_pretrained`), MLX en Apple Silicon, y el adaptador LoRA en la carpeta `mlx-lora` para usar solo con MLX sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wag-kodr (trishan9) | 1.5B | No disponible | HumanEval 69,5 % (EvalPlus); MBPP 70,4 % (EvalPlus, 378 problemas); reduce 30-40 % tokens frente al base | Apache 2.0 | HF, Ollama, LM Studio, llama.cpp, MLX, Transformers |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.5B | No disponible en la información proporcionada | Mismos resultados de precisión que wag-kodr; respuestas más largas; mayor mejora con votación (93 % vs 88 % en MBPP con pruebas dadas) | Apache 2.0 | HF, ecosistema Qwen |
| Otros modelos pequeños de código (no identificados en la info) | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor indica explícitamente que wag-kodr está pensado como complemento del modelo base, no como sustituto: para mayor precisión recomienda usar HelloWorld con votación y el modelo base. No se dispone de comparativas con otros modelos pequeños de código en la información proporcionada.

## Limitaciones y advertencias

- Solo entrena y evalúa funciones de Python; el autor no probó otros lenguajes ni tareas de texto general.
- No mejora la precisión respecto al modelo base: los cambios en benchmarks no son estadísticamente significativos y en HumanEval+ hay una caída de 2,4 puntos (aunque también puede ser azar).
- Hereda los errores y sesgos del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Riesgo de alucinación de código: el autor recomienda ejecutar el código en un sandbox antes de confiar en él.
- La calidad del entrenamiento está limitada por el tamaño del dataset (171 ejercicios) y por la votación por mayoría, que a veces está equivocada, por lo que algunas respuestas de entrenamiento son incorrectas.
- El modelo es menos diverso en sus respuestas, lo que reduce la eficacia de técnicas de votación: con HelloWorld, el modelo base obtiene 93 % en MBPP frente al 88 % de wag-kodr.
- Idioma: solo inglés en la etiqueta de la model card; no se declara soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial sin las restricciones típicas de licencias de modelos de código más restrictivas; el autor indica que los pesos incluyen cambios respecto al original (el entrenamiento LoRA).
- Longitud de contexto no documentada en la información disponible; comprobar la del modelo base antes de usar en tareas de contexto largo.
- Poca tracción en Hugging Face (0 descargas, 1 like en el momento de la consulta), lo que limita la validación comunitaria y el soporte.
- No consta soporte documentado de tool calling, agentes o modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trishan9/wag-kodr
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio HelloWorld: https://github.com/trishan9/HelloWorld
- Resultados de las respuestas: https://github.com/trishan9/HelloWorld/blob/main/model/results
- Resultados EvalPlus: https://github.com/trishan9/HelloWorld/blob/main/model/results/evalplus
- Instrucciones para reproducir el modelo: https://github.com/trishan9/HelloWorld/blob/main/model/README.md#make-it-yourself
- EvalPlus (herramienta de evaluación): https://github.com/evalplus/evalplus
