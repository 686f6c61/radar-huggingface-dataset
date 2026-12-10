# satost112/Qwen4-28B-A3B-ja-clean-GGUF

## Resumen
Qwen4-28B-A3B-ja-clean-GGUF es una distribucion cuantizada en formato GGUF, lista para llama.cpp, del modelo satost112/Qwen4-28B-A3B-ja-clean, un ajuste en japones del Qwen4-35B-A3B del equipo Qwen de Alibaba. El autor, satost112 (desarrollado y publicado por Skill Bridge Co., Ltd.), ha reducido el numero de expertos por capa MoE de 256 a 192 para mitigar la mezcla de idiomas en japones (caracteres chinos simplificados, hangul y concatenaciones de minusculas latinas tras texto japones). El resultado es un modelo de aproximadamente 48.100 millones de parametros totales, con arquitectura MoE y una ventana de contexto que el autor documenta hasta 16.384 tokens en configuracion cuantizada.

La relevancia de esta ficha esta en el empaquetado: el autor ha calibrado con imatrix sobre corpus japones y ha disenado un esquema de cuantizacion que permite ejecutar las 41 capas completas en una unica GPU de 16 GB, algo poco habitual en modelos de esta escala. La variante IQ4_XS ocupa 14,91 GiB de VRAM reales con contexto de 16k y KV cache en q8_0, y la IQ3_M baja a 12,62 GiB, lo que deja margen para entornos con escritorio grafico.

El modelo se publica bajo licencia Apache 2.0, con pesos en GGUF de un solo archivo y un archivo imatrix separado para recalibrar otras cuantizaciones. Esta pensado para generacion de texto conversacional y tareas en japones e ingles, con soporte de modo de razonamiento (thinking) configurable en llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas GatedDeltaNet, Hyper-Connection y MTP (multi-token prediction); 40 capas de cuerpo mas 1 capa MTP |
| Parametros totales | 48.116.926.336 (aprox. 48,1 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere 3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 16.384 tokens en la configuracion de referencia documentada por el autor |
| Tipos de cuantizacion | IQ3_M (3 bits con calibracion por importancia), IQ4_XS (4 bits con calibracion por importancia), Q4_K_M (4 bits K-quant); imatrix japones separado |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo archivo por cuantizacion); modelo base en BF16 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con expertos por capa. El ajuste satost112/Qwen4-28B-A3B-ja-clean reduce el numero de expertos por capa de 256 a 192, lo que rebaja el total de parametros hasta los 48,1 mil millones y, segun el autor, disminuye la mezcla de idiomas en generacion japonesa. La arquitectura incorpora componentes especificos de Qwen4 que el autor protege de forma individual durante la cuantizacion: capas GatedDeltaNet con puertas de decaimiento (ssm_beta_alpha), conexiones Hyper-Connection en la salida (output_hc_.*), convolucion corta de primera capa (ple_conv1d), expertos compartidos siempre activos (ffn_.*_shexp) y proyeccion MTP (nextn.eh_proj). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica principal de esta distribucion es el esquema de cuantizacion con proteccion selectiva de tensores. La tabla de asociacion de tokens de primera capa (per_layer_token_embd) se almacena en iq4_nl no lineal, lo que reduce el archivo en unos 10 GiB; en inferencia se carga bajo demanda con --lazy-mode on y no consume VRAM. La capa de salida (output.weight) se cuantiza a q8_0 y la embedding de entrada (token_embd.weight) a q6_k, ambas calibradas con un imatrix japones de 100 fragmentos usando --process-output --nextn. Las conexiones Hyper-Connection de salida, las puertas GatedDeltaNet y la convolucion de primera capa se mantienen en f16 sin perdida, mientras que las conexiones de flujo (hc_.*), los expertos compartidos y la proyeccion MTP se fijan en q8_0.

## Capacidades
- Generacion de texto conversacional en japones e ingles, con control del modo de razonamiento (thinking) mediante plantilla de chat.
- Razonamiento de multiples pasos en modo thinking, con esfuerzo de razonamiento configurable (reasoning_effort).
- Codigo: el modelo base reporta HumanEval 90,24% en la version BF16.
- Matematicas: GSM8K 96,21% y MGSM-ja 85,20% en BF16.
- Instrucciones y formato: IFEval 79,85% en BF16.
- Capacidades multilingues limitadas a japones e ingles de forma declarada; el ajuste busca eliminar filtraciones de otros idiomas (chino simplificado, hangul).
- Prediccion multi-token (MTP) integrada en la arquitectura, con la capa nextn incluida en el GGUF.
- No se documenta soporte de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso
- Asistencia conversacional en japones en local: el modelo mantiene conversaciones multi-turno con 16.384 tokens de contexto y, gracias a la calibracion imatrix japonesa, evita filtraciones de chino simplificado o hangul que el modelo original Qwen4-35B-A3B produce en un 46,0% de los casos segun la tabla del autor. Adecuado para atencion al cliente en japones desplegada en una estacion de trabajo con GPU de 16 GB.
- Generacion de codigo en japones: con HumanEval 90,24% en BF16 y soporte de plantilla de chat, puede integrarse en un servidor llama-server compatible con la API de OpenAI para autocompletar y explicar codigo en japones dentro de un IDE o pipeline interno.
- Razonamiento matematico y tutoria: GSM8K 96,21% y MGSM-ja 85,20% permiten usarlo como asistente de resolucion de problemas paso a paso en japones, activando el modo thinking solo cuando se requiere precision.
- Procesamiento de documentos en japones: el contexto de 16k y la reduccion de mezcla de idiomas lo hacen util para resumir y extraer informacion de informes y contratos en japones en un entorno sin conexion.
- Despliegue en hardware de consumo: la variante IQ3_M (12,62 GiB reales) permite ejecutar el modelo completo en una GPU de 16 GB con escritorio grafico activo, habilitando prototipado local sin depender de la nube.
- Evaluacion y ajuste de modelos japoneses: el archivo imatrix japones publicado permite recalibrar otras cuantizaciones del mismo modelo, util para equipos que investigan el efecto de la cuantizacion en la calidad linguistica.
- Servicio de inferencia autohospedado: llama-server expone una API compatible con OpenAI, lo que facilita sustituir endpoints en aplicaciones existentes sin reescribir el cliente.

