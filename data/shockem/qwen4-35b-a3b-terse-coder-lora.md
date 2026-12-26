# Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA

## Resumen

Qwen4-35b-A3B-Terse-Coder-LoRA es un adaptador LoRA de PEFT publicado por Shockem sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye como un unico fichero `adapter_model.safetensors` de 62,0 MiB (65.056.024 bytes) con rango `r=16` y `alpha=32`, y solo modifica modulos de atencion y Gated DeltaNet (190 modulos repartidos en las 40 capas del modelo base). Su objetivo es doble: mejorar la precision en generacion de codigo y reducir los bucles de sobre-razonamiento en cadena de pensamiento sin degradar el seguimiento de instrucciones, el uso de herramientas ni las salidas estructuradas.

El adaptador se entrena con RLVR on-policy verificado por ejecucion (variante RPO con replay) sobre mezclas derivadas de EvalPlus, MBPP, CodeContests, KodCode y conjuntos Python/razonamiento derivados de OpenFrontier, excluyendo estrictamente los benchmarks de evaluacion. La version publicada corresponde al checkpoint `clean-v18-soup-7030`, resultado de un souping de LoRA hermanos en proporcion 70/30.

Es relevante ahora porque propone una via de bajo coste (63 MB descargables frente a un checkpoint completo) para especializar un modelo MoE de 35B con capacidad de razonamiento en tareas de codigo, aplicando el adaptador en tiempo de ejecucion sobre una cuantizacion NVFP4 en formato Basalt sin ruido de recuantizacion. Segun el autor, esto produce sus mejores puntuaciones verificadas: 97/100 en Frozen EvalPlus y 121/200 en CodeContests no vistos, con una reduccion del 48% en tokens de razonamiento y del 57% en tareas de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido con atencion y Gated DeltaNet, 40 capas; modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b` (190 modulos) |
| Parametros totales | 65.056.024 bytes en el adaptador (62,0 MiB); parametros del modelo base Qwen4-35B-A3B: no disponible |
| Parametros activos | Modelo base etiquetado como A3B (no disponible cifra exacta del adaptador, que no es MoE) |
| Longitud de contexto | No disponible en la ficha; la configuracion de ejemplo de Basalt usa `max-context: 16384` |
| Tipos de cuantizacion | BF16 para el modelo base; NVFP4 en el pack basalt complementario `Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `adapter_model.safetensors` (safetensors); libreria `peft`; integracion con Basalt NVFP4 `.basalt` |

## Arquitectura y entrenamiento

El adaptador sigue un esquema LoRA clasico con `r = 16`, `lora_alpha = 32` (escala 2,0), `lora_dropout = 0,0` y sin bias. Solo afecta a modulos de atencion y a los proyecciones especificas de Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que implica un desplazamiento ponderado muy pequeno respecto al modelo base: `||ΔW|| / ||W|| ≈ 0,069%`. El autor advierte que el adaptador debe mantenerse como LoRA en tiempo de ejecucion o fusionarse en FP32 directamente en el formato de cuantizacion objetivo, ya que redondear un checkpoint fusionado en BF16 elimina aproximadamente el 48% del delta.

El entrenamiento se describe como RLVR on-policy verificado mediante ejecucion (RPO + replay) sobre conjuntos derivados de EvalPlus, MBPP, CodeContests, KodCode y splits de Python y razonamiento derivados de OpenFrontier, excluyendo todos los benchmarks de evaluacion. Posteriormente se aplica un souping de LoRA hermanos 70/30 (`clean-v18-soup-7030`). No se especifican numero de tokens de entrenamiento, composicion exacta del dataset ni tecnicas adicionales de alineacion (RLHF/DPO). La inferencia evaluada en el model card usa la configuracion `reasoning-effort: high` de Basalt.

## Capacidades

- Generacion de codigo en Python con verificacion de ejecucion, orientada a reducir tokens de razonamiento y errores sintacticos.
- Razonamiento multi-paso con modo de esfuerzo de razonamiento configurable en Basalt (`reasoning-effort`).
- Seguimiento de instrucciones y salidas estructuradas (JSON) segun los resultados de la Hard Suite de 25 pruebas, que incluye tareas de codigo, razonamiento, JSON/tools y compactacion.
- Soporte de tool calling / function calling, mantenido intacto tras el entrenamiento del adaptador.
- Mejora en generacion de codigo competitivo (CodeContests) con cero errores de sintaxis en la evaluacion publicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales medidas: reduccion del 57% de tokens de razonamiento en tareas de codigo y del 48% en el conjunto Hard Suite.

## Casos de uso

- Generacion de codigo en CI/CD: el adaptador se puede aplicar en tiempo de ejecucion sobre un base NVFP4 o BF16 y usarse en pipelines de generacion de tests o parches, con reduccion documentada de tokens de razonamiento y cero errores sintacticos en la evaluacion.
- Asistentes de programacion en IDE: mantener el LoRA con PEFT sobre el base BF16 para autocompletar y completar funciones en Python con menor coste de cadena de pensamiento.
- Resolucion de problemas competitivos: el adaptador esta entrenado con CodeContests y muestra 121/200 en contiendas no vistas, lo que lo hace adecuado para entornos de evaluacion algoritmica y pruebas tipo OJ.
- Agentes con uso de herramientas: la Hard Suite conserva 25/25 con tareas de JSON/tools y compactacion, por lo que el adaptador puede integrarse en agentes que combinan function calling y salida estructurada.
- Procesado de prompts con presupuesto de tokens ajustado: la reduccion del 48% de tokens de razonamiento en el Hard Suite y del 57% en codigo permite desplegar con contextos de 16k sin exceder cuotas de latencia.
- Experimentacion academica en RLVR: al ser un LoRA pequeno y con receta publicada (RPO + replay + souping), sirve como referencia reproducible para investigacion sobre verificacion por ejecucion.

