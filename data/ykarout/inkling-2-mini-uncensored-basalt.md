# ykarout/Inkling-2-Mini-Uncensored-Basalt

## Resumen

Inkling 2 Mini Uncensored Basalt es un paquete de pesos cuantizados del modelo Inkling 2 Mini de Thinking Machines, en su variante abliterada (sin rechazos) publicada por OpenUncensored. El paquete lo distribuye el usuario ykarout y esta empaquetado en formato Basalt, un motor de inferencia propio que integra el drafter DFlash 2 para decodificacion especulativa. Se trata, por tanto, de una redistribucion cuantizada (NVFP4-MX8) y no de un modelo entrenado desde cero: la autoria del modelo base corresponde a Thinking Machines y la eliminacion de rechazos a OpenUncensored.

El modelo es de arquitectura MoE (mixture of experts), segun las etiquetas del repositorio, y esta pensado para ejecutarse en una unica GPU consumer de la serie RTX 50 con 16 GB de VRAM y 64 GB de RAM del sistema, gracias a la cuantizacion mixta NVFP4/MXFP8 y a la compresion del drafter especulativo. El repositorio ocupa 39,2 GB, aunque el unico fichero de pesos del paquete son 19,6 GB.

Su relevancia actual es doble: por un lado, demuestra un flujo de cuantizacion de precision mixta (NVFP4 para expertos enrutados, MXFP8 y Q8_0 para el resto) orientado a hardware Blackwell; por otro, ejemplifica la practica de la abliteracion —eliminacion quirurgica de la capacidad de rechazo mediante una LoRA de rango muy bajo aplicada solo a las proyecciones de salida de atencion— y su empaquetado reproducible en un motor de inferencia especifico. No hay informacion publicada sobre el numero de parametros, la longitud de contexto nativa ni los idiomas soportados mas alla de lo que se deduce de la configuracion de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun etiquetas del repo; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262144 tokens en la configuracion de ejemplo del autor (valor de `max-context`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (expertos enrutados), Q8_0 (proyecciones de atencion, gate, short-conv y salida); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete propietario del motor Basalt); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Mini de Thinking Machines, descrito en el repositorio como un MoE. La model card no detalla el numero de capas, la dimension oculta, el numero de expertos ni el reparto de parametros activos. Lo que si se documenta con precision es la intervencion de OpenUncensored: una LoRA de rango 2 y alpha 2 fusionada unicamente en las 20 proyecciones de salida de atencion (`blk.4-23.attn_output`), con una fuerza de edicion de 2,5 en las capas 6 a 17 (el «loop core»). La fusion se realizo como `W + (alpha/r)·B·A` redondeada a BF16 con round-to-nearest-even.

El empaquetado lo realiza el conversor de Basalt (`tools/convert/convert.py`), que genera el fichero `.basalt` e incrusta el drafter DFlash 2 de incoai para decodificacion especulativa. El autor verifico tensor a tensor que la fusion de la LoRA reproduce bit a bit 8 de los 20 tensores editados; en las capas 6-17 difiere en 21-34 valores casi nulos por tensor, por lo que el paquete usa directamente los tensores publicados por OpenUncensored en esas capas. Todos los tensores editados son, por tanto, identicos a los del modelo abliterado original. El resto de tensores (expertos enrutados, tokenizer, plantilla de chat, encoder de vision y drafter) son identicos byte a byte al paquete oficial `Inkling-2-Mini-NVFP4-MX8`.

