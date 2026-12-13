# satost112/Qwen4-28B-A3B-ja-clean-GGUF

## Resumen

Qwen4-28B-A3B-ja-clean-GGUF es una distribucion cuantizada en formato GGUF, publicada por el usuario satost112 (desarrollo atribuido a Skill Bridge Co., Ltd.), del modelo satost112/Qwen4-28B-A3B-ja-clean, que a su vez deriva de Qwen/Qwen4-35B-A3B de Alibaba Qwen. El modelo base ha sido modificado para reducir la mezcla de idiomas no deseados en japones (caracteres chinos simplificados, hangul y concatenacion de minusculas inglesas tras texto japones), un problema habitual en modelos multilingues de gran tamano. La variante aqui descrita comprime los expertos MoE de cada capa de 256 a 192, reduciendo el total de parametros del modelo original.

La aportacion principal de esta publicacion es el empaquetado para inferencia local: un unico archivo GGUF calibrado con una matriz de importancia (imatrix) sobre corpus japones, con proteccion selectiva de tensores sensibles y una tabla de asociacion de palabras de la primera capa almacenada en 4 bits no lineal con carga bajo demanda. Segun el autor, esto permite ejecutar los 41 niveles (40 del cuerpo mas 1 de MTP) en una GPU de 16 GB con contexto de 16.384 tokens, algo relevante para quienes despliegan modelos MoE de ~48.000 millones de parametros totales en hardware de consumo o de gama profesional compacta.

El modelo es relevante ahora porque combina tres tendencias: arquitecturas MoE con pocos parametros activos (A3B), optimizacion agresiva para GPU de 16 GB y especializacion linguistica en japones con preservacion de capacidades en ingles. La licencia Apache-2.0 facilita su uso comercial, aunque conviene revisar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun tags: moe; incluye MTP y componentes GatedDeltaNet/Hyper-Connection segun la model card) |
| Parametros totales | 48.116.926.336 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 16.384 tokens (contexto de referencia usado en las mediciones) |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M; imatrix en f16/q8_0/q6_k/iq4_nl por tensor |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo es una variante MoE derivada de Qwen4-35B-A3B, con los expertos de cada capa reducidos de 256 a 192. La model card menciona componentes estructurales especificos: capas MTP (multi-token prediction), GatedDeltaNet con puertas de decaimiento (ssm_beta_alpha), conexiones Hyper-Connection en la salida (output_hc_.*) y una tabla de asociacion de palabras por capa (per_layer_token_embd) con filas de longitud 128. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable esta en el proceso de cuantizacion: se aplica una imatrix calibrada con 100 fragmentos de corpus japones (con --process-output --nextn) y se protegen tensores sensibles con precisiones especificas: output.weight en q8_0, token_embd.weight en q6_k, y f16 para las puertas GatedDeltaNet, la convolucion corta de la primera capa y las Hyper-Connection de salida. Los tensores de union de flujo (hc_.*), los expertos compartidos (ffn_.*_shexp) y la proyeccion MTP (nextn.eh_proj) se mantienen en q8_0. La tabla per_layer_token_embd se almacena en iq4_nl (bloques de 32), lo que segun el autor ahorra unos 10 GiB de tamano de archivo.

## Capacidades

- Generacion de texto conversacional en japones e ingles con bajas tasas de mezcla de idiomas no deseada (0,0 % de caracteres chinos simplificados en las pruebas del autor con pp=1.5).
- Razonamiento con modo de pensamiento (thinking) activable o desactivable mediante plantilla de chat y parametros de razonamiento.
- Prediccion multi-token (MTP) integrada en la arquitectura.
- Capacidades preservadas en tareas en lenguas extranjeras (27/27 segun la evaluacion del autor).
- Inferencia local en llama.cpp con soporte de servidor compatible con la API de OpenAI.
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Asistencia conversacional en japones en produccion: el modelo mantiene respuestas limpias en japones sin contaminacion de caracteres chinos simplificados ni hangul, lo que lo hace adecuado para atencion al cliente y chatbots orientados a usuarios japoneses.
- Despliegue en GPU de 16 GB: con IQ3_M (12,62 GiB medidos en H200 con contexto de 16k) cabe en tarjetas de 16 GB con margen de unos 3,4 GiB para el sistema y la interfaz grafica, permitiendo ejecutar los 41 niveles en GPU.
- Servidor local compatible con OpenAI: el ejemplo de llama-server con --lazy-mode on y -ot "token_embd\.weight=CPU" permite exponer el modelo como API en un equipo de sobremesa con GPU de 16 GB.
- Generacion de texto en japones con contexto medio-largo: los 16.384 tokens permiten resumir documentos, mantener conversaciones multi-turno extensas o procesar articulos tecnicos en japones.
- Traduccion y redaccion bilingue ja/en: la preservacion de capacidades en ingles (27/27 en la evaluacion) permite tareas de traduccion y redaccion en ambos idiomas.
- Prototipado e investigacion local: la licencia Apache-2.0 y el empaquetado en un unico archivo GGUF facilitan experimentos reproducibles sin infraestructura de centro de datos.
- Inferencia en modo sin pensamiento para baja latencia: la configuracion con --reasoning off y enable_thinking:false reduce el coste de generacion en escenarios de respuesta rapida.

