# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una redistribución cuantizada del modelo meta-llama/Llama-3.2-3B de Meta, publicada por Xylolabs, orientada específicamente a la ejecución sobre NPUs Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos originales a formatos de coma flotante por bloques (block-floating-point, BFP) que el hardware Tensix procesa de forma nativa.

El repositorio ofrece dos variantes: BFP4, que cuantiza las capas de atención y MLP a bfloat4_b manteniendo el resto en bf16, y BFP8, que aplica bfloat8_b a esas mismas capas. Ambas se almacenan como tiles Tensix empaquetados (Tensix tile bytes) y requieren la herramienta tensix-runner para cargarse. El modelo base conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con aproximadamente 3.210 millones de parámetros y una ventana de contexto de 128.000 tokens.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de LLM en aceleradores no-GPU (NPUs Tenstorrent), con métricas de rendimiento publicadas sobre Blackhole: 9.499 tok/s en prefill pp512, 57,7 tok/s en decodificación tg128 y un consumo de 65,1 W en decodificación. Es un caso práctico de cuantización BFP para hardware específico, no una alternativa generalista a los pesos originales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos convertidos a tiles Tensix BFP |
| Parametros totales | ~3.210 millones (modelo base Llama-3.2-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | en, ko (según metadatos del repo); el modelo base soporta oficialmente 8 idiomas |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); no safetensors estándar pese al tag del repo; se pueden desempaquetar a bf16 |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B, un transformer decoder-only con atención por grupos (GQA), entrenado por Meta con datos hasta diciembre de 2023. Xylolabs no reentrena el modelo: aplica un proceso de cuantización BFP (block-floating-point) sobre las capas de atención y MLP, manteniendo el resto de componentes en bf16. Los pesos resultantes se reorganizan en el formato de tiles que las NPUs Tensix consumen directamente, eliminando la necesidad de conversión en tiempo de ejecución.

La innovación técnica principal es el empaquetado en tiles Tensix y la cuantización bfloat4_b/bfloat8_b, que reducen el tamaño del checkpoint a 2,383 GB (BFP4) y 3,792 GB (BFP8) frente a los ~6 GB en bf16. El autor reporta una divergencia media KL respecto a bf16 de 0,0440 para BFP4 y 0,0009 para BFP8, lo que cuantifica la pérdida de fidelidad de cada variante. No se documentan datos de entrenamiento adicionales, RLHF ni DPO específicos de esta conversión, ya que se heredan del modelo original de Meta.

## Capacidades

- Generación de texto autoregresiva, razonamiento y respuesta a instrucciones heredadas de Llama 3.2 3B.
- Generación de código y matemáticas básicas, dentro de los límites propios de un modelo de 3B parámetros.
- Capacidades multilingües limitadas: los metadatos declaran en y ko; el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- No se declara soporte de tool calling ni function calling en la model card.
- No se declara soporte de agentes ni razonamiento multi-paso específico.
- No dispone de visión, audio ni modo thinking; es un modelo de solo texto.
- Ejecución nativa en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar Llama 3.2 3B en NPUs Wormhole o Blackhole sin GPU, usando tensix-runner para cargar los tiles empaquetados.
- Inferencia de bajo consumo: con 65,1 W en decodificación sobre Blackhole, encaja en entornos donde el presupuesto energético es crítico (edge, laboratorios, clústeres de NPUs).
- Prototipado de pipelines de cuantización BFP: sirve para validar el flujo tensix-bfp-gptq y comparar la fidelidad BFP4 frente a BFP8 antes de cuantizar modelos mayores.
- Servicio de generación de texto en inglés y coreano: adecuado para asistentes conversacionales sencillos en esos idiomas, con la ventana de 128k tokens del modelo base.
- Investigación en aceleradores no-GPU: útil para estudiar latencia, throughput y precisión de LLMs en Tensix frente a GPU, con métricas publicadas de prefill y decode.
- Evaluación de pérdida por cuantización: la tabla de KL permite decidir si BFP4 (2,383 GB) es suficiente o si se necesita BFP8 (3,792 GB) para una tarea concreta.
- Desempaquetado a bf16 para Transformers: mediante tensix_bfp.packed se obtiene un checkpoint bf16 utilizable en pipelines estándar, sirviendo como paso intermedio de conversión.

## Benchmarks y rendimiento

Rendimiento publicado sobre Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones:

| Metrica | BFP8 (bfp8-packed) |
|---|---|
| Prefill pp512 (tok/s) | 9.499 |
| Primer token, prompt de 512 tokens (ms) | 53,9 |
| Decode tg128 (tok/s) | 57,7 |
| Decode a profundidad 4096 (tok/s) | 52,8 |
| Potencia en decode (W) | 65,1 |

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (bfp4-packed) | 2,383 | 0,0440 |
| BFP8 (bfp8-packed) | 3,792 | 0,0009 |

El autor indica que 32 tokens greedy en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 14 y 27 presentan un PCC de al menos 0,99995. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (probado en un chip Blackhole de placa p300c / TT-QuietBox 2).
- No está pensado para GPU convencional: los pesos son tiles Tensix empaquetados y requieren tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Huella en disco: 2,383 GB (BFP4) y 3,792 GB (BFP8) empaquetados; el repo completo ocupa 5,4 GB.
- VRAM: no aplica; el consumo es en memoria de la NPU Tensix, no en VRAM de GPU.
- Despliegue alternativo: desempaquetado a bf16 con tensix_bfp.packed y ejecución en Transformers (requiere GPU o CPU con memoria suficiente para ~6 GB en bf16).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (9.499 tok/s prefill, 57,7 tok/s decode en Blackhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix (BFP4/BFP8) | ~3,21B | 128k | NPU Tensix (Wormhole, Blackhole) | Llama 3.2 Community | Tiles Tensix BFP |
| meta-llama/Llama-3.2-3B (original) | ~3,21B | 128k | GPU/CPU | Llama 3.2 Community | safetensors bf16 |
| Llama-3.2-3B-Instruct (original) | ~3,21B | 128k | GPU/CPU | Llama 3.2 Community | safetensors bf16 |

La comparación directa con alternativas cuantizadas para GPU (GPTQ, AWQ, GGUF) no está disponible en la información proporcionada. La diferencia clave frente al original es el formato de pesos y el hardware destino, no la capacidad del modelo.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todos los sesgos y limitaciones de Llama 3.2 3B, incluido el riesgo de alucinación propio de un modelo de 3B parámetros.
- La cuantización BFP4 introduce una divergencia media KL de 0,0440 frente a bf16, notablemente superior a la de BFP8 (0,0009); puede degradar tareas sensibles a la precisión.
- El formato de pesos es propietario del ecosistema Tensix: no se carga con Transformers, vLLM ni llama.cpp sin desempaquetado previo.
- Dependencia de versión: requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0; versiones distintas pueden no cargar los tiles.
- Idiomas declarados limitados a en y ko en los metadatos, pese a que el modelo base soporta más idiomas.
- Licencia Llama 3.2 Community: restricciones de uso comercial, obligación de incluir el aviso "Built with Llama" y cumplimiento de la Acceptable Use Policy de Meta.
- El repo cambió de estructura (eliminación de las carpetas bfp4/ y bfp8/ desempaquetadas el 2026-12-12); scripts antiguos que apunten a esas rutas fallarán.
- No hay datos publicados de calidad (MMLU, HumanEval, GSM8K) que permitan evaluar la degradación en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Commit de referencia de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
- Benchmarks completos (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
