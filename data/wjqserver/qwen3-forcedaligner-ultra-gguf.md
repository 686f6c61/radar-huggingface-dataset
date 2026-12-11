# wjqserver/Qwen3-ForcedAligner-Ultra-GGUF

## Resumen
Qwen3-ForcedAligner-Ultra es un modelo especializado en alineamiento forzado (forced alignment), es decir, la tarea de asignar marcas temporales precisas a palabras o fonemas dentro de un audio de habla. Parte de la familia Qwen3 y lo publica el usuario 17slever17 en Hugging Face, mientras que la version aqui descrita es una cuantizacion GGUF realizada por wjqserver. Resuelve el problema de obtener timestamps a nivel de palabra o segmento en transcripciones, algo critico para subtitulado, doblaje o analisis fonetico.

El modelo cuenta con aproximadamente 917,7 millones de parametros totales y se distribuye en formato GGUF con varias cuantizaciones (F16, Q8_0, Q4_K y Q4_K_L), ademas de una cabeza local opcional de refinamiento de fronteras en F32. La licencia es Apache 2.0, lo que facilita su uso comercial. La relevancia actual radica en que ofrece alineamiento de alta precision en un paquete ligero y cuantizable, ejecutable en entornos con recursos limitados.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y contexto es escasa; la model card se centra en el proceso de conversion y cuantizacion mas que en las caracteristicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de Qwen3 (detalles no disponibles); incluye una torre de audio tipo Qwen3-ASR y una cabeza local de refinamiento |
| Parametros totales | 917.755.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K, Q4_K_L; cabeza local en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base mas alla de su vinculacion con Qwen3 y con una torre de audio de Qwen3-ASR. El paquete GGUF incluye el fichero F16 oficial (verificado por SHA-256) junto con sus cuantizaciones y una cabeza local opcional de refinamiento de fronteras (`head/ultra-local-head-f32.gguf`, unos 1,6 MB). La torre de audio se mantiene en el suelo Q8_0 de Qwen3-ASR en todas las cuantizaciones.

El proceso de cuantizacion se realizo con CrispASR v0.8.56: las cuantizaciones con `crispasr-quantize` y la cabeza con `models/convert-qwen3-ultra-head-to-gguf.py`. La receta Q4_K mantiene tensores sensibles en tipos superiores, y Q4_K_L eleva `attn_v`, `ffn_down`, `token_embd` y `output` a Q6_K. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Alineamiento forzado de audio y transcripcion, con marcas temporales a nivel de palabra.
- Refinamiento de fronteras mediante la cabeza local opcional, usada a traves de `crispasr_align_words_ultra_abi`.
- Procesamiento de audio gracias a la torre Qwen3-ASR integrada.
- Ejecucion mediante el ecosistema CrispASR y llama.cpp en formato GGUF.
- Soporte de cuantizaciones que permiten despliegue en entornos con memoria limitada.
- Capacidades de generacion de texto, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso
- Subtitulado automatico: el modelo genera timestamps por palabra que permiten construir subtitulos sincronizados (SRT/VTT) a partir de una transcripcion existente.
- Doblaje y localizacion: las marcas temporales precisas facilitan ajustar la duracion de cada frase al audio original.
- Analisis fonetico y linguistico: investigadores pueden alinear transcripciones con audio para estudiar duracion de fonemas o pausas.
- Busqueda dentro de audio: indexar palabras con sus tiempos permite localizar fragmentos concretos en archivos largos.
- Post-procesado de ASR: corregir y anclar las salidas de un sistema de reconocimiento de voz con tiempos fiables.
- Edicion de video basada en transcripcion: cortar o etiquetar segmentos usando los limites de palabra detectados.
- Despliegue en local: al estar en GGUF y con cuantizaciones Q4, puede ejecutarse en equipos modestos mediante CrispASR o llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `COMPARISON.md` que mide cada cuantizacion frente al F16, pero no se aportan cifras en el material proporcionado.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 917,7 M de parametros, la F16 ronda los 1,8 GB y las cuantizaciones Q4_K/Q4_K_L aproximadamente 0,5-0,6 GB, a lo que se suma la cabeza F32 (unos 1,6 MB).
- GPU recomendadas: no disponibles; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de modelos con 4 GB o mas de VRAM.
- Opciones de despliegue: CrispASR (herramienta con la que se generaron las cuantizaciones) y llama.cpp para los ficheros GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias
- La informacion sobre arquitectura, contexto e idiomas es muy limitada; conviene consultar el modelo base antes de usarlo en produccion.
- Riesgo de errores en la alineacion con audio ruidoso, acentos marcados o habla solapada (no documentado en la model card).
- Sesgos: no disponibles.
- La cabeza local debe permanecer en F32 porque el cargador de CrispASR lo exige; no debe recuantizarse.
- La torre de audio se mantiene en Q8_0 en todas las cuantizaciones, lo que limita el ahorro maximo de memoria en esa parte.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el fichero LICENSE incluido y las condiciones del modelo base.

## Enlaces
- [Hugging Face: wjqserver/Qwen3-ForcedAligner-Ultra-GGUF](https://huggingface.co/wjqserver/Qwen3-ForcedAligner-Ultra-GGUF)
- [Modelo base: 17slever17/Qwen3-ForcedAligner-Ultra](https://huggingface.co/17slever17/Qwen3-ForcedAligner-Ultra)
- [GGUF previo: cstr/qwen3-forced-aligner-ultra-GGUF](https://huggingface.co/cstr/qwen3-forced-aligner-ultra-GGUF)
