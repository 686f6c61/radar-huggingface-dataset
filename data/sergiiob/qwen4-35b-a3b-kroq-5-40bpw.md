# SergiioB/Qwen4-35B-A3B-KroQ-5.40bpw

## Resumen

Qwen4-35B-A3B-KroQ-5.40bpw es una cuantizacion de 5,40 bits por peso (bpw) del modelo MoE multimodal Qwen/Qwen4-35B-A3B, realizada por el autor SergiioB mediante la tecnica KroQ (Kronecker-Fisher Quantization, formatos KRQ1 y KRZ1). El checkpoint reduce el modelo base a 24,27 GB sin embeddings (22,61 GiB) y 25,29 GB totales manteniendo los embeddings, el encoder de vision y los pesos de hyper-connection en BF16 sin perdida.

Su relevancia practica es que comprime el modelo hasta un tamano que cabe en una unica GPU de 32 GB (Intel Arc Pro B70) o en dos B70, con una calidad estadisticamente equivalente a BF16 en evaluacion de una sola sesion (KL hacia delante de 17,19 mnat frente a BF16, PPL macro de 3,2238 frente a 3,2107 del profesor). Incluye ademas receta de calibracion de 64K con seis dominios, asignacion MCKP por experto y pulido forward-KL con EOS-nullspace.

