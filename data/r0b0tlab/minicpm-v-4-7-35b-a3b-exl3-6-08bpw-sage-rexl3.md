# r0b0tlab/MiniCPM-V-4.7-35B-A3B-EXL3-6.08bpw-SAGE-REXL3

## Resumen

MiniCPM-V-4.7-35B-A3B EXL3 6.08 bpw (SAGE-REXL3) es una cuantizacion en formato EXL3 del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario r0b0tlab. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos cuantizados destinado a servirse con el runtime REXL3 sobre una unica NVIDIA DGX Spark (GB10). El modelo base es un MLLM de arquitectura MoE desarrollado por OpenBMB, con backbone de lenguaje derivado de Qwen3.6 y codificador visual SigLIP2, orientado a tareas image-text-to-text.

La relevancia de esta publicacion es practica: demuestra que un MoE multimodal de 35B parametros nominales puede comprimirse a 6,08 bits por peso (28,3 GB en cuatro shards safetensors) y ejecutarse en hardware de escritorio de gama alta con una ventana de contexto de 262.144 tokens, decodificacion especulativa y cache de prefijo. La cuantizacion preserva atencion, proyecciones gated-delta-net y expertos compartidos en 8 bits, mientras que los expertos enrutados y la cabeza de salida quedan en 6 bits.

