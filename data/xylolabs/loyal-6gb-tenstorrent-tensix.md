# Xylolabs/loyal-6gb-Tenstorrent-Tensix

## Resumen

Loyal 6GB es un modelo de lenguaje de 26,90B parametros con pesos ternarios (valores -1, 0 y +1) desarrollado por Loyal AI, derivado de Qwen 3.8 27B y pensado para ejecucion local en equipos personales. Su ventaja principal es el tamano: el checkpoint completo se distribuye como un unico GGUF de 6,16 GB, unas 8,7 veces menos que el mismo modelo en 16 bits (53,8 GB), lo que permite ejecutarlo en un portatil junto al resto de aplicaciones del usuario. Mantiene la ventana de contexto completa de 262K tokens, modo de razonamiento previo a la respuesta y llamadas a herramientas.

Esta ficha concreta corresponde a la exportacion de Xylolabs para aceleradores Tenstorrent Blackhole (arquitectura Tensix). Se trata de un reempaquetado de las 400 proyecciones lineales ternarias `TQ1_0` del checkpoint original a tensores de 2 bits `tq2` (`bfp2c`, tamano de grupo 256), con los vectores de signo `explicit-post` plegados fuera de linea en los trits y la rotacion de entrada compartida por bloque de 1024 aplicada en tiempo de ejecucion. El repositorio ocupa 8,9 GB e incluye embeddings y cabeza LM cuantizados a int8 por grupos, normas en BF16/FP32 y el estado del mecanismo Gated DeltaNet.

La relevancia de esta variante es que demuestra inferencia de un modelo ternario de 27B sobre hardware NPU no convencional (una sola chip Blackhole p300c con 32 GiB de DRAM), con paridad caractér a caractér frente a la ejecucion de referencia en llama.cpp sobre CPU/GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: Gated DeltaNet + GQA (heredada de Qwen 3.8 27B) |
| Parametros totales | 26,90B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | Ternaria (`TQ1_0` en el original, repaquetada a `tq2`/`bfp2c` de 2 bits con grupo 256); embeddings y LM head int8 por grupos (G=256); normas en BF16/FP32 |
| Idiomas soportados | no disponible (la verificacion de paridad incluye prompts en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de Transformers); el checkpoint base se publica como GGUF |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas Gated DeltaNet (una forma de atencion lineal con estado recurrente) con capas de atencion GQA clasica, heredada de Qwen 3.8 27B. La cuantizacion ternaria afecta a 400 proyecciones lineales: cada peso se almacena como -1, 0 o +1. En esta exportacion para Tensix, esas proyecciones se repaquetearon a tensores de 2 bits con formato de punto flotante de bloque `bfp2c` y tamano de grupo 256; los vectores de signo del esquema `explicit-post` del checkpoint original se plegaron de forma offline en los trits, y la rotacion de entrada compartida por bloque de 1024 se aplica en tiempo de ejecucion. El estado del GDN y las normas se mantienen en BF16/FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base indica que se trata del primer checkpoint y que el entrenamiento continua. La verificacion de fidelidad se realizo con decodificacion voraz (`temp=0`) sobre 9 prompts (ingles sin plantilla y con plantilla de chat, coreano, aritmetica, codigo, ciencia, logica e historia), obteniendo salidas identicas token a token entre las configuraciones `hifi2` trazada, `hifi4` trazada y `hifi4` eager, y coincidencia caractér a caractér con `loyal-6gb.gguf` en llama.cpp.

## Capacidades

- Generacion de texto con modo de razonamiento previo a la respuesta (etiquetas think).
- Llamada a herramientas y funciones, con formatos compatibles con el ecosistema Loyal; el modelo base reporta BFCL v3 y v4 como benchmarks principales.
- Ejecucion de tareas de multiples pasos y uso de memoria entre turnos (BFCL v4 incluye pruebas de multi-turno y memoria).
- Seguimiento de instrucciones, incluidas reglas nuevas no vistas en entrenamiento (IFBench).
- Capacidad multilingue parcial: la verificacion de paridad incluye prompts en coreano, aunque no se publica la lista completa de idiomas.
- Contexto largo de hasta 262K tokens, util para documentos extensos y conversaciones prolongadas.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Asistente personal local: el modelo cabe en 6,16 GB en formato GGUF y puede ejecutarse en un portatil junto a otras aplicaciones, manteniendo las conversaciones en la maquina del usuario sin enviar datos a la nube.
- Automatizacion de atencion al cliente con herramientas: con BFCL v4 de 75,0 y τ³-bench de 84,2, el modelo puede encadenar consultas a APIs internas, gestionar estado entre turnos y resolver tareas de varios pasos en un dialogo de soporte.
- Agentes de codigo en IDE: el soporte de llamadas a herramientas y el modo de razonamiento permiten integrarlo en asistentes que editan ficheros, ejecutan tests y consultan documentacion mediante function calling.
- Procesamiento de documentos largos: la ventana de 262K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue en hardware Tenstorrent: esta exportacion concreta permite servir el modelo en una NPU Blackhole p300c con 12,25 GiB de DRAM ocupada, con 152,76 tok/s de prefill a 512 tokens y 14,21 tok/s de generacion a 128 tokens en modo trazado `hifi2`.
- Evaluacion e investigacion en cuantizacion ternaria: el repositorio sirve como referencia reproducible de repaquetado `TQ1_0` a `bfp2c` con paridad verificada frente a llama.cpp, util para estudiar el impacto de la cuantizacion extrema en modelos de 27B.
- Ejecucion offline en entornos aislados: al ser un unico fichero de pesos con licencia Apache 2.0, encaja en escenarios sin conectividad o con requisitos de soberania de datos.

