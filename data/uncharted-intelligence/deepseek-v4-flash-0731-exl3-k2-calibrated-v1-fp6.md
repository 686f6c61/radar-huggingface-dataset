# uncharted-intelligence/DeepSeek-V4-Flash-0731-EXL3-K2-calibrated-v1-fp6

## Resumen

DeepSeek-V4-Flash-0731-EXL3-K2-calibrated-v1-fp6 es un checkpoint cuantizado del modelo DeepSeek-V4-Flash-0731 de DeepSeek, empaquetado por Uncharted Intelligence para su despliegue en NVIDIA DGX Spark. Combina dos artefactos: por un lado, una cuantizacion EXL3 K2 (2 bits por peso, codebook MCG) de los expertos enrutados, obra original de T.J. Purtell; por otro, un overlay denso en FP6 (`e2m3rel32`) que re-codifica determinados pesos lineales densos que el modelo base guarda en FP8. El resultado es un paquete de 45.088 millones de parametros y 87,5 GB en safetensors, pensado para servir el modelo con vLLM sobre hardware Blackwell de gama workstation.

La relevancia del artefacto es practica: permite ejecutar un modelo de la familia DeepSeek V4, con ventana de contexto configurable de hasta 1.048.576 tokens, en un nodo DGX Spark (GB10, sm_121a) en TP1 o en dos nodos en TP2 sobre RoCE. El modelo base emplea atencion MLA, enrutado MoE con expertos compartidos y decodificacion especulativa dSpark integrada (tres bloques drafter), y este checkpoint preserva esa arquitectura mientras reduce el coste de memoria de los expertos y de ciertas capas densas.