El pack incluye metadatos de evaluacion medidos por el autor (KL respecto al modelo bf16, velocidad de decodificacion y prefill, y varios benchmarks Q200), lo que permite evaluar la perdida de calidad introducida por la cuantizacion antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone de lenguaje Qwen3.6 + vision encoder SigLIP2), formato de pesos EXL3 (trellis) |
| Parametros totales | 14.140.174.768 (segun cabeceras safetensors del pack); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens (ventana configurada en el serving REXL3) |
| Tipos de cuantizacion | EXL3 trellis a 6,08 bits por peso global: expertos enrutados 6 bit, atencion / gated-delta-net / expertos compartidos 8 bit, cabeza de salida 6 bit; embeddings, vision tower, merger, projector, normas, router y gates pequenos en bf16/fp16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 28,3 GB), formato EXL3; requiere runtime REXL3/ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7-35B-A3B es un MLLM con mezcla de expertos (MoE) en su tronco de lenguaje, segun indica la model card, derivado de Qwen3.6, y con un codificador visual SigLIP2. La model card menciona proyecciones de tipo gated-delta-net, lo que apunta a componentes de atencion lineal o hibridos dentro del decoder. Esta publicacion concreta no entrena ni afina pesos: unicamente cuantiza las capas lineales del decoder al formato EXL3 trellis y reempaqueta los shards. Los tensores no cuantizados (embeddings de tokens, torre de vision, merger y projector, normas, router y proyecciones gate pequenas) se copian del modelo fuente en bf16 o fp16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de openbmb/MiniCPM-V-4.7-35B-A3B, no incluida en la informacion proporcionada. La innovacion tecnica de este pack es la cuantizacion selectiva por tipo de capa y el uso de decodificacion especulativa mediante un draft EXL3 de 6,00 bpw (r0b0tlab/MiniCPM-V-4.7-35B-A3B-DSpark-EXL3-6.00bpw), que acelera la generacion sin alterar las respuestas (68/68 comprobaciones de exactitud superadas).

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 262.144 tokens.
- Comprension de imagen y texto (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y razonamiento sobre imagenes.
- Razonamiento con modo thinking activable (los benchmarks Q200 se ejecutaron con thinking on y presupuesto de 8.192 tokens).
- Generacion de codigo: 100% en humaneval (40/40) en la evaluacion Q200 del autor.
- Matematicas: 93,75% en gsm8k (75/80) en la misma evaluacion.
- Seguimiento de instrucciones: 90% en ifeval (36/40).
- Tool calling / function calling: evaluado con BFCL v4 multi_turn_base hard20, con 65% (13/20).
- Soporte de decodificacion especulativa y cache de prefijo en el runtime REXL3.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del repositorio.

## Casos de uso

- Asistente documental con imagenes: el modelo puede procesar capturas, diagramas o paginas escaneadas junto a texto largo gracias a la ventana de 262.144 tokens, util para auditoria de contratos o revision de informes con anexos visuales.
- Generacion de codigo en pipelines: su 100% en humaneval y el soporte de tool calling permiten integrarlo en asistentes de IDE o revision automatica de parches, siempre con validacion humana.
- Razonamiento matematico asistido: el 93,75% en gsm8k lo hace adecuado para tutoria o verificacion de calculos en flujos educativos y financieros de baja criticidad.
- Agente multi-paso con herramientas: el 65% en BFCL v4 hard20 indica que puede encadenar llamadas a funciones en escenarios moderadamente complejos, por ejemplo automatizacion de back-office con APIs internas.
- Servicio conversacional de atencion al cliente en ingles o chino: la ventana larga y la cache de prefijo reducen el coste de conversaciones multi-turno con historial extenso.
- Despliegue en hardware unico de gama alta: pensado para una DGX Spark (GB10), permite montar un servidor multimodal de 4 slots sin cluster, con 111-112 tok/s de decodificacion y 1.855-2.673 tok/s de prefill.
- Prototipado de agentes visuales: la torre de vision sin cuantizar y el formato EXL3 facilitan experimentar con entrada de imagen en entornos de investigacion con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

| Metrica | Valor | Metodo |
|---|---|---|
| KL respecto al bf16 | 0,00521 (p50 0,00252, p99 0,0456) | 16 filas de texto de 2.048 tokens (32.768 posiciones), top-64 + cola, fp64 |
| Acuerdo top-1 con bf16 | 95,71% | mismas filas |
| Decodificacion, un stream | 111,5-112,1 tok/s | mediana de 5 muestras greedy de 256 tokens, 3 ejecuciones |
| Prefill | 2.656-2.673 tok/s a 131K; 1.855-1.859 tok/s a 260K | prompt frio de cada longitud, 3 ejecuciones |
| Exactitud del runtime | 68/68 comprobaciones | respuestas con draft iguales a seriales (24 casos), prefill troceado (5 casos hasta 261.260 tokens), cache de prefijo (83, 0 fallos) |
| Q200 gsm8k | 93,75% (75/80) | thinking on, temperatura 0, presupuesto 8.192 tokens |
| Q200 humaneval | 100% (40/40) | mismo run |
| Q200 ifeval | 90% (36/40) | mismo run |
| Q200 hard_reasoning | 100% (20/20) | revisor independiente |
| Q200 BFCL v4 multi_turn_base hard20 | 65% (13/20) | grader BFCL |

No se han publicado comparaciones directas con otros modelos en la informacion disponible; los datos anteriores son mediciones del autor del pack frente al modelo bf16 de referencia.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 28,3 GB en disco; en inferencia se suma el espacio de cache KV para 262.144 tokens y 4 slots, por lo que se recomienda al menos 64-128 GB de memoria unificada o VRAM.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware de referencia medido; tambien cabria en A100 80 GB o H100 si el runtime REXL3 soporta esas plataformas.
- Consumer GPU: no cabe en RTX 4090 (24 GB) con contexto completo; con ventanas reducidas y un solo slot podria intentarse, pero no hay datos publicados.
- Opciones de despliegue: runtime REXL3 (commit f813f75a, version 0.1.3) con soporte de MiniCPM-V 4.7, decodificacion especulativa y cache de prefijo. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111,5-112,1 tok/s de decodificacion en un stream y 2.656-2.673 tok/s de prefill a 131K tokens en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (EXL3 6,08 bpw) | 14.140.174.768 en safetensors; base 35B-A3B | 262.144 tokens | apache-2.0 | safetensors EXL3 | Hugging Face, 24 descargas |
| openbmb/MiniCPM-V-4.7-35B-A3B (bf16) | 35B-A3B | no disponible | apache-2.0 | safetensors | Hugging Face |
| r0b0tlab/MiniCPM-V-4.7-35B-A3B-DSpark-EXL3-6.00bpw | 35B-A3B | no disponible | apache-2.0 (presumible) | safetensors EXL3 | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de otros modelos multimodales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida: KL de 0,00521 respecto a bf16 y 95,71% de acuerdo top-1, con cola p99 de 0,0456 que puede afectar a tareas sensibles.
- La medicion de KL no incluye entradas de imagen; solo se indica que las comprobaciones de vision del gate pasaron.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion inherente a los MLLM, agravado en modo thinking con presupuestos largos; requiere verificacion en produccion.
- El 65% en BFCL v4 hard20 limita su uso como agente autonomo en flujos de herramientas complejos.
- Dependencia de un runtime especifico (REXL3/ExLlamaV3); no hay soporte documentado en vLLM, llama.cpp u Ollama, lo que reduce portabilidad.
- El modelo base se denomina 35B-A3B pero el recuento real de safetensors es de 14.140.174.768 parametros; conviene verificar la discrepancia antes de dimensionar hardware.
- Licencia apache-2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y la atribucion a OpenBMB y a turboderp (ExLlamaV3, MIT).
- Repositorio con 0 likes y 24 descargas: poca validacion comunitaria; el fingerprint sha256 del pack permite verificar integridad.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/MiniCPM-V-4.7-35B-A3B-EXL3-6.08bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Draft de decodificacion especulativa: https://huggingface.co/r0b0tlab/MiniCPM-V-4.7-35B-A3B-DSpark-EXL3-6.00bpw
- Runtime REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
- Paper MiniCPM-V: https://arxiv.org/abs/2408.01800
