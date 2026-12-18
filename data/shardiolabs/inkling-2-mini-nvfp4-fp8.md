# shardiolabs/Inkling-2-Mini-NVFP4-FP8

## Resumen

Inkling-2-Mini-NVFP4-FP8 es una derivada cuantizada de forma selectiva del modelo Thinking Machines' Inkling 2 Mini, publicada por el usuario shardiolabs. No se trata de una conversion completa a FP8: el checkpoint conserva byte a byte los expertos nativos NVFP4/MXFP8, la cabeza de salida en BF16, el borrador DSpark y el tokenizador, y unicamente convierte 144 proyecciones de atencion a E4M3 FP8 con escalas FP32 por canal de salida.

El modelo base emplea una arquitectura con 24 capas fisicas y 48 visitas de ejecucion, ya que las 12 capas centrales se recorren tres veces (nucleo con bucle o "looped core"). La motivacion de esta cuantizacion selectiva es reducir el trafico denso repetido de las proyecciones de atencion sin tocar los expertos de bajo bit ni la cabeza compartida con DSpark. Segun los datos del autor, el shard principal pasa de 19.526.019.168 a 18.882.995.072 bytes, y el ahorro logico estimado es de 1.286.086.656 bytes por token de salida en decodificacion simple con lote uno.

El checkpoint esta pensado para su uso con SGLang y se distribuye bajo licencia Apache 2.0, con soporte de entrada imagen-texto y un limite de contexto declarado de 1.048.576 tokens (no medido a esa longitud).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con nucleo en bucle (24 capas fisicas, 48 visitas), expertos NVFP4/MXFP8 y atencion FP8 E4M3 selectiva |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y el autor advierte de no inferir tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (limite por defecto del modelo; no medido a esa longitud) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos; FP8 E4M3FN en 144 proyecciones de atencion; BF16 en cabeza de salida, embeddings y otros tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard principal, `mtp.safetensors` y tokenizador) |
| Libreria de inferencia | sglang |
| Tamano del repo | 19,5 GB |
| Revision de pesos | `f3a7d6f69777e2713adaffbda1460581b1dabf60` |
| Revision del modelo fuente | `ed40e7da625f594fc9c4990f5f66be24873c22d7` |

## Arquitectura y entrenamiento

El modelo base es un transformer con un nucleo en bucle: 24 capas fisicas que se ejecutan como 48 visitas, porque las 12 capas centrales se visitan tres veces. Compartir pesos almacenados no elimina las lecturas repetidas de esos pesos, y ahi es donde incide la cuantizacion selectiva: las familias `wq_du`, `wk_dv`, `wv_dv`, `wr_du`, `gate_attn` y `wo_ud` de las 24 capas de atencion pasan a 144 matrices E4M3FN con 144 nuevas escalas FP32 de dequantizacion de forma `[output_channels, 1]`. Los expertos de las capas 0-19 (NVFP4) y 20-23 (MXFP8), la cabeza de salida, los embeddings, la vision, los routers, los controladores de bucle, los sinks, las convoluciones, la base de logits relativos y las normas se conservan sin cambios. El borrador `mtp.safetensors` y el tokenizador tambien son identicos byte a byte.

