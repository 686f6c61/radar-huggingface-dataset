# Xylolabs/flint-v1.1-GGUF

## Resumen

Flint v1.1 GGUF es la distribucion cuantizada en formato GGUF del modelo Recursive Flint 1.1, un transformer decoder-only de tipo mixture-of-experts (MoE) desarrollado por Recursive y empaquetado por Xylolabs para su uso con llama.cpp. El modelo cuenta con 39.785.287.456 parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que permite ejecutar un modelo de casi 40.000 millones de parametros en GPUs de consumo mediante cuantizacion agresiva.

El modelo esta especializado en agentes de codigo: investigacion de bases de codigo, correccion de errores, implementacion de funcionalidades y escritura de tests, con soporte de razonamiento y uso de herramientas multi-turno. La version 1.1 mejora la generalizacion entre distintos harnesses de agentes (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex) y reduce los errores de llamada a herramientas a valores iguales o inferiores al 0,4%.

La relevancia de esta ficha radica en que el repositorio proporciona cuantizaciones con metricas de fidelidad detalladas (divergencia KL y acuerdo top-1 frente a BF16), algo poco habitual, junto con una matriz de requisitos de memoria que permite elegir el nivel de cuantizacion segun la VRAM disponible. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts (49 capas: 2 densas y 47 MoE) |
| Parametros totales | 39.785.287.456 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token, incluyendo la cabeza de salida |
| Longitud de contexto | 262.144 tokens documentados (prompt y salida); las recetas de hardware del repo indican 32K en las configuraciones mostradas |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 con configuracion, tokenizer, plantilla de chat y kit de servicio SGLang |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer decoder-only con atencion hibrida: 35 capas con atencion de ventana deslizante de 513 tokens (el token actual mas 512 precedentes) y 14 capas de atencion completa. Emplea 32 cabezas de consulta y 4 cabezas clave/valor con dimension de cabeza de 128, normalizacion QK RMSNorm por cabeza y sumideros de atencion (attention sinks) aprendidos por cabeza. La codificacion posicional es RoPE en las capas de ventana deslizante, mientras que las capas de atencion completa no llevan codificacion posicional. Cada capa MoE dispone de 256 expertos enrutados, con 6 seleccionados por token, mas un experto compartido siempre activo. El vocabulario es de 150.144 tokens y la fecha de corte de conocimiento declarada es junio de 2026.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta una innovacion relevante en el plano de la cuantizacion: la robustez frente a 4 bits, con una caida de solo 1,2 puntos en tasa de resolucion bajo cuantizacion NVFP4 simulada en BF16 (92,0% a 90,8%), frente a 3,4 puntos en la version anterior Flint (81,6% a 78,2%). La cuantizacion GGUF se ha realizado con una matriz de importancia (`flint-v1.1.imatrix`, 450,767 MB) y el repositorio incluye graficas de divergencia KL media y acuerdo top-1 frente a BF16.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) y uso de herramientas multi-turno.
- Especializacion en agentes de codigo: investigacion de repositorios, localizacion y correccion de bugs, implementacion de funcionalidades y escritura de tests.
- Llamada a funciones y herramientas con baja tasa de errores en harnesses de agentes (igual o inferior al 0,4% en Pi, Mini-SWE-Agent, Claude Code, Cline y Codex).
- Razonamiento multi-paso y ejecucion de tareas agenticas de varios turnos.
- Capacidad multilingue: no disponible en la informacion proporcionada (los idiomas no estan declarados en los metadatos del Hub).
- Entrada y salida exclusivamente de texto (sin vision ni audio).
- Compatible con endpoints y con llama.cpp v0.9.0 o superior mediante la bandera `--jinja` para la plantilla de chat.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana documentados, lo que permite mantener historiales extensos de incidencias y documentacion de producto en la misma sesion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para proponer parches, ejecutar pruebas y corregir fallos de forma iterativa, con una tasa de errores de llamada a herramientas inferior al 0,4%.
- Agentes de correccion de bugs sobre repositorios: su especializacion en SWE-bench (76,6% en Verified y 91,5% en Pro v2) lo hace adecuado para tareas de localizacion y resolucion de incidencias en bases de codigo reales.
- Automatizacion de tareas de terminal: con un 64,5% en Terminal-Bench 2.1, puede operar como agente que ejecuta comandos, interpreta salidas y encadena acciones en entornos de shell.
- Asistentes de escritura de tests: el modelo puede generar y ampliar suites de pruebas a partir de especificaciones o del codigo existente, aprovechando su capacidad de razonamiento multi-paso.
- Busqueda y sintesis de informacion con herramientas: su rendimiento en WideSearch (66,6% de Item F1) y MCP-Atlas (66,8% filtrado) permite construir agentes que combinan busqueda web y servidores MCP para responder consultas tecnicas.
- Evaluacion de instrucciones y control de formato: con un 96,2% en IFEval, es adecuado para tareas que exigen cumplimiento estricto de instrucciones y formatos de salida.
- Despliegue en entornos con VRAM limitada: las cuantizaciones Q2_K (14,650 GB) y Q4_K_M (24,167 GB) permiten ejecutar el modelo en GPUs de 24 GB y 32 GB respectivamente, con 32K de contexto.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (temperatura 1.0, top-p 0.95, top-k 20; Terminal-Bench 2.1 con Terminus 2; SWE-bench con mini-swe-agent; pass@1 medio sobre 5 intentos salvo indicacion):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas (filtrado, 407/500) | 66,8% (pass@0.75) |
| WideSearch | 66,6% (Item F1) |
| IFEval | 96,2% |
| Tasa de resolucion en 6 harnesses de codigo (200 tareas cada uno) | 91,0%–93,5% |
| Errores de llamada a herramientas no ejecutables | Igual o inferior al 0,4% |

