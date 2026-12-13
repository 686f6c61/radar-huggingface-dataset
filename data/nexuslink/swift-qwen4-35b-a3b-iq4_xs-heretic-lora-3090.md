# nexuslink/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090

## Resumen

Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090 es un paquete de inferencia local publicado por el usuario nexuslink en Hugging Face, no un modelo entrenado desde cero. Combina pesos base de Qwen4 en formato GGUF (variante Swift, 35B totales con 3B activos, arquitectura MoE), una tabla PLE de n-gramas de 20,5B parametros, un proyector de vision, un LoRA de abliteration ("Heretic") y un drafter especulativo DFlash2 de 5 capas. El objetivo declarado es servir un modelo de razonamiento de 35B con 512K tokens de contexto en una unica RTX 3090 de 24 GB.

La relevancia tecnica del build esta en la gestion de memoria: la tabla PLE de 11,52 GB se fija en RAM del host con gather zero-copy hacia la GPU, el KV cache se comprime con el esquema SealKV `seal2` (3.388 bytes por token, unos 1,78 GB a 512K) y el LoRA se pliega en los pesos base al cargar, de modo que la decodificacion corre sin sobrecoste. Todo se apoya en el motor CUDA seppia y en el modulo `gpu-unlock`, que elimina el limite de tensor cores FP16/BF16/TF32 de las GeForce.

El autor reporta mediciones propias (no verificadas de forma independiente) de hasta 539 tok/s en decodificacion, 4.656 a 6.635 tok/s de prefill y un uso de 22.758 MiB de VRAM a contexto completo. La licencia declarada es Apache-2.0, aunque el motor seppia tiene licencia BUSL-1.1 con uso gratuito por debajo de un millon de dolares de facturacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con tabla PLE de n-gramas, proyector de vision y drafter DFlash2 de 5 capas |
| Parametros totales | 35B (etiqueta del nombre; recuento sin verificar) |
| Parametros activos | 3B (etiqueta A3B; sin verificar) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Base IQ4_XS; tabla PLE en IQ4_NL; proyector de vision BF16 cargado como w4a8; drafter en int8; LoRA en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (motor seppia: BUSL-1.1, gratuita por debajo de 1M USD de facturacion) |
| Formato de pesos | GGUF (safetensors para el drafter) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, en la variante Swift de 35B totales y 3B activos. Sobre esa base, este repositorio no entrena nada: ensambla piezas de terceros. La tabla PLE de n-gramas (20,5B parametros, cuantizada IQ4_NL, 11,52 GB) actua como memoria asociativa externa en RAM del host, consultada mediante gather zero-copy desde la GPU. El proyector de vision BF16 (902,8 MB) anade capacidad multimodal, y el drafter DFlash2 de 5 capas (790,3 MB en int8) habilita decodificacion especulativa pura.

El LoRA Heretic de OS-Software (199,6 MB) aplica abliteration para eliminar rechazos; se pliega en los pesos base a escala 0,8 durante la carga, por lo que en decodificacion no hay coste adicional. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni las fases de RLHF/DPO. La innovacion del build es de sistema, no de entrenamiento: compresion de KV con SealKV `seal2` (solo 11 capas de atencion completa empaquetadas a 3.388 bytes por token), gestion de memoria en dos niveles (VRAM para pesos enrutados, densos, drafter, vision y KV; RAM del host para la tabla PLE) y desbloqueo del techo de tensor cores de las GeForce mediante `gpu-unlock`.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con un presupuesto de salida de 32K tokens y EOS natural.
- Capacidad multimodal de vision a traves del proyector mmproj-BF16.
- Tool calling y function calling (el autor reporta 8/8 llamadas correctas en su suite).
- Recuperacion de informacion en contexto largo (5/5 en needle recall a 350K tokens).
- Modo "thinking" activable y desactivable; el autor reporta 0/50 rechazos con thinking activado y desactivado.
- Decodificacion especulativa DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 512K tokens de contexto cabe un arbol de codigo extenso en una sola ventana, lo que permite revisiones de seguridad o refactorizaciones que cruzan multiples ficheros sin trocear el contexto.
- Agentes autonomos de larga duracion: el soporte de tool calling y el contexto de medio millon de tokens permiten mantener el historial completo de una sesion de agente con decenas de llamadas a herramientas sin truncar.
- Asistencia sobre documentacion tecnica masiva: ingerir manuales, RFCs o normativa completa y responder preguntas con recall verificado a 350K tokens, util para soporte interno.
- Escritura tecnica asistida en local: el autor mide 294 tok/s en escritura general, adecuado para borradores largos y reescritura iterativa en una estacion de trabajo con una sola GPU.
- Procesamiento de imagenes con contexto textual largo: el proyector de vision permite adjuntar capturas o diagramas junto a documentos extensos, por ejemplo auditoria de interfaces contra especificaciones.
- Despliegue en hardware de consumo para prototipado: permite a un desarrollador individual probar un MoE de 35B con contexto extremo en una RTX 3090 sin infraestructura de servidor.
- Generacion de codigo en pipelines locales: la velocidad de prefill (4.656 a 6.635 tok/s) favorece tareas por lotes donde se reinyecta contexto grande en cada peticion.

