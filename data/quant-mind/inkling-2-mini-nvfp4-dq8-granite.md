# quant-mind/Inkling-2-Mini-NVFP4-DQ8-granite

## Resumen

Inkling 2 Mini NVFP4 DQ8 para Granite es un paquete de cuantizacion del modelo multimodal `thinkingmachines/Inkling-2-Mini`, distribuido por `quant-mind` en un unico archivo `.granite` de 19,7 GB. El paquete reempaqueta el checkpoint `jesdga/Inkling-2-Mini-Basalt` (commit `0e89d3cf`) dentro del motor de inferencia Granite, que solo funciona en configuracion de dos RTX 3090 en paralelo de tensores, y que no es compatible con GGUF ni safetensors.

El modelo base es de tipo image-text-to-text, es decir, acepta imagen y texto como entrada, con un encoder de vision incluido en el archivo. La cuantizacion NVFP4 conserva los expertos de 4 bits de las capas 0 a 19 y aplica Q8_0 a los expertos MXFP8 de las capas 20 a 23 y a las proyecciones BF16. Se declara soporte de contexto de hasta 262.144 tokens con cache KV en int8.

Su relevancia es de nicho: permite ejecutar localmente en dos GPU de consumo pela el modelo multimodal en formato de 4 bits, aunque la perdida de calidad respecto al BF16 de referencia es medible (perplejidad 7,0719 frente a 7,0655 sobre WikiText-2). No cuenta con datos publicados de parametros, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (image-text-to-text); no se detalla la topologia interna (MoE probable por la existencia de expertos, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (cache KV en int8) |
| Tipos de cuantizacion | NVFP4 (expertos de 4 bits, capas 0-19, sin cambios int8 frente a Basalt), MXFP8 a Q8_0 (expertos de capas 20-23), BF16 a Q8_0 (proyecciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.granite` (unico archivo de 19,7 GB; no es GGUF ni safetensors; contiene pesos, tokenizer, encoder de vision y drafter DSpark) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, segun los tags del autor. La ficha no documenta numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. El paquete es un reempaquetado de `jesdga/Inkling-2-Mini-Basalt` en el contenedor Granite sin alterar pesos: conserva los expertos de 4 bits de las capas 0 a 19 bit a bit respecto al modelo `thinkingmachines/Inkling-2-Mini` y cuantiza a Q8_0 los expertos MXFP8 de las capas 20 a 23 y las proyecciones BF16. El archivo incluye, ademas de los pesos, el tokenizer, el encoder de vision y el drafter DSpark para decodificacion especulativa. El motor Granite soporta cache KV int8 y un modo de vision dinamico (`--vision dynamic`).

Calidad medida frente al modelo original deserializado a BF16, sobre 100 fragmentos de 512 tokens de WikiText-2: divergencia KL media de 0,0029, coincidencia del token mas probable del 97,8 % y perplejidad 7,0719 frente a 7,0655. El SHA-256 del archivo es `7bbc04c54ef9db40c651b1d507add5fa1eab66662149b070df1fa5d9a79b6e85`.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (`image-text-to-text`).
- Soporte de contexto largo: hasta 262.144 tokens con cache KV en int8.
- Decodificacion especulativa mediante el drafter DSpark incluido en el archivo `.granite`.
- Modo de vision dinamico configurable en el arranque.
- No se documenta soporte de tool calling, agentes, capacidades de audio, idiomas concretos ni razonamiento multi-paso.

## Casos de uso

- Inferencia local en workstation con dos RTX 3090: el archivo `.granite` se lanza con `granite serve ... --gpu 0,1 --kv int8 --max-context 262144` y permite ejecutar el modelo multimodal sin conexion nube, con la ventaja de no requerir A100/H100.
- Analisis de imagenes tecnicas con contexto largo: el encoder de vision y la ventana de 262.144 tokens permiten introducir capturas, diagramas o documentacion escaneada junto a texto extenso para extraer resumenes o busqueda interna.
- Procesamiento de documentos paginados: el contexto de 262.144 tokens permite ingerir varios cientos de paginas en una sola pasada, util para resumir o responder preguntas sobre informes largos.
- Prototipado de aplicaciones multimodal sobre hardware de consumo: para desarrolladores que quieren validar un pipeline imagen-texto antes de migrar a infraestructura mayor, la cuantizacion NVFP4 reduce la huella para caber en 48 GB totales (2 x 24 GB).
- Evaluacion de perdida de calidad por cuantizacion: el paquete incluye metricas KL y perplejidad publicas, por lo que sirve como referencia para comparar esquemas NVFP4/Q8_0 frente al BF16 original.
- Despliegue de inferencia de bajo presupuesto con contexto largo: en el escenario de una Pyme o equipo de investigacion sin GPU de centro de datos, este paquete ofrece 256k tokens de contexto con dos GPU de consumo y cache KV int8.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media (vs. BF16, WikiText-2) | 0,0029 |
| Coincidencia de token mas probable | 97,8 % |
| Perplejidad (cuantizado) | 7,0719 |
| Perplejidad (BF16) | 7,0655 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el archivo ocupa 19,7 GB y el autor especifica dos RTX 3090 (48 GB totales en tensor parallel).
- GPU recomendadas: dos RTX 3090. No se documenta soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, con el requisito de dos RTX 3090 en paralelo; no se menciona soporte de una sola GPU.
- Opciones de despliegue: exclusivamente `granite serve Inkling-2-Mini-NVFP4-DQ8.granite --gpu 0,1 --kv int8 --max-context 262144 --vision dynamic`. No es compatible con vLLM, llama.cpp, Ollama ni TGI; solo Granite lee el formato `.granite`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling 2 Mini NVFP4 DQ8 (esta ficha) | no disponible | 262.144 tokens | NVFP4 + Q8_0 | Apache-2.0 | `.granite` (exclusivo Granite) | Reempaquetado de `jesdga/Inkling-2-Mini-Basalt` |
| `jesdga/Inkling-2-Mini-Basalt` | no disponible | no disponible | 4-bit experts (L0-19), MXFP8 (L20-23) | no disponible en esta ficha | no disponible | Fuente directa del paquete; mismo contenido de pesos |
| `thinkingmachines/Inkling-2-Mini` | no disponible | no disponible | BF16 / MXFP8 (original) | no disponible en esta ficha | no disponible | Modelo base sin cuantizar |

No hay en la informacion proporcionada datos para comparar con modelos de otra familia o de la misma categoria fuera de la propia estirpe Inkling 2 Mini.

## Limitaciones y advertencias

- Bloqueo de formato: solo el motor Granite lee este archivo; no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Bloqueo de hardware: el autor documenta unicamente tensor parallel en dos RTX 3090; no se garantiza funcionamiento en una sola GPU ni en GPU de centro de datos.
- Perdida de calidad medida pequena pero real frente a BF16: perplejidad 7,0719 frente a 7,0655 y coincidencia del token top-1 del 97,8 % en WikiText-2.
- Riesgo de alucinacion: no documentado por el autor; debe evaluarse en el caso de uso concreto.
- Sesgos conocidos y limitaciones de idioma: no disponibles en la model card.
- Modelo cuantizado: no debe usarse como referencia de calidad del modelo original; para evaluaciones rigurosas, comparar con el BF16.
- La informacion publicada no describe parametros, activaciones, idiomas ni estructura de red, lo que impide estimar coste de inferencia o latencia a priori.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el modelo base y el checkpoint intermedio pueden tener terminos adicionales no recogidos en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Inkling-2-Mini-NVFP4-DQ8-granite
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint empaquetado: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Motor Granite: https://github.com/quantforge-br/granite