Conviene subrayar que se trata de un artefacto de cuantizacion, no de un modelo nuevo: la tokenizer, el config y la logica de prompt son los del modelo base, y la calidad final depende de la perdida introducida tanto por EXL3 K2 en los expertos como por el overlay FP6 en las capas densas seleccionadas. La licencia es MIT, heredada de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, expertos compartidos y drafter especulativo dSpark integrado (familia DeepSeek V4) |
| Parametros totales | 45.088.823.230 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens segun config; servido a 131.072 en las pruebas del autor |
| Tipos de cuantizacion | EXL3 K2 (2 bpw, codebook MCG) en expertos enrutados; FP6 `e2m3rel32` en overlay denso; FP8 E4M3 block-scaled en pesos densos no cubiertos; KV cache FP8 (`fp8_ds_mla`) |
| Idiomas soportados | no disponible (la calibracion enfatiza ingles y chino con cola multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (10 shards + indice), mas `fp6/wfmt-e2m3rel32.safetensors` y manifiesto `fp6/wfmt.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia DeepSeek V4 con atencion MLA (multi-head latent attention), expertos enrutados y expertos compartidos, y tres bloques dSpark de decodificacion especulativa integrados en el propio checkpoint. Los pesos densos del modelo base se almacenan en FP8 E4M3 con escalado por bloques. Este repositorio no reentrena nada: aplica dos transformaciones de compresion sobre ese checkpoint.

La primera es la cuantizacion EXL3 K2 de T.J. Purtell, que lleva a 2 bpw con codebook MCG las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados, incluidos los tres bloques dSpark. La calibracion uso 1.426 prompts y 1.081.027 tokens con una mezcla orientada a despliegue: 360.274 tokens de revision y reescritura de codigo, 259.969 de conocimiento general multilingue, 220.421 de matematicas resueltas (NuminaMath-CoT y CMATH), 130.328 de razonamiento y terminacion, y 110.035 de tool calling estructurado con esquemas estilo xLAM. La cuantizacion se hizo capa a capa con replay del prefijo ya cuantizado, usando selecciones top-6 del router y candidatos deterministas de los rangos 7 a 12 para completar expertos por debajo de 1.024 filas, con Hessians acumulados en FP32 y transformados en FP64, y `sigma_reg = 0.025`.

La segunda es el overlay FP6 de Uncharted Intelligence, que re-codifica 322 tensores (4.414.504.960 pesos, unos 3,45 GB) en formato `e2m3rel32`: codigos E2M3 con un desplazamiento relativo por cada 32 elementos respecto a la escala de bloque FP8. Afecta a `wq_a`, `wkv`, `wq_b`, `wo_b` y el `wq_b` del indexer en las 43 capas objetivo, mas `w1`, `w2`, `w3` del experto compartido. No toca `wo_a`, la cabeza de salida, el drafter dSpark, el compresor ni los expertos enrutados. El overlay es determinista, reconstruible en CPU con unos 16 GB de RAM, y lossy respecto al checkpoint plano.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre ventanas de contexto muy largas (hasta 1.048.576 tokens segun config).
- Generacion y revision de codigo en Python, C++, CUDA, C, Rust y otros lenguajes, reforzada por la mezcla de calibracion.
- Razonamiento matematico con cadenas de pensamiento, calibrado sobre NuminaMath-CoT y material CMATH.
- Tool calling y function calling estructurado, con calibracion especifica sobre esquemas empaquetados estilo xLAM.
- Decodificacion especulativa integrada mediante los tres bloques dSpark, con cinco tokens draft en la configuracion probada.
- Capacidades multilingues: la calibracion enfatiza ingles y chino y conserva una cola multilingue; el inventario exacto de idiomas no esta disponible.
- Servicio mediante API compatible con OpenAI a traves de vLLM.
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Revision y reescritura de codigo a gran escala: el checkpoint esta calibrado con 360.274 tokens de revision, reescritura y ablacion de codigo, por lo que es adecuado para pipelines que analizan diffs, proponen parches y verifican regresiones sobre repositorios grandes aprovechando el contexto largo.
- Asistentes de ingenieria con contexto de repositorio completo: con 131.072 tokens servidos (y hasta 1.048.576 en config) puede mantener en contexto varios ficheros, historicos de commits y documentacion en una sola sesion.
- Agentes con tool calling estructurado: la calibracion incluye 110.035 tokens de llamadas a herramientas con esquemas xLAM, lo que lo hace apto para orquestadores que emiten JSON de llamadas a funciones de forma fiable.
- Analisis de documentos tecnicos largos: informes, especificaciones y papers que superan la ventana de modelos convencionales se pueden procesar en una sola pasada sin troceado.
- Razonamiento matematico asistido: resolucion de problemas con traza de pasos, util en tutoria automatica o verificacion de calculos en dominios cientificos.
- Despliegue en infraestructura de borde o workstation: al caber en un unico DGX Spark (TP1) o en dos (TP2 sobre RoCE), es viable para equipos que no disponen de clústeres de GPUs de centro de datos.
- Servicio interno compatible con OpenAI: al exponerse via vLLM con API compatible, se integra sin cambios en aplicaciones que ya consumen endpoints tipo OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el setup de servicio probado (DGX Spark GB10, TP1 y TP2, vLLM con soporte DeepSeek V4, EXL3 y dSpark, cinco tokens draft, KV cache FP8 y ventana de 131.072 tokens); no incluye cifras de MMLU, HumanEval, GSM8K ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 87,5 GB en safetensors; el checkpoint EXL3 K2 mas el overlay FP6 requieren del orden de esa cifra en memoria para pesos, mas KV cache FP8 y buffers de activacion.
- GPU validadas: NVIDIA DGX Spark (GB10, sm_121a), en configuracion TP1 (un nodo) y TP2 (dos nodos sobre RoCE).
- GPU de centro de datos: no se documenta soporte probado en A100, H100 ni RTX 4090; el runtime debe soportar DeepSeek V4 y EXL3 con codebook MCG.
- Cabe en consumer GPU: no hay evidencia en la informacion disponible; el tamano del repo y la necesidad de runtime especifico lo hacen inviable en GPUs de consumo convencionales.
- Opciones de despliegue: vLLM con soporte de DeepSeek V4, EXL3 (MCG) y decodificacion especulativa dSpark, mas el loader del overlay FP6. Transformers estandar no puede ejecutar los shards EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731-EXL3-K2-calibrated-v1-fp6 (este) | 45.088 M | 1.048.576 (config) | EXL3 K2 + FP6 + FP8 | MIT | Hugging Face, reupload |
| deepseek-ai/DeepSeek-V4-Flash-0731 (base) | no disponible | 1.048.576 (config) | FP8 E4M3 | MIT | Hugging Face |
| wrldsuksgo2mars/DeepSeek-V4-Flash-0731-EXL3-K2-calibrated-v1 (origen EXL3) | no disponible | no disponible | EXL3 K2 | MIT | no disponible anonimamente |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El runtime debe soportar DeepSeek V4 y EXL3 con codebook MCG; Transformers estandar no puede ejecutar los shards EXL3.
- El overlay FP6 solo lo lee un runtime que entienda `wfmt.json`; otros runtimes lo ignoran y sirven el checkpoint plano.
- Tanto los expertos EXL3 K2 (2 bpw) como el overlay FP6 son lossy respecto al modelo base: las salidas cambian frente al checkpoint sin cuantizar.
- Solo se ha probado en DGX Spark (GB10); no hay validacion documentada en otras GPUs.
- La calibracion enfatiza ingles y chino; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- No hay benchmarks publicados que permitan cuantificar la perdida de calidad frente al modelo base.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este checkpoint; hereda los del modelo base, no descritos en la informacion disponible.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El repositorio original del checkpoint EXL3 ya no esta disponible anonimamente; este reupload es la via de acceso actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uncharted-intelligence/DeepSeek-V4-Flash-0731-EXL3-K2-calibrated-v1-fp6
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Repositorio original EXL3 (referenciado, no disponible anonimamente): `wrldsuksgo2mars/DeepSeek-V4-Flash-0731-EXL3-K2-calibrated-v1`, revision `68eaca43e99bfbfd697a5559c7796b983deb38f8`
