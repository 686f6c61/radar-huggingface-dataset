# satost112/Qwen4-35B-A3B-ja-clean-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-ja-clean, un ajuste del modelo base Qwen4-35B-A3B del equipo Qwen de Alibaba orientado a eliminar la mezcla de idiomas (caracteres chinos simplificados, hangul y fragmentos de palabras en ingles) en las respuestas en japones. El autor de esta distribucion es satost112, vinculado a la empresa japonesa Skill Bridge, que publica el modelo bajo licencia Apache 2.0. El modelo base declara una evaluacion de 0,7613 en el benchmark interno pfgen-bench, y esta version cuantizada IQ4_XS alcanza 0,7444 en el mismo benchmark, superando al modelo original sin comprimir (0,7285).

La relevancia de esta ficha radica en su estrategia de despliegue: mediante cuantizacion con matriz de importancia (imatrix) calibrada en japones y la carga bajo demanda (`--lazy-mode on`) de la tabla de asociacion de tokens de la primera capa (unos 41 GB en BF16, almacenada en `iq4_nl`), el modelo completo de 41 capas cabe en una unica GPU de 24 GB (RTX 3090, 4090 o 5090) con contexto de 16.384 tokens. Las tres cuantizaciones publicadas (IQ3_M, IQ4_XS y Q4_K_M) caben en 24 GB de VRAM segun las mediciones del autor.

Arquitectonicamente se trata de un modelo MoE con 56.376.690.560 parametros totales (segun los safetensors del modelo base) y 3B de parametros activos por token, con 256 expertos y 41 capas (40 del cuerpo mas una capa MTP). Incorpora componentes poco habituales como GatedDeltaNet, Hyper-Connection en la salida y una tabla de asociacion de tokens por capa, lo que obliga a usar una version de llama.cpp compatible con Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, Hyper-Connection y capa MTP; 256 expertos, 41 capas |
| Parametros totales | 56.376.690.560 (56,4B) |
| Parametros activos | 3B (aproximado, segun el nombre A3B) |
| Longitud de contexto | 16.384 tokens (configuracion de referencia del autor; el maximo nativo no se especifica) |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M; imatrix de calibracion en japones incluida |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file) para llama.cpp; el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 56,4B parametros totales con 3B activos por token y 256 expertos, organizado en 41 capas (40 del cuerpo mas una capa de prediccion multi-token, MTP). Incluye componentes estructurales especificos de la familia Qwen4: GatedDeltaNet con puertas de decaimiento (`ssm_beta_alpha`), conexiones Hyper-Connection en la salida (`output_hc_.*`), convoluciones cortas en la primera capa (`ple_conv1d`), una tabla de asociacion de tokens por capa (`per_layer_token_embd`, de unos 41 GB en BF16) y expertos compartidos siempre activos (`ffn_.*_shexp`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El ajuste ja-clean se centra en suprimir la contaminacion linguistica en la generacion en japones, y la model card reporta una reduccion de la tasa de insercion de caracteres chinos simplificados del 46,0% (modelo original) al 1,7% (BF16 ajustado) en 300 pruebas. La cuantizacion emplea una imatrix calibrada con 100 fragmentos en japones y protege selectivamente los tensores sensibles: `output.weight` en `q8_0`, `token_embd.weight` en `q6_k`, Hyper-Connection de salida, puertas GatedDeltaNet y `ple_conv1d` en `f16`, y conexiones de flujo por capa, expertos compartidos y `nextn.eh_proj` en `q8_0`. La tabla `per_layer_token_embd` se almacena en `iq4_nl` con bloque de 32, lo que reduce el archivo unos 10 GiB.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con supresion de mezcla de idiomas en respuestas japonesas (0,7% de insercion de caracteres simplificados en IQ4_XS).
- Razonamiento en modo thinking opcional, desactivable mediante `--reasoning off` y `--chat-template-kwargs` con `enable_thinking: false`.
- Prediccion multi-token (MTP) integrada en la arquitectura para acelerar la decodificacion.
- Capacidad de retener tareas en idiomas extranjeros: 27/27 en la prueba de retencion de tareas en otros idiomas reportada por el autor.
- Generacion de codigo y matematicas: no se documenta de forma especifica en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Vision y audio: no disponibles en esta variante (pipeline text-generation).

## Casos de uso

- Asistentes conversacionales en japones en produccion: el ajuste ja-clean reduce la mezcla de caracteres chinos simplificados al 0,7% en IQ4_XS, lo que lo hace adecuado para atencion al cliente y chatbots donde la pureza idiomatica es un requisito de calidad.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: con IQ4_XS (18,92 GiB medidos) y contexto de 16.384 tokens, permite servir un MoE de 56B en hardware consumer (RTX 3090, 4090 o 5090) sin infraestructura de centro de datos.
- Servidor OpenAI-compatible local: `llama-server` expone una API compatible con OpenAI, lo que facilita integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de codigo.
- Generacion de documentacion tecnica y textos largos en japones: el contexto de 16k tokens y la ausencia de terminaciones prematuras, repeticiones o respuestas vacias (0 casos en 300 pruebas) lo hacen apto para resumenes y redaccion de documentos extensos.
- Entornos con memoria unificada de 32 GB o superior (Apple Silicon, workstations): la version Q4_K_M (21,16 GiB medidos) ofrece mayor fidelidad de cuantizacion para tareas donde la precision es prioritaria.
- Evaluacion e investigacion de tecnicas de cuantizacion: la publicacion incluye la imatrix de calibracion japonesa (0,37 GiB) y los scripts de refinado, lo que permite reproducir el proceso o generar formatos alternativos.
- Procesamiento por lotes sin requisitos de baja latencia: con `-np 1` y carga bajo demanda de la tabla de tokens desde disco (mmap), es adecuado para pipelines offline donde el throughput prima sobre la latencia por token.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (pfgen-bench: 50 preguntas x 30 intentos; mezcla de idiomas medida sobre 300 pruebas):

| Modelo | Motor | pfgen-bench | Simplificado (pp=1.5) | Simplificado (pp=0) | Ingles tras japones (pp=1.5) | Otras lenguas (pp=1.5) | Retencion extranjera |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-ja-clean-IQ4_XS (4bit, 18,92 GiB) | llama.cpp | 0,7444 | 2/300 (0,7%) | 2/300 (0,7%) | 4/300 (1,3%) | 5/300 (1,7%) | 27/27 |
| Qwen4-35B-A3B-ja-clean (BF16) | vLLM | 0,7613 | 5/300 (1,7%) | 1/300 (0,3%) | 6/300 (2,0%) | 6/300 (2,0%) | 27/27 |
| Qwen4-28B-A3B-ja-clean-IQ4_XS (4bit, 14,91 GiB) | llama.cpp | 0,6997 | 0/300 (0,0%) | 1/300 (0,3%) | 1/300 (0,3%) | 2/300 (0,7%) | 27/27 |
| Qwen/Qwen4-35B-A3B (BF16 original) | vLLM | 0,7285 | 138/300 (46,0%) | 113/300 (37,7%) | 66/300 (22,0%) | 141/300 (47,0%) | 27/27 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM medida por el autor con `llama-server`, `-ngl 99`, `--lazy-mode on`, `-ot "token_embd\.weight=CPU"`, contexto 16.384, KV cache `q8_0` y `-fa on`:
  - IQ3_M: 16.287 MiB (15,91 GiB); archivo de 26,26 GiB.
  - IQ4_XS: 19.369 MiB (18,92 GiB); archivo de 29,35 GiB.
  - Q4_K_M: 21.663 MiB (21,16 GiB); archivo de 31,68 GiB.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB) para IQ4_XS y Q4_K_M; GPU de 20-24 GB o 16 GB en modo headless para IQ3_M; Apple Silicon o workstations con 32 GB o mas de memoria unificada para Q4_K_M.
