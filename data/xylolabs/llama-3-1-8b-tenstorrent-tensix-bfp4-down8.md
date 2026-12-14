# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B realizada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo no introduce cambios en la arquitectura ni en los pesos logicos de Llama 3.1: lo que cambia es el formato numerico en que se almacenan y procesan los pesos, empleando block floating point (BFP) con tiles nativos de Tensix para maximizar la eficiencia en hardware de Tenstorrent.

La variante BFP4 etiquetada como Down8 combina atencion y puertas/up del MLP en bfloat4_b, la proyeccion down del MLP en bfloat8_b y el resto de pesos en bf16, todo empaquetado como tiles Tensix. El resultado es una carpeta de 6,985 GB que reduce el peso del checkpoint frente a los 9,535 GB de la variante BFP8, a costa de una divergencia mayor respecto al modelo BF16 de referencia (KL media de 0,03860 frente a 0,00095).

Es relevante ahora porque permite desplegar un modelo de 8 mil millones de parametros en aceleradores de inferencia de bajo consumo (71,9 W medidos en decodificacion sobre un chip Blackhole) manteniendo una calidad cercana al original, lo que abre la puerta a inferencia local y en el borde con hardware especializado distinto de GPU. Su utilidad esta ligada al ecosistema de software de Tenstorrent (tt-metal, ttNN, tensix-runner), no al stack convencional de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8B (modelo base meta-llama/Llama-3.1-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128k tokens) |
| Tipos de cuantizacion | bfloat4_b (atencion y MLP gate/up), bfloat8_b (MLP down), bf16 (resto); almacenamiento en tiles Tensix |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License + Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); no es un checkpoint estandar cargable directamente por transformers sin descomprimir |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B: transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado originalmente por Meta sobre un corpus multilingue. Xylolabs no reentrena ni ajusta el modelo; aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) guiada por GPTQ, segun se deduce del repositorio tensix-bfp-gptq referenciado en la model card. En BFP cada bloque de valores comparte un exponente comun y cada elemento conserva su mantisa, lo que encaja con el formato de tiles de los NPU Tensix.

La variante BFP4-Down8 asigna 4 bits de mantisa a las proyecciones de atencion y a las puertas/up del MLP, y 8 bits a la proyeccion down del MLP, que es la mas sensible a la cuantizacion por su papel en la mezcla de caracteristicas. El resto de tensores permanece en bf16. Los pesos se almacenan como bytes de tiles TT-NN y requieren tensix-runner (version e4361257 o posterior) para cargarse, o bien la herramienta `tensix_bfp.packed` del repositorio tensix-bfp-gptq para descomprimir a un checkpoint bf16 utilizable en transformers. La model card no detalla el numero de tokens de calibracion ni la composicion exacta del dataset de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento general y respuesta a instrucciones heredados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo original.
- Soporte de tool calling y function calling heredado de Llama 3.1 (no verificado especificamente en esta cuantizacion).
- Capacidad de contexto largo del modelo base (hasta 128k tokens en Llama 3.1), aunque la model card no confirma el comportamiento tras la cuantizacion.
- Ejecucion en NPU Tensix con decodificacion trazada (traced decode) y sin MTP (multi-token prediction) en las mediciones publicadas.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Inferencia en el borde con hardware Tenstorrent: desplegar un asistente de texto en un TT-QuietBox 2 o en tarjetas Wormhole/Blackhole alli donde no se quiere depender de GPU NVIDIA, aprovechando el consumo medido de 71,9 W en decodificacion.
- Servicio de generacion de texto de baja latencia: con 4.662 tok/s de prefill (pp512) y unos 110 ms hasta el primer token en un prompt de 512 tokens, es adecuado para chat interactivo con respuestas rapidas.
- Procesamiento por lotes de documentos en ingles y otros idiomas soportados: la ventana de contexto del modelo base permite resumir o extraer informacion de textos largos, aunque conviene validar la calidad tras la cuantizacion BFP4.
- Prototipado de pipelines de IA en entornos de investigacion con aceleradores Tenstorrent: sirve como banco de pruebas para medir el impacto de BFP4 frente a BFP8 (KL 0,03860 frente a 0,00095) en tareas reales.
- Generacion de codigo asistida en herramientas internas: el modelo hereda la capacidad de Llama 3.1 para completar y explicar codigo, integrable en editores o scripts CLI mediante tensix-runner.
- Traduccion y generacion multilingue entre los ocho idiomas declarados, especialmente en combinaciones con el ingles como pivote.
- Despliegue con requisitos energeticos estrictos: entornos con limitacion de vatios o refrigeracion reducida donde una GPU de datacenter no es viable.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye metricas de fidelidad respecto a BF16 y de rendimiento en hardware Blackhole.

