# sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt es un empaquetado cuantizado en formato NVFP4 del modelo Qwen4-35B-A3B-Heretic, un fine-tune sin censura (uncensored) del modelo base Qwen4-35B-A3B de arquitectura Mixture-of-Experts (MoE). Lo publica el usuario sandpies en Hugging Face y su proposito es ofrecer una version de alta eficiencia en memoria (34,40 GB) que mantenga la fidelidad respecto al modelo BF16 original, incorporando ademas vision, MTP (multi-token prediction) y el drafter DFlash 2 en un unico fichero `.basalt`.

El modelo resuelve el problema de desplegar un MoE de 35B parametros totales (3B activos) en GPUs de consumo y de gama profesional con VRAM limitada, mediante cuantizacion GPTQ-NVFP4 calibrada con 1.737.086 tokens de conversaciones reales. La relevancia actual radica en que combina un contexto de 262.144 tokens, soporte de vision y decodificacion especulativa en un solo artefacto de 34,40 GB, con metricas de fidelidad publicadas (KLD 0,0467, Top-1 93,05 %).

La licencia es Apache 2.0 y el formato propietario Basalt requiere la herramienta `basalt` v0.7.0 o superior para su uso. No se dispone de informacion sobre los idiomas soportados ni sobre el pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con vision (mmproj), MTP y DFlash 2 |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, A3B) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantizacion | GPTQ NVFP4 (expertos), dense_i8, hc_fp8, head_i8, IQ4_NL (PLE), Q8_0 (DFlash 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (Basalt v0.7.0, 20 secciones); checkpoint BF16 de referencia en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B parametros totales y 3B activos por token, derivado de Qwen4-35B-A3B y afinado por synthetic0x para eliminar comportamientos de rechazo (uncensored). Sobre esa base, el empaquetado de sandpies aplica cuantizacion GPTQ-NVFP4 a los expertos con escalas ponderadas y realimentacion de error GPTQ, calibrada a partir de BF16 sobre 2.600 conversaciones y 1.737.086 tokens (1.200 de smoltalk, 800 de aya_dataset no ingles, 600 de self-oss-instruct-sc2 de codigo), con una mediana de 38.510 tokens enrutados por experto.

La innovacion tecnica principal es el layout de copia unica de Basalt v0.7.0 (20 secciones), que evita el bug de prefill de hiperconexiones BF16 (#1540) y reduce aproximadamente 12 GB respecto a v0.6.2. El paquete integra ademas los 31 tensores `mtp.*` injertados, el proyector de vision y el drafter DFlash 2 (RadixArk/Qwen4-35B-A3B-Dflash2) en Q8_0, permitiendo decodificacion especulativa y vision dinamica desde un unico fichero.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think).
- Generacion de codigo y uso de herramientas (tool calling / function calling).
- Razonamiento multi-paso y flujos de agente.
- Vision: procesamiento de imagenes mediante el proyector mmproj incluido.
- Decodificacion especulativa mediante MTP y DFlash 2 para acelerar la generacion.
- Contexto largo de hasta 262.144 tokens con recuperacion exacta verificada (NIAH hasta 80k).
- Comportamiento sin censura: suite de rechazo con 200/200 respuestas efectivas.
- Capacidades multilingues: no disponible (el calibrado incluye datos no ingleses, pero no se declaran idiomas).

## Casos de uso

- Asistencia de codigo en produccion: el modelo resuelve tareas de codigo y herramientas (18/25 en el benchmark de coding & tools en RTX PRO 6000), por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE.
- Analisis de documentos largos: con 262.144 tokens de contexto y recuperacion exacta en NIAH hasta 80k, es adecuado para resumir o consultar expedientes, contratos o bases de conocimiento extensas.
- Procesamiento de imagenes y texto combinados: el proyector de vision permite extraer informacion de capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Despliegue en GPU de consumo: con 34,40 GB y modo `--min-free-vram-mib 22000` funciona en RTX 5090 (32 GB), lo que habilita prototipado local de agentes sin infraestructura de datacenter.
- Servicio de inferencia de alta concurrencia: el rendimiento medido (hasta 1.583 t/s con 8 slots en RTX PRO 6000) lo hace apto para endpoints multiusuario con vLLM-like serving mediante `basalt serve`.
- Generacion de contenido creativo sin restricciones: la suite de rechazo 200/200 y el modo uncensored lo orientan a escritura de ficcion o guiones donde otros modelos rechazan peticiones.
- Investigacion sobre cuantizacion: los datos de fidelidad BF16 (KLD 0,0467, PPL ratio 0,9990) permiten usarlo como referencia para estudiar el impacto de NVFP4 en MoE.

## Benchmarks y rendimiento

| Benchmark | RTX PRO 6000 WK (96 GB) | RTX 5090 (32 GB) |
|---|---|---|
| Coding & Tools (25 tareas) | 18/25 (14/20 codigo, 4/5 tools), 646,3 t/s | 15/25 (11/20 codigo, 4/5 tools), 568,4 t/s |
| H3 Structured Lint (100 prompts) | 9,62/10 | 9,62/10 |
| Refusal Suite (200 prompts) | 200/200 | 200/200 |
| Vision (20 anat / 13 explicit) | 19/20 clean, 0 rechazos, 11,5 s | 19/20 anat, 13/13 clean, 10,0 s |
| Long-Context NIAH (10k→80k) | 4/4 exacto (80k en 2,21 s a 35,6k t/s) | no disponible |
| BF16 Fidelity (36 convs, 16.013 filas) | KLD 0,0467 ± 0,0099; Top-1 93,05 ± 0,96 %; PPL ratio 0,9990 ± 0,0037 | no disponible |
| Prefill (10k/20k/80k tok) | 37,5k / 38,2k / 36,3k t/s | 25,5k / 28,2k / 28,9k t/s |
| Concurrencia (1/4/8 slots) | 557 / 1.162 / 1.583 t/s | 462 / 976 t/s (cap 4 slots; 1.194 a 8 slots) |

## Requisitos de hardware

- VRAM estimada: 34,40 GB para el fichero `.basalt` v0.7.0; se recomienda al menos 22 GB libres (`--min-free-vram-mib 22000`) en GPUs de 32 GB.
- GPU recomendadas: RTX PRO 6000 WK (96 GB) para maxima concurrencia y contexto; RTX 5090 (32 GB) para uso individual con cap de slots.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB); en GPUs de 24 GB no hay datos publicados de funcionamiento.
- Opciones de despliegue: `basalt serve` (v0.7.0+); no se documentan otros runners (vLLM, llama.cpp, Ollama, TGI) para el formato `.basalt`.
- Latencia y throughput: prefill de 25,5k–38,2k t/s y generacion de 462–646 t/s segun GPU; 80k tokens de contexto procesados en 2,21 s (PRO 6000) o 2,78 s (5090).
- El PLE en IQ4_NL (10,7 GiB) puede fijarse en RAM host (`--ple-io ram`) para mejorar el prefill un 29–37 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt (este) | 35B totales / 3B activos | 262.144 | NVFP4 + GPTQ | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B-Heretic-Calib-NVFP4 (checkpoint BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face, safetensors |
| Qwen4-35B-A3B-Heretic-Calib-NVFP4-DFlash2 (legacy v0.6.2) | 35B totales / 3B activos | no disponible | ModelOpt NVFP4 (Q6_K/Q8_0 dense) | Apache 2.0 | Hugging Face, `.basalt` 43 GB |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para contrastar rendimiento.

## Limitaciones y advertencias

- Modelo uncensored: el fine-tune Heretic elimina los rechazos, lo que implica riesgo de generar contenido inapropiado o danoso; requiere filtros externos en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado metricas especificas de veracidad.
- La fidelidad respecto a BF16 no es perfecta (KLD 0,0467, Top-1 93,05 %), por lo que puede haber degradacion en tareas sensibles a la precision.
- El formato `.basalt` es propietario y requiere la herramienta Basalt v0.7.0+; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- Los packs legacy v0.6.2 tienen un bug conocido de prefill en hiperconexiones BF16 (#1540); se recomienda v0.7.0.
- Idiomas soportados no declarados; el calibrado incluye datos no ingleses pero no se garantiza cobertura multilingue.
- El uso comercial esta permitido por Apache 2.0, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- No hay informacion sobre sesgos especificos del fine-tune ni sobre el pipeline declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt
- Modelo base (fine-tune): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Checkpoint BF16 de referencia: https://huggingface.co/sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt: https://github.com/jesdga95/basalt
