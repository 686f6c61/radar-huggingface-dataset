# quant-mind/Qwen4-35B-A3B-AutoRound-W4G32

## Resumen

Qwen4-35B-A3B-AutoRound-W4G32 es un conjunto de pesos cuantizados en INT4 de los expertos enrutados del modelo Qwen4-35B-A3B, publicado por el usuario quant-mind. No se trata de un checkpoint autonomo: el repositorio contiene unicamente las 30.720 proyecciones de expertos (40 capas x 256 expertos x gate_proj/up_proj/down_proj), empaquetadas en formato AutoRound con esquema W4A16 y grupo de cuantizacion de tamano 32. Para poder servir el modelo es necesario fusionar estos expertos en un checkpoint GPTQ del mismo modelo base.

El modelo base Qwen4-35B-A3B es una arquitectura MoE de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, que incorpora componentes poco habituales como Gated DeltaNet, hiperconexiones, una tabla PLE de n-gramas y una torre de vision, todos ellos preservados en BF16 en este proceso de cuantizacion. La relevancia de esta publicacion radica en que demuestra una receta de cuantizacion AutoRound aplicada exclusivamente a los expertos enrutados, con un conjunto de calibracion orientado especificamente a trafico de agentes de codigo.

El proceso se ejecuto en una unica A100 de 40 GB en Colab durante aproximadamente 6,1 horas, con 1.000 iteraciones por bloque y 256 muestras de 2.048 tokens. El autor advierte explicitamente de que no se han ejecutado evaluaciones downstream: las metricas publicadas miden unicamente la reconstruccion de cada bloque frente a su equivalente en BF16, no la calidad en tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet, hiperconexiones, tabla PLE de n-gramas y torre de vision (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | aproximadamente 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrica, grupo 32, eje de entrada; activaciones en 16 bits (W4A16); empaquetado auto_round:auto_gptq |
| Idiomas soportados | no disponibles en la model card (la calibracion incluye ingles y portugues de Brasil) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (40 ficheros de expertos, unos 18 GB en total; repo completo de 454,3 GB) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino el resultado de aplicar AutoRound 0.18.0 (commit c30bd9861c3e) sobre los expertos enrutados de Qwen4-35B-A3B en su revision 849378c8db0d4537b7c6731738147378729d8920. La cuantizacion emplea esquema W4A16 con simetria, group_size=32, 1.000 iteraciones por bloque, learning rate 1e-3, min-max tuning activado, entradas cuantizadas (enable_quanted_input) y AMP. Se mantienen en 16 bits, siguiendo los valores por defecto de AutoRound para Qwen4, los modulos linear_attn, self_attn y .ple.; solo se cuantizan los expertos enrutados.

El conjunto de calibracion se construyo a partir de conversaciones auto-destiladas: prompts de 13 datasets publicos respondidos por un checkpoint GPTQ INT4 del mismo modelo. Se generaron 640 ventanas de 2.048 tokens y se usaron las primeras 256, con esta distribucion: 40% codigo, 20% tool calls, 15% edicion de codigo, 8% razonamiento, 6% prosa en ingles, 6% prosa en portugues de Brasil y 5% codigo en portugues de Brasil. El autor documenta varias soluciones de compromiso de memoria en reproduce/quantize.py (streaming del modelo desde disco con AR_DISK_STREAM_MODEL=1, tabla de lookup compacta para la tabla PLE de n-gramas de 38 GiB y guardado atomico del estado de reanudacion cada 4 bloques), ninguna de las cuales altera la aritmetica.

El formato de empaquetado sigue el layout de GPTQ v1: qweight en int32 [in/8, out] con ocho nibbles por palabra (nibble bajo primero), scales en float16 [in/32, out] con signo (aproximadamente la mitad son negativas, por lo que la comprobacion correcta es scales != 0 y no scales > 0), y qzeros en int32 [in/32, out/8] fijados a 0x77777777. No hay g_idx (sin act-order); el script reproduce/assemble_unit.py anade el trivial que esperan los cargadores GPTQ. El fichero experts-layer-00.safetensors incluye ademas tensores mtp.layers.0.mlp.experts.* empaquetados por round-to-nearest sin ajuste, que el ensamblador descarta para conservar la capa MTP del checkpoint base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la cuantizacion puede degradarlas y no se ha medido el impacto.
- Generacion de codigo y edicion de codigo: el conjunto de calibracion dedica un 55% del presupuesto a codigo y edicion, por lo que la cuantizacion esta optimizada para este dominio.
- Tool calling y function calling: el 20% del calibrado son trazas de llamadas a herramientas, lo que orienta los pesos hacia este tipo de uso.
- Razonamiento multi-paso y agentes: el 8% del calibrado son datos de razonamiento; el modelo base esta disenado para flujos agenticos.
- Vision: el modelo base incluye torre de vision, pero en este repositorio la torre no esta cuantizada ni incluida; solo se sirve tras fusionar con el checkpoint GPTQ correspondiente.
- Capacidades multilingues: no documentadas en la model card; la calibracion cubre ingles y portugues de Brasil, sin datos sobre otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el calibrado esta dominado por trazas de codigo y tool calls, por lo que el modelo cuantizado es adecuado para asistentes que editan repositorios y ejecutan herramientas en pipelines de CI/CD, siempre que se valide la calidad tras el ensamblado.
- Autocompletado y edicion de codigo en IDE: el 55% del calibrado corresponde a codigo y edicion, lo que reduce el error de reconstruccion en las capas que procesan este tipo de trafico.
- Orquestacion de llamadas a funciones: el 20% del calibrado son tool calls, lo que hace al modelo util para enrutar peticiones a APIs externas en un backend de agentes.
- Razonamiento asistido con contexto de codigo: el 8% de datos de razonamiento permite abordar tareas de depuracion y explicacion de errores en bases de codigo.
- Despliegue en infraestructura con VRAM limitada: al reducir los expertos a INT4 (unos 18 GB para los 40 ficheros), el checkpoint fusionado puede servirse en GPUs de 40-80 GB, frente a los requisitos en BF16 del modelo base.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts de calibracion, cuantizacion, checkpointing y ensamblado en reproduce/, utiles para reproducir el proceso o adaptarlo a otros conjuntos de calibracion.
- Servicio multilingue limitado a ingles y portugues de Brasil: son los unicos idiomas representados en el calibrado, por lo que el uso en otros idiomas requiere validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks downstream en la informacion disponible. El autor lo indica explicitamente: las unicas metricas son la perdida de reconstruccion por bloque (MSE entre la salida del bloque cuantizado y la del bloque en BF16 sobre el conjunto de calibracion). El mejor valor alcanzado esta entre el 30% y el 81% del valor inicial (mediana 60%), y la perdida crece con la profundidad: desde 5,227e-07 en el bloque 0 hasta 1,008e-01 (valor truncado en la informacion disponible) en el bloque 39.

| Metrica | Valor |
|---|---|
| Perdida de reconstruccion, bloque 0 (mejor) | 5,227e-07 |
| Perdida de reconstruccion, bloque 39 (mejor) | 1,008e-01 (dato truncado) |
| Rango de mejora best/initial | 0,30 a 0,81 (mediana 0,60) |
| Evaluacion downstream | no ejecutada |

## Requisitos de hardware

- VRAM estimada para inferencia: los expertos cuantizados ocupan unos 18 GB; el checkpoint fusionado completo incluye ademas atencion, Gated DeltaNet, expertos compartidos, routers, hiperconexiones, tabla PLE, capa MTP y torre de vision en BF16, por lo que el requisito total es notablemente superior y no esta cuantificado en la informacion disponible.
- GPU recomendadas: A100 de 40 GB (la usada para la cuantizacion) y H100; no se documentan pruebas en otras GPU.
- GPU de consumo: no disponible; el modelo base de 35.000 millones de parametros con componentes en BF16 probablemente no cabe en GPUs de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: el formato auto_round:auto_gptq es compatible con cargadores GPTQ v1; se requiere fusionar previamente los expertos mediante reproduce/assemble_unit.py. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AutoRound-W4G32 (este) | 35B totales, ~3B activos | no disponible | INT4 W4A16, grupo 32, solo expertos | apache-2.0 | Hugging Face, requiere ensamblado |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | BF16 | apache-2.0 | Hugging Face |
| Checkpoint GPTQ INT4 de Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | INT4 GPTQ | no disponible | usado como referencia en la calibracion |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- No es un checkpoint autonomo: solo contiene los expertos enrutados; sin fusion con un GPTQ del mismo modelo no puede servirse.
- Sin evaluacion downstream: no hay evidencia de calidad en tareas reales; las metricas publicadas miden reconstruccion de bloques, no capacidad.
- Componentes no cuantizados: atencion, Gated DeltaNet, expertos compartidos, routers, hiperconexiones, tabla PLE, capa MTP, torre de vision y cabezas quedan en BF16, lo que limita el ahorro de memoria y el rendimiento real.
- Los tensores MTP de experts-layer-00.safetensors se empaquetaron por round-to-nearest sin ajuste y el ensamblador los descarta; no deben usarse directamente.
- Las escalas tienen signo: las comprobaciones que asuman scales > 0 rechazan tensores validos; debe comprobarse scales != 0.
- Sesgos conocidos: no documentados; el calibrado esta sesgado hacia codigo y tool calls, lo que puede degradar el rendimiento en otros dominios.
- Riesgo de alucinacion: no evaluado; la cuantizacion INT4 puede incrementarlo respecto al modelo base.
- Idiomas: solo ingles y portugues de Brasil estan representados en el calibrado; el resto no esta validado.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y los componentes derivados deben cumplir sus propias condiciones.
- El repositorio ocupa 454,3 GB, muy por encima de los 18 GB de expertos, lo que complica su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