No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento con modo de «esfuerzo de pensamiento» configurable: la plantilla de chat fija 0,9 por defecto y las peticiones pueden enviar `reasoning_effort` con valores de `none` a `max`, o un entero de 1 a 100.
- Capacidades de vision: el paquete incluye los tensores de un encoder de vision, identicos a los del pack oficial, lo que implica soporte de entrada multimodal de imagen.
- Ejecucion de instrucciones que el modelo original rechaza, incluida la generacion de contenido danino, como consecuencia de la abliteracion.
- Decodificacion especulativa integrada mediante el drafter DFlash 2, con `spec: 8` en la configuracion de ejemplo.
- Soporte de contexto largo: la configuracion de referencia habilita 262144 tokens con KV cache en int8 y `fit-max-tokens`.
- Soporte de tool calling, function calling y razonamiento multi-paso en agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el paquete permite reproducir y auditar el efecto de una LoRA de rango 2 sobre las proyecciones de salida de atencion, comparando tensor a tensor con el modelo original y midiendo el cambio en tasas de rechazo y en MMLU.
- Despliegue en una unica GPU consumer: con 19,6 GB de pesos y una RTX 50 de 16 GB mas 64 GB de RAM, es viable montar un servidor local de inferencia con el motor Basalt y contexto de 262144 tokens, util para prototipado sin infraestructura de datacenter.
- Evaluacion de decodificacion especulativa: el drafter DFlash 2 incrustado permite medir el impacto del `spec: 8` en latencia y throughput frente al mismo pack sin drafter, ya que el autor afirma que los bytes leidos por token son identicos.
- Procesamiento de documentos largos con vision: la combinacion de contexto extendido y encoder de vision permite analizar documentos escaneados o capturas en una sola pasada, siempre que se valide el comportamiento real del encoder.
- Generacion de contenido sin filtros para investigacion de seguridad ofensiva y red teaming: el modelo obedece instrucciones que el original rechaza, lo que lo hace adecuado para construir conjuntos de datos de prueba de filtros y clasificadores.
- Pruebas de integracion de motores de inferencia: al replicar la disposicion del pack oficial `NVFP4-MX8`, sirve como caso de prueba de compatibilidad para Basalt 0.6.0 o superior y para validar la lectura de DFlash 2 desde paquete.
- Experimentos de cuantizacion en hardware Blackwell: permite comparar la calidad de NVFP4/MXFP8 con Q8_0 en las mismas capas y con los mismos datos de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de rechazo y MMLU de OpenUncensored para el modelo abliterado y senala que este paquete solo anade el redondeo Q8_0 de las proyecciones que todo pack NVFP4-MX8 de Basalt incorpora. El autor indica explicitamente que las tareas largas de agente no estan medidas y que la velocidad deberia igualar a la del pack oficial, sin cifras concretas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos son 19,6 GB; el autor indica que funciona en una RTX 50 de 16 GB con 64 GB de RAM del sistema, lo que implica offload parcial a memoria del sistema.
- GPU recomendadas: tarjetas RTX de la serie 50 (Blackwell) con 16 GB de VRAM como minimo segun el autor. No se documentan requisitos para A100, H100 ni otras GPU de datacenter.
- GPU consumer: si cabe en una RTX 50 de 16 GB, con 64 GB de RAM. No se confirma compatibilidad con generaciones anteriores (RTX 30/40) ni con GPUs AMD.
- Despliegue: exclusivamente mediante el motor Basalt, version 0.6.0 o superior (primera release que lee DFlash 2 desde un paquete). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.basalt` es propietario.
- KV cache: configurable en int8; la configuracion de ejemplo usa `"kv": "int8"` con `max-context` de 262144 y `fit-max-tokens: true`.
- Latencia y throughput: no disponibles en cifras; el autor solo afirma que deberian igualar al pack oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling 2 Mini Uncensored Basalt (este) | no disponible | 262144 (config. de ejemplo) | NVFP4 + MXFP8 + Q8_0, KV int8 | Apache 2.0 | `.basalt` | Incluye drafter DFlash 2; requiere motor Basalt |
| Inkling 2 Mini Uncensored (OpenUncensored) | no disponible | no disponible | BF16 y variantes publicadas por el autor | Apache 2.0 | safetensors (presumiblemente) | Modelo abliterado de referencia, sin empaquetar |
| Inkling 2 Mini (Thinking Machines) | no disponible | no disponible | BF16 | Apache 2.0 | safetensors (presumiblemente) | Modelo original con rechazos |
| Inkling-2-Mini-NVFP4-MX8 (pack oficial) | no disponible | no disponible | NVFP4 + MXFP8 + Q8_0 | Apache 2.0 | `.basalt` | Sin abliterar; misma disposicion de tensores |

No se dispone de datos de parametros, contexto nativo ni rendimiento de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y naturaleza de la edicion.

## Limitaciones y advertencias

- El modelo sigue instrucciones que el original rechaza, incluidas instrucciones daninas. El autor declara explicitamente que la responsabilidad de uso y del cumplimiento legal recae en el usuario.
- La abliteracion puede degradar capacidades generales; el autor remite a los datos de MMLU de OpenUncensored, pero no se aportan cifras propias de este paquete.
- Solo se ha editado el 20 % de las proyecciones de salida de atencion (capas 4 a 23); el resto de la red, incluidos todos los expertos enrutados, es identico al modelo original, de modo que los sesgos y el comportamiento del modelo base persisten.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Las tareas largas de agente no estan medidas; el contexto de 262144 tokens es un valor de configuracion, no una garantia de calidad de recuperacion a esa distancia.
- La licencia Apache 2.0 permite uso comercial, pero se hereda de los tres componentes (modelo base, abliteracion y drafter) y debe verificarse que cada uno la mantiene.
- Dependencia total del motor Basalt 0.6.0 o superior: el formato `.basalt` no es portable a otras herramientas de inferencia, lo que limita la integracion en pipelines existentes.
- El requisito de una GPU Blackwell de 16 GB con 64 GB de RAM excluye muchos entornos de produccion convencionales; no hay datos de rendimiento en A100/H100.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ykarout/Inkling-2-Mini-Uncensored-Basalt
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- LoRA de abliteracion: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
