# raulwesche/Qwen4-35B-A3B-EXL3-2.56bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.56bpw es una cuantizacion EXL3 reproducible del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La ficha corresponde al trabajo de cuantizacion publicado por el usuario raulwesche, no al modelo original. El resultado es un checkpoint de 24,8 GB de repositorio que combina pesos EXL3 de 2,56 bits por peso efectivos (excluyendo `lm_head`) con una tabla Engram (PLE) cuantizada en trellis K=4 de 9,8 GB mapeada desde SSD, de modo que no consume VRAM.

La relevancia de esta ficha es practica: demuestra que un MoE de gran tamano puede ejecutarse en un Mac de 24 GB de RAM unificada (M4 base) o en una DGX Spark, con una huella activa de GPU de aproximadamente 13,2-14,5 GB. El autor verifica el modelo nativamente en Apple Silicon mediante el runtime `mlx-exl3` y en CUDA con ExLlamaV3 v1.7.2 o superior, e incluye una comparativa head-to-head frente a otras cuantizaciones del mismo modelo base.

El checkpoint se construyo el 12 de diciembre de 2026 sobre los pesos del 8 de diciembre de 2026 con la cabeza MTP corregida. La licencia heredada es Apache 2.0. No se dispone de informacion sobre idiomas soportados, arquitectura detallada del modelo base ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantizacion EXL3 con tabla Engram (PLE) en trellis K=4 |
| Parametros totales | 7.067.950.720 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B, no disponible el desglose oficial |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible en la model card; las pruebas del autor usan 131K tokens de contexto |
| Tipos de cuantizacion | EXL3: 2,5 bpw en expertos MoE enrutados (codebook `mul1`), 4,0 bpw en atencion/GDN/expertos compartidos, 6,0 bpw en `lm_head` y torre de vision, 4,0-6,0 bpw en el drafter MTP; tabla Engram en trellis K=4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria `exllamav3`); tabla `ngram_embedding.safetensors` con mmap K=4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) segun la etiqueta `qwen4_moe` del repositorio. La model card no detalla el numero de capas, dimension oculta, numero de expertos, atencion (incluye componentes GDN y expertos compartidos segun los bitrates asignados) ni el volumen o composicion de los datos de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineamiento. La cabeza MTP (multi-token prediction) esta presente y se usa como drafter para decodificacion especulativa.

La innovacion tecnica de esta ficha es la cuantizacion: EXL3 con codebook `mul1`, Hessians de afinidad MoE por experto (`-mae 0.01`), calibracion propia de 300 muestras x 2048 tokens (35 % codigo, 20 % tecnico, 20 % wiki, 12 % C4, 5 % multilingue, 8 % aleatorio) y una tabla Engram (PLE) de 160.003.584 x 128 cuantizada en trellis K=4 y mapeada desde SSD, que no ocupa VRAM. El comando de conversion es reproducible y se incluye en la model card. El autor reporta verificacion nativa en Apple Silicon con `mlx-exl3` y en CUDA con ExLlamaV3 v1.7.2+.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento con modo thinking activable; las pruebas del autor usan `Thinking ON (xhigh)`.
- Generacion de codigo, incluida la produccion de escenas Three.js procedurales en las pruebas publicadas.
- Capacidades de vision: el checkpoint incluye torre de vision (`model.visual.*`) cuantizada a 6,0 bpw, y las pruebas usan un describer visual externo para autoevaluacion.
- Decodificacion especulativa mediante la cabeza MTP (`--speculative mtp --draft-tokens 2` en `mlx-exl3`).
- Soporte de contexto largo en la practica: las pruebas se ejecutan con 131K tokens de contexto (la longitud oficial del modelo base no se detalla).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; las pruebas incluyen rondas de autoevaluacion (hasta 3) sobre el codigo generado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Desarrollo de escenas 3D procedurales: el autor valida el modelo generando escenas Three.js de 20 segundos (`lighthouse`, `venice`, `observatory`) con autoevaluacion visual; el checkpoint es adecuado porque mantiene calidad con 0 errores finales en las tres escenas a 13,2 GB de VRAM.
- Inferencia local en Apple Silicon de gama consumer: con ~13,2-14,5 GB de RAM de GPU activa cabe en Macs de 24 GB (M4 Mac mini base) y deja mas de 100 GB libres en un Mac Studio de 128 GB, lo que permite ejecutar un MoE grande sin GPU dedicada.
- Despliegue en estaciones compactas tipo DGX Spark (GB10): el autor construyo y verifico el checkpoint en una unica DGX Spark, por lo que es un caso realista para laboratorios con hardware de borde.
- Generacion de codigo con contexto largo: las pruebas usan 131K tokens de contexto y decenas de miles de tokens de salida por escena, adecuado para tareas de refactorizacion o generacion de proyectos completos con historial extenso.
- Prototipado de agentes con autoevaluacion: el modelo se uso con hasta 3 rondas de autoevaluacion contra un describer visual neutro, un patron aplicable a pipelines de agente que iteran sobre su propia salida.
- Experimentacion con cuantizacion extrema: el comando de conversion reproducible y la calibracion documentada permiten reproducir o adaptar la receta a otros modelos Qwen4, util para investigadores que estudian el impacto de 2,56 bpw en calidad.
- Servicio de inferencia local via `mlx-exl3 serve` o ExLlamaV3: util para entornos de desarrollo sin acceso a la nube que necesiten un endpoint compatible con text-generation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica una comparativa head-to-head en tareas de generacion de escenas Three.js frente a otras cuantizaciones del mismo modelo base, con `Thinking ON (xhigh)`, 131K de contexto, `temp=0.6`, `top_p=0.95`, `top_k=20`:

