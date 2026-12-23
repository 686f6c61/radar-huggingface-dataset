# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. El modelo base pertenece a la familia Nemotron de NVIDIA y emplea la arquitectura `nemotron_h`, un diseno hibrido orientado a generacion de texto y conversacion con un total de 30B parametros y 3B parametros activos (nomenclatura A3B, tipica de un Mixture of Experts disperso).

La relevancia de esta ficha radica en que permite ejecutar el modelo en Apple Silicon mediante la libreria MLX, con cuantizacion afin de 8 bits (grupo g=64, normas, escalas y sesgos en BF16). Segun la model card, el checkpoint de 8 bits ocupa 34,98 GB y mantiene una divergencia KL media de 0,004752 frente a la referencia BF16 en WikiText-2, con un 97,17% de acuerdo top-1.

El repositorio tiene 35,0 GB, 372 descargas y 0 likes en el momento de la consulta. Se distribuye bajo licencia "other" y no declara idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, segun el tag del modelo) |
| Parametros totales | 30B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no verificado) |
| Longitud de contexto | Hasta 32K en Mac con 64 GB o mas de memoria unificada; 8K en Mac de 48 GB |
| Tipos de cuantizacion | MLX 8-bit (afin, grupo g=64, normas/escalas/sesgos en BF16); existe variante MLX 4-bit (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, con arquitectura identificada como `nemotron_h`. La nomenclatura 30B-A3B indica un modelo de tipo Mixture of Experts con aproximadamente 30.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponderian a la ficha del modelo base de NVIDIA.

La innovacion tecnica especifica de este repositorio es la cuantizacion: pesos en 8 bits con cuantizacion afin y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar precision. El autor reporta evaluacion de divergencia KL frente a la referencia BF16 en WikiText-2 y en prosa reservada. Ademas, la model card menciona soporte de decodificacion especulativa MTP en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true` en la configuracion del modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: no se documentan capacidades especificas en la model card de esta cuantizacion; dependen del modelo base Nemotron 3.5.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los metadatos no declaran idiomas.
- Decodificacion especulativa MTP mediante `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx_lm.generate`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 64 GB o mas de memoria unificada, sin depender de la nube.
- Generacion de texto en portatiles Apple: con 48 GB de memoria unificada y contexto de 8K, es viable para tareas de redaccion, resumen y reescritura en local.
- Prototipado de aplicaciones LLM en Apple Silicon: permite desarrollar y depurar pipelines con `mlx_lm` antes de desplegar el modelo BF16 en infraestructura GPU.
- Evaluacion de cuantizacion: util como referencia practica para medir el impacto de 8 bits frente a BF16 (KL de 0,004752 y 97,17% top-1 en WikiText-2) en tareas propias.
- Despliegue con servidor local `omlx serve`: permite exponer el modelo como servicio en una Mac Studio y consumirlo desde aplicaciones internas.
- Aceleracion con decodificacion especulativa MTP: en flujos interactivos donde la latencia por token es critica, la decodificacion especulativa de `oMLX` puede reducir el tiempo de generacion.
- Comparativa de variantes de cuantizacion: el par 8-bit (34,98 GB) y 4-bit OBS (20,29 GB) del mismo autor permite elegir el equilibrio entre calidad y huella de memoria segun el hardware disponible.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin g=64, BF16 normas/escalas/sesgos) | 34,98 GB | 0,004752 | 97,17% | 0,005568 | 97,06% |
| Xylolabs MLX 4-bit (OBS) | 20,29 GB | 0,019470 | 94,25% | 0,019010 | 94,65% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a `BENCHMARKS.md` del repositorio para la comparativa completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,98 GB de pesos en 8 bits, mas overhead de contexto y KV cache. La model card indica 48 GB para contexto de 8K y 64 GB o mas para 32K.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB, 64 GB, 128 GB o 256 GB (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra).
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 48 GB de memoria unificada; no esta pensado para GPU NVIDIA consumer, ya que el formato es MLX.
- Opciones de despliegue: `mlx_lm.generate` y `omlx serve` (con soporte de decodificacion especulativa MTP en `oMLX >= 0.8.6rc1`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 30B totales / 3B activos (no verificado) | 8K-32K segun memoria | MLX 8-bit, safetensors | other | KL 0,004752 en WikiText-2 |
| Xylolabs MLX 4-bit (OBS) | 30B totales / 3B activos (no verificado) | No especificado | MLX 4-bit, safetensors | other | 20,29 GB; KL 0,019470 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos (no verificado) | No disponible | BF16, safetensors | No disponible | Referencia de precision completa |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una divergencia KL de 0,004752 y un 97,17% de acuerdo top-1 frente a BF16; en tareas sensibles a la precision puede haber degradacion.
- El modelo esta empaquetado en formato MLX y solo es ejecutable en Apple Silicon; no es directamente utilizable en GPU NVIDIA o AMD sin conversion.
- La licencia es "other": es necesario revisar los terminos exactos del modelo base de NVIDIA antes de cualquier uso comercial.
- No se declaran idiomas soportados; el rendimiento multilingue no esta verificado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- Los recuentos de parametros (30B totales, 3B activos) proceden de la nomenclatura del modelo base y no estan verificados en este repositorio.
- El contexto maximo practico depende de la memoria unificada disponible: 8K en equipos de 48 GB y 32K en equipos de 64 GB o mas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
