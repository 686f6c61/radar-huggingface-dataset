# sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-MTP-GGUF es una cuantizacion en formato GGUF del modelo abliterado OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un derivado sin mecanismos de rechazo del Qwen4-35B-A3B del equipo Qwen. La aportacion principal de esta version es que restaura la cabeza de prediccion multi-token (MTP, tambien llamada NextN) que el modelo abliterado original habia eliminado, lo que permite emplear la decodificacion especulativa nativa de llama.cpp sobre un tronco sin censura.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parametros totales, de los cuales aproximadamente 3.000 millones se activan por token (de ahi la denominacion A3B). El autor publica dos cuantizaciones: Q8_0 (~56 GB) y Q4_K_M (~34 GB), ambas con el conjunto completo de tensores MTP `blk.40.nextn.*` incluido.

La relevancia de esta ficha es doble: por un lado, demuestra una tecnica de injerto de pesos (tomar la cabeza MTP del release oficial FP8, dequantizarla a BF16 e insertarla en el tronco abliterado) que preserva la distribucion de salida del tronco; por otro, es, segun el autor, el unico GGUF abliterado de Qwen4-35B-A3B en el Hub que incluye los tensores MTP, lo que habilita aceleracion por decodificacion especulativa en llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP (NextN) de una capa |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3.000 millones por token (A3B) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q8_0 (~56 GB), Q4_K_M (~34 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atencion estandar y una cabeza de prediccion multi-token (MTP/NextN) de una sola capa (`num_mtp_layers: 1`). La cabeza MTP contiene 1.565 tensores `mtp.*`, incluyendo una capa MoE completa con 256 expertos, y se emplea exclusivamente para decodificacion especulativa: propone tokens que el tronco verifica, de modo que la distribucion de salida final es identica a la del tronco sin la cabeza.

El proceso de construccion fue el siguiente: se dequantizaron los tensores MTP del release oficial Qwen/Qwen4-35B-A3B-FP8 (block-FP8 a BF16, con escala por bloques de 128x128), se injertaron en el tronco BF16 abliterado de OBLITERATUS, se fusiono el indice safetensors y se convirtio con `convert_hf_to_gguf.py` de llama.cpp (master actual, con exportacion nativa de Qwen4-MoE y MTP/NextN). Finalmente se cuantizo a Q8_0 y Q4_K_M con `llama-quantize`. No hubo finetuning ni edicion de pesos mas alla del injerto; el tronco es byte-identico a la abliteracion de OBLITERATUS (tras dequantizar) y la cabeza es byte-equivalente a la del release oficial (tras dequantizar). La abliteracion del modelo base elimina los comportamientos de rechazo, presumiblemente mediante la tecnica clasica de ablacion de direcciones de rechazo en el espacio de activaciones, aunque la model card no detalla el metodo exacto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta multi-turno gracias a su naturaleza de modelo instructivo derivado de Qwen4.
- Capacidad MoE con ~3B parametros activos: inferencia rapida con calidad de modelo de mayor tamano.
- Decodificacion especulativa mediante la cabeza MTP restaurada (aceleracion de ~174 a ~242,7 tok/s en la build vLLM hermana, segun el autor).
- Comportamiento sin censura: responde a peticiones que modelos alineados rechazan (abliterated/uncensored).
- Compatibilidad con llama.cpp, LM Studio y endpoints compatibles.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion en seguridad y red-teaming: el modelo permite estudiar comportamientos sin rechazo y evaluar la eficacia de tecnicas de abliteracion, comparando respuestas frente al Qwen4-35B-A3B alineado.
- Evaluacion de decodificacion especulativa: sirve como banco de pruebas para medir tasas de aceptacion de la cabeza MTP en llama.cpp sobre un tronco modificado, con la garantia de que la distribucion de salida no cambia.
- Despliegue local en Apple Silicon: con Q8_0 en un Mac de 128 GB de memoria unificada se obtiene calidad maxima y espacio sobrado para contexto; con Q4_K_M en maquinas de 48 GB se logra una cuantizacion casi sin perdida para un MoE A3B.
- Generacion de texto a alta velocidad en produccion: los ~3B parametros activos por token y la cabeza MTP permiten throughput elevado (el autor reporta 242,7 tok/s en la build vLLM hermana) en escenarios de generacion masiva de contenido.
- Asistente sin filtros para usuarios adultos: conversacion general en ingles donde se prefieren respuestas directas sin rechazos, con la advertencia de responsabilidad sobre el uso.
- Experimentacion con cuantizaciones GGUF: comparar Q8_0 frente a Q4_K_M en un MoE de 56B para estudiar el impacto de la cuantizacion en calidad y velocidad.
- Prototipado de pipelines de inferencia en LM Studio: cargar el modelo como cualquier GGUF y aprovechar la velocidad base del MoE aunque la version de LM Studio no exponga aun la decodificacion especulativa MTP en la interfaz.

## Benchmarks y rendimiento

El autor menciona una bateria de calidad de 12 tareas y un "refusal gauntlet" realizados sobre la build vLLM hermana (sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP), que pasaron de forma identica con y sin la cabeza injertada, con una mejora de velocidad de 174 a 242,7 tok/s. No se publican resultados numericos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Metrica | Sin cabeza MTP | Con cabeza MTP |
|---|---|---|
| Velocidad de decodificacion (build vLLM hermana) | 174 tok/s | 242,7 tok/s |
| Calidad (bateria de 12 tareas) | referencia | identica |
| Tasa de rechazo (refusal gauntlet) | referencia | identica |

## Requisitos de hardware

- VRAM estimada para Q8_0: ~56 GB de pesos, mas espacio para contexto; recomendable 64 GB o mas de memoria unificada o VRAM.
- VRAM estimada para Q4_K_M: ~34 GB de pesos; encaja en maquinas de 48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB para Q8_0; RTX 4090 (24 GB) no es suficiente para ninguna de las dos cuantizaciones completas.
- Consumer GPU: no cabe en GPUs de 24 GB o menos; si cabe en Macs con memoria unificada de 128 GB (Q8_0) o 48 GB (Q4_K_M).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, y la build vLLM hermana en FP8 para servidores.
- Latencia y throughput: el autor reporta 242,7 tok/s con decodificacion especulativa MTP en la build vLLM hermana; sin MTP, 174 tok/s. Para llama.cpp no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF | 56,4B | ~3B | no disponible | apache-2.0 | GGUF con cabeza MTP restaurada |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 56,4B | ~3B | no disponible | apache-2.0 | Tronco abliterado sin tensores MTP |
| Qwen/Qwen4-35B-A3B | 56,4B | ~3B | no disponible | no disponible | Modelo oficial alineado |
| Qwen/Qwen4-35B-A3B-FP8 | 56,4B | ~3B | no disponible | no disponible | Release oficial en FP8, fuente de la cabeza MTP |

## Limitaciones y advertencias

- Modelo sin censura: la abliteracion elimina los rechazos, por lo que puede producir contenido que modelos alineados bloquearian. El autor lo restringe a investigacion, red-teaming y usuarios adultos, y prohibe su despliegue a menores o en contextos donde la salida sin filtrar pueda causar dano.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se especifica en la model card; el ejemplo de uso fija 32768 tokens, pero no se confirma como maximo.
- Licencia apache-2.0: permite uso comercial, pero el autor anade una advertencia de responsabilidad sobre el uso de un modelo sin censura que conviene revisar antes de produccion.
- Dependencia de la version de llama.cpp: la decodificacion especulativa MTP requiere una build con soporte; en versiones sin ella los tensores se ignoran y se pierde la aceleracion.
- Procedencia del injerto: la cabeza MTP proviene de un modelo censurado; aunque el autor argumenta y valida que la distribucion de salida no cambia, se trata de una manipulacion de pesos no auditada de forma independiente.
- Sin descargas ni likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8 (fuente de la cabeza MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build vLLM hermana con MTP: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP
- llama.cpp (conversor y decodificacion especulativa MTP): https://github.com/ggml-org/llama.cpp
