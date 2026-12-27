# Toto06/qwen2.5-coder-14b-tom

## Resumen

`Toto06/qwen2.5-coder-14b-tom` es un ajuste fino (QLoRA) del modelo `unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit` orientado a generar codigo en TOM 1.6, un lenguaje de programacion reciente con herramientas de compilacion propias (`tomc` 2.0.0). Lo publica el usuario Toto06 en Hugging Face bajo licencia Apache 2.0 y metadatos en frances. El problema que aborda es especifico: los modelos generalistas de codigo no conocen la sintaxis de TOM, por lo que un adaptador entrenado sobre ejemplos verificados por su compilador permite escribir codigo valido para ese lenguaje.

El adaptador se entreno sobre 685 ejemplos de codigo TOM 1.6 validados por `tomc`, divididos en 651 de entrenamiento y 34 de evaluacion (dos ejemplos de mas de 2048 tokens fueron descartados). Se exporto a GGUF en cuantizacion Q4_K_M (8,99 GB) y se acompania del adaptador PEFT de la epoca 2, que obtuvo la mejor perdida de evaluacion (0.41951). La relevancia es acotada a un nicho: no es un modelo de proposito general, sino una adaptacion pequena y verificable para un lenguaje emergente.

El autor advierte que el modelo requiere un memo de sistema de entrenamiento copiado literalmente en las conversaciones; sin el, el modelo regresa a sintaxis que no corresponde a TOM. El contexto de entrenamiento es de 2048 tokens. El repositorio tiene 0 descargas y 0 likes en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-14B-Instruct) con adaptador LoRA/QLoRA; inferencia via llama.cpp |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens para entrenamiento; la inferencia se muestra con `n_ctx=2048` |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador base entrenado en 4-bit (bnb-4bit) |
| Idiomas soportados | Frances (`fr`); el contenido del dataset es codigo TOM 1.6, sin idioma natural especificado salvo instrucciones en frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen2.5-coder-14b-tom-q4_k_m.gguf, 8 988 121 664 bytes) y adaptador PEFT (adapter-epoque-2/); safetensors en el repo segun tags |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit`, un Qwen2.5-Coder de 14B en instruct cuantizado en 4 bits. Sobre esa base se aplico QLoRA con rango 32, alpha 32, dropout 0 y sesgo none, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento uso tasa de aprendizaje 2e-4 con decaimiento coseno, 3 pasos de warmup, lote efectivo 16 (2 x 8), precision bf16, checkpointing de gradiente, semilla 42 y 3 epocas. La perdida se calculo solo sobre la respuesta del asistente (system y user enmascarados), con longitud maxima de 2048 sin truncamiento.

El dataset consta de 685 ejemplos de codigo TOM 1.6 verificados por el compilador `tomc`, con particion 651/34 y dos ejemplos descartados por superar 2048 tokens. Las perdidas por epoca fueron: epoca 1, 0.4341 train / 0.46355 eval; epoca 2, 0.2149 train / 0.41951 eval (retenida); epoca 3, 0.1141 train / 0.42335 eval. El entrenamiento duro 9,1 minutos en una A100-SXM4-40GB y la exportacion a GGUF 11,9 minutos. Versiones: torch 2.14.1, transformers 5.18.0, trl 1.20.0, peft 0.22.0 y unsloth 2026.12.16. Los ejemplos Collatz y Puissance 4 se excluyeron intencionadamente del dataset para medir el comportamiento antes y despues.

## Capacidades

- Generacion de codigo TOM 1.6 siguiendo la sintaxis del memo de sistema: indentation de 4 espacios, `let`/`let mut`, tipos `Int`, `Bool`, `String`, `Array[T]`, `Option[T]`, `Result[T, E]`.
- Escritura de funciones con parametros inmutables, retornos tipados y `main` con codigo de salida.
- Uso de las funciones de biblioteca estandar de TOM: `stdout_write`, `to_string`, `concat`, `byte_at`, `byte_len`, `array_new[T]`, `array_push[T]`, `array_len[T]`.
- Conversacion multi-turno via chat completions (formato conversacional `conversational`).
- Inferencia en llama.cpp / llama-cpp-python con el preambulo de sistema obligatorio.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Generacion asistida de codigo TOM en editores y pipelines de integration: usar el GGUF local con llama-cpp-python y el memo de sistema como preambulo para autocompletar funciones TOM validas por `tomc`.
- Docencia y ejemplos de TOM 1.6: producir fragmentos pequenos y correctos de sintaxis para explicar `let mut`, `Array[T]`, `Option[T]`, `Result[T, E]` sin recurrir a modelos generalistas que desconocen el lenguaje.
- Validacion de entradas en un flujo educativo: generar ejercicios y soluciones en TOM para compilarlos y comparar con `tomc`, aprovechando que el dataset ya fue filtrado por compilador.
- Prototipado rapido de utilidades en TOM sobre GPU de consumo: con Q4_K_M (8,99 GB) y `n_gpu_layers=-1` se puede ejecutar en tarjetas de 12 GB o superiores para tareas de menos de 2048 tokens.
- Traduccion de pequenos algoritmos a TOM: convertir pseudocodigo o trozos breves a la sintaxis TOM usando el memo de sistema como contrato de formato.
- Evaluacion de adaptaciones QLoRA de bajo coste: reutilizar los datos de perdida por epoca y las 9,1 minutos de entrenamiento en A100 como referencia para replicar o comparar experimentos con otros lenguajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 8 988 121 664 bytes (8,99 GB), por lo que se necesitan aproximadamente 10-11 GB de VRAM contando cache KV para `n_ctx=2048` (no se aporta medicion de VRAM por el autor; dato no disponible).
- GPU recomendadas: el autor entreno sobre A100-SXM4-40GB, pero la inferencia en Q4_K_M cabe en GPU de consumo de 12 GB o superiores y en GPUs de gama profesional como L4, A10G, A6000, A100 o H100.
- GPU de consumo: si cabe en tarjetas de 12 GB (p. ej. RTX 3060 12 GB, RTX 4070 Ti) o de 16 GB (RTX 4060 Ti 16 GB), RTX 4080/4090 24 GB; no se confirma el rendimiento en 8 GB.
- Opciones de despliegue: llama.cpp y llama-cpp-python (ejemplo oficial con `n_gpu_layers=-1`, `n_ctx=2048`); `llama.cpp` en el tag de libreria; los tags incluyen `endpoints_compatible`; no se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toto06/qwen2.5-coder-14b-tom | No disponible (base 14B) | 2048 | QLoRA sobre TOM 1.6 (685 ejemplos) | Apache 2.0 | GGUF Q4_K_M + adaptador PEFT |
| unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit | 14B (base) | No disponible en la informacion | Base cuantizada 4-bit | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct | 14B | No disponible en la informacion | Instruct generalista sin adaptacion TOM | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la base generalista no conoce la sintaxis de TOM y el adaptador esta acotado a ese lenguaje. Otros modelos comparables en TOM no disponibles.

## Limitaciones y advertencias

- Dependencia critica del memo de sistema: sin el preambulo exacto de entrenamiento, el modelo regresa a sintaxis que no es TOM. El autor indica explicitamente que debe usarse tal cual.
- Dataset muy pequeno (685 ejemplos, 651 de entrenamiento), lo que limita la generalizacion a construcciones de TOM no representadas.
- Contexto de 2048 tokens: no es adecuado para archivos de codigo completos ni conversaciones largas.
- Idioma del dataset y metadatos en frances; las instrucciones en otros idiomas no estan documentadas y pueden degradar la calidad.
- Riesgo de alucinacion de funciones de biblioteca no incluidas en el memo de sistema (por ejemplo `print`, `len`, `range`, `append` o concatenacion con `+`), que el memo prohibe expresamente.
- Metricas de evaluacion limitadas a la perdida (eval_loss 0.41951); no hay evaluacion por compilacion ni benchmarks de codigo.
- Repositorio sin descargas ni likes, creado y actualizado el mismo dia en los datos disponibles: no hay evidencia de uso comunitario ni mantenimiento.
- Licencia Apache 2.0 del adaptador; el uso comercial queda sujeto ademas a las condiciones del modelo base y de la cuantizacion de origen (`unsloth`/Qwen), que en la informacion disponible figuran como Apache 2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Toto06/qwen2.5-coder-14b-tom
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit
- Archivo GGUF: qwen2.5-coder-14b-tom-q4_k_m.gguf (8 988 121 664 bytes), SHA-256 918dda26be33bcf97a11a145db4e33dbfcec1622272939a43efdeab90fa3a1a8
- Adaptador PEFT: direccion `adapter-epoque-2/` dentro del repositorio
- Metricas: archivo `metrics.json` dentro del repositorio
- Paper, blog, repositorio de codigo y demos: no disponible
