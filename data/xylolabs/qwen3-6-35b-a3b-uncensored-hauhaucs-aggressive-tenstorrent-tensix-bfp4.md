# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 es una cuantizacion en coma flotante por bloques (`bfloat4_b`, tambien llamada BFP4) del checkpoint HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, que a su vez deriva de Qwen/Qwen3.6-35B-A3B. El objetivo es obtener una version sin filtros de seguridad del modelo Qwen3.6-35B-A3B comprimida a 4 bits por bloque para ejecutarla en aceleradores Tensix de Tenstorrent (Blackhole y Wormhole) mediante el stack tt-metal/ttnn.

El checkpoint conserva unicamente la parte de texto del modelo original: se ha eliminado la torre de vision y la capa MTP, por lo que, pese a la etiqueta `image-text-to-text` del repositorio, el modelo resultante es solo de texto. La cuantizacion deja en `bf16` las puertas de los expertos compartidos, el `lm_head`, los embeddings y las normalizaciones, y aplica `bfloat4_b` a atencion, Gated DeltaNet y expertos (ruteados y compartidos). El peso total ronda los 21 GB.

Su relevancia actual es doble: por un lado, demuestra que es viable ejecutar un MoE de ~35B con 4 bits por bloque en hardware NPU no convencional; por otro, publica una evaluacion de exactitud frente a la referencia des-cuantizada (`Q8_K_P`) y una comparativa de capacidades frente al modelo base sin censura, con deltas medidos en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet (familia Qwen3.6, `qwen3_5_moe` en Hugging Face); sin torre de vision ni capa MTP |
| Parametros totales | ~35B segun el identificador del modelo (dato no verificado en el repositorio) |
| Parametros activos | ~3B segun el identificador del modelo (`A3B`); no disponible de forma verificada |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point, 4 bits por bloque) en atencion, Gated DeltaNet y expertos ruteados y compartidos; `bf16` en embeddings, normas, puertas de expertos compartidos y `lm_head`; referencia upstream `Q8_K_P` |
| Idiomas soportados | No disponible (el conjunto de evaluacion de fidelidad usado por el autor incluye texto en ingles y coreano) |
| Licencia | Apache 2.0 (cuantizacion realizada por `hletrd`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.6-35B-A3B, un MoE de aproximadamente 35B de parametros totales con unos 3B activos por token, combinando mecanismos de atencion clasicos con capas Gated DeltaNet, una atencion lineal recurrente por estados. Sobre esa base, la variante "Uncensored HauhauCS Aggressive" aplica un ajuste adicional para eliminar el rechazo de peticiones sensibles. La ficha no documenta el conjunto de datos, el numero de tokens, ni si hubo RLHF, DPO o RF. Tampoco detalla el proceso de cuantizacion mas alla de indicar que se des-cuantizo desde el checkpoint upstream `Q8_K_P` (`f12a584f`) y que existe un mapa por proyeccion en `quant4.json`.

La innovacion tecnica principal es la cuantizacion `bfloat4_b` aplicada de forma selectiva: los expertos y las proyecciones de atencion/Gated DeltaNet se almacenan en 4 bits por bloque, mientras que los modulos sensibles (embeddings, `lm_head`, normas y puertas de expertos compartidos) se mantienen en `bf16`. El autor reporta una divergencia KL media de 0,04970 y una coincidencia top-1 del 89,90 % frente a la referencia `Q8_K_P`, medido sobre 8.188 tokens de texto en ingles y coreano. Los artefactos estan preparados para `ttnn`/`tt-metal` sobre Tensix, con el pipeline de inferencia estandar de `transformers` como via rapida de comprobacion.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat de Qwen.
- Razonamiento y matematicas: en la evaluacion del autor obtiene 80,90 % en MMLU (5-shot) y 85,90 % estricto / 87,19 % flexible en GSM8K (5-shot), con caidas de ~1 punto frente al base.
- Instrucciones: 83,18 % estricto en lo relativo a instruccion y 88,85 % en lo relativo a prompt en IFEval (0-shot), practicamente identico al base.
- Modo de razonamiento con etiquetas think (la evaluacion se ejecuto con el pensamiento desactivado).
- Generacion de codigo y soporte de tool calling: no se detallan en la informacion proporcionada; deben verificarse contra la ficha del modelo Qwen3.6-35B-A3B.
- Multilingue: no disponible; el test de fidelidad incluye ingles y coreano.
- Sin vision ni audio: la torre de vision y la capa MTP han sido eliminadas en esta cuantizacion.
- Sin filtros de rechazo: la variante "Uncensored Aggressive" responde a peticiones que el base rechazaria.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Tensix (Blackhole, Wormhole): el formato `bfloat4_b` esta pensado para `tt-metal`/`ttnn`, por lo que permite servir el MoE de ~35B en NPUs de borde con ~21 GB de pesos.
- Evaluacion comparativa de cuantizacion: el repositorio publica divergencia KL y top-1 frente a `Q8_K_P`, util para medir el coste de exactitud de BFP4 en un modelo concreto antes de adoptarlo en produccion.
- Razonamiento matematico y problemas de varios pasos: el rendimiento en GSM8K (85,90 % estricto) lo hace adecuado para tutoria o generacion de soluciones paso a paso con verificacion posterior.
- Asistentes conversacionales sin rechazos por politica: la variante "uncensored" permite construir bots de investigacion, escritura creativa o analisis de contenido sensible donde el base bloquearia peticiones.
- Generacion de codigo y tareas de instrucciones: soporta plantilla de chat y puntua alto en IFEval, por lo que puede usarse en pipelines de asistencia al desarrollo con una capa de validacion.
- Prototipado rapido con `transformers`: el script de inicio rapido (`AutoModelForCausalLM` con `dtype="bfloat16"`) permite validar el cuantizado en GPU/CPU antes de portarlo a Tensix.
- Investigacion sobre cuantizacion block-floating-point: la combinacion de `bfloat4_b` en expertos y `bf16` en modulos sensibles sirve de referencia metodologica para otros MoE.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a la referencia des-cuantizada `Q8_K_P` (8.188 tokens de ingles y coreano):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

Capacidad frente al modelo base Qwen/Qwen3.6-35B-A3B (BF16, vLLM, decodificacion greedy, `temperature=0`, pensamiento desactivado, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

Ojo: la comparativa base vs. uncensored se ejecuto en BF16 sobre el checkpoint des-cuantizado, no sobre la version BFP4 de este repositorio. No se publican resultados de benchmarks en BFP4 mas alla de la fidelidad KL/top-1 descrita.

## Requisitos de hardware

- VRAM/VARM estimada: los pesos de la cuantizacion BFP4 ocupan 20,991 GB, por debajo de 24 GB, por lo que cabe con holgura en una GPU consumer de gama alta (RTX 4090 de 24 GB) y en NPUs Tensix con al menos esa capacidad de memoria de dispositivo.
- GPUs recomendadas: para tensionar el contexto o trabajar en bf16 de referencia se recomienda A100 80GB o H100 80GB; para inferencia en cuantizado BFP4, 24 GB deberian ser suficientes solo para los pesos, dejando margen para la cache KV.
- Contexto largo: no se da la longitud de contexto soportada; la memoria de la cache KV crece con ella y con los tokens activos, por lo que conviene validar empiricamente en el modelo objetivo.
- Despliegue: `transformers` (via rapida documentada, con `device_map="auto"` y `dtype="bfloat16"`), `tt-metal`/`ttnn` para NPUs Tensix; vLLM fue el motor de la comparativa base vs. uncensored. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de hardware: el autor indica que el proyecto es independiente, no afiliado a Tenstorrent Inc. (marcas registradas Blackhole, Wormhole, Tensix).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4, Tensix) | ~35B totales, ~3B activos (IDs no verificados) | No disponible | 80,90 % / 85,90 % (evaluado en BF16) | Apache 2.0 | Hugging Face, 1187 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B / ~3B activos | No disponible | 82,36 % / 86,88 % | Licencia del modelo Qwen (no indicada en la ficha) | Hugging Face |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | ~35B / ~3B activos | No disponible | 80,90 % / 85,90 % (mismo checkpoint que se cuantiza) | Apache 2.0 | Hugging Face |
| Referencia `Q8_K_P` des-cuantizada | ~35B / ~3B activos | No disponible | Divergencia KL 0,04970 y top-1 89,90 % frente a si misma como baseline | Apache 2.0 | Usada como referencia por el autor |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Filtro de seguridad eliminado: la variante "Uncensored Aggressive" puede generar contenido que el base rechazaria, con el riesgo legal y reputacional asociado al uso en produccion.
- Perdida de exactitud por cuantizacion: BFP4 frente a la referencia `Q8_K_P` presenta KL media de 0,04970 y top-1 del 89,90 %, lo que implica aproximadamente 1 de cada 10 tokens con coincidencia top-1 distinta; el impacto en tareas largas no esta cuantificado.
- Caida de capacidad frente al base: MMLU cae 1,46 pp y GSM8K estricto 0,99 pp con el ajuste uncensored; no hay evaluaciones equivalentes en BFP4.
- Sin vision ni MTP: la torre de vision y la capa MTP se eliminaron; no se puede usar como modelo multimodal pese a la etiqueta `image-text-to-text` del repositorio.
- Idiomas: no disponibles de forma declarada; el test de fidelidad solo cubre ingles y coreano.
- Contexto maximo no documentado: hay que verificarlo contra el modelo Qwen base antes de desplegarlo en escenarios de documento largo.
- Licencia y marcas: Apache 2.0 sobre la cuantizacion, pero la marca Tenstorrent/Tensix no tiene respaldo oficial; el proyecto es independiente y no esta avalado por Tenstorrent Inc.
- Licencia del modelo base Qwen no documentada en la ficha; conviene revisarla antes de uso comercial.
- Repositorio de referencia cruzada: la tarjeta de ejemplo apunta a `hletrd/...` en lugar de a este repositorio (`Xylolabs/...`); hay que confirmar la correspondencia antes de ejecutar el codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base uncensored: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio citado en el inicio rapido: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Fichero de benchmarks: `./BENCHMARKS.md` dentro del repositorio
- Mapa de cuantizacion por proyeccion: `quant4.json` dentro del repositorio