## Benchmarks y rendimiento

Resultados publicados en el model card, medidos a traves de Basalt con `reasoning-effort: high` sobre el `Qwen4-35B-A3B-NVFP4.basalt` de serie:

| Benchmark | Stock Qwen4 NVFP4 | `.basalt` v18 | Este LoRA (63 MB) |
| --- | ---: | ---: | ---: |
| Frozen HumanEval+ 50 + MBPP+ 50 | 89/100 (42/47, 48 med tw) | 94/100 (46/48 x3, 20 med tw) | **97/100** (48/49, 18 med tw) |
| HumanEval+ completo (164) | — | 149/164 (157 base, 423t) | 148/164 (158 base, 399t) |
| Practical Coding (20) | 20/20 (18 fin, 916,5t) | 20/20 (20 fin, 650,8t, -29%) | 20/20 (20 fin, 623,5t, -32%) |
| CodeContests Holdout (100) | 51/100 (3 syn, 1.175t) | 55/100 (2 syn, 849t) | 59/100 (0 syn, 847t, -28%) |
| CodeContests Final Unseen (100) | 63/100 (2 syn, 921t) | 62/100 (0 syn, 789t) | 62/100 (0 syn, 758t, -18%) |
| Combined 200 unseen contests | 114/200 (5 syn, 1.048t) | 117/200 (2 syn, 819t, -22%) | **121/200** (0 syn, 803t, -23%) |
| Hard Suite (25 tests) | 25/25 (522,5 mean / 84,5 med think; coding 1.591t) | 25/25 (317,4 mean / 46,0 med; coding 903t) | **25/25** (270,4 mean / 45,5 med; coding 678t, -48% / -57%) |

No se han publicado datos de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 62,0 MiB y puede residir en VRAM junto con el modelo base; no hay requisitos propios distintos de los del base Qwen4-35B-A3B.
- VRAM estimada para el base: no disponible en la informacion proporcionada. El ejemplo del autor usa dos GPU con `"gpu": "0,1"` y `"gpu-mode": "split"` sobre NVFP4 con `kv: fp16` y `max-context: 16384`.
- GPUs recomendadas: no disponibles (el autor no especifica modelos concretos de GPU; solo menciona reparto entre 2 GPU en el ejemplo de Basalt).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue documentadas: Basalt v2 (con `--adapter` o clave `adapter` en configuracion) y PEFT/Transformers con `PeftModel.from_pretrained` sobre el base BF16. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se reportan unicamente metricas de tokens de razonamiento (por ejemplo, 399t en HumanEval+ completo y 623,5t en Practical Coding).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen4-35b-A3B-Terse-Coder-LoRA (este) | LoRA PEFT sobre Qwen4-35B-A3B | 62,0 MiB (adaptador) | max-context 16384 en config ejemplo | Hard Suite 25/25; 121/200 CodeContests unseen; 97/100 Frozen EvalPlus | Apache 2.0 | Hugging Face (Shockem) |
| Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt | Pack NVFP4 + LoRA fusionado | no disponible | no disponible | 117/200 CodeContests unseen; 94/100 Frozen EvalPlus | Apache 2.0 (heredada) | Hugging Face (Shockem) |
| Qwen/Qwen4-35B-A3B (base) | Transformer hibrido MoE | no disponible | no disponible | 114/200 CodeContests unseen; 89/100 Frozen EvalPlus | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-NVFP4.basalt (base cuantizado) | Base NVFP4 en formato Basalt | no disponible | no disponible | referencia "Stock Qwen4 NVFP4" del autor | Apache 2.0 (heredada) | No disponible como enlace directo en esta ficha |

## Limitaciones y advertencias

- Los benchmarks publicados son internos del autor (Frozen EvalPlus, Practical Coding, Hard Suite) y no provienen de evaluaciones independientes.
- El adaptador es fino: `||ΔW|| / ||W|| ≈ 0,069%`. Fusionarlo en BF16 pierde aproximadamente el 48% del delta; debe mantenerse como LoRA en tiempo de ejecucion o fusionarse en FP32 dentro del formato de cuantizacion destino.
- No se documentan datos de sesgo, alucinacion ni comportamientos fuera de las tareas de codigo y razonamiento evaluadas.
- El idioma de entrenamiento y soporte multilingue no se especifican; la evaluacion es mayoritariamente Python.
- La licencia es Apache 2.0, heredada del modelo base; para uso comercial deben tenerse en cuenta tambien las condiciones de Qwen/Qwen4-35B-A3B.
- El adaptador no incluye el modelo base: requiere descargar Qwen/Qwen4-35B-A3B o Qwen4-35B-A3B-NVFP4.basalt por separado.
- El model card enlaza a un enlace de donacion (Ko-fi) del autor; no afecta a la licencia del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-LoRA
- Pack NVFP4 Basalt complementario: https://huggingface.co/Shockem/Qwen4-35b-A3B-Terse-Coder-NVFP4-Basalt
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la ficha, sin enlace directo disponible)
