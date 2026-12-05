# spuriousbugfix/Qwen4-35B-A3B-Glacier-Strix-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Esta ficha concreta, publicada por el usuario spuriousbugfix bajo el identificador `spuriousbugfix/Qwen4-35B-A3B-Glacier-Strix-GGUF`, no es el modelo original sino una cuantizacion GGUF de un solo archivo (19,27 GiB) construida directamente desde los pesos BF16 sin cuantizar, orientada a su ejecucion en hardware AMD con graficos integrados RDNA 3.5.

La particularidad tecnica de este empaquetado es la aplicacion de una rotacion Walsh-Hadamard exacta `H_2048` sobre las proyecciones de entrada de atencion y Gated DeltaNet, junto con una calibracion de importancia por experto en 256 slices. El resultado es un archivo que exige el motor propietario Glacier.Strix y que producira salida corrupta en llama.cpp estandar u otros runtimes que no apliquen la transformada FWHT(2048) en linea. Es, por tanto, un artefacto de nicho para un ecosistema de inferencia muy concreto.

El modelo base emplea una arquitectura hibrida que combina capas DeltaNet, atencion QSA y un cabezal MTP (multi-token prediction), con una tabla PLE Engram separada que debe descargarse aparte. La relevancia de esta publicacion radica en su receta de cuantizacion medida empíricamente y en los datos de rendimiento sobre un GMKtec NucBox EVO-X1, utiles para quien quiera ejecutar un MoE de 35B en una maquina de escritorio con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas DeltaNet, atencion QSA y cabezal MTP; 40 capas de tronco |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | ~3B (A3B, segun nombre del modelo base) |
| Longitud de contexto | 65.536 tokens (configurado en las pruebas con `--ctx 65536`) |
| Tipos de cuantizacion | Q4_K, Q5_K, Q6_K, Q8_0, IQ4_NL, F16, BF16, F32 (mezcla por componente) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo archivo de 19,27 GiB, 911 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas de tronco que intercala capas DeltaNet (un tipo de state space model) con capas de atencion QSA, e incorpora un cabezal MTP (multi-token prediction) embebido en el bloque `blk.40`. Los expertos enrutados son 256 por capa, con enrutamiento Top-8. Ademas, el modelo requiere una tabla PLE (Per-Layer Embedding) Engram externa, que se descarga por separado desde el repositorio de unsloth y se mapea en memoria con busqueda O(1).

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si detalla la model card es la receta de cuantizacion de esta version: cuantizacion directa desde BF16 para evitar perdida por doble cuantizacion, rotacion Hadamard `H_2048` sobre las entradas de atencion y DeltaNet (que eleva la SNR ponderada por activacion de 22,62 dB sin imatrix y 22,91 dB con imatrix a 23,66 dB, una mejora de +1,04 dB), y calibracion de importancia por experto con 256 slices sobre los expertos enrutados (que supera a la rotacion Hadamard en +0,31 a +0,50 dB y elimina 80 despachos FWHT en linea por token). No se emplean tensores Q3_K en ningun punto del archivo.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y recuperacion de sintaxis de API, segun las pruebas de reconstruccion de la receta de cuantizacion.
- Generacion de codigo multiarchivo, mencionada como criterio de preservacion en la calibracion.
- Decodificacion especulativa mediante el sidecar `strix_shortlist_16k.bin` (shortlist de 16K del `lm_head` en Q4_K).
- Prediccion multi-token (MTP) a traves del cabezal `blk.40`.
- Soporte de contexto largo de hasta 65.536 tokens.
- Capacidades de vision, audio, tool calling o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en mini-PC con GPU integrada: el empaquetado esta medido sobre un GMKtec NucBox EVO-X1 (Ryzen AI 9 HX 370, Radeon 890M, 64 GiB de memoria unificada), de modo que sirve para ejecutar un MoE de 35B en un equipo de escritorio sin GPU dedicada, usando Vulkan 1.4 RADV y el motor Glacier.Strix.
- Generacion de codigo en entornos con recursos limitados: la receta preserva la precision en nombres de API y codigo multiarchivo manteniendo los expertos enrutados en Q4_K o Q5_K, lo que permite usarlo como asistente de programacion local sin el coste de memoria de un build UD-Q4_K_XL de 24,7 GB.
- Decodificacion especulativa de bajo coste: el sidecar de shortlist de 16K (unos 29 MB) reduce el peso activo por token de 2,188 GB/tok a 1,800 GB/tok durante el drafting, util para acelerar la generacion en hardware con ancho de banda de memoria ajustado.
- Procesamiento de documentos largos: con 65.536 tokens de contexto puede resumir o extraer informacion de contratos, informes o bases de codigo de tamano medio en una sola pasada.
- Experimentacion con arquitecturas hibridas: al combinar DeltaNet, QSA y MTP, es un banco de pruebas para investigadores que quieran estudiar el comportamiento de state space models dentro de un MoE cuantizado.
- Despliegue en pipelines de investigacion sobre AMD: para equipos que ya trabajan con el stack Vulkan/RADV y quieren evaluar modelos grandes sin depender de CUDA ni de GPUs de datacenter.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Si presenta mediciones de throughput controladas con `strix-bench` sobre el GMKtec NucBox EVO-X1 (Ryzen AI 9 HX 370, Radeon 890M, 64 GiB LPDDR5X-7500, Fedora 45, Vulkan 1.4 RADV):

