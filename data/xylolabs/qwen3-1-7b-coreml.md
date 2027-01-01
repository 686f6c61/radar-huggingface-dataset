# Xylolabs/Qwen3-1.7B-CoreML

## Resumen

Xylolabs/Qwen3-1.7B-CoreML es una conversión cuantizada del modelo Qwen3-1.7B de Alibaba/Qwen a formato Core ML, orientada a ejecutarse sobre la Apple Neural Engine (ANE) de los chips Apple silicon mediante el runtime xyloNPU. El paquete se distribuye con pesos de 8 bits (2.1 GB) y una ventana de contexto de hasta 2.048 tokens, compartida entre prompt y respuesta. Lo publica Xylolabs el 26 de diciembre de 2026 y la última actualización es del 29 de diciembre de 2026.

El problema que resuelve es la inferencia local de un modelo de razonamiento de 1.700 millones de parámetros en ordenadores Mac sin GPU dedicada, aprovechando la Neural Engine en lugar de la CPU o la GPU integrada. Según la model card, en un Mac mini con M4 la latencia al primer token es de 48 ms y la generación alcanza 29 tokens por segundo con hasta 512 tokens en contexto, bajando a 25 tokens por segundo cuando el contexto se acerca a 2.048 tokens.

Su relevancia radica en que demuestra cuantización con división del caché en cuatro bloques de 512 tokens, lo que evita leer todo el contexto en cada paso de decodificación, y en que mantiene una divergencia KL de 0,0010 frente al original en FP32 sobre WikiText-2 (98,6% de coincidencia en el token más probable). La licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) convertido a Core ML para Apple Neural Engine |
| Parametros totales | 1.700 millones (1.7B, segun el modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta juntos) |
| Tipos de cuantizacion | Pesos de 8 bits (unico formato publicado) |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen3-1.7B es multilingue, con evaluacion en coreano y WikiText-2 |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`model.mlmodel` particionado en `part-00` a `part-03`, mas `ane.json`); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada a Core ML del Qwen/Qwen3-1.7B original. La arquitectura subyacente es un transformer de 1.700 millones de parámetros del linaje Qwen3, con pesado a 8 bits y compilación específica para la Apple Neural Engine. El paquete incluye el artefacto `model.mlmodel` dividido en cuatro partes (`part-00` a `part-03`) y el fichero de configuración `ane.json`; el repositorio ocupa 2,1 GB.

La innovación técnica principal de esta conversión es la gestión del caché KV: el espacio para tokens pasados se divide en cuatro bloques de 512 tokens y cada paso de decodificación lee únicamente los bloques en uso. Según el changelog del 27 de diciembre de 2026, esta partición multiplicó por 1,3–1,5 la velocidad de respuesta respecto a la versión anterior, a costa de requerir xyloNPU v0.4.0. El modelo no ejecuta el paso de pensamiento del Qwen3 original y selecciona siempre el token más probable (decodificación greedy), por lo que el runtime no expone la etiqueta think ni modos de decodificación alternativos.

No se detallan en la información disponible los datos de entrenamiento, número de tokens, composición del corpus ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen3-1.7B y no se reproducen en esta ficha.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas del modelo base, con evaluación reportada en WikiText-2 y Wikipedia en coreano.
- Instrucciones conversacionales en formato chat, servido a través de una API compatible con OpenAI (`xylo-npu serve` expone `http://127.0.0.1:8000/v1`).
- Inferencia local en Apple silicon sin GPU dedicada, usando exclusivamente la Apple Neural Engine.
- Respuestas deterministas por decodificación greedy (siempre el token más probable).
- Contexto de hasta 2.048 tokens combinando prompt y respuesta.
- No incluye modo de razonamiento (thinking): xyloNPU responde sin el paso de pensamiento del Qwen3 original.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: con una ventana de 2.048 tokens y 29 tokens/s en M4, el modelo puede gestionar preguntas y respuestas cortas sin conexión ni servicios en la nube, útil en entornos con requisitos de privacidad.
- Automatización de tareas de escritura en macOS: integrado como servidor OpenAI-compatible en `127.0.0.1:8000/v1`, permite sustituir en scripts y herramientas locales llamadas a una API remota, con latencia al primer token de 48 ms.
- Clasificación y extracción de información en documentos cortos: la ventana de 2.048 tokens cubre correos, notas y fragmentos de documentación técnica; la decodificación greedy hace las salidas reproducibles para pruebas automatizadas.
- Resúmenes y reescritura de textos breves: el modelo puede reescribir o condensar párrafos dentro del límite de contexto, con un coste energético declarado de 0,18–0,20 J por token, adecuado para equipos portátiles.
- Prototipado de copilotos en aplicaciones nativas de macOS: la distribución en Core ML y el runtime xyloNPU permiten embeber el modelo en apps de escritorio que requieran funcionar sin red.
- Investigación en cuantización y despliegue en Neural Engine: el par de métricas KL de 0,0010 y 98,6% de coincidencia en el token más probable sirven como referencia para comparar conversiones propias a Core ML de 8 bits o menos.
- Evaluación de rendimiento energético: los datos de 0,18 J por token (384 tokens en contexto) y 0,20 J (1.664 tokens) permiten dimensionar despliegues en dispositivos alimentados por batería.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Divergencia KL frente al original (WikiText-2) | 0,0010 | ANE frente a FP32, menor es mejor |
| Coincidencia en el token más probable (WikiText-2) | 98,6% | ANE frente a FP32 |
| Divergencia KL frente al original (Wikipedia en coreano) | 0,0009 | ANE frente a FP32 |
| Coincidencia en el token más probable (Wikipedia en coreano) | 98,2% | ANE frente a FP32 |
| Latencia al primer token | 48 ms | Mac mini M4, pregunta corta |
| Velocidad de generación | 29 tokens/s | Hasta 512 tokens de contexto |
| Velocidad de generación | 27 tokens/s | 513–1.024 tokens de contexto |
| Velocidad de generación | 26 tokens/s | 1.025–1.536 tokens de contexto |
| Velocidad de generación | 25 tokens/s | 1.537–2.048 tokens de contexto |
| Velocidad de lectura de prompt | 1.488 tokens/s | Hasta 512 tokens |
| Velocidad de lectura de prompt | 1.020 tokens/s | 1.537–2.048 tokens |
| Consumo energético | 0,18–0,20 J por token | Según contexto (384 frente a 1.664 tokens) |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados en la información disponible; las métricas anteriores corresponden a fidelidad frente al modelo original y a rendimiento de inferencia, no a calidad de tareas.