Metricas de fidelidad de las cuantizaciones GGUF frente a BF16 de llama.cpp:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 14,650 GB | 2,715807 | 45,20% | 2,745751 | 49,03% | 4,443271 | 25,90% |
| Q3_K_M | 19,100 GB | 1,049115 | 68,20% | 0,844621 | 75,93% | 0,943493 | 70,16% |
| IQ4_XS | 21,325 GB | 0,891303 | 69,93% | 0,706253 | 76,29% | 0,848865 | 70,01% |
| Q4_K_S | 22,688 GB | 0,753238 | 74,93% | 0,619480 | 79,66% | 0,705433 | 76,00% |
| Q4_K_M | 24,167 GB | 0,712905 | 75,63% | 0,571636 | 80,91% | 0,648530 | 77,75% |
| Q5_K_M | 28,314 GB | 0,477939 | 81,15% | 0,378760 | 85,23% | 0,435723 | 83,23% |
| Q6_K | 32,721 GB | 0,384132 | 83,73% | 0,286282 | 87,09% | 0,372698 | 85,42% |
| Q8_0 | 42,350 GB | 0,267400 | 87,51% | 0,212938 | 89,90% | 0,280755 | 88,14% |

El autor advierte de que el suelo de divergencia KL frente al BF16 de llama.cpp es alto porque pequenas diferencias numericas cambian el enrutamiento de expertos en algunos tokens.

## Requisitos de hardware

- VRAM estimada para inferencia, segun la tabla del autor: 24 GB para Q2_K (14,650 GB) con 32K de contexto; 32 GB para Q4_K_M (24,167 GB) con 32K; 48 GB para Q6_K (32,721 GB) con 32K; 80 GB para Q8_0 (42,350 GB) con 32K.
- GPU recomendadas: las cuantizaciones Q4_K_M en adelante encajan en GPUs de 32 GB como A100 40GB o RTX 5090; Q6_K y Q8_0 requieren GPUs de 48 GB o 80 GB (A100 80GB, H100). Q2_K y Q3_K_M permiten uso en GPUs de 24 GB como RTX 4090.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q2_K y, con margen ajustado, Q3_K_M (19,100 GB); en GPUs de 32 GB (RTX 5090, si se dispone de ella) con Q4_K_M.
- Opciones de despliegue: llama.cpp v0.9.0 o superior (comando de ejemplo: `llama-cli -hf Xylolabs/flint-v1.1-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`); el modelo base incluye un kit de servicio SGLang para BF16; no se indica soporte explicito de vLLM, Ollama o TGI en la informacion disponible, aunque el formato GGUF es compatible con Ollama y llama.cpp.
- Latencia y throughput estimados: no disponible. El modelo es MoE con aproximadamente 2,5B de parametros activos, lo que reduce el coste computacional por token, pero no se han publicado cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa no puede elaborarse con rigor. A modo de referencia estructural, el propio modelo se compara consigo mismo en su version anterior (Flint): la tasa de resolucion media en los seis harnesses de codigo pasa de 81,6% a 92,0% en BF16, y la caida por cuantizacion a 4 bits se reduce de 3,4 a 1,2 puntos. Para alternativas de la misma categoria (MoE de ~40B especializados en codigo), no hay datos disponibles en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta sesgos especificos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de alucinacion; en tareas de codigo el riesgo se manifiesta como APIs o funciones inexistentes, aunque el modelo esta optimizado para uso con herramientas.
- Limitaciones de contexto: aunque se documentan 262.144 tokens, las recetas de hardware del repositorio muestran 32K de contexto en todas las configuraciones, lo que sugiere que el contexto efectivo en despliegue practico puede ser menor por restricciones de memoria KV.
- Limitaciones de idioma: los idiomas soportados no estan declarados; el modelo esta orientado a codigo y texto en ingles presumiblemente, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; el repositorio incluye ficheros LICENSE y NOTICE que deben conservarse.
- Caveat de cuantizacion: el autor advierte de que el suelo de divergencia KL frente a BF16 es alto por el enrutamiento de expertos; Q2_K muestra un acuerdo top-1 de solo 25,90% en held-out, por lo que no es recomendable para tareas sensibles a la precision.
- Caveat de produccion: las metricas de SWE-bench y Terminal-Bench se han obtenido con harnesses concretos (mini-swe-agent, Terminus 2) y pass@1 sobre 5 intentos; el rendimiento puede variar con otros agentes o prompts.
- El repositorio ocupa 205,8 GB en total, lo que exige planificar el almacenamiento antes de descargar todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Xylolabs/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organizacion RecursiveSI en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Release de llama.cpp v0.9.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.9.0
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