| Motor y modelo | Tamano | Carga en frio | tg128 plano (@715 / @2608) | tg128 MTP-adaptativo (@715 / @2608) | Prefill (pp715 / pp2608) |
|---|---|---|---|---|---|
| llama.cpp Vulkan (UD-Q4_K_XL + MTP-2) | 24,7 GB | ~12 s | 18,63 / 18,45 | — / 25,94 | 363 / 429 |
| Glacier.Strix (UD-Q4_K_XL Tier 1) | 24,7 GB | 3,0 s | 26,49 / 25,48 (+42%) | 31,44 / 35,22 (+36%) | 456,6 / 449,9 |
| Glacier.Strix (build Strix, datos truncados) | 19,27 GB | no disponible | no disponible | no disponible | no disponible |

La fila correspondiente al build objeto de esta ficha aparece truncada en la informacion disponible, por lo que no se pueden citar sus cifras completas.

## Requisitos de hardware

- VRAM o memoria estimada: el archivo GGUF ocupa 19,27 GiB, a los que se suma la tabla PLE Engram en Q8_0 de 20,27 GiB (mapeada en CPU) y el sidecar de shortlist de 18,06 MiB. En un sistema de memoria unificada como el EVO-X1 con 64 GiB, el conjunto cabe holgadamente.
- GPU recomendadas: el empaquetado esta pensado para graficos integrados AMD RDNA 3.5 (Radeon 890M) mediante Vulkan 1.4 RADV. No hay datos de rendimiento para A100, H100 o RTX 4090 en la informacion disponible.
- GPU de consumo: si cabe en iGPU AMD RDNA 3.5 con memoria unificada. La compatibilidad con GPUs NVIDIA de consumo no esta documentada.
- Opciones de despliegue: exclusivamente Glacier.Strix (https://github.com/ian-cowley/Glacier.Strix). No es compatible con llama.cpp estandar, vLLM, Ollama ni TGI, ya que estos no aplican la transformada FWHT(2048) en linea requerida.
- Latencia y throughput: medidos solo para el build UD-Q4_K_XL en Glacier.Strix (hasta 35,22 tok/s en tg128 con MTP-adaptativo y 456,6 tok/s en prefill pp715). Las cifras del build de 19,27 GiB no estan disponibles en la informacion proporcionada.
- Peso activo por token: 2,188 GB/tok en el tronco de 40 capas (1,202 GB densos + 0,568 GB Top-8 MoE + 0,417 GB lm_head Q6_K completo), que baja a 1,800 GB/tok durante el drafting especulativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (Glacier.Strix Q4_K + Hadamard) | 35B totales / ~3B activos | 65.536 | Q4_K/Q5_K con rotacion H_2048 | Apache 2.0 | Solo Glacier.Strix |
| Qwen4-35B-A3B UD-Q4_K_XL (unsloth) | 35B totales / ~3B activos | no disponible | Q4_K_XL (24,7 GB) | Apache 2.0 | llama.cpp, Glacier.Strix |
| Qwen4-35B-A3B engram Q8_0 (unsloth) | Tabla PLE auxiliar | no disponible | Q8_0 (20,27 GiB) | Apache 2.0 | Glacier.Strix (complemento) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a alternativas de la misma categoria. La comparacion disponible es de empaquetado y motor de inferencia.

## Limitaciones y advertencias

- Incompatibilidad de motor: el archivo produce salida corrupta en llama.cpp estandar y en cualquier runtime que no realice la transformada FWHT(2048) en linea despues de `hc_attn_mix`. El uso esta restringido a Glacier.Strix.
- Dependencia externa obligatoria: sin la tabla PLE Engram (`Qwen4-35B-A3B-engram-Q8_0.gguf_file`, 20,27 GiB) descargada de unsloth, el modelo no funciona.
- Idiomas limitados: solo ingles y chino; no hay soporte declarado de castellano ni de otras lenguas.
- Sin datos de calidad: no se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo o alucinacion, por lo que el riesgo de alucinacion no esta cuantificado.
- Ecosistema reducido: cero descargas y cero likes en el momento de la ficha, y un unico autor; no hay validacion comunitaria independiente.
- Rendimiento medido en un solo equipo: todas las cifras provienen de un GMKtec NucBox EVO-X1 con Fedora 45 y Vulkan RADV; no son extrapolables a otras configuraciones.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del motor Glacier.Strix y de la tabla PLE de unsloth anade condiciones propias que conviene revisar antes de produccion.
- Fecha de publicacion futura (2026-12-05) en los metadatos de Hugging Face, lo que sugiere un artefacto reciente y escasamente probado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spuriousbugfix/Qwen4-35B-A3B-Glacier-Strix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE Engram (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Glacier.Strix: https://github.com/ian-cowley/Glacier.Strix
- Fabricante del hardware de referencia: https://www.gmktec.com
