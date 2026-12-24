# nxtlvltech/Qwen4-35B-A3B-B-Line-int8

## Resumen

Qwen4-35B-A3B-B-Line-int8 es una cuantizacion de 8 bits del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) desarrollado por Qwen y publicado por nxtlvltech como bake específico para tarjetas Intel Arc Pro B70 y B65 (Battlemage). El modelo combina 40 capas con 256 expertos enrutados por capa, un shared expert, proyecciones Gated DeltaNet, mixers de hyper-connection y una torre de vision, lo que lo habilita para tareas de image-text-to-text ademas de generacion de texto.

La cuantizacion es selectiva: los expertos enrutados se almacenan en int8 con una escala simetrica fp32 por fila de salida (w8r1) y activaciones bf16 (W8A16), mientras que el tronco (attention, lm_head, normas, router y torre de vision) se guarda en BF16 y B-Line lo convierte a int8 por fila en tiempo de carga. La tabla de embeddings por capa (Engram, 20,5B parametros) tambien se almacena en int8. El resultado ocupa unos 60 GB y se acerca mas al modelo BF16 que el build de 4 bits, con una penalizacion de velocidad del 14 % en inferencia de un usuario (364 frente a 424 tok/s).

Su relevancia es de nicho pero clara: es una de las pocas distribuciones de Qwen4 preparadas para aceleracion en hardware Intel Arc Pro de doble tarjeta, con soporte de contexto de hasta 1M tokens en un pool KV de 1.853.568 tokens con dos tarjetas. No carga en transformers, vLLM, SGLang ni llama.cpp: requiere el runtime especifico B-Line.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con Gated DeltaNet, hyper-connection mixers y torre de vision |
| Parametros totales | 35B (segun nomenclatura del modelo base); Engram suma 20,5B parametros adicionales en tabla de embeddings |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens en 2 tarjetas (pool KV de 1.853.568 tokens, aproximadamente 7 chats de 262K) |
| Tipos de cuantizacion | int8 (W8A16) en expertos enrutados, con escala fp32 simetrica por fila; int8 por fila en lm_head y matrices densas (convertidas al cargar); int8 per row en tabla Engram; BF16 en router, gates, conv y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (expertos: `experts-L00..L39.safetensors`; tronco: `trunk-00.safetensors`, `trunk-01.safetensors`; tabla Engram: `ple-int8-00..07.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que contienen 256 expertos enrutados cada una, un shared expert, proyecciones Gated DeltaNet (una alternativa eficiente en estado recurrente a la atencion estandar), mixers de hyper-connection y una torre de vision para entrada imagen. Los pesos de la version B-Line derivan del checkpoint oficial Qwen/Qwen4-35B-A3B y no implican reentrenamiento: la unica diferencia respecto al BF16 original es la cuantizacion.

La cuantizacion de los expertos usa round-to-nearest sin datos de calibracion, con una escala simetrica fp32 unica por fila de salida en cada matriz experta, activaciones en bf16 (W8A16). El tronco se conserva en BF16 en disco y B-Line convierte las matrices densas grandes y lm_head a int8 por fila en tiempo de carga; router, gates, conv y normas permanecen en BF16. La tabla Engram (20,5B parametros) se cuantiza a int8 por fila con escala fp32. Segun la model card, la fidelidad frente a BF16 medida por KL en tarjetas es 0,0272 (frente a 0,0445 del build de 4 bits), con un 94,5-94,8 % de mismo token top que BF16 y una perplejidad de 3,81 (BF16: 3,80). No se indica en la informacion disponible si el modelo base incorporo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto y razonamiento, con ajustes de esfuerzo y presupuesto de pensamiento (budget de hasta 6.144 tokens en los tests).
- Entrada multimodal image-text-to-text (pipeline declarado en Hugging Face), con torre de vision incluida en el tronco.
- Soporte de tool calling y function calling: la model card documenta un fix en B-Line rc4 para `tool_choice: "none"` y la devolucion de llamadas a herramienta escritas dentro del bloque de pensamiento; los tests de tool calls pasan 18 de 18 en seis tareas de agente.
- Modo de razonamiento extenso (thinking), con etiquetas think gestionadas por el runtime.
- Capacidades de agente y razonamiento multi-paso, con soporte de contexto de hasta 1M tokens.
- Capacidades multilingues: no disponible.
- Rendimiento especifico en generacion de codigo (set de codigo de B-Line: 86/108 en 8-bit, 87/108 en 4-bit, sin errores).
- Decodificacion especulativa opcional via el drafter DFlash2 de RadixArk y la capa MTP del build de 4 bits.

## Casos de uso

- Atencion al cliente a gran escala: con un pool KV de 1.853.568 tokens en dos tarjetas se pueden sostener unas 7 conversaciones simultaneas de 262K tokens o una de 1M, lo que permite agentes con memoria de sesion extensa y contexto documental completo.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo puntua 86/108 en el set de codigo de B-Line sin errores, y puede integrarse con tool calling para invocar linters, ejecutar tests o consultar repositorios desde un agente.
- Razonamiento multimodal sobre imagenes: al ser un modelo image-text-to-text con torre de vision, permite extraer informacion de capturas, diagramas tecnicos o documentos escaneados y generar resumenes o codigo a partir de ellos.
- Despliegue en infraestructura Intel Arc Pro: para organizaciones con estaciones o servidores basados en Arc Pro B70/B65 (32 GB por tarjeta), este build ofrece una ruta de cuantizacion a 8 bits con mejor fidelidad a BF16 que el build de 4 bits y mayor capacidad de KV (1,85M frente a 3,4M tokens en 4 bits).
- Procesamiento por lotes de documentos largos: el contexto de 1M tokens permite resumir, clasificar o extraer datos de contratos, informes o expedientes que superan el contexto de modelos de 128K.
- Agentes autonomos multi-paso con herramientas: B-Line rc4 valida 18/18 llamadas a herramienta en seis tareas de agente, adecuado para flujos que requieren alternar razonamiento (thinking) y ejecucion de acciones.
- Extraccion y generacion de codigo a partir de UI: combinando vision y capacidad de codigo, puede generar componentes o scripts a partir de capturas de interfaces.

## Benchmarks y rendimiento

| Metrica | 4-bit | 8-bit | BF16 |
|---|---:|---:|---:|
| KL frente a BF16 en tarjetas (2.048 tokens) | 0,0445 | 0,0272 | referencia |
| Mismo token top que BF16 | 92,0 % | 94,5-94,8 % | referencia |
| Perplejidad | 3,84 | 3,81 | 3,80 |
| B-Line question bank | 253 / 315 | 253 / 315 | no disponible |
| B-Line coding set | 87 / 108 | 86 / 108 | no disponible |
| KL en harness CPU (solo expertos, 8 ventanas held-out) | 0,0615 | 0,0158 | referencia |
| Mismo token top en harness CPU | 91,56 % | 95,97 % | referencia |

Rendimiento medido en 2x Intel Arc Pro B70 (5 de diciembre de 2026, temperatura 0,6, effort xhigh, budget 6.144):

| Usuarios | 4-bit | 8-bit |
|---|---:|---:|
| 1 | 424 tok/s | 364 tok/s (0,86x) |
| 4 simultaneos, total | 675 tok/s | 595 tok/s |
| 16 simultaneos, total | 839 tok/s | 801 tok/s |

Exactitud de kernel: B-Line pasa 628/628 checks de exactitud bit a bit del kernel GPU frente a GEMM denso int8; la comprobacion KL es identica con 1 y con 4 filas por paso. En prefill, la model card reporta unos 9.850 tok/s a 6K y 10.300 tok/s a 32K con Qwen4 en 2 tarjetas.

## Requisitos de hardware

- VRAM: se requieren 2 tarjetas Intel Arc Pro B70 o B65 (32 GB cada una), es decir 64 GB totales. Con una sola tarjeta solo caben 4.643 de los 10.240 expertos y el rendimiento baja a 142 tok/s por usuario.
- Memoria host: unos 30 GB de RAM libre, porque la tabla Engram se mantiene en RAM.
- Compatibilidad GPU: exclusivamente Intel Arc Pro B70/B65 (Battlemage). No es compatible con NVIDIA, AMD ni cargas estandar de CUDA/ROCm.
- Software: runtime B-Line con soporte de int8 (commit `7cf0ed9` o posterior, 6 de diciembre de 2026) e Intel compute-runtime 26.44 (el instalador de B-Line lo configura). No carga en transformers, vLLM, SGLang ni llama.cpp.
- Despliegue: instalacion mediante `scripts/install.sh --bits 8` del repositorio B-Line; empaquetado opcional de expertos con `build/bline-bake pack-native` para acelerar el arranque. Los packs nativos de dos tarjetas (`native/`, unos 32 GB) no estan incluidos en el repo.
- Latencia y throughput estimados: 364 tok/s con 1 usuario, 595 tok/s totales con 4 usuarios y 801 tok/s totales con 16 usuarios en 2x Arc Pro B70 (medido en una caja con 12 tarjetas compartiendo PCIe x8 Gen4; slots x16 en escritorio podrian leer mas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int8 (este) | 35B totales, 3B activos | Hasta 1M en 2 tarjetas (pool 1,85M) | int8/bf16, 2x Intel Arc Pro B70/B65 | Apache-2.0 | Hugging Face (60,1 GB) |
| Qwen4-35B-A3B-B-Line-int4 | 35B totales, 3B activos | Hasta 1M en 2 tarjetas (pool 3,41M) | int4, 2x Intel Arc Pro B70/B65 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 35B totales, 3B activos | No especificado en la informacion disponible | BF16 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | Drafter para decodificacion especulativa | Apache-2.0 | Hugging Face (RadixArk) |

Frente al build de 4 bits, el 8-bit sacrifica velocidad (0,86x con un usuario) y reduce a la mitad el pool KV (1,85M frente a 3,41M tokens) a cambio de mayor fidelidad: KL de 0,0272 frente a 0,0445 en tarjetas y 0,0158 frente a 0,0615 en el harness CPU. En los tests de tarea (question bank 253/315 en ambos; coding set 86/108 frente a 87/108) los resultados son indistinguibles dentro del ruido entre ejecuciones, segun la propia model card.

## Limitaciones y advertencias

- Dependencia de runtime propietario en la practica: no carga en transformers, vLLM, SGLang ni llama.cpp, lo que bloquea despliegues estandar y obliga a usar B-Line en Intel Arc.
- Hardware exclusivo: solo funciona en 2x Intel Arc Pro B70 o B65. Con una sola tarjeta no caben todos los expertos y se degrada a 142 tok/s.
- Rendimiento algo inferior al 8-bit frente al 4-bit (0,86x con un usuario) y a BF16 (3,6-5,9 % por detras en respuestas normales a 4 y 16 usuarios, aunque con ajustes de pensamiento distintos).
- Contexto maximo real dependiente de la memoria: 1.853.568 tokens de pool KV en dos tarjetas; con 1M de contexto solo cabe una conversacion simultanea.
- Elevado consumo de memoria host: unos 30 GB de RAM libres necesarios por la tabla Engram.
- Sin datos de idiomas soportados ni de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la documentacion; como con cualquier LLM de 3B parametros activos, conviene validar salidas en produccion y rely on tool calling para datos factuales.
- Los expertos se cuantizan con round-to-nearest sin datos de calibracion, lo que puede afectar mas a dominios fuera de la distribucion de entrenamiento.
- El drafter DFlash2 de RadixArk es licencia Apache-2.0 segun su pagina, pero se distribuye aparte y hay que conservar su licencia en cualquier copia compartida.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se mencionan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Runtime B-Line: https://github.com/nxtlvlyt/b-line
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