- Para equipos de 16 GB con salida de pantalla en uso, el autor remite a la variante de 28B (192 expertos): IQ3_M 12,62 GiB e IQ4_XS 14,91 GiB.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI). No se documenta soporte para vLLM, TGI, Ollama ni otros motores en esta variante GGUF.
- Requisito critico: version de llama.cpp compatible con Qwen4 y con la opcion `--lazy-mode on`; sin ella, la tabla de tokens de la primera capa consume memoria de GPU.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pfgen-bench | Licencia | Formato / disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-ja-clean-IQ4_XS (este) | 56,4B totales / 3B activos | 16.384 | 0,7444 | Apache 2.0 | GGUF, llama.cpp |
| Qwen4-35B-A3B-ja-clean (BF16) | 56,4B totales / 3B activos | no disponible | 0,7613 | Apache 2.0 | safetensors, vLLM |
| Qwen/Qwen4-35B-A3B (original) | 56,4B totales / 3B activos | no disponible | 0,7285 | Apache 2.0 | safetensors, vLLM |
| Qwen4-28B-A3B-ja-clean-GGUF (192 expertos) | 28B (aproximado) | 16.384 (config. de referencia) | 0,6997 | Apache 2.0 | GGUF, llama.cpp |

## Limitaciones y advertencias

- Modelo especializado en japones e ingles: el rendimiento en castellano u otros idiomas no esta evaluado y podria degradarse respecto al modelo base.
- La mezcla de idiomas no se elimina por completo: IQ4_XS presenta un 0,7% de insercion de caracteres chinos simplificados y un 1,7% de insercion de otras lenguas en las pruebas del autor.
- La cuantizacion introduce perdida de calidad: pfgen-bench cae de 0,7613 (BF16) a 0,7444 (IQ4_XS), una diferencia de 0,0169 puntos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion de incertidumbre.
- Dependencia de una version especifica de llama.cpp con soporte Qwen4 y `--lazy-mode on`; sin esta opcion, el modelo no cabe en 24 GB de VRAM.
- La carga bajo demanda de la tabla de tokens desde disco puede aumentar la latencia en el primer token o con acceso a almacenamiento lento.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados.
- No se documentan capacidades de tool calling, agentes, vision ni audio en esta variante.
- La model card incluye contenido comercial de la empresa desarrolladora (servicios de desarrollo e implantacion de LLM locales); no debe interpretarse como aval tecnico independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base BF16 ajustado: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Variante de 28B para 16 GB: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de codigo, evaluacion y reporte tecnico: https://github.com/skill-bridge/qwen4-ja-clean
- Reporte tecnico: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/technical-report.md
- Script de refinado de la variante 35B: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/run_35b_refine.sh
- Script de generacion GGUF de la variante 28B: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/run_28b_gguf.sh
- Desarrollador (Skill Bridge): https://skillbridge.co.jp/
- Servicio de desarrollo con IA local: https://skillbridge.co.jp/ai-kaihatsu-teigaku/