## Benchmarks y rendimiento

Resultados publicados por Loyal AI para el modelo base (Loyal 6GB) frente a Qwen 3.8 27B en 16 bits y Bonsai 2.5 27B, otro modelo ternario de 27B:

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolucion de problemas de usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamada a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Completado de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB: Non-live AST 84,4; Live 78,2; deteccion de irrelevancia 77,9; multi-turno 53,0; memoria 69,3.

Rendimiento de esta exportacion en una chip Blackhole p300c (32 GiB DRAM, 19,49 GiB libres con `max_seq=4352`), decodificacion voraz, un solo chip:

| Fidelidad | Modo | pp32 (tok/s) | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | DRAM (GiB) |
|---|---|---:|---:|---:|---:|---:|
| `hifi2` (por defecto) | trazado | 122,01 | 152,76 | 14,21 | 14,01 | 12,25 / 31,74 |
| `hifi4` | trazado | 100,62 | 131,75 | 10,31 | 10,20 | 12,25 / 31,74 |
| `hifi4` | eager | 102,10 | 131,77 | 5,67 | 5,20 | 12,25 / 31,87 |

## Requisitos de hardware

- Tenstorrent Blackhole p300c: 1 chip con 32 GiB de DRAM; el modelo ocupa 12,25 GiB, dejando margen para el contexto. Es el unico hardware con cifras medidas en la informacion disponible.
- El checkpoint base en GGUF ocupa 6,16 GB, por lo que en GPU consumer cabe en tarjetas con 8 GB o mas de VRAM; no se publican cifras de latencia para ese formato en la informacion disponible.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0 para Tenstorrent; llama.cpp (con el parche `explicit-post` y el commit indicado en `runtime/llama-cpp-base-commit.txt`) para el GGUF original.
- Throughput medido en Blackhole: 152,76 tok/s de prefill a 512 tokens y 14,21 tok/s de generacion en `hifi2` trazado; `hifi4` reduce la generacion a 10,31 tok/s en modo trazado y 5,67 tok/s en modo eager.
- La fidelidad `hifi4` se activa con la variable de entorno `TENSIX_TERNARY_FIDELITY=hifi4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Loyal 6GB (esta exportacion) | 26,90B | 262K | Ternaria 2 bits (`bfp2c`) | Apache 2.0 | Hugging Face (Xylolabs) y GGUF en LoyalAI |
| Bonsai 2.5 27B | 27B | no disponible | Ternaria | no disponible | no disponible |
| Qwen 3.8 27B | 27B | no disponible | 16 bits | no disponible | no disponible |

Frente a Bonsai 2.5 27B, Loyal 6GB obtiene mejores resultados en IFBench (75,9 frente a 71,0), BFCL v3 (76,2 frente a 72,6), BFCL v4 (75,0 frente a 67,2) y τ³-bench (84,2 frente a 73,9), con resultados similares en IFEval y τ²-bench. Frente a Qwen 3.8 27B en 16 bits, la version ternaria mejora en todos los benchmarks de la tabla salvo IFEval, donde la diferencia es minima (91,8 frente a 91,3), lo que sugiere que la cuantizacion ternaria no degrada estas tareas en este checkpoint.

## Limitaciones y advertencias

- Es el primer checkpoint de Loyal 6GB y el entrenamiento continua: el comportamiento puede cambiar entre versiones.
- El modelo base en GGUF requiere una compilacion especifica de llama.cpp (con el parche `explicit-post` y el commit concreto) porque los pesos estan almacenados en una base rotada; una compilacion estandar no lo cargara correctamente.
- Esta exportacion de Xylolabs solo se ha verificado en Tenstorrent Blackhole con TT-NN 0.83.0 y las versiones concretas de `tensix-runner` y `tensix-kernels` indicadas; no hay datos de compatibilidad con Wormhole ni con otras versiones de software.
- La verificacion de paridad se limita a 9 prompts; no cubre todos los dominios ni idiomas.
- No se publica informacion sobre sesgos, riesgo de alucinacion ni composicion del dataset de entrenamiento.
- La lista completa de idiomas soportados no esta disponible; solo se confirma paridad en ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero la model card de esta exportacion advierte de que es un proyecto comunitario independiente sin afiliacion con Tenstorrent Inc.
- El proyecto es reciente (creado en diciembre de 2026) y no registra descargas ni likes en el momento de la consulta, por lo que la madurez del soporte es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF del modelo base: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Pagina del modelo en Loyal AI: https://loyal.ai/6gb
- Benchmark τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- Benchmark τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
