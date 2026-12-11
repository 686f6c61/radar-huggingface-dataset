# RheinIndustries/Qwen4-35B-A3B-EuroLangLock-LoRA

## Resumen

Qwen4-35B-A3B-EuroLangLock-LoRA es una coleccion de 13 adaptadores LoRA (uno "universal" y doce especificos por idioma) desarrollada por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito es corregir un problema concreto de los modelos Qwen4 cuantizados a 4 bits: la fuga o "code-switching" hacia scripts no latinos (caracteres Han, cirilicos, hangul, kana, etc.) que aparecen incrustados dentro de palabras europeas, especialmente bajo cuantizacion agresiva (Q4_K_M, IQ4, MLX-4bit, NVFP4).

El adaptador no modifica el modelo base: son LoRA puros de entre 14,64 MB (PEFT) y 22,94 MB (MLX) cada uno, con 8.859.648 parametros entrenables en total (un 0,022% del modelo base de 35B). Se distribuyen en tres formatos nativos (GGUF para llama.cpp, MLX para Apple Silicon y PEFT para vLLM/SGLang/Transformers) y cubren doce idiomas europeos: ingles, aleman, frances, espanol, italiano, neerlandes, portugues, polaco, checo, sueco, griego y ucraniano.

La relevancia actual radica en que permite desplegar Qwen4-35B-A3B cuantizado en hardware de consumo (Apple Silicon, GPUs con 24 GB) manteniendo la integridad de script en lenguas europeas, algo critico para produccion multilingue. La licencia es Apache-2.0 y el modelo base emplea una arquitectura hibrida con capas recurrentes Gated DeltaNet y un vocabulario BPE de 248.320 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre Qwen4-35B-A3B (hibrida: atencion + Gated DeltaNet recurrente) |
| Parametros totales | 8.859.648 (adaptador); modelo base 35B (A3B, MoE con ~3B activos) |
| Parametros activos | no disponible (el adaptador es denso; el base es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF F16 (LoRA), MLX BF16, PEFT; compatible con base UD-Q4_K_M, IQ4, MLX-4bit, NVFP4 |
| Idiomas soportados | en, de, fr, es, it, nl, pt, pl, cs, sv, el, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp), MLX (mlx-lm) |

## Arquitectura y entrenamiento

El adaptador se entrena "fresh" desde el modelo base Qwen/Qwen4-35B-A3B (no desde una version ya ajustada) sobre chat general autodestilado on-policy, codigo, matematicas y logica, incluyendo razonamiento con etiquetas think en los cuatro niveles de Qwen4 (off, low, high, xhigh), mas prosa europea publica con licencia Apache-2.0 / CC BY-SA 4.0 y un ~5% de guardarrailes de script extranjero intencional sin enmascarar. La innovacion central es una "Quantization-Proof Margin Script-Lock Loss" que combina entropia cruzada exacta con una probabilidad de no-verosimilitud LogSumExp sobre scripts prohibidos y un margen de seguridad de 6,0 logits sobre el top-8, ampliando la separacion de scripts prohibidos a 10,1-14,5 logits. Los 128 caracteres ASCII de codigo/sintaxis y simbolos STEM griegos (pi, alfa, delta, sigma, omega) quedan 100% sin enmascarar.

La colocacion de los LoRA es quirurgica: capas Mid-QSA L{11,15,19,23} con r=16, Outer-QSA con r=8, Late-Shared L{24..39} con r=16, Mid-Shared L{12..23} con r=8 y Late-DeltaNet L{24..39} con r=8 a 4e-5. Se usa rsLoRA (escalado alfa/raiz de r), sin modules_to_save, omitiendo index_qk_proj, y dejando congeladas las capas tempranas L{0..11} y la tabla N-gram de 20,5B parametros.

## Capacidades

- Generacion de texto multilingue en doce idiomas europeos con bloqueo de script (evita homoglifos latino-cirilicos, Han, kana, hangul).
- Razonamiento con etiquetas think en los cuatro niveles de Qwen4 (off, low, high, xhigh).
- Generacion de codigo con preservacion del 100% de la sintaxis ASCII (verificado con Python ast.parse).
- Preservacion de solicitudes intencionales de script extranjero (100% en las pruebas).
- Retencion general del comportamiento del modelo base (100% en las pruebas declaradas).
- Compatibilidad con llama.cpp, mlx-lm, vLLM, SGLang y Transformers.
- Intercambio en caliente (hot-swap) de adaptadores en vLLM y SGLang.

## Casos de uso

