# Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 es una cuantizacion NVFP4 (formato `W4A16_NVFP4` de NVIDIA ModelOpt) del modelo Qwen3-30B-A3B-Thinking-2507 de Alibaba Qwen. La reduce de 61,07 GB en BF16 a 18,09 GB repartidos en cuatro shards de safetensors, manteniendo en BF16 exacto las capas mas sensibles (embeddings, `lm_head`, RMSNorm y las 48 puertas router de los expertos MoE). El autor es Xylolabs, un tercero independiente de Qwen, y la licencia se mantiene en Apache 2.0.

El modelo base es un transformer MoE con 30,6 mil millones de parametros totales y aproximadamente 3,3 mil millones activos por token, disenado para razonamiento en modo "thinking" con contexto largo. La cuantizacion a 4 bits E2M1 con micro-escalas E4M3 (`group_size=16`) aplica a las 18.624 matrices lineales de atencion y de expertos MoE, y esta pensada para servir con vLLM en GPUs NVIDIA Blackwell, Hopper o Ada.

Su relevancia practica es clara: reduce el peso en disco y en memoria de pesos a menos de un tercio del original, lo que permite desplegar un MoE de 30B con calidad casi identica al BF16 (KL media de 0,0164 y 94,95% de coincidencia Top-1 en la evaluacion publicada) en un unico acelerador de 24 GB o 48 GB segun configuracion. Es una opcion atractiva para laboratorios y equipos de desarrollo que quieren razonamiento de nivel Qwen3 sin el coste de un despliegue BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3 MoE, `qwen3_moe`) |
| Parametros totales | 30,6 mil millones (modelo base; recuento sin verificar en el repo) |
| Parametros activos | Aproximadamente 3,3 mil millones por token (MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-30B-A3B-Thinking-2507 soporta contexto largo, pero no se detalla aqui) |
| Tipos de cuantizacion | NVFP4 `W4A16_NVFP4` (pesos en 4 bits E2M1, activaciones en 16 bits, micro-escalas E4M3, `group_size=16`); embeddings, `lm_head`, RMSNorm y router gates en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, 18,09 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Thinking-2507 es un transformer con mezcla de expertos: 30,6B parametros totales y unos 3,3B activos por token, con 48 puertas router que seleccionan expertos por capa. Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA ModelOpt en formato NVFP4 `W4A16`. Las 18.624 matrices lineales de atencion y de expertos MoE se cuantizan a 4 bits E2M1 con micro-escalas E4M3 de tamano de grupo 16, mientras que embeddings, `lm_head`, capas RMSNorm y las 48 puertas router se conservan en BF16 exacto del modelo original. Este diseno de "weight-only" mantiene las activaciones en 16 bits y preserva la precision de los componentes mas sensibles a la cuantizacion (routers y proyecciones de salida).

No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card unicamente documenta el proceso de cuantizacion y la evaluacion de fidelidad frente al BF16, medida en una NVIDIA H200 SXM contra el commit `144afc2f379b` del modelo original.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), heredado del modelo base Qwen3-30B-A3B-Thinking-2507.
- Razonamiento multi-paso y cadenas de pensamiento largas, adecuado para problemas complejos de matematicas y logica.
- Generacion de codigo y tareas de ingenieria de software, con soporte para instrucciones largas.
- Capacidades multilingues heredadas del modelo base (no se detalla el listado exacto de idiomas en la informacion disponible).
- Conversacion multi-turno y formato instructivo (`conversational` en los tags).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita su integracion en servicios de inferencia.
- Servicio con vLLM usando `--quantization modelopt_fp4` y `--reasoning-parser qwen3`, lo que permite extraer el razonamiento estructurado del modo thinking.
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion proporcionada; deben verificarse contra la model card del modelo base.

## Casos de uso

