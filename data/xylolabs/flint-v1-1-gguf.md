# Xylolabs/flint-v1.1-GGUF

## Resumen

Flint v1.1 GGUF es la distribucion cuantizada en formato GGUF del modelo RecursiveSI/flint-v1.1, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por RecursiveSI y orientado especificamente a agentes de programacion. El modelo base cuenta con 39.785.287.456 parametros totales (unos 39,8 mil millones) y aproximadamente 2,5 mil millones de parametros activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamano equivalente. Esta version GGUF la publica Xylolabs para su uso con llama.cpp en entornos locales y de servidor.

El modelo esta disenado para investigar bases de codigo, corregir errores, implementar funcionalidades y escribir pruebas. Soporta entrada y salida de texto, razonamiento y uso de herramientas multi-turno, y segun la model card del autor mejora la generalizacion entre distintos arneses de agentes (harnesses) de programacion respecto a la version anterior. La relevancia actual reside en que ofrece capacidades de agente de codigo con un coste de activacion bajo y en un formato que cabe en GPUs de consumo mediante cuantizaciones agresivas.

Esta ficha describe principalmente la distribucion GGUF: ocho cuantizaciones (de Q2_K a Q8_0) mas un fichero imatrix, con tamanos que van de 14,650 GB a 42,350 GB. La licencia es Apache 2.0 tanto para el modelo base como para la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 39.785.287.456 (39,8 mil millones) |
| Parametros activos | Aproximadamente 2,5 mil millones por token |
| Longitud de contexto | 32.768 tokens (32K) segun los ejemplos de ejecucion de la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (mas fichero imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en BF16 (safetensors) |

## Arquitectura y entrenamiento

Flint v1.1 es un modelo de mezcla de expertos con 39,8 mil millones de parametros totales y unos 2,5 mil millones activos por token. La model card del autor no detalla el numero de expertos, el numero de capas ni el esquema de enrutamiento, por lo que esos datos no estan disponibles. El modelo base se publica en BF16 junto con configuracion, tokenizador, plantilla de chat y un kit de servicio para SGLang. No se especifica en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable en esta distribucion es el proceso de cuantizacion con imatrix (matriz de importancia) para llama.cpp, que busca preservar la precision bajo cuantizaciones de 4 bits. La model card advierte de que el suelo de divergencia KL frente al BF16 de llama.cpp es alto porque pequenas diferencias numericas cambian a que expertos enrutan algunos tokens, un comportamiento tipico de los modelos MoE cuantizados. Se requieren llama.cpp v0.9.0 o superior.

## Capacidades

- Generacion de texto y razonamiento: el modelo soporta modo de razonamiento segun la model card del autor.
- Programacion y agentes de codigo: disenado para explorar bases de codigo, corregir errores, implementar funcionalidades y escribir pruebas.
- Uso de herramientas multi-turno (tool calling): soportado de forma nativa, con mejoras declaradas en la reduccion de errores de llamada a herramientas.
- Generalizacion entre arneses: probado en Pi, Mini-SWE-Agent (incluido con argumentos de herramienta renombrados), Claude Code, Cline y Codex.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; la model card solo menciona entrada y salida de texto.
- Plantilla de chat compatible con Jinja (flag `--jinja` en llama.cpp).

## Casos de uso

- Agente de correccion de errores en repositorios: el modelo puede recibir el contexto de un repositorio y una descripcion de fallo, navegar por los ficheros con herramientas y proponer un parche. Su ventana de 32K tokens permite incluir varios ficheros relevantes y el historial de la conversacion.
- Implementacion de funcionalidades guiada por issues: integrado en un arnes tipo SWE-agent, el modelo lee la issue, localiza los puntos de cambio y genera el codigo y las pruebas asociadas, con soporte de tool calling para ejecutar comandos y tests.
- Generacion de pruebas automatizadas: dado un modulo, el modelo puede escribir pruebas unitarias y ejecutarlas mediante herramientas, iterando sobre los fallos dentro de la misma sesion.
- Asistente de terminal y CLI: con llama.cpp y el flag `--jinja`, puede desplegarse como asistente local que ejecuta comandos, interpreta la salida y encadena pasos multi-turno.
- Revision de codigo en pipelines de CI: el modelo puede analizar diffs y dejar comentarios estructurados sobre riesgos, errores y pruebas faltantes, aprovechando su bajo coste de activacion (2,5B activos) para ejecutarse en hardware modesto.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q2_K (14,650 GB) y Q4_K_M (24,167 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB y 32 GB respectivamente, util para desarrollo sin conexion o con requisitos de privacidad.
- Busqueda y sintesis sobre codigo (WideSearch): el modelo obtuvo 66,6% de Item F1 en WideSearch segun el autor, lo que lo hace apto para tareas de localizacion de informacion en grandes bases de codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo base (temperatura 1.0, top-p 0.95, top-k 20; pass@1 medio sobre 5 intentos salvo indicacion):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas (filtrado, pass@0.75) | 66,8% |
| WideSearch (Item F1) | 66,6% |
| IFEval | 96,2% |

Precision de las cuantizaciones GGUF frente al BF16 de llama.cpp (acuerdo top-1 y divergencia KL):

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

El autor declara ademas que, en seis arneses de agentes de codigo (200 tareas cada uno, un intento), el modelo mantiene tasas de resolucion del 91,0% al 93,5% con errores de llamada a herramienta no ejecutables iguales o inferiores al 0,4%. No se proporcionan comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 14,650 GB (Q2_K) y 42,350 GB (Q8_0) solo para los pesos; hay que anadir la memoria para el contexto (32K tokens) y el estado de inferencia.
- GPU recomendadas segun el autor:
  - RTX 4090 / RTX 3090 (24 GB): Q2_K con contexto de 32K.
  - RTX 5090 (32 GB): Q4_K_M con contexto de 32K.
  - RTX 6000 Ada o 2 x 24 GB: Q6_K con contexto de 32K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: si, con Q2_K en 24 GB y Q4_K_M en 32 GB; las cuantizaciones mayores requieren 48 GB o mas.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 y 512 GB) pueden ejecutar Q8_0.
- Opciones de despliegue: llama.cpp v0.9.0 o superior (comando de ejemplo `llama-cli -hf Xylolabs/flint-v1.1-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`); el modelo base incluye un kit de servicio para SGLang. No se mencionan otros runtimes en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. A continuacion se resumen los datos conocidos del propio modelo para facilitar la comparacion futura:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint v1.1 (esta ficha) | 39,8B | ~2,5B | 32K | Apache 2.0 | GGUF, BF16 |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje, puede generar codigo o explicaciones plausibles pero incorrectas; en tareas de agente conviene validar los parches con tests automatizados.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados; la model card solo menciona texto sin detallar cobertura linguistica.
- Contexto limitado a 32K tokens segun los ejemplos del autor; no se documenta soporte de contexto extendido.
- Cuantizacion agresiva: Q2_K presenta un acuerdo top-1 de solo 45,20% en WikiText-2 y 25,90% en held-out, con divergencia KL alta; no es recomendable para produccion. Q3_K_M e IQ4_XS mejoran pero siguen por debajo del 70% en held-out. Para uso serio se recomienda Q5_K_M o superior.
- Sensibilidad de los modelos MoE a la cuantizacion: el autor advierte de que pequenas diferencias numericas alteran el enrutamiento de expertos, lo que explica el alto suelo de KL.
- Requiere llama.cpp v0.9.0 o superior; versiones anteriores pueden no cargar correctamente el modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio por si incluye atribuciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organizacion en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local (GitHub): https://github.com/recursive-oss/rec
- Documentacion: https://docs.recursive.com/getting-started
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp v0.9.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.9.0