| Metrica | BFP4 (Down8) | BFP8 |
|---|---:|---:|
| Tamano empaquetado (GB) | 6,985 | 9,535 |
| KL media a BF16 (8.184 posiciones, ingles y coreano) | 0,03860 | 0,00095 |

| Metrica en Blackhole (TT-QuietBox 2, batch 1) | BFP8 |
|---|---:|
| Prefill pp512 (tok/s) | 4.662 |
| Primer token, prompt de 512 tokens (ms) | 109,8 |
| Decodificacion tg128 (tok/s) | 32,0 |
| Decodificacion a profundidad 4096 (tok/s) | 30,2 |
| Consumo en decodificacion (W) | 71,9 |

Las mediciones se realizaron sobre un chip Blackhole de una placa p300c, con decodificacion trazada, relojes de fabrica y media de 3 ejecuciones con tensix-runner. La model card indica que 32 tokens greedy en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 16 y 31 presentan un PCC de al menos 0,99996. No se ofrecen cifras de rendimiento para la variante BFP4 en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole. No esta pensado para GPU convencional.
- VRAM: no aplica; el modelo se ejecuta en memoria del NPU. El tamano empaquetado de la variante BFP4 es de 6,985 GB y el de BFP8 de 9,535 GB.
- GPU recomendadas: no disponible; el modelo no se ejecuta en GPU sin descomprimir a bf16 (lo que requeriria aproximadamente 16 GB en bf16, dato no confirmado en la model card).
- Cabe en GPU de consumo: solo tras descomprimir a bf16 con `tensix_bfp.packed`; en ese caso seria necesario validar el tamano resultante.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; descompresion a bf16 mediante tensix-bfp-gptq para su uso con transformers.
- Latencia y throughput: en un chip Blackhole, 4.662 tok/s de prefill, 109,8 ms hasta el primer token con prompt de 512 tokens, 32,0 tok/s de decodificacion a batch 1 y 30,2 tok/s a profundidad 4096, con 71,9 W de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 (este) | 8B | no disponible (base: 128k) | BFP4/BFP8 para Tensix | llama3.1 | Hugging Face, 112 descargas |
| meta-llama/Llama-3.1-8B | 8B | 128k | bf16, GPU/CPU | llama3.1 | Hugging Face, ampliamente usado |
| Llama-3.1-8B-Tenstorrent-Tensix-BFP8 (misma familia) | 8B | no disponible | BFP8 para Tensix, 9,535 GB | llama3.1 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8B | 128k | GGUF, llama.cpp en CPU/GPU | llama3.1 | Amplia disponibilidad |

La comparacion directa con cuantizaciones GGUF es pertinente porque ambas buscan reducir el peso del checkpoint; sin embargo, este modelo solo es utilizable en hardware Tenstorrent o tras descomprimir a bf16, mientras que GGUF se ejecuta en CPU y GPU convencionales. No se dispone de datos de benchmarks de calidad comparables entre ambas familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible respecto a BF16 (KL media de 0,03860 frente a 0,00095 en BFP8), lo que puede degradar tareas sensibles como matematicas o generacion de codigo.
- El modelo solo se carga con tensix-runner en NPU Tensix; no es un checkpoint estandar de transformers y requiere descompresion previa para su uso en GPU o CPU.
- La model card no documenta sesgos especificos de esta cuantizacion; hereda los del modelo base Llama 3.1 8B, incluidos sesgos de genero, culturales y linguisticos.
- Riesgo de alucinacion propio de un modelo de 8B, no mitigado por la cuantizacion.
- La cobertura multilingue declarada (ocho idiomas) no incluye el catalan, el gallego ni el euskera; el rendimiento en idiomas distintos del ingles puede ser irregular.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el titular de la licencia) y obliga a cumplir la Acceptable Use Policy.
- El repositorio ha cambiado de estructura varias veces (fusion de BFP4 y BFP8, eliminacion de carpetas desempaquetadas en diciembre de 2026), lo que puede romper scripts de descarga antiguos.
- Las metricas de rendimiento publicadas corresponden unicamente a BFP8 en Blackhole; no hay cifras de throughput para BFP4.
- El modelo tiene 112 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo (referenciado en la model card): https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8/blob/main/BENCHMARKS.md