## Requisitos de hardware

- Hardware: Apple silicon con macOS 15 o posterior. Las mediciones de la model card se han tomado en un Mac mini con chip M4.
- VRAM/RAM: el paquete ocupa 2,1 GB en disco; el entorno requiere además unos 19 GB de espacio libre, la mayor parte para las copias que macOS compila para la Neural Engine.
- GPU dedicadas (A100, H100, RTX 4090): no compatibles, al ser un paquete Core ML para Neural Engine; no se documenta un despliegue en GPU NVIDIA.
- Opciones de despliegue: runtime xyloNPU v0.4.0 o superior (Rust 1.100+ y `uv`), con los comandos `xylo-npu fetch`, `xylo-npu run` y `xylo-npu serve`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Primera ejecución: justo menos de un minuto mientras macOS prepara el modelo para la Neural Engine; a partir de entonces, unos 2 segundos de arranque. Si el disco se llena, macOS elimina esas copias y el siguiente arranque vuelve a tardar.
- `serve` prepara el resto en segundo plano durante unos tres minutos; una respuesta que supere los 512 tokens en ese intervalo puede pausarse hasta 20 segundos.
- Latencia y throughput: 48 ms hasta el primer token y 29 tokens/s con hasta 512 tokens de contexto, degradando hasta 25 tokens/s en el tramo 1.537–2.048 (datos en Mac mini M4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-CoreML | 1.7B | 2.048 tokens | Core ML, Apple Neural Engine | Apache-2.0 | KL 0,0010 en WikiText-2; 29 tokens/s en M4 |
| Qwen/Qwen3-1.7B (original FP32) | 1.7B | No disponible en esta ficha | Pesos originales (no Core ML) | Apache-2.0 | Referencia FP32 para las métricas KL anteriores |
| Otras conversiones de 8 bits o menos de Qwen3-1.7B | 1.7B | No disponible | Core ML | Apache-2.0 en su caso | La model card indica que esta versión es más fiel que las otras de 8 bits o menos, sin cifras de estas |
| Modelos de texto de ~1-2B en GGUF (llama.cpp/Ollama) | ~1-2B | Variable | GGUF, CPU/GPU | Variable | No disponible (no se mencionan en la información) |

No se dispone de comparativa con alternativas de otros fabricantes en la información proporcionada; la única comparación explícita de la model card es frente a otras compilaciones de 8 bits o menos del mismo Qwen3-1.7B, indicando que esta tiene menor divergencia KL.

## Limitaciones y advertencias

- Solo funciona en Apple silicon con macOS 15 o superior y requiere xyloNPU v0.4.0 o superior; no es un paquete portable a Linux, Windows ni GPUs NVIDIA.
- Ventana de contexto limitada a 2.048 tokens entre prompt y respuesta, insuficiente para documentos largos o conversaciones extensas.
- Sin paso de razonamiento: el modelo no ejecuta la etiqueta think de Qwen3 y decodifica siempre de forma greedy, lo que reduce la variedad de respuestas y puede afectar a tareas que se benefician de razonamiento paso a paso.
- La cuantización a 8 bits introduce desviaciones frente al original (KL 0,0010 en WikiText-2, 98,6% de coincidencia en el token más probable), por lo que no es equivalente bit a bit al modelo FP32.
- La primera ejecución compila el modelo para la Neural Engine y necesita unos 19 GB de disco libre; si macOS elimina esas copias, los tiempos de arranque aumentan de nuevo.
- Los datos de rendimiento son de un Mac mini con M4; no se han publicado mediciones en otros chips (M1, M2, M3, M4 Pro, M4 Max) ni con contextos reales de uso mixto.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad; el contenido generado debe validarse en aplicaciones en producción.
- Idiomas soportados no declarados en la model card; las únicas evaluaciones de fidelidad publicadas son en inglés (WikiText-2) y coreano (Wikipedia).
- Licencia Apache-2.0 con fichero NOTICE; se recomienda revisar ese NOTICE para cumplir con los requisitos de atribución al redistribuir.
- El modelo base Qwen3-1.7B tiene sus propias limitaciones que hereda esta conversión; esta ficha no las detalla por no estar en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-coreml/
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio de referencia para assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