## Benchmarks y rendimiento

Resultados publicados por el autor (pfgen-bench, 50 preguntas x 30 intentos):

| Modelo | Ejecucion | pfgen-bench | Chino simplificado (pp=1.5) | Chino simplificado (pp=0) | Concatenacion de minusculas (pp=1.5) | Mezcla total (pp=1.5) | Retencion en lenguas extranjeras |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen4-28B-A3B-ja-clean-IQ4_XS.gguf | llama.cpp, reintento en respuestas vacias | 0,6997 | 0/300 (0,0 %) | 1/300 (0,3 %) | 1/300 (0,3 %) | 2/300 (0,7 %) | 27/27 |
| Qwen4-28B-A3B-ja-clean (BF16) | vLLM, toma unica | 0,7049 | 0/300 (0,0 %) | 1/300 (0,3 %) | 1/300 (0,3 %) | 2/300 (0,7 %) | 27/27 |
| Qwen4-35B-A3B-ja-clean (35B BF16) | vLLM, toma unica | 0,7613 | 5/300 (1,7 %) | 1/300 (0,3 %) | 6/300 (2,0 %) | 6/300 (2,0 %) | 27/27 |
| Qwen/Qwen4-35B-A3B (35B BF16) | vLLM, toma unica | 0,7320 | 138/300 (46,0 %) | 113/300 (37,7 %) | 66/300 (22,0 %) | 141/300 (47,0 %) | 27/27 |

El autor advierte que las condiciones de ejecucion difieren entre GGUF (llama-server con reintentos) y BF16 (vLLM con toma unica), por lo que las cifras no son estrictamente comparables entre filas. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM medida en NVIDIA H200 con contexto de 16.384 tokens, KV en q8_0, --lazy-mode on y token_embd en CPU: IQ3_M 12.925 MiB (12,62 GiB); IQ4_XS 15.269 MiB (14,91 GiB); Q4_K_M 16.993 MiB (16,59 GiB).
- GPU de 16 GB: IQ3_M es la opcion recomendada si se comparte GPU con pantalla (margen de ~3,4 GiB); IQ4_XS solo cabe en equipos sin salida de pantalla (~1,1 GiB de margen).
- GPU de 20-24 GB: Q4_K_M o IQ4_XS con margen holgado.
- Apple Silicon con memoria unificada: Q4_K_M segun la model card.
- Despliegue: llama.cpp con soporte para Qwen4 (llama-server, servidor compatible con OpenAI); requiere --lazy-mode on y, en 16 GB, -ot "token_embd\.weight=CPU".
- Tamano de archivo: IQ3_M 22,89 GiB; IQ4_XS 25,24 GiB; Q4_K_M 26,99 GiB; imatrix 0,28 GiB. El repositorio completo ocupa 81,0 GB.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | pfgen-bench | Licencia | Formato |
|---|---|---:|---:|---|---|
| Qwen4-28B-A3B-ja-clean-GGUF (este) | 48.116.926.336 | 16.384 | 0,6997 (IQ4_XS) | Apache-2.0 | GGUF |
| Qwen4-28B-A3B-ja-clean (BF16) | 48.116.926.336 | no disponible | 0,7049 | Apache-2.0 | safetensors |
| Qwen4-35B-A3B-ja-clean | no disponible | no disponible | 0,7613 | Apache-2.0 | safetensors / GGUF |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | 0,7320 | Apache-2.0 | safetensors |

La comparativa se limita a las variantes documentadas por el autor; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en japones e ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Las mediciones de VRAM se realizaron en una NVIDIA H200, no en GPU de 16 GB reales; el ajuste en hardware de consumo debe validarse.
- Las cifras de pfgen-bench no son directamente comparables entre GGUF y BF16 por diferencias de ejecucion y de manejo de respuestas vacias.
- La reduccion de expertos de 256 a 192 implica una perdida de conocimiento respecto al modelo de 35B; el autor reporta un pfgen-bench inferior (0,6997 frente a 0,7613 del 35B).
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones especificas de factualidad.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache-2.0 se aplica a esta publicacion, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El uso de --lazy-mode on depende de acceso a disco para la tabla de asociacion de palabras; en almacenamiento lento puede afectar la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean-GGUF
- Modelo base BF16: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean
- Variante 35B GGUF: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Variante 35B BF16: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo de entrenamiento, cuantizacion y evaluacion: https://github.com/skill-bridge/qwen4-ja-clean
- Script de cuantizacion: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/run_28b_gguf.sh
- Desarrollador: https://skillbridge.co.jp/
- Equipo de desarrollo de IA: https://skillbridge.co.jp/ai-kaihatsu-teigaku/
