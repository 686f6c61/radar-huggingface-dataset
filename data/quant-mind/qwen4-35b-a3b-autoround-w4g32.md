# quant-mind/Qwen4-35B-A3B-AutoRound-W4G32

## Resumen

`quant-mind/Qwen4-35B-A3B-AutoRound-W4G32` es un repositorio de pesos cuantizados en INT4 (esquema W4A16, grupo de 32) para los expertos enrutados del modelo `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture-of-Experts (MoE) de Qwen. La cuantizacion se ha realizado con AutoRound (version 0.18.0, commit `c30bd9861c3e`) sobre una unica A100-40GB en Colab, con un coste de ajuste de aproximadamente 6,1 horas.

El punto critico es que **este repositorio no es un checkpoint autonomo**: contiene unicamente las 30.720 proyecciones de expertos enrutados (40 capas x 256 expertos x `gate_proj`/`up_proj`/`down_proj`), unos 18 GB en total. Quedan fuera la atencion, Gated DeltaNet, los expertos compartidos, los routers, las hyper-connections, la tabla PLE de n-gramas, la capa MTP, el tower de vision y las cabezas de salida. Para servir el modelo hay que fusionar estos expertos en un checkpoint GPTQ del mismo modelo base.

Su relevancia es de nicho: sirve como pieza intermedia dentro de un pipeline de cuantizacion reproducible, con scripts de calibracion, cuantizacion, checkpointing y ensamblado incluidos en `reproduce/`. No hay evaluacion downstream publicada, por lo que su utilidad practica depende de completar el ensamblado con el resto del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Gated DeltaNet, hyper-connections, tabla PLE de n-gramas y capa MTP; solo se cuantizan los expertos enrutados |
| Parametros totales | 35B (segun el nombre del modelo base); parametros activos 3B (segun el nombre `A3B`) |
| Parametros activos | 3B (aproximado, derivado del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico, group size 32, W4A16 (activaciones en 16 bits); packing `auto_round:auto_gptq` compatible con GPTQ v1 |
| Idiomas soportados | no disponible en la ficha; el set de calibracion incluye ingles y portugues de Brasil |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors por capa (`experts/experts-layer-NN.safetensors`, 40 archivos) con `qweight`, `scales` y `qzeros` en layout GPTQ; sin `g_idx` (sin act-order) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE de 35B parametros totales y aproximadamente 3B activos, con 40 capas de decodificador y 256 expertos por capa. Ademas de la atencion y los expertos, incorpora Gated DeltaNet (mecanismo de atencion lineal), hyper-connections, una tabla PLE (n-gram table) de 38 GiB, una capa MTP (multi-token prediction) y un tower de vision. En este repositorio solo se cuantizan las proyecciones de los expertos enrutados; el resto de componentes permanece en 16 bits y debe tomarse del checkpoint base.

El proceso de cuantizacion usa AutoRound 0.18.0 con transformers 5.26.0, esquema W4A16, `sym=True`, `group_size=32`, 1.000 iteraciones por bloque, learning rate 1e-3, min-max tuning activado, entradas de bloque cuantizadas (`enable_quanted_input`) y AMP. Se usaron 256 muestras de 2.048 tokens, batch 4 con 2 pasos de acumulacion de gradiente (efectivo 8). La calibracion se construyo con ventanas de 2.048 tokens extraidas de conversaciones auto-destiladas (prompts de 13 datasets publicos respondidos por un checkpoint GPTQ INT4 del mismo modelo), con esta distribucion: 40% codigo, 20% tool calls, 15% ediciones de codigo, 8% razonamiento, 6% prosa en ingles, 6% prosa en portugues de Brasil y 5% codigo en portugues de Brasil. Se generaron 640 ventanas (`reproduce/calib-640x2048.json`) y se usaron las 256 primeras.

Detalles tecnicos destacables del formato: las `scales` son con signo (aproximadamente la mitad negativas, porque el INT4 simetrico de AutoRound toma el signo del grupo del peso de mayor magnitud), por lo que una comprobacion `scales > 0` rechaza tensores validos; hay que comprobar `scales != 0`. Los `qzeros` son siempre `0x77777777` (zero point 8 almacenado como zp - 1). `experts-layer-00.safetensors` incluye ademas `mtp.layers.0.mlp.experts.*` (2.304 tensores) empaquetados por round-to-nearest sin ajuste; el ensamblador los descarta y conserva la capa MTP del checkpoint base. Para gestionar memoria se uso `AR_DISK_STREAM_MODEL=1` (streaming desde disco) y una tabla de lookup compacta para la tabla PLE de 38 GiB, con salidas verificadas como iguales a la tabla completa. El estado de reanudacion se guarda de forma atomica cada 4 bloques.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no evaluadas en este repositorio.
- Codigo y ediciones de codigo: el set de calibracion dedica un 55% a codigo y ediciones de codigo, lo que orienta la cuantizacion hacia cargas de trabajo de agentes de programacion.
- Tool calling / function calling: un 20% de la calibracion son tool calls, indicando soporte esperado en el modelo base.
- Razonamiento multi-paso y agentes: un 8% de la calibracion es razonamiento; el modelo base incluye capa MTP para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la ficha; la calibracion cubre ingles y portugues de Brasil.
- Vision: el modelo base incluye tower de vision, pero no esta incluido en este repositorio.
- No es un modelo autonomo: las capacidades solo son utilizables tras fusionar los expertos en un checkpoint GPTQ completo.

## Casos de uso

- Pipeline de cuantizacion reproducible: usar los scripts de `reproduce/` como referencia para cuantizar los expertos enrutados de un MoE con AutoRound en una unica GPU de 40 GB, replicando la receta W4A16 con group size 32.
- Servicio de agentes de programacion en produccion: tras ensamblar el checkpoint completo, el sesgo de calibracion hacia codigo, tool calls y ediciones de codigo (55% del presupuesto) lo hace adecuado para asistentes de IDE y agentes que modifican repositorios.
- Despliegue con memoria reducida: al mantener solo los expertos enrutados en INT4 y el resto en 16 bits, se reduce el peso de los 30.720 tensores de expertos a unos 18 GB, lo que facilita servir el modelo en GPUs de 40-48 GB tras el ensamblado.
- Investigacion sobre cuantizacion de MoE: el repositorio publica la perdida de reconstruccion por bloque (MSE entre la salida del bloque cuantizado y la del bloque BF16), util para estudiar la acumulacion de error con la profundidad en arquitecturas MoE.
- Fine-tuning o ajuste posterior sobre expertos cuantizados: los pesos GPTQ v1 con `qweight`/`scales`/`qzeros` permiten integrarse en flujos que ya cargan checkpoints GPTQ, anadiendo el `g_idx` trivial que esperan los loaders.
- Evaluacion comparativa de esquemas de cuantizacion: sirve como punto de partida para comparar W4G32 simetrico frente a otros esquemas (AWQ, GPTQ con act-order) sobre el mismo modelo base.
- Calibracion orientada a dominios: el desglose por buckets (codigo, tool calls, portugues de Brasil) es un ejemplo practico de como construir un set de calibracion alineado con el trafico real de un agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks downstream en la informacion disponible. El autor indica explicitamente que la evaluacion downstream no se ha ejecutado y que las cifras publicadas miden la reconstruccion de cada bloque, no la calidad en tareas.

La metrica disponible es la perdida de reconstruccion por bloque (MSE entre la salida del bloque cuantizado y la del bloque BF16 sobre el set de calibracion). El ajuste redujo la perdida en todos los bloques, con un valor final entre el 30% y el 81% del inicial (mediana 60%). La perdida crece con la profundidad: desde 1,727e-06 en el bloque 0 hasta 1,604e-01 en el bloque 38 (valor inicial), con mejores valores de 5,227e-07 en el bloque 0 y 8,273e-02 en el bloque 38.

| Metrica | Valor |
|---|---|
| Perdida inicial, bloque 0 | 1,727e-06 |
| Mejor perdida, bloque 0 | 5,227e-07 (iter 990, 0,30 del inicial) |
| Perdida inicial, bloque 38 | 1,604e-01 |
| Mejor perdida, bloque 38 | 8,273e-02 (iter 4, 0,52 del inicial) |
| Rango de mejora (mejor/inicial) | 0,30 a 0,81, mediana 0,60 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo completo; este repositorio ocupa 19,1 GB (unos 18 GB de expertos en INT4 mas metadatos). El checkpoint ensamblado requerira ademas el resto de componentes en 16 bits, incluida la tabla PLE de n-gramas de 38 GiB.
- GPU recomendadas: el autor uso una A100-40GB en Colab para la cuantizacion. Para inferencia del modelo ensamblado se necesitan GPUs de gama alta (A100/H100) por el tamano combinado de expertos y tabla PLE.
- Cabe en consumer GPU: no disponible; el peso del repositorio (19,1 GB) mas el resto del checkpoint y la tabla PLE de 38 GiB hacen improbable su ajuste en GPUs de consumo.
- Opciones de despliegue: requiere fusionar los expertos en un checkpoint GPTQ del mismo modelo base; los loaders GPTQ necesitan un `g_idx` trivial que anade `reproduce/assemble_unit.py`. No se documentan opciones de servidor (vLLM, TGI, llama.cpp, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos ni resultados de evaluacion que permitan comparar rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| quant-mind/Qwen4-35B-A3B-AutoRound-W4G32 | 35B totales / 3B activos (segun nombre del base) | no disponible | apache-2.0 | Repositorio de expertos cuantizados, no autonomo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Checkpoint completo en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un checkpoint autonomo: faltan atencion, Gated DeltaNet, expertos compartidos, routers, hyper-connections, tabla PLE, capa MTP, tower de vision y cabezas. No puede cargarse directamente para inferencia.
- Sin evaluacion downstream: no hay datos de calidad en tareas (MMLU, HumanEval, GSM8K, etc.); las cifras publicadas son solo perdida de reconstruccion por bloque.
- Acumulacion de error con la profundidad: la perdida de reconstruccion crece de forma marcada en las capas finales (hasta 1,604e-01 en el bloque 38), lo que puede degradar la calidad de las capas profundas.
- Scales con signo: las `scales` pueden ser negativas; las comprobaciones `scales > 0` en loaders o scripts propios rechazan tensores validos. Usar `scales != 0`.
- Capa MTP descartada: los tensores `mtp.layers.0.mlp.experts.*` de `experts-layer-00.safetensors` se empaquetaron por round-to-nearest sin ajuste y el ensamblador los descarta; se conserva la capa MTP del checkpoint base.
- Sin `g_idx`: el repositorio no incluye el `g_idx` que esperan los loaders GPTQ; hay que anadirlo con `reproduce/assemble_unit.py`.
- Calibracion sesgada a codigo: el 55% del presupuesto de calibracion es codigo y ediciones de codigo, y solo un 6% es prosa en ingles; el rendimiento en otros dominios puede ser inferior.
- Idiomas: no se documentan los idiomas soportados; la calibracion solo cubre ingles y portugues de Brasil.
- Licencia: apache-2.0 en este repositorio; verificar la licencia del modelo base antes de uso comercial.
- Sin datos de despliegue: no hay informacion sobre latencia, throughput ni servidores compatibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: `849378c8db0d4537b7c6731738147378729d8920`
- Scripts de reproduccion: carpeta `reproduce/` del repositorio (calibracion, cuantizacion, checkpointing, ensamblado, reconstruccion de `lm_head`, edicion uncensored)
- Set de calibracion: `reproduce/calib-640x2048.json`
