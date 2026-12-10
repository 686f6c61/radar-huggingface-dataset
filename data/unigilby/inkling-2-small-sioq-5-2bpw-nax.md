# unigilby/Inkling-2-Small-SiOQ-5.2bpw-nax

## Resumen

Inkling-2-Small-SiOQ-5.2bpw-nax es una distribucion cuantizada del modelo multimodal Inkling-2-Small de Thinking Machines, empaquetada por el autor independiente unigilby en el formato propietario SiOQ (Silicon-Optimized Quantization). No se trata de un modelo nuevo, sino de un artefacto de despliegue optimizado especificamente para Apple M5 Ultra con 512 GB de memoria unificada y Metal 4.1 NAX, servido mediante el runtime TensorFold escrito en Zig.

El modelo base Inkling-2-Small es un transformer de mezcla de expertos (MoE) con capacidad de vision (pipeline image-text-to-text) y un total de 594.051 mil millones de parametros. Esta version aplica una receta de cuantizacion mixta que resulta en 5,16 bits por peso (bpw) efectivos sobre los pesos principales, empaquetados en 30 shards SIOQ0001 alineados a paginas de 16 KiB, sin ningun fichero safetensors.

Su relevancia es acotada pero clara: demuestra que es posible ejecutar un modelo MoE de casi 600B parametros con capacidades multimodales en hardware consumer de gama alta (un solo equipo Apple), con decodificacion especulativa integrada (DSpark Q6 + MTP) y una fidelidad numerica verificada frente al modelo original (divergencia KL media de 0,004473 y 98,12% de acuerdo top-1 sobre 2.711 tokens). La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de vision (multimodal image-text-to-text) |
| Parametros totales | 594.051B |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (flag `--context 65536` verificado) |
| Tipos de cuantizacion | SiOQ mixta: tronco denso `AFFINE_Q6_G64` (6,00 bpw), expertos enrutados y vision en `NVFP4`/`MXFP8` (lossless desde upstream ModelOpt); media efectiva 5,16 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sioq` (SIOQ0001, layout_abi=APPLE_NAX, alineacion 16 KiB); sin safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con un encoder de vision integrado, orientado a tareas image-text-to-text y conversacionales. Incluye cabezas de decodificacion especulativa (MTP) y un drafter adicional DSpark empaquetado por separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta distribucion reside en el formato SiOQ: un contenedor de pesos de copia cero con mmap, disenado para maximizar el ancho de banda de memoria por generacion de ISA. El tronco denso se empaqueta en Q6_g64 para reducir el trafico de decodificacion dominante en BF16 un 34,7% y recuperar 6,21 GiB de RAM de GPU cableada, mientras que los expertos enrutados y el encoder de vision conservan la precision original de ModelOpt (NVFP4/MXFP8) sin perdida de bits. Se incluyen dos drafters co-empaquetados: `dspark-q6.sioq` (1,250 GiB, 45 tensores Q6_g64, vinculado criptograficamente al tronco mediante `drafter_target_sha256`) y `mtp.sioq`. El conjunto pesa 358,42 GiB, 13,55 GiB menos que el layout mixto en safetensors.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y matematicas: la suite de calidad reporta 97/100 en GSM8K.
- Conocimiento general: 81/100 en MMLU segun la suite interna del autor.
- Seguimiento de instrucciones: 19/20 en el subconjunto de instrucciones.
- Contexto largo: 8/8 en pruebas de long-context, con needle test verificado a 34K y 64K.
- Vision: pipeline image-text-to-text con encoder multimodal, verificado con flag `--vision`.
- Decodificacion especulativa: drafters DSpark Q6 y MTP co-empaquetados con paridad greedy de 0 bytes frente a decodificacion plana (4/4 PASS_0B).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: con 51,3 tok/s en decodificacion greedy sobre carga `lru_code` y contexto de 64K, el modelo puede mantener conversaciones largas sobre repositorios completos en una estacion de trabajo Apple M5 Ultra sin salir a la nube.
- Analisis de documentos con imagenes: el encoder de vision permite procesar capturas, diagramas y PDFs escaneados junto con texto en una misma sesion, util para auditoria documental o extraccion de datos estructurados.
- Razonamiento matematico verificado: el 97% en GSM8K de la suite interna lo hace adecuado para tutoria o generacion de problemas resueltos con comprobacion paso a paso, siempre con revision humana.
- Procesamiento de contexto largo: los 65.536 tokens y el needle test a 64K permiten resumir contratos, actas o transcripciones extensas en una sola pasada.
- Despliegue en produccion interna con concurrencia: el flag `--parallel 4` verificado permite atender cuatro peticiones simultaneas con decodificacion especulativa, util para equipos pequenos con requisitos de soberania de datos.
- Prototipado de agentes multimodales: la combinacion de vision, contexto largo y decodificacion especulativa permite construir pipelines que inspeccionan pantallas, leen documentacion y razonan sobre ella sin depender de APIs externas.
- Evaluacion comparativa de tecnicas de cuantizacion: el artefacto incluye verificacion de integridad (SHA256SUMS, CRC32C, `drafter_target_sha256`) y metricas de divergencia KL frente al modelo original, lo que lo convierte en una referencia reproducible para investigacion en formatos de pesos.

## Benchmarks y rendimiento

Medidos en Apple M5 Ultra (512 GB, Metal 4.1 NAX) con `--parallel 4 --context 65536 --vision` y DSpark Q6:

| Metrica | Resultado | Protocolo |
|---|---|---|
| Decodificacion `T=1.0` c=1 (codigo / chat) | 43,32 / 28,92 tok/s | 3 semillas (101, 202, 303), thinking off |
| Decodificacion greedy `T=0` c=1 con spec | 47,09 tok/s (media 4 cargas); 51,3 tok/s en codigo | 4/4 PASS_0B frente a 32,57 tok/s plano |
| Prefill en frio (pp2K) | 520,5 tok/s | 2.709 tokens |
| Carga en frio / RAM GPU cableada | 76,6 s / 365,33 GiB | SIOQ puro |
| Suite de calidad (228 items) | 205/228 (89,9%) | T=0, thinking off, 473,6 s |
| GSM8K / MMLU / instrucciones / contexto largo | 97/100 / 81/100 / 19/20 / 8/8 | misma suite |
| Divergencia KL media / acuerdo top-1 | 0,004473 (mediana 0,000022) / 98,12% | 2.711 tokens frente a upstream ModelOpt |

No se han publicado resultados de benchmarks estandar (MMLU oficial, HumanEval, etc.) en la informacion disponible; las cifras anteriores provienen de la suite propia del autor.

## Requisitos de hardware

- VRAM/RAM unificada: 365,33 GiB cableados en GPU (361,38 GiB de pesos mas scratch); el flag recomendado `INKLING2_LOAD_LIMIT_GB=470` deja margen sobre 512 GB.
- GPU objetivo: exclusivamente Apple M5 Ultra con 512 GB de memoria unificada y Metal 4.1 NAX. No hay soporte documentado para NVIDIA, AMD ni otras GPU.
- GPU consumer: no cabe en ninguna GPU consumer discreta (RTX 4090 con 24 GB, etc.); el modelo completo ocupa 358,42 GiB en disco.
- Despliegue: solo mediante el runtime TensorFold (`zig build native -Doptimize=ReleaseFast`), compilado con Zig 0.17.0; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,32 tok/s en codigo y 28,92 tok/s en chat con T=1.0; 47,09 tok/s greedy con decodificacion especulativa; prefill de 520,5 tok/s; carga en frio de 76,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-SiOQ-5.2bpw-nax (este) | 594,051B (MoE) | 65.536 | SiOQ, Apple M5 Ultra 512 GB | Apache 2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Small (base) | 594,051B (MoE) | no disponible | safetensors / ModelOpt NVFP4-MXFP8 | Apache 2.0 | Hugging Face |
| Alternativas de tamano similar en hardware consumer | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime TensorFold y del formato SiOQ: no es un checkpoint portable a otros frameworks (vLLM, llama.cpp, transformers estandar).
- Requiere hardware muy especifico: Apple M5 Ultra de 512 GB. No funciona en ningun otro equipo documentado.
- La cuantizacion a 5,16 bpw introduce una divergencia medible frente al modelo original (KL media 0,004473, acuerdo top-1 del 98,12%), aceptable pero no identica al upstream.
- El modelo base es un MoE de casi 600B parametros: riesgo de alucinacion y sesgos no cuantificados en la informacion disponible; no hay evaluaciones de sesgo ni de seguridad publicadas.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano ni en otros idiomas distintos del ingles sin evaluacion propia.
- Los benchmarks presentados son de la suite interna del autor (228 items), no de evaluaciones estandar de terceros.
- Repositorio con 0 descargas y 0 likes: ecosistema practicamente sin validacion externa; conviene verificar los hashes SHA256SUMS y CRC32C antes de confiar en los pesos.
- Aunque la licencia es Apache 2.0, el uso comercial esta sujeto a las condiciones del modelo base de Thinking Machines; revisar la licencia upstream.
- El proceso de compilacion requiere Zig 0.17.0 y, opcionalmente, el componente MetalToolchain de Xcode; la reproducibilidad depende de la rama `sioq-v08-release`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Inkling-2-Small-SiOQ-5.2bpw-nax
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Runtime TensorFold: https://github.com/gilby/TensorFold
- Repositorio de Thinking Machines: no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