- Razonamiento y resolucion de problemas matematicos: el modo thinking del modelo base permite cadenas de razonamiento largas; la cuantizacion NVFP4 reduce el coste de servir estas cargas intensivas en tokens de salida en una sola GPU.
- Generacion de codigo en pipelines de desarrollo: el modelo puede generar y revisar codigo con contexto largo, y su version NVFP4 abarata el despliegue en entornos de CI/CD o asistentes internos.
- Asistentes conversacionales multi-turno: el formato instructivo y el contexto largo del modelo base permiten mantener conversaciones extensas; la cuantizacion facilita servir estas sesiones en hardware de gama media-alta.
- Analisis de documentos largos: con el contexto extendido del modelo base, se pueden procesar informes, contratos o articulos tecnicos completos en una sola pasada, con un coste de memoria de pesos de solo 18,09 GB.
- Prototipado e investigacion en laboratorios con GPUs Hopper o Ada: permite evaluar el comportamiento de un MoE de 30B con calidad casi BF16 (KL media 0,0164) sin necesidad de un nodo multi-GPU.
- Despliegue en produccion con vLLM: la integracion nativa con `modelopt_fp4` y el parser de razonamiento Qwen3 simplifican el servicio de un modelo thinking en endpoints compatibles.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir la perdida de fidelidad de NVFP4 frente a BF16 en tareas de razonamiento, gracias a los datos de KL y Top-1 publicados.

## Benchmarks y rendimiento

Evaluacion publicada en la model card, medida en una NVIDIA H200 SXM contra el modelo BF16 original (`Qwen/Qwen3-30B-A3B-Thinking-2507` @ `144afc2f379b`):

| Precision | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Mean Top-1 | Greedy Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| `W4A16_NVFP4` | 18,09 GB | 0,0164 | 0,0142 | 0,0186 | 0,0164 | 94,95% | 32/33 (BF16: 32/33) |

No se publican en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada. Los datos de KL y Top-1 indican una fidelidad alta frente al BF16, con una coincidencia de respuestas greedy identica al modelo original (32/33).

## Requisitos de hardware

- VRAM estimada para pesos: 18,09 GB en NVFP4; el espacio adicional para KV cache y activaciones depende de la longitud de contexto y del numero de peticiones concurrentes.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50), Hopper (H100, H200) y Ada (RTX 4090, L40S), segun la model card.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 5090) para pesos; conviene vigilar el KV cache en contextos largos.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --reasoning-parser qwen3`. No se documentan en la informacion disponible soporte para llama.cpp, Ollama o TGI con este formato NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 | 30,6B totales / ~3,3B activos | No disponible | NVFP4 W4A16 (18,09 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (BF16) | 30,6B totales / ~3,3B activos | No disponible | BF16 (61,07 GB) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 30,6B totales / ~3,3B activos | No disponible | 4-8 bits segun variante | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base y sus variantes de cuantizacion, ya que la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria. No se dispone de cifras de benchmarks estandar para comparar con otros MoE de tamano similar.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: KL media de 0,0164 y 94,95% de coincidencia Top-1 frente al BF16. Aunque baja, no es nula y puede afectar a tareas muy sensibles.
- El formato NVFP4 requiere hardware y software compatibles (vLLM con `modelopt_fp4` y GPUs Blackwell, Hopper o Ada); no es portable a todos los stacks de inferencia.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible; deben consultarse en la model card del modelo base Qwen3-30B-A3B-Thinking-2507.
- El modo thinking genera cadenas de razonamiento largas, lo que incrementa el consumo de tokens de salida y la latencia; conviene configurar el parser de razonamiento para separar el pensamiento de la respuesta final.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda verificar los terminos del modelo base y de cualquier componente de terceros (ModelOpt) antes de un despliegue en produccion.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el, sino de los 18,09 GB documentados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de la evaluacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
- Licencia Apache 2.0 (referenciada en la model card): https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/LICENSE
- Assets de Xylolabs: https://github.com/XylolabsInc/assets