El conversor usa escalado por maximo absoluto por fila y redondeo al mas cercano a E4M3, sin calibracion de activaciones ni optimizacion de calidad buscada. El motor emplea el metodo linear FP8 de compressed-tensors con activaciones FP8 dinamicas por token y salidas BF16 hacia los kernels de atencion y bucle sin modificar; una pequena proyeccion sink se separa en su propia linear BF16. El loader aplica comprobaciones de dtype exacto, tensores desconocidos o duplicados y completitud, y elimina el stub de cuantizacion obsoleto de nivel superior para que no ensombrezca los grupos hibridos de `hf_quant_config.json`. El shard principal mide 18.882.995.072 bytes frente a 19.526.019.168 del fuente, con 1.100 tensores no objetivo copiados y verificados contra hashes del origen, y un indice reparado que mapea 1.388 tensores (18.882.827.424 bytes de payload tensor). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento con modo de esfuerzo alto por defecto (0,9) y presupuesto de tokens de razonamiento dentro del limite de salida.
- Generacion de codigo, evaluada en HumanEval (149/164 con este checkpoint en el setup medido).
- Matematicas, evaluadas en GSM8K (240/250 en el setup medido).
- Soporte de tool calling o function calling, evaluado con 28/30 en el setup medido.
- Decodificacion especulativa mediante el borrador DSpark incluido (`mtp.safetensors`), configurado con gamma 7 y bloque 8 en las mediciones.
- Capacidades multilingues: no disponible.
- Capacidades de vision: el pipeline es imagen-texto y los tensores de vision se conservan, pero no se detallan tareas concretas.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con un limite de contexto declarado de 1.048.576 tokens, aunque la recuperacion solo se verifico hasta 220k, por lo que es adecuado para historiales largos siempre que se valide el tramo de contexto usado.
- Generacion de codigo en produccion: con soporte de tool calling (28/30 en la evaluacion del autor) y HumanEval de 149/164, puede integrarse en pipelines que requieran llamadas a herramientas y generacion de parches.
- Razonamiento matematico asistido: el resultado de 240/250 en GSM8K lo hace util para resolver problemas aritmeticos encadenados con modo de razonamiento activado.
- Despliegue en hardware de borde o estacion de trabajo con GB10: el checkpoint esta medido en GB10 con SGLang y DSpark, con 47,31 a 134,13 tokens/s agregados segun el numero de streams, lo que permite servir cargas interactivas en un equipo unico.
- Servicio de inferencia multimodal: al conservar los tensores de vision y el pipeline imagen-texto, puede usarse para responder preguntas sobre imagenes en entornos con SGLang.
- Evaluacion comparativa de cuantizacion: el checkpoint sirve como referencia reproducible para medir el efecto de cuantizar solo la atencion en un modelo con nucleo en bucle, con hashes y manifiesto por tensor publicados.
- Decodificacion de contexto largo: la decodificacion se verifico hasta 110k tokens con 32,72 tokens/s en el setup medido, util para tareas de resumen o recuperacion sobre documentos extensos.

## Benchmarks y rendimiento

Mediciones del autor en GB10 con SGLang PR #51926 en `92e894ef904bfdb5c0cf2f2a541cbd4eec023573`, parche de loader, DSpark gamma 7 / bloque 8, KV en BF16, cuota de memoria 0,80 y `MAX_JOBS=2`. Esfuerzo alto por defecto (0,9), temperatura cero, EOS normal, prompts fijos de chat y codigo, un calentamiento y tres rondas medidas. Las columnas cortas son tokens de finalizacion agregados por ronda de tiempo de pared, incluido un stream; la decodificacion larga excluye TTFT; ambas con tope de 512 tokens de salida total incluido razonamiento.

| Setup | Corto tokens/s, 1 / 2 / 4 / 8 streams | Decode tokens/s, 8k / 32k / 64k / 110k | GSM8K | Tools | HumanEval |
|---|---|---|---|---|---|
| Este checkpoint, SGLang DSpark parcheado | 47,31 / 66,59 / 89,06 / 134,13 | 42,67 / 40,57 / 40,99 / 32,72 | 240/250 | 28/30 | 149/164 |
| Pesos originales, SGLang DSpark | 46,42 / 62,35 / 83,42 / 128,53 | 38,21 / 36,45 / 34,89 / 33,12 | 49/50 (solo cribado) | 30/30 (solo cribado) | 151/164 |
| Receta comunitaria estandar reproducida (`tv-std`) | 48,58 / 62,51 / 84,34 / 129,86 | 41,42 / 40,79 / (datos truncados en la informacion) | no disponible | no disponible | no disponible |

Ahorro logico de bytes por token de salida en decodificacion simple con lote uno, segun calculo del autor a partir de formas (no es trafico DRAM medido ni prediccion de velocidad):

