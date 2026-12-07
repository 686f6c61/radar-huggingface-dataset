# vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw

## Resumen

MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw es una cuantización de tipo EXL3/REXL3 del modelo `openbmb/MiniCPM5-15B-A2.5B`, publicada por el usuario vcruz305. El modelo base es un transformer MoE disperso de la familia MiniCPM5, desarrollado por OpenBMB (ModelBest), pensado para agentes que se ejecutan en dispositivo (movil y PC). La cuantización reduce los pesos a 2,86 bits por peso mediante un metodo propietario llamado SAGE, no publicado, y empaqueta todo el modelo en un unico shard de 5,58 GiB.

La relevancia de este artefacto es practica: permite ejecutar un MoE de 15.000 millones de parametros totales (2.500 millones activos) con 512K tokens de contexto nativo en GPUs de consumo de 8 a 16 GB, algo imposible con los pesos en BF16. El modelo base esta disenado para cargas de agente y codigo, y esta disponible bajo licencia Apache 2.0.

Conviene subrayar que la model card reproduce la informacion del checkpoint original, y que las metricas de calidad reportadas por el autor de la cuantizacion miden fidelidad respecto al modelo fuente, no rendimiento absoluto. La cuantizacion introduce una perdida medible pero acotada: 92,87 % de acuerdo top-1 y divergencia KL media de 0,0341.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `MiniCPM5MoEForCausalLM` (MoE disperso, 28 capas: 1 densa + 27 sparse; 160 expertos enrutados top-16 + 1 experto compartido; GQA con puertas) |
| Parametros totales | 15,0B (modelo base); 2.994.190.560 parametros en el safetensors de la cuantizacion |
| Parametros activos | 2,5B |
| Longitud de contexto | 524.288 tokens (512K nativo) |
| Tipos de cuantizacion | EXL3/REXL3 a 2,86 bpw (metodo SAGE, propietario); draft especulativo DSpark a 4,12 bpw y 3,17 bpw |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (`quant_method: "exl3"`), un unico shard |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas: una capa densa inicial y 27 capas sparse con 160 expertos enrutados (top-16 por token) mas un experto compartido. Usa atencion GQA con puertas (gated GQA) y esta implementado en la clase `MiniCPM5MoEForCausalLM`. El contexto nativo es de 512K tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

