# qwegnai/Qwen4-35B-A3B-QAT-DSpine-QWP_4

## Resumen

Qwen4-35B-A3B-QAT-DSpine-QWP_4 es un paquete de pesos de tipo drafter (modelo borrador para decodificacion especulativa) publicado por el usuario qwegnai, derivado de incoai/Qwen4-35B-A3B-DFlash2 y disenado especificamente para el motor de inferencia Qwegn sobre Apple Silicon (M1-M6). No es un modelo generativo autonomo completo, sino el componente que acelera la decodificacion del modelo objetivo Qwen4-35B-A3B-QAT-QWP_4 (un MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun el nombre del paquete) mediante bloques especulativos de 8 tokens verificados contra el modelo objetivo.

El drafter emplea una arquitectura DSpine de 5 capas con 537,8 millones de parametros, un puente de codigo de prefijo seleccionado de rango 256 y una tabla de refinamiento exacto contra el lm_head del modelo objetivo. Su relevancia practica reside en que la verificacion exacta garantiza cero deriva distribucional (0,0000 nats de KLD frente a decodificacion serial) mientras reporta hasta 360,4 tok/s en decodificacion especulativa predecible en un Apple M5 Max, un 2,86x sobre la decodificacion serial del mismo entorno.

El paquete ocupa 397,86 MiB en formato propietario QWP1 (model.qwp), no es compatible con safetensors, GGUF ni MLX, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpine, drafter causal de bloques especulativos de 5 capas (hidden 2048, intermediate 6144 SiLU, 16 cabezas Q / 2 KV GQA, head_dim 128, ventana deslizante 2048, rope_theta 10.000.000, block_size 8, conv_kernel_size 2, conv_group_size 16) |
| Parametros totales | 537.830.912 (537,8 M), incluyendo draft_lm_head.weight de [98304, 2048] |
| Parametros activos | no disponible (no es MoE; es un drafter denso de 5 capas) |
| Longitud de contexto | no disponible como valor propio del drafter; el entorno de evaluacion reportado usa 73.728 tokens de contexto del modelo objetivo |
| Tipos de cuantizacion | SHVQ4_G32 (37 tensores, 85,20% de los parametros, 458.227.712 parametros) y BF16 (50 tensores, 14,80%, 79.603.200 parametros); media de 6,21 bits/parametro |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | QWP1 (contenedor model.qwp, 87 tensores, 397,86 MiB); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DSpine de 5 capas causales que genera bloques de 8 tokens candidatos (block_size = 8, draft_block_causal = true) que despues verifica el modelo objetivo. Combina un puente de codigo de prefijo seleccionado de baja dimension (code_size = 256, rank = 256) con una tabla de refinamiento en dos pasadas condicionada por emisor contra el lm_head exacto del objetivo (16 x 16 por slot de borrador, head_topk = 16). Incluye ademas un draft_lm_head.weight de 98.304 filas en SHVQ4_G32 ordenado por frecuencia, con una cobertura del 99,86% de tokens BPE y una reduccion del 50% de trafico DRAM en la primera pasada de la cabeza.

Los puntos de extraccion de caracteristicas del modelo objetivo son las capas 19, 23, 27, 31 y 35 (target_layer_ids), con hc_tap_reduction = "next_attn_hc" y token de mascara 248077. El entrenamiento se realizo con Qwegn-Gym sobre el drafter base incoai/Qwen4-35B-A3B-DFlash2, mediante un puente de homotopia con inicializacion a cero (zero-init homotopy bridge) y alineado con QAT (quantization-aware training) para los objetivos Qwen4-35B-A3B-QAT-QWP_4 y QAT-QWP-Mixed. No se dispone de datos sobre el numero de tokens de entrenamiento ni de la composicion del dataset.

## Capacidades

- Generacion de borradores especulativos para decodificacion acelerada del modelo objetivo Qwen4-35B-A3B-QAT-QWP_4 y QAT-QWP-Mixed, con seleccion automatica por el motor Qwegn cuando se activa --mtp-backend dspine.
- Verificacion sin perdida de distribucion: paridad top-1 del 100,0% y KLD media de 0,0000 nats frente a decodificacion serial d=0 en modo greedy.
- Rechazo muestreado en dispositivo (Leviathan-Chen modificado) para T > 0, lo que permite aceleracion tambien en generacion estocastica (161,82 tok/s a T=1.0 reportados).
- Soporte de contextos largos en el entorno de evaluacion: 73.728 tokens con kv=q4 y lsa=auto, con 332,7 tok/s a 64K y tau = 7,11.
- Capacidades heredadas del modelo objetivo en las pruebas de protocolo: disciplina de esquema JSON (6/6), seleccion y argumentos de herramientas (18/18), y recuperacion de passkey de 3 agujas a 16K (3/3).
- No es un modelo autonomo: no genera texto por si solo ni tiene capacidades de vision, audio o tool calling propias; estas dependen del modelo objetivo que acompana.

## Casos de uso