| Ambito | Bytes/token fuente | Bytes/token este checkpoint |
|---|---:|---:|
| Proyecciones de atencion seleccionadas (48 visitas y escalas FP32) | 2.576.351.232 | 1.290.264.576 |
| Atencion seleccionada + expertos top-8/128 + cabeza de salida | 5.342.039.136 | 4.055.952.480 |

## Requisitos de hardware

- El autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del recuento de parametros del Hub. El repo ocupa 19,5 GB y el shard principal mide 18.882.995.072 bytes, por lo que se necesita al menos esa cantidad de memoria para los pesos, mas KV cache y activaciones.
- Medicion realizada en GB10 con cuota de memoria 0,80, KV en BF16 y DSpark gamma 7 / bloque 8.
- GPU recomendadas: no disponible mas alla de la GB10 medida; no hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (no se ha publicado medicion).
- Opciones de despliegue: SGLang con el PR #51926 y el parche de loader suministrado; la receta comunitaria de referencia usa vLLM con imagen fijada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,31 a 134,13 tokens/s agregados en corto segun streams (1 a 8); 32,72 a 42,67 tokens/s en decodificacion de 8k a 110k en el setup medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-FP8 (este) | no disponible | 1.048.576 (limite por defecto) | GSM8K 240/250, Tools 28/30, HumanEval 149/164; decode 32,72-42,67 tok/s | Apache 2.0 | Hugging Face (revision fijada) |
| Inkling-2-Mini (original, Thinking Machines) | no disponible | no disponible | GSM8K 49/50 y Tools 30/30 solo cribado, HumanEval 151/164; decode 33,12-38,21 tok/s | no disponible en esta ficha | Hugging Face |
| Receta comunitaria `tv-std` (vLLM) | no disponible | 262.144 | Corto 48,58-129,86 tok/s; decode 40,79-41,42 tok/s | no disponible | GitHub (tonyd2wild) |
| Receta comunitaria `tv-fp8` (vLLM) | no disponible | 1.048.576 | no disponible | no disponible | GitHub (tonyd2wild) |

## Limitaciones y advertencias

- No es una conversion completa a FP8: solo 144 proyecciones de atencion estan en E4M3; el resto conserva NVFP4/MXFP8 o BF16.
- La cuantizacion usa escalado por maximo absoluto por fila y redondeo al mas cercano, sin calibracion de activaciones ni optimizacion de calidad; puede haber degradacion no medida en tareas distintas de las evaluadas.
- El limite de contexto de 1.048.576 tokens es el valor por defecto del modelo, no una capacidad medida: la recuperacion se verifico hasta 220k y la decodificacion hasta 110k, y nada mas alla de 220k se probo en este setup.
- El ahorro de bytes por token es un calculo a partir de formas, no trafico DRAM medido ni prediccion de velocidad.
- Los resultados de GSM8K y Tools del modelo original son solo de cribado (49/50 y 30/30) y no comparables directamente con las evaluaciones completas de este checkpoint.
- El repositorio estaba en privado hasta que se fusionara el PR de la receta; los enlaces usan la URL publica final.
- Requiere un PR concreto de SGLang y un parche de loader; no se documenta compatibilidad con otros motores.
- No hay datos sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- Riesgo de alucinacion: no disponible (no se han publicado evaluaciones especificas).

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/Inkling-2-Mini-NVFP4-FP8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversor y manifiesto por tensor: https://github.com/shardiolabs/recipes/tree/main/sglang/inkling-2-mini-shardiolabs-fp8-gb10/convert
- Comparativa de builds en GB10: https://github.com/shardiolabs/recipes/tree/main/comparisons/inkling-2-mini-builds-gb10
- Receta comunitaria de referencia: https://github.com/tonyd2wild/Inkling-2-Mini-NVFP4-DGX-Spark
- PR de SGLang citado: #51926 en `92e894ef904bfdb5c0cf2f2a541cbd4eec023573` (sin URL directa en la informacion disponible)
