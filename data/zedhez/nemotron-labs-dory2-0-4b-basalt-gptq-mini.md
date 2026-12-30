# ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini

## Resumen

Nemotron-Labs-Dory2.0-4B Basalt GPTQ Mini es un empaquetado comunitario en formato Basalt (`.basalt`) del modelo NVIDIA Nemotron-Labs-Dory2.0-4B, publicado por el usuario ZedHez. El modelo original es un transformer hibrido de 4.000 millones de parametros con atencion NoPE y Gated DeltaProduct (GDP), disenado para razonamiento y generacion de texto con una ventana de contexto nativa de 262.144 tokens.

Este empaquetado aplica cuantizacion GPTQ NVFP4 calibrada por activaciones sobre las 8 matrices MLP MXFP8 mas grandes y embeddings en IQ4_NL, reduciendo el tamano a 2,615 GiB (un 20,4% menos que el paquete NVFP4 oficial de NVIDIA, de 3,285 GiB). El objetivo es ofrecer un equilibrio entre tamano, velocidad y fidelidad para uso cotidiano, con un motor compilado para SM 120 incluido.

Es relevante porque permite ejecutar un modelo de razonamiento de contexto largo en una unica GPU de consumo (RTX 5090) con decodificacion especulativa y velocidades superiores a 200 tok/s, manteniendo una fidelidad frente a BF16 del 96,30% en top-1 y un KLD medio de 0,01479 nats.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion NoPE y Gated DeltaProduct (GDP); 52 capas fisicas (14 de entrada + 24 recurrentes x K loops + 14 de salida) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GPTQ NVFP4 (calibrada por activaciones) en 8 matrices MLP MXFP8; IQ4_NL en embeddings; resto de tensores en NVFP4/MXFP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiqueta `other`; pesos gobernados por NVIDIA) |
| Formato de pesos | Basalt (`.basalt`), 2,615 GiB |
| Tamano del repositorio | 2,8 GB |
| Motor incluido | Binario `basalt` precompilado para SM 120 (34,2 MiB) |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

El modelo subyacente utiliza una arquitectura hibrida de 52 capas fisicas organizadas en tres bloques: 14 capas de entrada, 24 capas recurrentes repetidas K veces (loop) y 14 capas de salida. La atencion es NoPE (sin codificacion posicional explicita) y se combina con Gated DeltaProduct, que aplica 3 reflexiones de Householder por token. Esta configuracion permite un contexto nativo de 262.144 tokens sin degradacion por extrapolacion posicional.

No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion de este empaquetado se realizo con GPTQ calibrada sobre activaciones para las 8 matrices MLP MXFP8 mas grandes, manteniendo el resto de tensores oficiales NVFP4/MXFP8 sin cambios, y usa embeddings IQ4_NL. El autor verifico la fidelidad frente a BF16 con 17.652 tokens de asistente (top-256 logprobs): KLD medio de 0,01479 nats, top-1 del 96,30% y ratio de perplejidad de 1,0170.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (thinking) y modo sin razonamiento.
- Razonamiento matematico: GSM8K con thinking al 81,0% en todas las respuestas y 91,5% en respuestas completadas; sin thinking al 83,0%.
- Generacion de codigo: HumanEval pass@1 del 86,0% en modo sin thinking.
- Tool calling y function calling: 16/16 llamadas con argumentos JSON validos y 0 fugas de XML.
- Contexto largo nativo de 262.144 tokens, util para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa con `--loop-draft` para acelerar la generacion.
- Capacidades multilingues: solo ingles segun la model card.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 262.144 tokens, manteniendo coherencia en hilos largos sin truncar contexto.
- Generacion de codigo en produccion: con HumanEval del 86,0% y soporte de tool calling con JSON valido, puede integrarse en pipelines de CI/CD para generar tests, parches o documentacion tecnica.
- Razonamiento matematico y resolucion de problemas: el modo thinking alcanza el 91,5% en GSM8K sobre respuestas completadas, adecuado para asistentes de analisis cuantitativo o tutoria.
- Agentes autonomos multi-paso: el soporte de function calling con 16/16 llamadas validas permite construir agentes que invocan herramientas externas sin errores de formato.
- Analisis de documentos largos: con 262.144 tokens de contexto nativo, puede resumir, extraer entidades o responder preguntas sobre informes extensos, bases de codigo o expedientes.
- Despliegue en GPU de consumo: con 2,615 GiB de pesos y unos 5 GiB de VRAM a contexto de 32.768 tokens, es viable en una RTX 5090 para prototipado e inferencia local con mas de 200 tok/s.
- Generacion de texto estructurado: los benchmarks de fixtures (conv/struct/prose a 237/336/229 tok/s) indican buen rendimiento en salidas con formato JSON o prosa tecnica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del paquete | 2,615 GiB (-20,4% frente a NVFP4 oficial de 3,285 GiB) |
| Fidelidad top-1 vs BF16 | 96,30% (oficial NVFP4: 96,50%) |
| KLD medio vs BF16 | 0,01479 nats (oficial NVFP4: 0,01319) |
| Ratio de perplejidad | 1,0170 |
| Out-of-distribution (4.800 tokens) | top-1 93,47%, KLD 0,02550 |
| GSM8K thinking | 81,0% todas las respuestas / 91,5% respuestas completadas |
| GSM8K no-thinking | 83,0% |
| HumanEval no-thinking pass@1 | 86,0% |
| Tool calls | 16/16 con JSON valido, 0 fugas XML |
| Velocidad (RTX 5090, K=4, loop-draft 7) | 237 / 336 / 229 tok/s (conv / struct / prose) |
| Generacion thinking mono-stream | 268 tok/s |
| Prefill 16K / 32K | 3.784 / 3.458 tok/s |