El modelo esta pensado para despliegue con el runtime `xe-serve` (v0.20.0+) sobre hardware Intel XPU, por lo que su ecosistema de inferencia es mas restringido que el de cuantizaciones GGUF o AWQ equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`) con encoder de vision y pesos de hyper-connection (HC) |
| Parametros totales | 14.579.040.970 (suma de tensores en el Hub; el nombre del repo indica 35B totales) |
| Parametros activos | No disponible en la informacion proporcionada (la nomenclatura A3B sugiere 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | KroQ 5,40 bpw: KRQ1 (expertos MoE enrutados), KRZ1 Zipf 6,0 bpw (lm_head, Block-256 LDLQ), INT8-g128 en atencion; embeddings, vision, norms, routers y HC en BF16 sin perdida |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (KRQ1/KRZ1) |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con componente multimodal (pipeline `image-text-to-text`). La cuantizacion aplica Kronecker-Fisher Quantization: los expertos enrutados del MoE se codifican con KRQ1 usando asignacion MCKP por experto, la cabeza de salida `lm_head` se cuantiza con KRZ1 Zipf a 6,0 bpw mediante LDLQ en bloques de 256, y la atencion usa INT8 con grupo de 128. Los tensores de embedding, encoder de vision, normas, routers y hyper-connection se conservan en BF16 byte a byte identicos al original (verificacion SHA-256 sin errores).

El proceso de cuantizacion emplea una calibracion de 64K tokens repartida en seis dominios con solapamiento nulo de 8-gramas con el conjunto de evaluacion, y un paso de pulido forward-KL con EOS-nullspace que no modifica normas ni routers. Las verificaciones reportadas incluyen dequantizacion exacta 0-ULP en las 40 capas y en el `lm_head`, y validez de ABI en el runtime (`test_v3_crown_abi` y `xe_kroq_v4_abi_check.py`, ambos con codigo de retorno 0). No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion de dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con encoder de vision conservado en BF16.
- Razonamiento, codigo, matematicas y salida JSON: los dominios de evaluacion cubren `wiki`, `code`, `math`, `json`, `es` y `chat`.
- Capacidad multilingue parcial evidenciada por el dominio `es` en la evaluacion (nivel de soporte por idioma no disponible).
- Compatibilidad con el runtime `xe-serve` v0.20.0+ sobre Intel Arc (XPU), con modo de streaming BF16-PLE.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de 32 GB: el checkpoint ocupa 25,29 GB totales, de modo que cabe junto con cache KV en una Intel Arc Pro B70 y permite servir un modelo MoE multimodal de gran tamano en hardware de gama profesional compacta.
- Asistente multimodal en local: al conservar el encoder de vision en BF16, se puede usar para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados en entornos con requisitos de privacidad.
- Generacion de codigo con salida estructurada: el dominio `code` y `json` forman parte del conjunto de evaluacion con KL bajo (19,80 y 16,78 mnat), lo que lo hace adecuado para tareas de generacion de JSON validado en pipelines internos.
- Evaluacion comparativa de cuantizaciones: la ficha y la lineup de cinco niveles (2,50 a 6,25 bpw) permiten elegir el compromiso tamano/calidad segun la VRAM disponible, con datos de KL, top-1 y deriva EOS por nivel.
- Investigacion sobre cuantizacion Kronecker-Fisher: reproducible con el cuantizador `SergiioB/kroq` (Apache-2.0), util para estudiar asignacion MCKP por experto y pulido forward-KL.
- Servicio de inferencia experimental en Intel XPU: el runtime `xe-serve` permite levantar un endpoint HTTP (`--port 8080`) tras descargar el checkpoint con `huggingface-cli`.
- Razonamiento matematico de baja latencia: el dominio `math` registra el KL mas bajo de los seis (12,04 mnat), indicando buena fidelidad en ese tipo de tareas.

## Benchmarks y rendimiento

Evaluacion en `eval6` (3.066 tokens puntuados en seis dominios) sobre Intel Arc Pro B70 en modo streaming BF16-PLE de PyTorch XPU, frente a un profesor BF16 compartido (PPL 3,2107; suelo de repetibilidad de 9,1494 mnat entre dos pasadas BF16).

| Metrica | KroQ-5.40bpw | EXL3-KFC-v2-5.40bpw | Delta |
|---|---:|---:|---:|
| Tamano NoEmb | 24,27 GB | 24,32 GB | -50,56 MB |
| Forward KL vs BF16 (mnat) | 17,19 | 17,65 | -0,46 (IC 95% [-3,36, +1,99], p = 0,268) |
| Reverse KL vs BF16 (mnat) | 17,77 | No disponible | No disponible |
| Macro PPL (BF16 = 3,2107) | 3,2238 | No disponible | No disponible |
| Top-1 agreement | 95,63% | No disponible | No disponible |
| Deriva EOS agregada (<= 0,15) | 0,0419 (PASS) | No disponible | No disponible |
| Dominios con EOS PASS | 4/6 (peor 0,347) | No disponible | No disponible |

KL hacia delante por dominio (mnat): `wiki` 23,73; `code` 19,80; `math` 12,04; `json` 16,78; `es` 20,49; `chat` 10,30.

Lineup completa KroQ (NoEmb / total con embedding BF16 / KL / top-1 / EOS):

| Nivel | NoEmb | Total | Fwd KL (mnat) | Top-1 | EOS agregada |
|---|---:|---:|---:|---:|---:|
| 2,50 bpw | 11,21 GB | 12,23 GB | 105,01 | 89,37% | 0,2780 (FAIL) |
| 3,50 bpw | 16,51 GB | 17,52 GB | 35,24 | 93,97% | 0,0773 (PASS) |
| 4,50 bpw | 20,53 GB | 21,55 GB | 20,87 | 95,53% | 0,0690 (PASS) |
| 5,40 bpw | 24,27 GB | 25,29 GB | 17,19 | 95,63% | 0,0419 (PASS) |
| 6,25 bpw | 28,55 GB | 29,57 GB | 15,20 | 95,66% | 0,0498 (PASS) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,29 GB para pesos (23,55 GiB) mas cache KV y overhead del runtime; el autor indica que cabe en una GPU de 32 GB (Intel Arc Pro B70) o en 2x B70.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) en configuracion unica o doble; el autor etiqueta el modelo con `intel-arc-battlemage`. No hay datos de ejecucion en A100, H100 ni RTX 4090 con `xe-serve`.
- GPU de consumo general (RTX 4090, 24 GB): no cabe en precision completa del checkpoint; habria que recurrir al nivel 4,50 bpw (21,55 GB totales) o inferior, siempre que el runtime soporte esas GPU (no confirmado).
- Opciones de despliegue: `xe-serve` v0.20.0+ (runtime oficial del autor, sobre Intel XPU); no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| KroQ-5.40bpw (este) | 14.579.040.970 en Hub (base 35B-A3B) | No disponible | safetensors Kronecker-Fisher, 5,40 bpw | Apache-2.0 | Embeddings, vision y HC en BF16 |
| EXL3-KFC-v2-5.40bpw | Base Qwen4-35B-A3B | No disponible | EXL3, 5,40 bpw | Apache-2.0 | 24,32 GB NoEmb; KL 17,65 mnat; cuantiza embeddings |
| KroQ-4.50bpw | Base Qwen4-35B-A3B | No disponible | safetensors Kronecker-Fisher, 4,50 bpw | Apache-2.0 | 20,53 GB NoEmb, KL 20,87 mnat, top-1 95,53% |
| KroQ-6.25bpw | Base Qwen4-35B-A3B | No disponible | safetensors Kronecker-Fisher, 6,25 bpw | Apache-2.0 | 28,55 GB NoEmb, KL 15,20 mnat, top-1 95,66% |

## Limitaciones y advertencias

- El modelo solo esta publicado para el ecosistema `xe-serve` sobre Intel XPU; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita su portabilidad.
- La calidad se mide contra el profesor BF16 y frente a EXL3-KFC-v2-5.40bpw, con un empate estadistico (IC del 95% cruza cero, p = 0,268); no hay calidad evaluada con benchmarks estandar ni tareas largas.
- El suelo de ruido de la evaluacion es alto: dos pasadas BF16 consecutivas en XPU difieren 9,15 mnat, por lo que las diferencias sub-mnat no son concluyentes.
- Peor rendimiento relativo en el dominio `wiki` (23,73 mnat) frente a EXL3-KFC-v2 a niveles 2,50-5,40 bpw; solo a 6,25 bpw KroQ supera a EXL3 en `wiki`.
- La deriva EOS pasa en agregado (0,0419) pero solo en 4 de 6 dominios, con un peor caso de 0,347, lo que puede afectar a la parada de generaciones en determinados dominios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente con validacion limitada por terceros.
- Riesgo de alucinacion y sesgos: no se han documentado en la informacion del modelo; heredados del modelo base Qwen4-35B-A3B.
- El streaming PLE requiere la tabla separada `SergiioB/Qwen4-35B-A3B-PLE` cuando se habilita en `xe-serve`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir la licencia de Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-5.40bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador KroQ: https://github.com/SergiioB/kroq
- Runtime de inferencia xe-serve: https://github.com/SergiioB/xe-serve
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Otros niveles de la lineup:
  - 2,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-2.50bpw
  - 3,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-3.50bpw
  - 4,50 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-4.50bpw
  - 6,25 bpw: https://huggingface.co/SergiioB/Qwen4-35B-A3B-KroQ-6.25bpw