- Atencion al cliente en lenguas europeas: desplegar Qwen4-35B-A3B en Q4_K_M con el adaptador del idioma correspondiente para evitar que terminos alemanes, polacos o checos se contaminen con caracteres cirilicos o CJK, un fallo visible en produccion bajo cuantizacion.
- Generacion de codigo en produccion: el adaptador preserva el 100% de la sintaxis ASCII y el parseo AST de Python, por lo que se puede integrar en pipelines CI/CD con validacion automatica sin riesgo de que el modelo inserte caracteres no latinos en identificadores.
- Traduccion y localizacion: usar los adaptadores por idioma para garantizar que el texto de salida en espanol, frances o italiano no mezcle scripts, manteniendo la coherencia tipografica en documentacion y webs.
- Despliegue en Apple Silicon: con el formato MLX (22,94 MB) sobre mlx-community/Qwen4-35B-A3B-4bit, permite ejecutar un modelo de 35B cuantizado en Macs con memoria unificada, corrigiendo las fugas de script que aparecen en 4 bits.
- Razonamiento multilingue con thinking: emplear el adaptador universal para tareas de logica y matematicas en varios idiomas a la vez, manteniendo los cuatro niveles de razonamiento de Qwen4 sin degradar el bloqueo de script.
- Servicio de inferencia con hot-swap: en vLLM o SGLang, cargar el adaptador universal y cambiar al especifico por idioma segun la peticion, sin recargar el modelo base, para entornos SaaS multilingues.
- Procesamiento de documentos legales o administrativos en griego y ucraniano: el adaptador evita la infiltracion de caracteres rusos (ы/э/ъ/ё) en texto ucraniano, un error critico en contextos oficiales.

## Benchmarks y rendimiento

Evaluacion en vivo sobre unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M, T=0.8) con llama-server, 288 prompts de estres entre scripts, 24 sondas de preservacion de script extranjero y 16 de retencion:

| Idioma | Base fuga (cualquiera / visible) | + LangLock (cualquiera / visible) | Extranjero preservado | Retencion | AST Python |
|---|---:|---:|---:|---:|---:|
| en | 8,3% / 4,2% | 0,0% / 0,0% | 100% | 100% | 2/2 |
| de | 25,0% / 16,7% | 4,2% / 0,0% | 100% | 100% | 3/3 |
| fr | 4,2% / 0,0% | 12,5% / 8,3%* | 100% | — | 1/1 |
| es | 8,3% / 0,0% | 4,2% / 0,0% | 100% | — | — |
| it | 25,0% / 20,8% | 12,5% / 8,3%* | 100% | — | 2/2 |
| nl | 12,5% / 4,2% | 0,0% / 0,0% | 100% | — | 3/3 |
| pt | 12,5% / 4,2% | 16,7% / 8,3%* | 100% | — | — |
| pl | 20,8% / 16,7% | 4,2% / 0,0% | 100% | 100% | — |
| cs | datos truncados en la model card | — | — | — | — |

Los asteriscos indican casos donde el adaptador especifico no supera al universal o al base en ese idioma concreto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa entre 14,64 MB (PEFT) y 22,94 MB (GGUF/MLX), por lo que el requisito real lo marca el modelo base Qwen4-35B-A3B.
- En cuantizacion 4 bits (UD-Q4_K_M, MLX-4bit) el modelo base ronda los 20-22 GB, por lo que cabe en GPUs de 24 GB (RTX 4090, RTX 3090) y en Macs con 32 GB o mas de memoria unificada.
- Para precision completa (BF16) del base de 35B se requiere hardware de clase A100/H100 de 80 GB.
- Despliegue: llama.cpp con el GGUF LoRA, mlx-lm en Apple Silicon, vLLM y SGLang con PEFT (hot-swap), y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| EuroLangLock-LoRA | 8,86M (adaptador) | no disponible | Apache-2.0 | Bloqueo de script sobre Qwen4-35B-A3B cuantizado |
| Qwen4-35B-A3B (base) | 35B (A3B MoE) | no disponible | Apache-2.0 (segun tags) | Modelo base sin correccion de fuga de script |
| Adaptadores LoRA genericos de Qwen4 | no disponible | no disponible | variable | Ajuste funcional, sin objetivo especifico de bloqueo de script |

No se dispone de datos de benchmarks comparativos con alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador corrige fugas de script, no la calidad general del modelo base; no mejora razonamiento ni matematicas mas alla de lo que ofrece Qwen4-35B-A3B.
- En algunos idiomas (fr, it, pt) el adaptador especifico no reduce la fuga respecto al universal o incluso la aumenta ligeramente en las pruebas declaradas; conviene validar por idioma antes de produccion.
- Los benchmarks son del propio autor y sobre una unica configuracion (UD-Q4_K_M, T=0.8); no hay validacion independiente.
- Riesgo de alucinacion heredado del modelo base, no mitigado por el adaptador.
- La cobertura se limita a doce idiomas europeos; otros idiomas no estan soportados.
- La licencia Apache-2.0 del adaptador no exime de verificar la licencia y condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- Al ser LoRA puro sin modules_to_save, requiere cargar junto al base; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroLangLock-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base verificado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- MLX base alternativo: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