## Requisitos de hardware

- VRAM de pesos en inferencia: 2,33 GiB (2.392 MiB).
- RAM de proceso del sistema: aproximadamente 1,1 GiB.
- VRAM total con contexto completo: la configuracion de benchmark (`--max-context 262144 --loops 4`) preasigna unos 15,1 GiB de cache KV, elevando el proceso a 18.926 MiB (18,48 GiB) y el total de `nvidia-smi` a unos 19,5-19,7 GiB incluyendo escritorio.
- Con `--max-context 32768`: la VRAM del modelo baja a unos 5 GiB sin perdida de calidad.
- GPU recomendada: NVIDIA RTX 5090 (SM 120) para usar el motor precompilado incluido; para otras GPU hace falta aplicar el parche de codigo fuente incluido.
- Compatibilidad con GPU de consumo: si, con el binario SM 120 incluido; para arquitecturas distintas se requiere compilar el parche.
- Opciones de despliegue: motor Basalt incluido (`engine/bin/basalt`); requiere soporte de `token_embd` IQ4_NL (PR #4612 en stock no lo incluye por defecto). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este paquete.
- Latencia y throughput: 237-336 tok/s en fixtures, 268 tok/s en thinking mono-stream y prefill de 3.458-3.784 tok/s en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Top-1 vs BF16 | GSM8K think | HumanEval | Licencia | Compatibilidad stock PR #4612 |
|---|---|---|---|---|---|---|---|---|
| Basalt GPTQ Mini (este) | 4B | 262.144 | 2,615 GiB | 96,30% | 81,0% | 86,0% | OpenMDW-1.1 | No (motor incluido) |
| Basalt GPTQ NanoHead | 4B | 262.144 | 2,306 GiB | 95,85% | 84,5% | 86,6% | OpenMDW-1.1 | No (motor incluido) |
| NVIDIA NVFP4 oficial | 4B | 262.144 | 3,285 GiB | 96,50% | no disponible | no disponible | OpenMDW-1.1 | Si |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Es una release comunitaria no oficial: el autor no es NVIDIA y el motor SM 120 esta compilado para RTX 5090; en otras GPU hay que aplicar el parche de codigo fuente.
- La licencia OpenMDW-1.1 impone restricciones de uso comercial; es necesario revisar los terminos en openmdw.ai antes de desplegar en produccion.
- Requiere soporte de `token_embd` IQ4_NL (PR #4612); el binario stock no lo incluye, por lo que hay que usar el motor incluido o parchear.
- El uso por defecto con contexto completo preasigna unos 15,1 GiB de cache KV; sin ajustar `--max-context` el consumo de VRAM sube a unos 18,5 GiB.
- La fidelidad frente a BF16 es ligeramente inferior a la del NVFP4 oficial (KLD 0,01479 frente a 0,01319; top-1 96,30% frente a 96,50%), aunque a cambio reduce el tamano un 20,4%.
- Riesgo de alucinacion inherente a modelos de 4B; no se proporcionan datos de evaluacion de sesgos ni de seguridad.
- En datos out-of-distribution la fidelidad baja (top-1 93,47%, KLD 0,02550), lo que puede afectar a dominios muy alejados del corpus de calibracion.
- No se han publicado detalles del entrenamiento (tokens, dataset, RLHF/DPO), lo que limita la evaluacion de sesgos y robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini
- Modelo base GGUF: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Pack GPTQ NanoHead: https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead
- Pack Nemotron Cascade 3: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Autor: https://huggingface.co/ZedHez
