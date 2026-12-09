# Taras-Sambirskiy/iskra-100m-GGUF

## Resumen

Iskra-100M GGUF es la distribucion en formato GGUF del modelo base Iskra-100M, desarrollado por Taras-Sambirskiy. Se trata de un modelo de lenguaje de tipo base, con 109.859.392 parametros (aproximadamente 110 millones), pensado para experimentacion e investigacion en arquitecturas alternativas a la familia Llama. El repositorio contiene unicamente los pesos cuantizados en GGUF, no el modelo original, que se distribuye por separado bajo la licencia Apache 2.0.

La relevancia tecnica del modelo no reside en su rendimiento, sino en su arquitectura: Iskra incorpora innovaciones como una capa Canon (una mezcla causal de los ultimos 4 tokens tras la capa 8), una compuerta de atencion sigmoide por cabeza, qk-norm y un soft-cap de logits de 20. Estas modificaciones hacen que el modelo no sea compatible con llama.cpp estandar, Jan, LM Studio ni Ollama sin un parche especifico.

El modelo fue entrenado sobre aproximadamente 2.000 millones de tokens y esta pensado como modelo base, por lo que el autor advierte que produce texto fluido pero a menudo incorrecto. No dispone de datos publicados de benchmarks, idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa Canon (bloque recurrente sin atencion), compuerta de atencion sigmoide por cabeza, qk-norm y soft-cap de logits de 20 |
| Parametros totales | 109.859.392 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (222 MB) y Q8_0 (119 MB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Iskra-100M es un transformer de aproximadamente 110 millones de parametros que se aparta del diseno Llama clasico. Su elemento distintivo es la capa Canon, una mezcla causal de los ultimos 4 tokens aplicada tras la capa 8, almacenada como un bloque recurrente independiente (`blk.9`) sin atencion. Su kernel `[w4, w3, w2, w1, 1]` reproduce exactamente la operacion `x + Σ shift(x, lag)·w[lag]`. Ademas, el modelo incorpora una compuerta de atencion sigmoide por cabeza, qk-norm y un soft-cap de logits de 20.

El entrenamiento se realizo sobre aproximadamente 2.000 millones de tokens. No se dispone de informacion sobre la composicion del dataset, el uso de RLHF o DPO, ni sobre otras tecnicas de alineacion. El parche de llama.cpp menciona que tambien soporta las caracteristicas de Iskra v2 (Canon en cada bloque, saltos U-Net, x0-mix y XSA), verificadas token a token contra PyTorch, aunque no se especifica si el modelo distribuido en este repositorio las incorpora.

## Capacidades

- Generacion de texto autoregresiva como modelo base, sin ajuste por instrucciones.
- Razonamiento basico y continuacion de texto, limitado por su tamano de 110 millones de parametros.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio. La unica particularidad es la arquitectura Canon y sus mecanismos de atencion.
- Inferencia compatible con API OpenAI a traves de `llama-server` una vez aplicado el parche.

## Casos de uso

- Investigacion de arquitecturas alternativas: el modelo permite estudiar el efecto de la capa Canon, la compuerta sigmoide por cabeza y el soft-cap de logits en modelos pequenos, comparando su comportamiento con transformers clasicos de tamano similar.
- Experimentacion con llama.cpp parcheado: sirve como banco de pruebas para validar el soporte de la arquitectura `iskra` en llama.cpp y en el ecosistema de inferencia local.
- Prototipado de pipelines de generacion de texto en entornos con recursos muy limitados: sus 119 MB en Q8_0 permiten ejecutarlo en CPU y en dispositivos de baja memoria.
- Educacion y docencia: util para explicar el funcionamiento interno de un transformer, la cuantizacion GGUF y el proceso de parcheo de motores de inferencia.
- Pruebas de compatibilidad de herramientas: permite verificar el comportamiento de clientes OpenAI-compatibles (Jan, LM Studio) frente a arquitecturas no estandar.
- Generacion de texto exploratoria sin requisitos de precision: util para tareas de continuacion creativa o generacion de borradores donde la exactitud no es critica, dado que el autor advierte de que el texto suele ser incorrecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 222 MB en F16 y 119 MB en Q8_0 para los pesos; el consumo adicional depende del contexto y del estado de la capa Canon.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: exclusivamente llama.cpp compilado con el parche `iskra-llama.cpp.patch` sobre el commit `52db471`, usando `llama-cli` o `llama-server`. Ollama, LM Studio y Jan no soportan la arquitectura sin el parche; Jan puede conectarse como proveedor remoto compatible con OpenAI una vez levantado `llama-server`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Iskra-100M GGUF | 109,9 M | No disponible | Apache 2.0 | GGUF | Requiere llama.cpp parcheado |
| Modelos base de ~100 M tipo GPT-2 small | ~124 M | 1024 tokens | MIT / modificada | safetensors, GGUF | Compatible con llama.cpp estandar |
| Modelos base de ~110 M tipo TinyLlama-like | ~110 M | variable | Apache 2.0 | safetensors, GGUF | Compatible con ecosistema estandar |

No se dispone de datos de rendimiento comparativo entre Iskra-100M y estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable.
- El autor advierte explicitamente de que produce texto fluido pero a menudo incorrecto; alta probabilidad de alucinacion.
- No es compatible con llama.cpp estandar, Ollama, Jan ni LM Studio sin el parche especifico, lo que limita su adopcion en produccion.
- Longitud de contexto no documentada; no se recomienda su uso en tareas que requieran ventanas largas.
- Idiomas soportados no documentados.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de documentacion sobre el entrenamiento hace arriesgado su uso en produccion.
- El parche aplica sobre un commit concreto (`52db471`); cambios posteriores en llama.cpp pueden romper la compilacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Taras-Sambirskiy/iskra-100m-GGUF
- Modelo base: https://huggingface.co/Taras-Sambirskiy/iskra-100m
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche de llama.cpp: `iskra-llama.cpp.patch` (referenciado en la model card, sin URL directa disponible)
