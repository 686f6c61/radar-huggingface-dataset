# Useruser2statsaltalt/Eclipse-0.1-1.1M

## Resumen

Eclipse-0.1-1.1M es un modelo de lenguaje de tipo nano-SLM (small language model) desarrollado por el usuario Useruser2statsaltalt como experimento de entrenamiento en CPU. Se trata de un transformer decoder-only de 1,13 millones de parametros, con un vocabulario de 4.096 tokens y una longitud de contexto maxima de 128 posiciones, entrenado sobre el dataset HuggingFaceTB/cosmopedia-100k en aproximadamente 10 minutos en CPU.

El modelo se publica bajo licencia Apache 2.0 y su proposito es puramente educativo y experimental: demostrar que es posible entrenar un modelo de generacion de texto desde cero con recursos minimos. No esta pensado para uso en produccion ni para tareas de conocimiento, ya que, segun el propio autor, no genera frases coherentes.

Aunque tecnicamente es un modelo de generacion de texto con arquitectura transformer completa (atencion multi-cabeza causal, LayerNorm previo, embeddings posicionales aprendidos y weight tying), su tamano y su entrenamiento extremadamente corto lo sitúan en la categoria de prototipo didactico mas que de herramienta utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 1,13 M (1.130.000 aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no disponible (entrenamiento en ingles, segun dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best_model.pt`), tokenizer en `tokenizer.json` |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| `vocab_size` | 4.096 |
| `hidden_size` | 128 |
| `intermediate_size` | 512 |
| `num_hidden_layers` | 3 |
| `num_attention_heads` | 4 |
| `head_dim` | 32 |
| `max_position_embeddings` | 128 |
| Funcion de activacion | GELU |
| Dropout | 0,1 |
| Normalizacion | Pre-LayerNorm |
| Embeddings posicionales | Absolutos aprendidos |
| Weight tying | Si |
| Tokenizer | Byte-Level BPE |
| Precision | FP32 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con atencion causal multi-cabeza, tres capas, cuatro cabezas de atencion de dimension 32 cada una y una dimension oculta de 128. La capa feed-forward tiene una dimension intermedia de 512 (ratio 4x respecto a `hidden_size`). Emplea Pre-LayerNorm, activacion GELU, dropout de 0,1 y weight tying entre la matriz de embeddings de entrada y la proyeccion de salida, lo que reduce el numero total de parametros. Los embeddings posicionales son absolutos y aprendidos, con un maximo de 128 posiciones.

El entrenamiento se realizo sobre el dataset HuggingFaceTB/cosmopedia-100k, un conjunto de textos sinteticos orientados a contenido educativo. Segun el autor, el modelo se entreno en CPU en unos 10 minutos, lo que implica un numero muy reducido de tokens procesados y, por tanto, un grado de convergencia muy bajo. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion. Tampoco se describen innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto autoregresiva basica con prompts cortos (hasta 128 tokens de contexto).
- Capacidad de continuar texto a nivel de caracteres/subpalabras, aunque la salida no es coherente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: el dataset de entrenamiento es en ingles y no hay evaluacion en otros idiomas.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- No se documenta soporte de system prompts ni plantillas de chat.

## Casos de uso

- Prototipo educativo para aprender a entrenar un SLM desde cero: el modelo sirve como ejemplo minimo funcional de pipeline completo (tokenizer BPE, arquitectura transformer, entrenamiento en CPU, publicacion en Hugging Face) para cursos o talleres de introduccion.
- Experimentos de investigacion sobre scaling laws en regimen extremo: permite estudiar el comportamiento de modelos por debajo del millon de parametros efectivos y comparar curvas de perdida con configuraciones mayores.
- Pruebas de infraestructura de inferencia en CPU: al ser un modelo de 1,13 M de parametros en FP32 (unos 4,5 MB de pesos), es util para validar pipelines de carga de checkpoints, tokenizers y bucles de generacion sin requerir GPU.
- Benchmarking de frameworks ligeros: puede emplearse como caso de prueba para medir overhead de librerias de inferencia (PyTorch, ONNX Runtime) en modelos diminutos.
- Generacion de texto sintetico de relleno en tests de software: util para probar interfaces de chat o visores de modelos con salidas no vacias pero sin requisitos de calidad.
- Demostracion de limitaciones de modelos no alineados: sirve para ilustrar en formacion por que los modelos pequenos y poco entrenados producen texto incoherente y por que no deben usarse en produccion.

## Benchmarks y rendimiento

El autor publica dos resultados en la model card:

| Tarea | Metrica | Valor |
|---|---|---|
| arc_easy | acc | 0,2538 |
| arc_easy | acc_norm | 0,2723 |

Estos valores son ligeramente superiores al azar en una tarea de opcion multiple de cuatro opciones (0,25), lo que confirma que el modelo apenas ha aprendido patrones utiles. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (los pesos ocupan aproximadamente 4,5 MB). Cabe en cualquier GPU, incluso integrada, y funciona sin problemas en CPU.
- GPU recomendadas: ninguna en particular; el modelo esta disenado para ejecutarse en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es sobrada.
- Cabe en consumer GPU: si, en todas, y tambien en Raspberry Pi o microcontroladores con suficiente RAM.
- Opciones de despliegue: inferencia directa con PyTorch segun el snippet de la model card (`torch.load` + `net.generate`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos en GGUF ni safetensors, estas herramientas no son directamente aplicables sin conversion.
- Latencia y throughput estimados: no disponibles. Dado el tamano, la generacion de 100 tokens en CPU deberia completarse en menos de un segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion disponible. Los SLM de referencia habituales (SmolLM-135M, Qwen2.5-0.5B, TinyLlama-1.1B) son entre 100 y 1.000 veces mayores en parametros y no resultan comparables en regimen de entrenamiento. A modo orientativo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eclipse-0.1-1.1M | 1,13 M | 128 | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face |

La comparativa de rendimiento con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo no genera frases coherentes y no es recomendable para tareas de conocimiento.
- Riesgo de alucinacion muy alto: las salidas son secuencias de tokens sin coherencia semantica, como se observa en los ejemplos de la model card.
- Ventana de contexto muy limitada (128 tokens), insuficiente para la mayoria de aplicaciones reales.
- Entrenamiento extremadamente corto (10 minutos en CPU), lo que implica un modelo practicamente sin converger.
- No hay evaluacion multilingue; el dataset de entrenamiento es en ingles y el tokenizer BPE de 4.096 tokens no cubre bien otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion por su calidad.
- No se publican pesos en formatos estandar de despliegue (GGUF, safetensors); solo un checkpoint PyTorch (`best_model.pt`) y el tokenizer, lo que dificulta su integracion en stacks habituales.
- El snippet de inferencia de la model card referencia un `repo_id` distinto (`EclipseCPULabs/Eclipse-0.1-1.1M`) y una clase `NanoSLM` no incluida en el repositorio, por lo que la reproducibilidad no esta garantizada.
- El tamano del repositorio aparece como 0.0 GB en los metadatos, lo que sugiere que los archivos pueden no estar correctamente subidos o son extremadamente pequenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Useruser2statsaltalt/Eclipse-0.1-1.1M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
- Repositorio referenciado en el snippet (posible origen): https://huggingface.co/EclipseCPULabs/Eclipse-0.1-1.1M