## Benchmarks y rendimiento

| Modelo | Base | pfgen-bench (50x30) | Chino simplificado pp=1.5 | Chino simplificado pp=0 | Latinas tras japones pp=1.5 | Otras lenguas pp=1.5 | Retencion tareas extranjeras |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen4-28B-A3B-ja-clean-IQ4_XS.gguf | llama.cpp | 0,6997 | 0/300 (0,0%) | 1/300 (0,3%) | 1/300 (0,3%) | 2/300 (0,7%) | 27/27 |
| Qwen4-28B-A3B-ja-clean (BF16) | vLLM | 0,7049 | 0/300 (0,0%) | 1/300 (0,3%) | 1/300 (0,3%) | 2/300 (0,7%) | 27/27 |
| Qwen4-35B-A3B-ja-clean (BF16) | vLLM | 0,7613 | 5/300 (1,7%) | 1/300 (0,3%) | 6/300 (2,0%) | 6/300 (2,0%) | 27/27 |
| Qwen/Qwen4-35B-A3B (BF16) | vLLM | 0,7285 | 138/300 (46,0%) | 113/300 (37,7%) | 66/300 (22,0%) | 141/300 (47,0%) | 27/27 |

Resultados del modelo base BF16 (segun la model card del autor): JMMLU 67,40%, MMLU 73,15%, GSM8K 96,21%, MGSM-ja 85,20%, HumanEval 90,24%, IFEval 79,85%. La perdida de pfgen-bench al cuantizar a IQ4_XS es de 0,0052 puntos (0,7049 a 0,6997) y se mantienen 0/300 casos de mezcla de chino simplificado y 0 respuestas vacias o truncadas.

## Requisitos de hardware
- VRAM medida con llama-server, 41 capas en GPU (-ngl 99), --lazy-mode on, token_embd en CPU, contexto 16.384 con KV q8_0:
  - IQ3_M: 12.925 MiB (12,62 GiB), archivo de 22,89 GiB.
  - IQ4_XS: 15.269 MiB (14,91 GiB), archivo de 25,24 GiB.
  - Q4_K_M: 16.993 MiB (16,59 GiB), archivo de 26,99 GiB.
- GPU recomendadas: una unica GPU de 16 GB para IQ3_M e IQ4_XS; 20-24 GB o Apple Silicon con memoria unificada para Q4_K_M. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible, aunque por capacidad encajan tarjetas de 16 GB como RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080 o superiores.
- Cabe en GPU de consumo: si, con IQ4_XS en 16 GB dedicados y IQ3_M en 16 GB con escritorio activo (que consume 1,5-2 GB en Windows).
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4; requiere --lazy-mode on y, en 16 GB, -ot "token_embd\.weight=CPU". La API es compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-28B-A3B-ja-clean-GGUF (IQ4_XS) | 48,1 mil millones | 16.384 | Apache 2.0 | GGUF | Calibrado en japones, cabe en 16 GB |
| Qwen4-28B-A3B-ja-clean (BF16) | 48,1 mil millones | no disponible | Apache 2.0 | safetensors/BF16 | Requiere vLLM y VRAM muy superior |
| Qwen4-35B-A3B-ja-clean (BF16) | 35B segun nombre, no confirmado | no disponible | Apache 2.0 | safetensors/BF16 | Mejor pfgen-bench (0,7613) pero mayor mezcla de idiomas |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible | no disponible | Apache 2.0 | safetensors/BF16 | Modelo original; mezcla de idiomas en 46,0% de casos |

## Limitaciones y advertencias
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen4, puede heredar sesgos del corpus original.
- Alucinacion: no se aportan metricas de factualidad; el modo thinking puede aumentar la longitud de respuesta y el coste computacional.
- Contexto: la ventana de 16.384 tokens es la configuracion validada; no se confirma si el modelo soporta contextos mayores.
- Idioma: solo japones e ingles de forma declarada; el ajuste esta orientado a eliminar filtraciones de otros idiomas, por lo que el rendimiento en castellano u otras lenguas no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE; conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-10; es un artefacto reciente sin validacion externa. Requiere una version de llama.cpp con soporte de Qwen4 y el flag --lazy-mode on; sin el, la tabla de asociacion de tokens consume VRAM adicional.
- El nombre A3B sugiere 3 mil millones de parametros activos, pero no se confirma en la informacion disponible; verificar antes de dimensionar el hardware.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean-GGUF
- Modelo base BF16: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean
- Version 35B: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo de entrenamiento, cuantizacion y evaluacion: https://github.com/skill-bridge/qwen4-ja-clean
- Script de cuantizacion: https://github.com/skill-bridge/qwen4-ja-clean/blob/main/compact/run_28b_gguf.sh
- Desarrollador: https://skillbridge.co.jp/
- Servicio de desarrollo con IA: https://skillbridge.co.jp/ai-kaihatsu-teigaku/