## Benchmarks y rendimiento

Datos reportados por el autor en su model card (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| Hard-20 IQ | 20/20 |
| Rechazos (thinking on/off) | 0/50 |
| Tool calls | 8/8 |
| Needle recall a 350K tokens | 5/5 |
| Decodificacion mediana (Hard-20) | 539,3 tok/s |
| Escritura sostenida (mediana) | 390,0 tok/s (rango 355,9 a 435,8) |
| Escritura general (c1) | 294,3 tok/s |
| Prefill (4K a 512K) | 4.656 a 6.635 tok/s |
| VRAM a 512K contexto | 22.758 MiB (22,2 GiB) |
| Ancho de banda DRAM (rafaga corta) | 969,9 GB/s (sostenido 802 a 832 GB/s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 22.758 MiB a contexto completo de 512K segun el autor; imprescindible una GPU de 24 GB como minimo.
- GPU objetivo: RTX 3090 (sm_86); el build de seppia incluido esta compilado para esa arquitectura.
- RAM del host: al menos 11,52 GB libres para la tabla PLE, mas margen para el resto del sistema.
- Modulo de kernel `gpu-unlock` v2.0.0 necesario para levantar el limite de tensor cores de las GeForce; sin el, el rendimiento declarado no es alcanzable.
- Despliegue: motor seppia (CUDA, sm_86) con DFlash2 y SealKV; no se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas para este stack concreto.
- Latencia y throughput: TTFT y tok/s por profundidad de contexto detallados en la tabla de benchmarks del autor; prefill de 4.656 a 6.635 tok/s y decodificacion de 294 a 539 tok/s segun tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090 | 35B totales / 3B activos (sin verificar) | 512K | Apache-2.0 (motor BUSL-1.1) | Build de inferencia local con PLE, vision y DFlash2; requiere parche de kernel |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | Apache-2.0 | Pesos base sin LoRA Heretic ni drafter; mismo modelo subyacente |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | 35B / 3B | no disponible | Apache-2.0 | Variante abliterated sin el stack de inferencia de 3090 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | no disponible | Apache-2.0 | Aporta solo el drafter especulativo de 5 capas |

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- Todos los benchmarks son mediciones del autor sin replicacion independiente; tratalos como indicativos.
- El modulo `gpu-unlock` es un parche de kernel GPL-2.0 que modifica el comportamiento de la GPU; implica riesgos de estabilidad, garantia y cumplimiento de terminos de uso del fabricante.
- El motor seppia usa BUSL-1.1: el uso comercial por encima de un millon de dolares de facturacion requiere licencia.
- El LoRA Heretic elimina rechazos de forma deliberada; el modelo puede producir contenido sin filtros, lo que exige controles propios en produccion.
- El build esta compilado para sm_86 (RTX 3090); no hay garantia de funcionamiento en otras arquitecturas sin recompilar.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones multilingues.
- El contexto de 512K depende de SealKV `seal2` y de la tabla PLE en RAM; degradaciones de memoria del host afectan directamente al rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/nexuslink/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090
- Repositorio GitHub del build: https://github.com/nexuslinkproductions/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090
- Documentacion teorica (footprint, KV, bandwidth): https://github.com/nexuslinkproductions/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090/blob/main/docs/THEORY.md
- Modelo base Swift GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor seppia: https://github.com/sfumato-ai/seppia y https://github.com/zengjiajun0623/seppia
- gpu-unlock: https://github.com/Zagitta/gpu-unlock
- Perfil del autor en X: https://x.com/_nexuslink
