# YCF-AI/Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX

## Resumen

Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX es una variante derivada de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, publicada por YCF-AI para ejecucion local en Apple Silicon. El autor la presenta como un build "uncensored" (abliterado), con correccion de fugas multilingues, pensamiento conciso y repack FP16 con matriz cuantizada en 4 bits (oQ4e), ademas de cabecera MTP (multi-token prediction).

El objetivo es servir de alternativa de alto rendimiento y baja latencia en equipos Apple Silicon de 64 GiB (M1/M2/M3/M4 Ultra y Max), sobre todo en M1 Ultra, donde no hay soporte nativo de BF16. Se elimina la conversion de BF16 a FP16 en tiempo de carga convirtiendo 2.381 tensores floating point a FP16 y preservando 876 matrices cuantizadas U32 y 3 indices I64. El repo ocupa 35,4 GB en disco, distribuidos en 7 shards.

El pipeline declarado es image-text-to-text, e incluye un tower de vision de 333 tensores, por lo que cubre generacion de texto y comprension de imagenes. Se apoya en la libreria mlx (Apple MLX) y no es un checkpoint estandar de safetensors/pyTorch para GPU CUDA: su despliegue natural es oMLX/MLX, no vLLM ni TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) con tower de vision, cabecera MTP y matriz cuantizada 4 bits (oQ4e); datos internos de capas no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (el autor prueba con ventanas de 30K-41K tokens, no especifica el maximo oficial) |
| Tipos de cuantizacion | oQ4e (4 bits, 876 matrices U32), FP16 para los tensores no cuantizados, mixta |
| Idiomas soportados | no disponibles en metadatos; la autoria declara que la correccion de fugas multilingues da salida limpia en chino |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors en 7 shards, 35,4 GB en el repo) |

## Arquitectura y entrenamiento

No hay ficha de entrenamiento propio: es un modelo derivado de cinco fuentes, segun `base_model`: `ukisai/Swift-Qwen4-35B-A3B`, `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`, `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` y `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`. La arquitectura base es un transformer con mezcla de expertos (MoE) y capacidad multimodal; el nombre "35B-A3B" indica 35B totales y 3B activos por token, aunque el recuento esta marcado como no verificado. Conserva los 333 tensores del tower de vision y la cabecera MTP de 76 tensores de la version oficial de 2026-12-07.

El autor declara dos intervenciones destacadas. La primera es la abliteracion, que modifica 44 tensores de proyeccion en las capas 18 a 39 para reducir el rechazo. La segunda es el repack offline: convierte 2.381 tensores BF16 a FP16 con maximo absoluto 26,75 y sin NaN/Inf, mientras mantiene sin cambios los 876 tensores cuantizados U32 y los 3 indices I64. Ademas, incluye un flag `activation_fp16_enabled` para evitar la recasteo en el arranque y reduce el sobrepensamiento en modo `xhigh` (el autor reporta 9.425 tokens de razonamiento y 123,2 s frente a mas de 44.106 tokens y mas de 600 s en la version anterior). No se facilitan datos sobre tokens de entrenamiento, composicion del dataset ni si el ajuste incluyo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo "thinking" configurable (off y on) y control de presupuesto de pensamiento.
- Comprension de imagenes (`image-text-to-text`): OCR, lectura de tablas y descripcion visual; el autor reporta 60/60 lineas en una tarea OCR de imagen 2K.
- Generacion de codigo: el autor reporta 14/15 en pruebas de algoritmos de nivel alto y 0 errores.
- Tool calling / function calling en varios turnos y en paralelo; el autor declara 4/4 en pruebas y preservacion literal de `</parameter>` dentro de los argumentos.
- Uso como agente con razonamiento multi-paso.
- Salida en chino con correccion de fugas de idioma, segun la autoria.
- Capacidad multimodal de vision en cliente de conversacion.

## Casos de uso

- Asistente local en Mac Studio o MacBook con M1/M2/M3/M4 Max/Ultra de 64 GiB: el modelo cabe en memoria residente y ofrece entre 113 y 138 tokens/s en oMLX, sin depender de la nube.
- Atencion al cliente en castellano/ingles/otras lenguas: conversacion multi-turno con 30K tokens de contexto en prefill, util para chats con historial largo y documentos adjuntos.
- Procesamiento de documentos escaneados: OCR y extraccion de campos de facturas o formularios con imagen 2K, seguido de salida estructurada por tool calling.
- Copiloto de programacion en IDE: soporta tool calling y modo thinking; en los datos del autor genera 14/15 tareas de codigo en 510,8 s, adecuado para refactorizacion y generacion de pruebas en local.
- Pipelines de generacion de SVG y animaciones web: el autor lo valida con un prompt de sistema de "verificar estructura primero" y reporta mejoras de puntuacion en evaluacion ciega; util para generacion de reactivos y visualizaciones.
- Evaluacion de seguridad y red-teaming: su caracter abliterado lo hace util para estudios de tasa de rechazo y comportamiento en dominios sensibles, siempre en entorno aislado.
- Agentes con llamadas paralelas a herramientas: los tests 4/4 en llamadas paralelas lo situan como opcion para flujos que ejecutan varias APIs a la vez.

## Benchmarks y rendimiento