- Aceleracion de inferencia local en Mac con Apple Silicon: el paquete se carga nativamente en Qwegn sobre M1-M6 y reduce la latencia de decodificacion del modelo objetivo, pasando de 126,2 tok/s seriales a 360,4 tok/s en decodificacion predecible en un M5 Max.
- Servidores de chat con contexto largo: en el escenario de Repository Cortex Server con prompts de 46,3K y 53,7K tokens se reportan 188,35 y 159,95 tok/s respectivamente, lo que lo hace adecuado para asistentes sobre repositorios o documentos extensos en local.
- Generacion de codigo en pipelines interactivos: con 189,55 tok/s en C++20 greedy (tau = 2,76) y 222,38 tok/s en JSON greedy (tau = 3,71), es util en asistentes de edicion de codigo que necesitan respuestas estructuradas de baja latencia.
- Razonamiento matematico asistido: 286,04 tok/s en modo greedy de matematicas (tau = 5,32), adecuado para tutoria o resolucion de problemas paso a paso con verificacion exacta.
- Despliegue en produccion con garantias de fidelidad: al verificar cada bloque contra el modelo objetivo, se puede usar en entornos donde la salida debe ser identica a la decodificacion serial (paridad top-1 del 100% y 212/212 aserciones MUST superadas en la suite de protocolo).
- Evaluacion comparativa de motores de inferencia: el paquete sirve como referencia reproducible para medir el impacto de la decodificacion especulativa (comparativas frente a QAT-DFlash2 con incrementos del 10,4% al 22,2% segun escenario).

## Benchmarks y rendimiento

Los datos disponibles son mediciones de throughput del entorno Qwegn en Apple M5 Max (llmprobe v0.6.18, maxResident, 73.728 de contexto, kv=q4, lsa=auto), no benchmarks academicos estandar.

| Escenario | DSpine-QWP_4 | Referencia QAT-DFlash2 | Mejora |
|---|---|---|---|
| Decodificacion especulativa predecible | 360,4 tok/s (2,86x serial 126,2) | 300,4 tok/s | +20,0% |
| Decodificacion forzada de 192 tokens (mediana) | 195,9 tok/s | 177,4 tok/s | +10,4% |
| Decodificacion novel de 512 tokens | 212,0 tok/s | no disponible | +22,2% |
| Decodificacion predecible a 64K | 332,7 tok/s (tau = 7,11) | no disponible | +17,3% |
| Matematicas greedy | 286,04 tok/s (tau = 5,32) | no disponible | no disponible |
| JSON greedy | 222,38 tok/s (tau = 3,71) | 197,8 tok/s | +12,4% |
| C++20 greedy | 189,55 tok/s (tau = 2,76) | no disponible | no disponible |
| Prosa greedy | 163,69 tok/s (tau = 2,24) | no disponible | no disponible |
| Estocastico GPU T=1.0 | 161,82 tok/s | no disponible | no disponible |
| Prompt 46,3K (Cortex Server Turn-1) | 188,35 tok/s | no disponible | no disponible |
| Prompt 53,7K (Cortex Server Turn-2) | 159,95 tok/s | no disponible | no disponible |

Fidelidad reportada: KLD media 0,0000 nats y maxima 0,000 nats frente a serial d=0; paridad top-1 del 100,0% (3/3 rutas greedy identicas bit a bit); 212/212 aserciones MUST, 36/36 de capacidad, 9/9 de QA multi-knob en QWServer y 3/3 de recuperacion de passkey a 16K. En la exportacion BF16 a SHVQ4_G32, el tronco del drafter (36 tensores, 256,9 M de parametros) presenta coseno de 0,999962 y SQNR de 41,20 dB.

## Requisitos de hardware

- VRAM/almacenamiento: el paquete ocupa 397,86 MiB (417.183.227 bytes), lo que permite cargarlo junto al modelo objetivo en equipos con memoria unificada.
- GPU recomendadas: Apple Silicon M1-M6 con Metal 4; el rendimiento reportado se midio en un Apple M5 Max.
- No hay datos de despliegue en GPU NVIDIA ni en consumer GPU x86; el formato QWP1 y la libreria qwegn son especificos de Apple Silicon.
- Opciones de despliegue: motor Qwegn (activando --mtp-backend dspine), con carga nativa en Mac; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 126,2 tok/s seriales y 360,4 tok/s con DSpine en decodificacion predecible; 161,82 tok/s en modo estocastico T=1.0; cero asignaciones en estado estacionario segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-DSpine-QWP_4 (este) | 537,8 M (drafter) | no disponible (entorno de 73.728) | 360,4 tok/s predecible en M5 Max | apache-2.0 | Qwegn / Apple Silicon |
| Qwen4-35B-A3B-QAT-DFlash2 | no disponible | no disponible | 300,4 tok/s predecible | no disponible | Qwegn / Apple Silicon |
| incoai/Qwen4-35B-A3B-DFlash2 (base del drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros drafters comparables fuera del ecosistema Qwegn.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter emparejado con Qwen4-35B-A3B-QAT-QWP_4 o QAT-QWP-Mixed dentro del motor Qwegn.
- Formato propietario QWP1: no se puede cargar en safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama.
- Dependencia de plataforma: disenado para Apple Silicon M1-M6 con Metal 4; no hay soporte documentado para GPU NVIDIA o x86.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion SHVQ4_G32 introduce una perdida medida de coseno de 0,999962 y SQNR de 41,20 dB en el tronco, aunque la verificacion contra el objetivo mantiene la fidelidad de la salida final.
- Riesgo de alucinacion: no evaluado de forma independiente en la informacion disponible; las garantias de fidelidad se refieren a la coincidencia con el modelo objetivo, no a la veracidad del contenido.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema muy nicho (libreria qwegn) y sin validacion externa conocida.
- Los resultados de rendimiento proceden de mediciones del propio autor en un unico entorno (M5 Max); no hay replicacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-DSpine-QWP_4
- Modelo base del drafter: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo objetivo principal: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Modelo objetivo alternativo: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
