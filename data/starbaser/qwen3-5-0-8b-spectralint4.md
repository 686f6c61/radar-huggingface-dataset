# starbaser/qwen3.5-0.8b-spectralint4

## Resumen

`starbaser/qwen3.5-0.8b-spectralint4` es una cuantización W4A16 del modelo Qwen/Qwen3.5-0.8B publicada por el usuario independiente starbaser bajo el nombre de su método propietario SPECTRE ("spectral quantization"). Se trata de un checkpoint de 0,8 mil millones de parámetros en formato `compressed-tensors` de Hugging Face Transformers, con pesos INT4 simétricos de grupo 128 y activaciones en 16 bits, que ocupa 1,29 GB en el repositorio. El modelo base es multimodal (pipeline `image-text-to-text`) y la cuantización pretende conservar el comportamiento del original con una degradación mínima frente a GPTQ.

La relevancia de la ficha es doble: por un lado, permite ejecutar un modelo de Qwen3.5 de 0,8B con una ventana configurable de hasta 262 144 tokens en GPUs de consumo, con carga directa en Transformers, vLLM y SGLang sin código personalizado; por otro, sirve como estudio de caso de cuantización de bajo nivel de bits, ya que el autor publica una evaluación comparativa detallada (MMLU, ARC, perplejidad, divergencia KL) frente al modelo original en BF16 y frente a W4A16 GPTQ. El autor advierte explícitamente de que los pesos y las evaluaciones se liberan bajo Apache-2.0, pero no los métodos de SPECTRE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-0.8B, multimodal image-text-to-text; no se detalla la arquitectura interna en la información proporcionada) |
| Parámetros totales | Aproximadamente 0,8B según el nombre del modelo (recuento de parámetros no verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 262 144 tokens según el ejemplo de servido con vLLM (`--max-model-len 262144`) |
| Tipos de cuantización | W4A16: INT4 simétrico, group size 128 (1,29 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (enlaza la licencia del modelo base Qwen/Qwen3.5-0.8B) |
| Formato de pesos | safetensors en formato `compressed-tensors` de Hugging Face Transformers |

## Arquitectura y entrenamiento

La información disponible describe la cuantización, no el entrenamiento. El checkpoint deriva del modelo base Qwen/Qwen3.5-0.8B de Alibaba Qwen y ha sido convertido mediante el método propietario SPECTRE, descrito por el autor como "spectral quantization" en W4A16: pesos en INT4 simétrico con tamaño de grupo 128 y activaciones en 16 bits. No se publican detalles de la arquitectura del transformer base, del corpus de preentrenamiento, del número de tokens consumidos ni del proceso de ajuste (RLHF, DPO u otras etapas).

Lo relevante desde el punto de vista técnico es que el resultado es un checkpoint compatible de serie con Hugging Face Transformers, vLLM y SGLang sin código personalizado, con una carga de `vllm serve qwen3.5-0.8b-spectralint4 --max-model-len 262144`. El autor ha publicado también los registros brutos de `lm-evaluation-harness` 0.4.13 en `benchmarks/lm-evaluation-harness.json`, lo que permite reproducir las métricas. Los detalles internos de SPECTRE no se han liberado: el autor argumenta que se trata de una herramienta de precisión ("precision tooling") que prefiere mantener como motor propietario, a la manera de proyectos como Unsloth o Firecrawl.

## Capacidades

- Procesamiento de entrada de imagen y texto (`pipeline_tag: image-text-to-text`), orientado a tareas de conversación multimodal.
- Generación de texto conversacional multi-turno en contexto.
- Razonamiento y comprensión lingüística evaluados con MMLU, ARC-Easy y ARC-Challenge.
- Evaluación publicada de uso agéntico multi-turno ("Multi-Turn Agent"), lo que indica captura de formatos de agente, aunque no se documentan capacidades explícitas de tool calling o function calling.
- Ventana de contexto configurable hasta 262 144 tokens en despliegue vLLM, adecuada para documentos o diálogos largos.
- Compatible con endpoints de Inferencia (`endpoints_compatible` en las etiquetas del repositorio).
- No se documentan capacidades de audio, ni un modo de razonamiento explícito con etiquetas think, ni idiomas concretos más allá de lo que se pueda inferir del modelo base.

## Casos de uso

- Atención al cliente automatizada: con una ventana de hasta 262 144 tokens en vLLM, el modelo mantiene el historial de conversaciones multi-turno y el contexto de productos o cuentas sin fragmentar el prompt.
- Descripción y preguntas sobre imágenes en aplicaciones de bajo coste: el pipeline image-text-to-text permite colocar el modelo en una GPU de consumo para generar descripciones, alt-text o respuestas acotadas sobre capturas y fotografías.
- Inferencia en el borde o en portátiles: los 1,29 GB de pesos W4A16 lo hacen desplegable en GPUs con poca VRAM o incluso en CPU mediante Transformers, útil para prototipos y demos locales.
- Agentes conversacionales multi-turno en entornos de I+D: las evaluaciones de "Multi-Turn Agent" con KL de 0,0323 nats y 94,46 % de acuerdo top-1 con el modelo BF16 lo hacen adecuado para prototipar flujos de agente donde se requiere fidelidad al modelo original.
- Estudio de cuantización: los ficheros `benchmarks/lm-evaluation-harness.json` y las tablas comparativas frente a GPTQ W4A16 permiten usarlo como referencia académica para analizar el impacto de cuantizar a 4 bits un modelo de 0,8B.
- Indexado y resumen de documentación técnica larga: con contexto amplio (262 144 tokens en vLLM) y un coste de memoria inferior a 2 GB, sirve para resumir manuales o transcripciones en una sola pasada.
- Clasificación y respuesta a preguntas en tareas de estudiantes o proyectos docentes: el MMLU de 44,98 y el ARC-Easy de 64,10 se acercan al modelo original (48,08 y 65,49), suficiente para tareas de conocimiento general con requisitos de precisión moderados.

## Benchmarks y rendimiento

Evaluados con `lm-evaluation-harness` 0.4.13 frente a Qwen/Qwen3.5-0.8B en BF16 y frente a W4A16 GPTQ.

Comprensión lingüística y razonamiento (precisión, mayor es mejor):

| Benchmark | Original (BF16) | GPTQ | SPECTRE |
| --- | ---: | ---: | ---: |
| MMLU (57 subjects, 14 042) | 48,08 | 44,72 | 44,98 |
| MMLU STEM (3 018) | 43,36 | 40,69 | 41,33 |
| MMLU Other (3 097) | 52,24 | 46,93 | 48,70 |
| MMLU Humanities (4 705) | 44,57 | 41,53 | 41,19 |
| MMLU Social Sciences (3 077) | 54,11 | 51,51 | 50,76 |
| ARC-Easy (2 376, acc / acc_norm) | 65,49 / 61,62 | 61,78 / 57,91 | 64,10 / 59,18 |
| ARC-Challenge (1 172, acc / acc_norm) | 33,11 / 37,63 | 30,38 / 33,70 | 32,25 / 35,67 |

Perplejidad de palabra / bits por byte (menor es mejor):

| Dataset | Original (BF16) | GPTQ | SPECTRE |
| --- | ---: | ---: | ---: |
| WikiText-2 (62 docs) | 19,65 / 0,8034 | 22,00 / 0,8340 | 21,12 / 0,8230 |
| C4 (45 576 docs) | 61,55 / 0,9930 | 69,31 / 1,0217 | 65,69 / 1,0087 |

Divergencia KL de vocabulario completo (media en nats, menor es mejor) / acuerdo top-1 (mayor es mejor) respecto al BF16:

| Conjunto | Nearest | GPTQ | SPECTRE |
| --- | ---: | ---: | ---: |
| Multi-Turn Chat (25 905 tokens generados) | 0,1214 / 86,01 % | 0,0769 / 88,20 % | 0,0304 / 92,67 % |
| Multi-Turn Agent (1 966 tokens generados) | 0,0978 / 91,00 % | 0,0843 / 91,71 % | 0,0323 / 94,46 % |
| Open-Platypus Conversations (74 427 tokens) | 0,0987 / 89,16 % | 0,0343 / 93,42 % | 0,0324 / 93,76 % |
| WikiText-2 (296 960 posiciones) | 0,1313 / 81,51 % | 0,1010 / 83,84 % | 0,0623 / 87,32 % |
| C4 (524 288 posiciones) | 0,1178 / 81,74 % | 0,0945 / 83,70 % | 0,0565 / 87,60 % |

No se han publicado benchmarks de código (HumanEval), matemáticas (GSM8K) ni vision-language en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 1,29 GB en INT4 W4A16; con activaciones en FP16, caché KV y overhead de runtime, se estima un rango práctico de 2 a 4 GB para contextos modestos, aunque el dato exacto no está publicado. A 262 144 tokens de contexto, la caché KV puede dominar el consumo y no se ha cuantificado.
- GPU recomendadas: cualquier GPU NVIDIA con al menos ~4 GB de VRAM para uso en contextos cortos; tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o A100/H100 permiten contextos mucho mayores y mayor throughput. No hay cifras publicadas de latencia ni tokens por segundo.
- GPU de consumo: sí, cabe en GPUs de gama media y baja (por ejemplo RTX 3050 8 GB o similares) y presumiblemente en muchas GPUs integradas con soporte de cuantización; también puede ejecutarse en CPU vía Transformers, con latencias altas.
- Opciones de despliegue: Hugging Face Transformers de serie, vLLM (`vllm serve qwen3.5-0.8b-spectralint4 --max-model-len 262144`) y SGLang, sin código personalizado. No se menciona soporte de llama.cpp, Ollama ni TGI, y el formato `compressed-tensors` no es directamente convertible a GGUF sin recalcular la cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | MMLU | Licencia | Disponibilidad |
| --- | --- | --- | --- | ---: | --- | --- |
| qwen3.5-0.8b-spectralint4 | ~0,8B | W4A16 INT4 g128 | hasta 262 144 (según ejemplo vLLM) | 44,98 | Apache-2.0 | Hugging Face, Transformers, vLLM, SGLang |
| Qwen/Qwen3.5-0.8B (BF16) | ~0,8B | BF16 | no disponible | 48,08 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B GPTQ W4A16 | ~0,8B | W4A16 GPTQ | no disponible | 44,72 | Apache-2.0 | Hugging Face |
| "Nearest" (baseline W4A16 del autor, método no especificado) | ~0,8B | W4A16 | no disponible | no disponible | no disponible | no disponible |

En la misma categoría de cuantizaciones W4A16 del mismo modelo base, SPECTRE supera a GPTQ en MMLU (44,98 frente a 44,72), ARC-Easy (64,10 frente a 61,78), perplejidad en WikiText-2 (21,12 frente a 22,00) y C4 (65,69 frente a 69,31), y reduce sustancialmente la divergencia KL en Multi-Turn Chat (0,0304 frente a 0,0769). Frente al BF16, la pérdida es de 3,10 puntos en MMLU y de 1,39 puntos en ARC-Easy.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación medible: MMLU baja de 48,08 a 44,98 y ARC-Easy de 65,49 a 64,10; en producción conviene validar la tarea concreta antes de sustituir el modelo original.
- No se ha publicado información sobre sesgos del modelo base ni sobre el idioma español en concreto; no hay lista de idiomas soportados en el repositorio.
- El riesgo de alucinación no está cuantificado; al ser un modelo de 0,8B, la tasa de errores factuales será alta en tareas de conocimiento, como refleja el MMLU de 44,98 incluso en BF16.
- La ventana indicada de 262 144 tokens proviene del ejemplo de servido con vLLM y no de una verificación de la calidad del modelo en contextos largos; el consumo de memoria de la caché KV puede hacer inviable ese contexto en GPUs de consumo.
- Licencia Apache-2.0: uso comercial permitido, incluida la redistribución, siempre que se cumplan las condiciones de la licencia del modelo base Qwen/Qwen3.5-0.8B enlazada en el README.
- Los métodos de SPECTRE no se han liberado, por lo que no es posible reproducir la cuantización a partir del BF16 ni auditar el procedimiento; los pesos son un binario dado.
- El formato `compressed-tensors` limita el despliegue a ecosistemas que lo soportan (Transformers, vLLM, SGLang); no hay conversión a GGUF publicada.
- El modelo base tiene 0,8B de parámetros: no es adecuado para tareas de razonamiento complejo, matemáticas avanzadas ni generación de código en producción; su uso natural es prototipado, tareas acotadas o ejecución local.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta y está creado y actualizado el mismo día, por lo que no existe evidencia de uso comunitario ni validación independiente más allá de los benchmarks del autor.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño de 0,8B procede del nombre y del modelo base declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/starbaser/qwen3.5-0.8b-spectralint4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Registros de evaluación: `benchmarks/lm-evaluation-harness.json` dentro del repositorio
- Vídeo de presentación: https://streamable.com/jng56j
- Vídeo sobre Qwen18-Color: https://streamable.com/lx2pv0
- Objetivo siguiente del autor: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Autor en X: https://x.com/starbaser
- Contacto: mail@eigenmage.com
- Ensayo citado en la model card: https://nihilunbounded.substack.com/p/who-watches-the-watchmen