| Escena | Modelo | VRAM GPU | Primer intento (v0) | Build final |
|---|---|---|---|---|
| Lighthouse | Este quant (2,56 bpw) | 13,2 GB | 20,3K tok · 71,9 tok/s · 0 errores | 82,5K tok · 20,5 min · 0 errores |
| Lighthouse | Mia v1 (2,5 bpw) | 14,0 GB | 74,2K tok · 74,4 tok/s · 1 error | 204,3K tok · 49,5 min · 0 errores |
| Lighthouse | 4-bit oQ4e (oMLX) | 33,0 GB | 21,3K tok · 144,2 tok/s · 1 error | 90,3K tok · 10,3 min · 0 errores |
| Venice | Este quant (2,56 bpw) | 13,2 GB | 99,9K tok · 67,1 tok/s · 1 error | 165,6K tok · 41,9 min · 0 errores |
| Venice | Mia v1 (2,5 bpw) | 14,0 GB | 9,4K tok · 92,4 tok/s · 1 error | 111,3K tok · 26,7 min · 0 errores |
| Venice | 4-bit oQ4e (oMLX) | 33,0 GB | 54,3K tok · 132,9 tok/s · 0 errores | 161,2K tok · 19,3 min · 0 errores (camara recortada en t=10s) |
| Observatory | Este quant (2,56 bpw) | 13,2 GB | 80,3K tok · 70,8 tok/s · 1 error | 157,0K tok · 38,6 min · 0 errores |
| Observatory | Mia v1 (2,5 bpw) | 14,0 GB | 81,8K tok · 74,0 tok/s · 1 error | 229,1K tok · 58,1 min · 0 errores |
| Observatory | 4-bit oQ4e (oMLX) | 33,0 GB | 41,8K tok · 127,2 tok/s · 0 errores | 234,1K tok · 30,5 min · 0 errores (v2, r3 poco claros) |

Nota del autor: en prompts cortos `mlx-exl3` alcanza ~180-197 tok/s; en builds largas de 20K-100K tokens con thinking activo, el 4-bit `oMLX` mantiene mayor velocidad de decodificacion (127-144 tok/s frente a 67-92 tok/s) por el coste de atencion KV en contexto largo en `mlx-exl3`.

## Requisitos de hardware

- VRAM estimada: ~13,2-14,5 GB de RAM de GPU activa en Apple Silicon con `mlx-exl3`; los pesos GPU son 13,2 GB y la tabla Engram de 9,8 GB se mapea desde SSD sin ocupar VRAM.
- GPU recomendadas: NVIDIA DGX Spark (GB10) para construccion y ejecucion CUDA con ExLlamaV3 v1.7.2+; Apple Silicon M4 (Mac mini base de 24 GB) como minimo, Mac Studio M4 Max de 128 GB para margen amplio.
- Cabe en GPU consumer: si, en Macs de 24 GB de RAM unificada; no se documenta compatibilidad con GPUs consumer NVIDIA de 24 GB en la informacion.
- Opciones de despliegue: `mlx-exl3 serve` (Apple Silicon, con `--speculative mtp --draft-tokens 2`) y ExLlamaV3 v1.7.2+ (CUDA, con soporte nativo de mmap K=4 de `ngram_embedding.safetensors`).
- Latencia y throughput: ~180-197 tok/s en prompts cortos con `mlx-exl3`; 67-92 tok/s en generaciones largas con thinking activo; 127-144 tok/s con 4-bit `oMLX` en el mismo escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM GPU | Velocidad (larga, thinking ON) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este quant (Qwen4-35B-A3B EXL3 2,56 bpw) | 7,07B en safetensors (base 35B-A3B) | No disponible (pruebas a 131K) | 13,2 GB | 67-92 tok/s | Apache 2.0 | Hugging Face |
| Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw | Mismo base | No disponible | 14,0 GB | 74-92 tok/s | Apache 2.0 (heredada) | Hugging Face (repo de 55 GB) |
| 4-bit oQ4e (oMLX) | Mismo base | No disponible | 33,0 GB | 127-144 tok/s | No disponible | oMLX |

## Limitaciones y advertencias

- La cuantizacion a 2,56 bpw puede degradar la calidad frente al modelo base BF16; la model card no incluye evaluaciones estandar que cuantifiquen esa perdida.
- El autor reconoce que en contexto largo con thinking activo `mlx-exl3` es mas lento que la alternativa 4-bit `oMLX` (67-92 tok/s frente a 127-144 tok/s).
- La tabla Engram requiere mmap desde SSD; el rendimiento depende de la velocidad del almacenamiento y del soporte nativo de K=4 en el runtime (ExLlamaV3 v1.7.2+ o `mlx-exl3` con soporte trellis).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion especifico, idiomas soportados ni limitaciones de contexto oficiales del modelo base.
- El checkpoint depende de los pesos del 8 de diciembre de 2026 con cabeza MTP corregida; versiones anteriores del modelo base pueden no ser compatibles.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse en el repositorio original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- La comparativa publicada es una prueba cualitativa de generacion de escenas Three.js con un describer visual externo, no un benchmark estandar reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/raulwesche/Qwen4-35B-A3B-EXL3-2.56bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Runtime Apple Silicon `mlx-exl3`: https://github.com/Weschera/mlx-exl3
- Cuantizacion alternativa Mia-AiLab: https://huggingface.co/Mia-AiLab