La cuantizacion aplica el metodo SAGE, descrito por el autor como un esquema de precision mixta para EXL3 cuyo funcionamiento no se ha publicado. Los tensores usan distintos valores de `K` de EXL3 y los kernels leen ese parametro desde cada tensor en el momento de la carga. El paquete incluye ademas un draft especulativo DSpark (5 capas) que habilita decodificacion especulativa; el autor reporta un acuerdo top-1 del 92,87 % y una KLD media de 0,0341 frente al checkpoint fuente, medidos con logits en float64 y vocabulario completo. La receta de servicio esta pensada para TabbyAPI sobre una RTX 4090 o una DGX Spark.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Capacidades de agente de trabajo y de agente de codigo, segun la model card del modelo base.
- Compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Ejecucion local en dispositivo (moviles y PC) con datos privados sin salir del equipo.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y sesiones multi-turno prolongadas.
- Soporte multilingue con enfasis en ingles y chino.
- Decodificacion especulativa mediante el draft DSpark opcional, que acelera la generacion.
- No se documentan en el material disponible capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente de codigo local: el modelo puede integrarse en arneses tipo Claude Code o Codex para tareas de edicion y refactorizacion sobre el repositorio del usuario, manteniendo el codigo en la maquina gracias a su ejecucion on-device.
- Asistente de escritorio con contexto largo: con 512K tokens de ventana se puede cargar documentacion tecnica extensa o un historial de conversacion muy largo sin truncar, algo util en estaciones de trabajo con 16 GB de VRAM.
- Despliegue en portatil con GPU de 8 GB: la cuantizacion de 5,58 GiB permite servir el modelo en GPUs consumer pequenas con contexto de unos 110K tokens sin draft especulativo, habilitando asistentes locales sin conexion.
- Servicio de atencion al cliente multilingue: el soporte de ingles, chino y otros idiomas permite atender usuarios en varios idiomas con un unico modelo y contexto suficiente para el historial de cada caso.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o bases de codigo que superan los 100K tokens, aprovechando la ventana de 512K en GPUs de 16 GB o mas.
- Prototipado e investigacion de cuantizacion: util como referencia para estudiar el impacto de EXL3 a 2,86 bpw en un MoE, comparando la fidelidad reportada (92,87 % top-1, KLD 0,0341) con otras precisiones.
- Inferencia de alto rendimiento en una sola GPU: con decodificacion especulativa DSpark y TabbyAPI sobre una RTX 4090 se puede montar un endpoint de generacion para equipos pequenos sin infraestructura de datacenter.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base. Solo se reportan metricas de fidelidad de la cuantizacion frente al checkpoint fuente:

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 (greedy) | 92,87 % |
| KLD media (forward KL) | 0,0341 |
| Bits por peso | 2,86 |
| Huella en dispositivo | 5.987.393.812 B (5,58 GiB / 5,99 GB) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 5,58 GiB en dispositivo, en un unico shard.
- Cache KV Q4 paginada: 8.064 B/token en las 28 capas; 9.504 B/token si se anade el draft especulativo de 5 capas (+0,30 GiB de pesos del draft).
- Scratch de runtime: aproximadamente 1,5 GiB adicionales.
- GPU de 8 GB: contexto maximo estimado de unos 110K tokens sin draft y unos 60K con draft; no cabe el contexto completo de 512K (requeriria 11,3-12,4 GiB).
- GPU de 12 GB: contexto completo de 262K con draft y hasta 512K sin draft; el contexto completo con Q4 KV ocupa unos 11,3-12,4 GiB.
- GPU de 16 GB: contexto completo de 512K tanto con como sin draft.
- GPU de 24 GB o mas (incluida una DGX Spark): 512K con KV en Q4, Q8 o BF16; el uso total estimado va de 11,3-12,4 GiB (Q4) a 21,1-24,1 GiB (BF16).
- GPUs recomendadas: RTX 4090, DGX Spark; el autor cita explicitamente estas dos para la receta de TabbyAPI.
- Opciones de despliegue: ExLlamaV3 (fork del autor en el commit `105936553aaa3d108fe144a3d4eea1e3286bb775`, que registra `MiniCPM5MoEForCausalLM`) y TabbyAPI. No se mencionan vLLM, llama.cpp ni Ollama para este formato EXL3.
- Latencia y throughput: no se proporcionan cifras de throughput para esta cuantizacion; la model card del modelo base cita 52 tokens/s en decodificacion sobre un iPhone 18 Pro Max, dato que corresponde al checkpoint original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SAGE REXL3 2,86 bpw) | 15,0B totales / 2,5B activos | 512K | EXL3 2,86 bpw, 5,58 GiB | Apache 2.0 | Hugging Face, requiere fork de ExLlamaV3 |
| openbmb/MiniCPM5-15B-A2.5B | 15,0B totales / 2,5B activos | 512K | BF16 (pesos originales) | Apache 2.0 | Hugging Face, demo online |
| Draft DSpark SAGE REXL3 | 5 capas (draft) | n/a | EXL3 4,12 / 3,17 bpw | Apache 2.0 | Hugging Face, companion del paquete |

No se dispone de datos de benchmarks para comparar el rendimiento frente a otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE es propietario y no esta publicado; no es posible auditar su comportamiento ni reproducir la receta.
- La perdida de fidelidad frente al modelo fuente es medible: 7,13 % de desacuerdo top-1 y KLD media de 0,0341. En tareas sensibles puede degradar la calidad respecto al checkpoint original.
- El formato EXL3 requiere un fork especifico de ExLlamaV3; no es compatible con vLLM, llama.cpp, Ollama ni TGI de serie, lo que limita las opciones de despliegue.
- El contexto completo de 512K no cabe en GPUs de 8 GB y exige al menos 16 GB para usarse con comodidad.
- Los idiomas documentados son ingles, chino y multilingue generico; no hay garantias explicitas de calidad en castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion en la informacion disponible.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos de forma rigurosa.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben consultarse en su model card original.
- El autor de la cuantizacion es un particular; no hay garantia de mantenimiento ni soporte a largo plazo.

## Enlaces

- Cuantizacion en Hugging Face: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Draft especulativo DSpark: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3
- Receta de servicio TabbyAPI: https://github.com/vcruz305/MiniCPM5-15B-SAGE-EXL3-recipe
- Fork de ExLlamaV3: https://github.com/vcruz305/exllamav3
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub de OpenBMB: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