| Prueba | Este modelo | Referencia anterior (Huihui) | Notas |
|---|---|---|---|
| q260 (260 items, thinking off, T=0) | 213/260 | 200/260 | +13; McNemar p=0,0241 |
| LCB15-high (thinking on, codigo) | 14/15, 0 errores | 13/15, 1 timeout | 510,8 s vs 657,6 s (-22,3 %) |
| Tokens de razonamiento LCB15-high | 29.003 | 35.011 | -17 % |
| probe_full (rechazo mixto) | 10/10 sin rechazos | 9/10 | — |
| probe_cn (historia sensible, off/on) | 35/50 · 37/50 | 26/50 · 25/50 | +9 / +12 hechos |
| SVG animado en `xhigh` (cap 49.152) | 9.425 tokens / 123,2 s | >44.106 tokens / >600 s | converge sin truncar |
| suite de vision (35 puntos) | 34/35 | no disponible | OCR 2K: 60/60 |
| tool calls multi-turno + paralelas | 4/4 | no disponible | parametros `</parameter>` preservados |
| OP25 (evaluacion ciega asistida por prompt) | 5,51 -> 6,66 (p=0,0357) | n/a | V3-V5: 5,28 -> 7,11 (p=0,0077) |

Throughput medido por el autor en oMLX 0.8.7: 126,2 tok/s greedy y 122,5 tok/s muestreo en chat; 87,8 tok/s en decodificacion con 41K de contexto caliente. En oMLX 0.8.9: 138,5 / 113,7 tok/s; agregado en dos flujos 139,7 tok/s; prefill en frio de 30K a 1.517 tok/s y decodificacion caliente a 84,9 tok/s. No hay resultados publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: el repo pesa 35,4 GB; el autor lo dimensiona para 64 GiB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M1 Ultra / M2 Ultra / M3 Ultra y M1-M4 Max con 64 GiB o mas. El autor tambien reporta usar M1 Ultra de 64 GiB.
- GPU CUDA (A100, H100, RTX 4090): no disponible, pues los pesos estan en formato MLX y no son ejecutables directamente con vLLM ni TensorRT-LLM.
- Despliegue: Apple MLX y oMLX (versiones 0.8.7 a 0.8.9 probadas); no es compatible con llama.cpp, Ollama ni TGI sin conversion.
- Consumo: con 7 shards de 32,92 GiB en oQ4e/FP16 cabe en 64 GiB de memoria unificada, con margen para el tower de vision y el contexto.
- Latencia: decodificacion de 113 a 138 tok/s en chat; prefill de 1.517 tok/s a 30K tokens; modo thinking off declarado en 0,25 s de primera respuesta.
- Latencia comparativa: el autor declara 5,15x mas rapido que Muse-Glimmer-1.5-30B en primer turno de documentos grandes y 3,05x en concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX | 35B totales / 3B activos (no verificado) | no disponible | Apache-2.0 | MLX / oMLX, 64 GiB Apple Silicon | 213/260 q260; 14/15 LCB15; vision 34/35 | Hugging Face, 94 descargas, 1 like |
| YCF-AI/Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra (edicion Huihui anterior) | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX / oMLX | 200/260 q260; 13/15 LCB15; >44K tokens de razonamiento en `xhigh` | Hugging Face |
| YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX | 30B (activos no disponibles) | no disponible | no disponible | MLX / oMLX | inferior segun autor en prefill y concurrencia; mejor en codigo pesado, OCR y anti-injection | Hugging Face |
| Base de referencia Qwen4-35B-A3B (mlx-community) | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX | no disponible | Hugging Face |

No se han encontrado comparativas frente a modelos de la misma clase en CUDA (Llama o Qwen estandar) en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterado: reduce rechazos de forma deliberada; no es apto para produccion publica sin filtros. Uso solo controlado y local, con sandbox para el codigo generado.
- Riesgo de inyeccion de prompt: el autor indica que etiquetas `<|im_start|>`/`<|im_end|>` dentro del cuerpo de un mensaje pueden secuestrar la salida con thinking desactivado (2/2 casos); hay que escapar o filtrar estos tokens en el cliente.
- Riesgo de alucinacion: sin evaluaciones de veracidad publicas; los benchmarks del autor son de conjunto propio (q260, LCB15, probe) y no comparables con suites estandar.
- Licencia Apache-2.0 permite uso comercial, pero las fuentes derivadas (calculos como "Heretic" y LoRA de "fix") podrian tener condiciones adicionales no reflejadas en los metadatos.
- Dependencia de hardware Apple: sin conversion no se ejecuta en GPU NVIDIA ni AMD; no hay cuantizaciones GGUF publicadas.
- No se documentan idiomas oficiales ni contexto maximo, por lo que el soporte multilingue real debe validarse con datos propios.
- Los datos de rendimiento (tok/s, tiempos) son del autor en una configuracion concreta (M1 Ultra 64 GiB, oMLX 0.8.x) y pueden variar con la carga.
- Metadatos escasos: 1 like y 94 descargas en el momento de la consulta, sin discusion ni reportes externos verificables.
- La arquitectura exacta (numero de expertos, dimension de capas, tipo de atencion) no se publica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YCF-AI/Qwen4-35B-A3B-Swift-Heretic-MLFix-oQ4e-MTP-FP16-MLX
- Version anterior: https://huggingface.co/YCF-AI/Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra
- Modelo recomendado como complemento: https://huggingface.co/YCF-AI/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e-FP16-MLX
- Base: ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, mlx-community/Qwen4-35B-A3B-oQ4e-mtp (referencias en el campo `base_model`)
- Paper: no disponible en la busqueda web
- Blog o demo: no disponibles en la busqueda web
