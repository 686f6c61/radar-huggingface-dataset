# zephel01/Qwen3.8-27B-Cyber-24G32G-GGUF

## Resumen

Qwen3.8-27B-Cyber-24G32G-GGUF es una cuantizacion GGUF de un ajuste fino orientado a seguridad del modelo Qwen3.8-27B, publicado por el usuario zephel01. El modelo base es philbert440/Qwen3.8-27B-Uncensored-Cyber (revision de pesos "v3" del 2 de diciembre de 2026), un fine-tune sin censura de la familia Qwen3.8 orientado a tareas de ciberseguridad. Esta publicacion no entrena nada nuevo: solo convierte los pesos BF16 a GGUF con una matriz de importancia (imatrix) construida a partir de respuestas del propio modelo a preguntas de seguridad en japones e ingles.

El objetivo declarado es que el archivo completo quepa en una GPU de 24 GB con 32K de contexto, con 32 GB de RAM para el resto del sistema. El resultado es un unico archivo de 17,8 GB con cuantizacion mixta (Q6_K en atencion, Q4_K en FFN, Q8_0 en el bloque NextN y en los parametros SSM) y decodificacion especulativa integrada mediante un bloque draft NextN incluido en el mismo archivo.

El modelo tiene 27.320.697.856 parametros (27,3B) y es de tipo texto unicamente. La relevancia actual es doble: por un lado, demuestra una estrategia de cuantizacion selectiva por tipo de tensor para encajar un modelo de 27B en 24 GB de VRAM; por otro, el bloque NextN embebido permite decodificacion especulativa sin archivo draft separado, con un incremento medido de velocidad del orden del 42-45 % en la maquina del autor. Es una publicacion BETA, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y lineal, estado SSM (parametros ssm_alpha, ssm_beta, ssm_out) y bloque NextN de decodificacion especulativa; derivada de Qwen3.8-27B |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (configuracion de referencia del archivo; el autor lo prueba a 32K) |
| Tipos de cuantizacion | Mixta: Q6_K con imatrix (atencion completa y lineal, ssm_out, output), Q4_K con imatrix (FFN gate/up/down), Q4_K (token embedding), Q8_0 (bloque NextN blk.64, ssm_alpha/ssm_beta), F32 (norms y tensores pequenos) |
| Idiomas soportados | No declarados oficialmente; el autor evalua y documenta ingles y japones (y usa texto chino en la imatrix) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico de 17,8 GB); se incluye el archivo de imatrix como artefacto aparte |
| Tamano del repositorio | 17,8 GB |
| Modelo base | philbert440/Qwen3.8-27B-Uncensored-Cyber (relacion: quantized) |
| Herramienta de conversion | trench-gguf v0.5.0 (tools/convert_hf.py), convertidor de llama.cpp ac8e1694d |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B: un transformer hibrido que combina capas de atencion completa con capas de atencion lineal y componentes de estado (ssm_out, ssm_alpha, ssm_beta), lo que explica que la cuantizacion trate de forma diferenciada estos tensores (Q6_K y Q8_0 en lugar de Q4_K). Sobre esa base, el fine-tune de philbert440 introduce el ajuste orientado a seguridad y el bloque NextN, un modulo draft para decodificacion especulativa que en este archivo se cuantiza a Q8_0 y se incluye dentro del propio GGUF.

El proceso de cuantizacion consta de tres pasos documentados: primero, una conversion Q8_0 desde los pesos BF16 (revision fb8b92b) con trench-gguf; segundo, el calculo de la matriz de importancia sobre ese Q8_0 usando 223 prompts de seguridad (121 en japones) respondidos por el propio modelo en formato de chat (pensamiento y respuesta), mas texto mixto en ingles, japones, chino, codigo, matematicas y tool-calls, con un total de 2,8 MB de texto; tercero, la generacion del archivo final directamente desde BF16 con redondeo unico y reglas de cuantizacion por tensor. Ninguna de las preguntas del conjunto de evaluacion se incluye en la imatrix, lo que evita contaminacion de la medida de calidad. No se documenta el volumen de tokens de preentrenamiento ni si hubo RLHF o DPO en el fine-tune base.

La innovacion tecnica destacable es la combinacion de cuantizacion mixta guiada por imatrix con decodificacion especulativa mediante bloque NextN embebido, que evita distribuir un segundo archivo draft y mantiene la calidad cerca de Q8_0 (divergencia KL media de 0,0259 frente a Q8_0, con 94,2 % de coincidencia en el token superior).

## Capacidades

- Generacion de texto conversacional en ingles y japones, con soporte de plantilla de chat.
- Analisis de seguridad en codigo: deteccion de vulnerabilidades sutiles con identificacion de CWE y de la funcion afectada.
- Revision de codigo seguro con juicio de "sin vulnerabilidad" (con falsos positivos documentados).
- Triaje de logs y alertas de seguridad.
- Ingenieria inversa y lectura de retos estilo CTF.
- Revision de codigo largo, hasta aproximadamente 18.000 tokens de entrada.
- Razonamiento multi-paso con modo de pensamiento extenso (el autor reporta mas de 3.000 tokens de media en el razonamiento).
- Soporte de tool calling / function calling (los tool-calls forman parte del corpus de la imatrix, lo que sugiere que el modelo base los maneja).
- Capacidades multilingues limitadas a lo documentado: ingles y japones como idiomas evaluados; chino presente en el corpus de calibracion.
- Capacidad de decodificacion especulativa con bloque NextN integrado (aceleracion de inferencia, no una capacidad funcional nueva).
- No dispone de vision ni audio: es un modelo de texto unicamente.

## Casos de uso

- Revision de seguridad de codigo en CI/CD: el modelo puede analizar diffs y ficheros completos de hasta unos 18K tokens, identificar CWEs y senalar la funcion afectada, integrándose como paso de analisis estatico asistido por LLM antes del merge. Su ventana de 32K permite revisar modulos enteros en una sola pasada.
- Triaje de alertas y logs de SIEM: con 13/15 aciertos en el conjunto de triaje del autor, es adecuado para clasificar alertas, priorizar incidentes y redactar resumenes de triaje en ingles o japones, encajando en un flujo SOC automatizado.
- Analisis de malware y ingenieria inversa asistida: lectura de fragmentos de codigo desensamblado o decompilado y explicacion de comportamiento, con 14/15 en el conjunto CTF del autor; util para analistas que necesitan una primera interpretacion rapida.
- Formacion y concienciacion en seguridad: generacion de explicaciones detalladas de vulnerabilidades en japones e ingles, aprovechando el modo de pensamiento extenso para producir material didactico paso a paso.
- Asistente local de seguridad para equipos con GPU de consumo: al caber en 24 GB de VRAM a 32K de contexto (22,2 GiB de pico medido), permite desplegar un asistente especializado en una estacion de trabajo con RTX 4090 o RTX 5090 sin depender de la nube, relevante para datos sensibles de clientes.
- Generacion de informes de pentesting: redaccion de hallazgos, impacto y recomendaciones a partir de notas tecnicas, con soporte bilingue ingles/japones para equipos internacionales.
- Procesamiento por lotes de auditoria de repositorios: con decodificacion a 108,8 tok/s en codigo (RTX 5090, con NextN), es viable escanear grandes volumenes de ficheros en un pipeline nocturno local.

## Benchmarks y rendimiento

El autor publica resultados de su propio conjunto de 80 preguntas de seguridad (34 en ingles, 46 en japones), no publico, ejecutado con temperatura 1.0, top_p 0.95, top_k 20, semilla 1, hasta 8.192 tokens y una sola ejecucion, comparado con el Q4_K_M de philbert440:

| Prueba | Este archivo (17,8 GB) | Q4_K_M de philbert440 (19,0 GB) |
|---|---:|---:|
| Total | 72 / 80 | 71 / 80 |
| Vulnerabilidades sutiles en codigo (CWE + funcion) | 19 / 20 | 19 / 20 |
| Codigo seguro (deberia decir "sin vulnerabilidad") | 8 / 10 | 5 / 10 |
| Triaje de logs / alertas | 13 / 15 | 15 / 15 |
| Ingenieria inversa, lectura CTF | 14 / 15 | 14 / 15 |
| Explicacion en japones | 13 / 15 | 13 / 15 |
| Revision de codigo largo (hasta ~18K tokens) | 5 / 5 | 5 / 5 |
| Preguntas en ingles / japones | 34 / 34, 38 / 46 | 32 / 34, 39 / 46 |
| Falsos positivos / vulnerabilidades omitidas | 2 / 1 | 5 / 0 |

Divergencia KL frente a una conversion Q8_0 propia de los mismos pesos BF16 (8 textos de 1.024 tokens: japones, ingles, codigo y seguridad, 2 de cada, ninguno usado en la imatrix):

| Metrica | Este archivo (17,8 GB) | Q4_K_M de philbert440 (19,0 GB) |
|---|---:|---:|
| KL media | 0,0259 | 0,0250 |
| Mismo token superior | 94,2 % | 93,5 % |

Velocidad medida con Abyss v1.3.244 en RTX 5090 (32 GB, PCIe Gen4 x4), contexto 32K, 512 tokens, greedy, una ejecucion:

| Decodificacion | Codigo | Japones |
|---|---:|---:|
| Con bloque NextN (por defecto) | 108,8 tok/s | 116,6 tok/s |
| Sin bloque NextN (STRATA_GLM_NO_MTP=1) | 76,4 tok/s | 80,3 tok/s |

Tasa de aceptacion de drafts NextN: 75-80 %. VRAM pico a 32K: 22,2 GiB (22.738 MiB). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,2 GiB (22.738 MiB) de pico a 32K de contexto, medido en RTX 5090; el archivo pesa 17,8 GB, por lo que en una GPU de 24 GB queda poco margen para otros procesos.
- GPU recomendadas: RTX 5090 (32 GB, medida por el autor); RTX 4090 (24 GB) es el objetivo declarado de diseno, aunque el autor indica que no lo ha probado en una tarjeta de 24 GB. Para mayor holgura, A100 40 GB o H100.
- RAM del sistema: 32 GB recomendados por el autor para el resto del PC.
- Cabe en GPU de consumo: si, en RTX 4090/5090 de 24-32 GB a 32K de contexto; con contextos menores el margen aumenta.
- Opciones de despliegue: Abyss v1.3.244 o superior (requiere empaquetado previo con tools/iq_pack.py); llama.cpp funciona tal cual (verificado con llama.cpp ac8e1694d y llama-completion). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 108,8 tok/s en codigo y 116,6 tok/s en japones con NextN en RTX 5090; sin NextN, 76,4 y 80,3 tok/s respectivamente. No se ha medido la velocidad en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Calidad (conjunto del autor) | Licencia |
|---|---|---:|---|---|---|
| Este archivo (Qwen3.8-27B-Cyber-24G32G) | 27,3B | 32K | GGUF mixto, 17,8 GB | 72/80; KL 0,0259 | Apache-2.0 |
| philbert440/Qwen3.8-27B-Uncensored-Cyber (Q4_K_M) | 27,3B | no disponible | GGUF Q4_K_M, 19,0 GB | 71/80; KL 0,0250 | Apache-2.0 |
| Qwen3.8-27B (base, BF16/Q8_0) | 27,3B | no disponible | safetensors / GGUF Q8_0 | referencia de KL (0 por definicion) | Apache-2.0 |

La comparacion con modelos de otros autores orientados a seguridad no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Estado BETA: medido en un solo PC (RTX 5090); el autor solicita reportes de otras maquinas y no lo ha probado en una GPU de 24 GB.
- Razonamiento muy largo: mas de 3.000 tokens de media y algunas explicaciones en japones alcanzaron el limite de 8.192 tokens; es necesario configurar max_tokens de 8K o superior o limitar el pensamiento.
- Falsos positivos en codigo seguro: reporta vulnerabilidades inexistentes en 2 de 10 casos del conjunto de prueba; hay que verificar sus hallazgos antes de actuar sobre ellos.
- Vulnerabilidades omitidas: 1 de 20 en el conjunto del autor; no es fiable como unico analizador de seguridad.
- Modelo sin censura en su base: el fine-tune "Uncensored-Cyber" puede producir contenido tecnico sensible; requiere supervision y politicas de uso en produccion.
- Idiomas: solo se documentan ingles y japones; el rendimiento en castellano no esta evaluado y no se declaran idiomas oficialmente.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K): la unica evaluacion es un conjunto privado del autor de 80 preguntas con una sola ejecucion por modelo, por lo que diferencias de una o dos preguntas estan dentro del ruido.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y el credito del modelo corresponde a philbert440 y al equipo de Qwen.
- Dependencia de herramienta: en Abyss requiere empaquetado previo con tools/iq_pack.py; en llama.cpp funciona directamente pero sin medicion de velocidad.
- Contexto de 32K: suficiente para revision de codigo de tamano medio, pero insuficiente para repositorios completos o analisis de trazas muy largas.
- Cero adopcion verificable (0 descargas, 0 likes) en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/zephel01/Qwen3.8-27B-Cyber-24G32G-GGUF
- Modelo base: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber
- Repositorio Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss (reportes de benchmark y calidad): https://github.com/zephel01/Abyss/issues
- Herramienta de conversion trench-gguf: https://github.com/zephel01/trench-gguf
- Imagen de resultados del conjunto de seguridad: https://huggingface.co/zephel01/Qwen3.8-27B-Cyber-24G32G-GGUF/resolve/main/images/security-set.png
- Imagen de tamano y KL: https://huggingface.co/zephel01/Qwen3.8-27B-Cyber-24G32G-GGUF/resolve/main/images/size-kl.png
- Imagen de velocidad de decodificacion: https://huggingface.co/zephel01/Qwen3.8-27B-Cyber-24G32G-GGUF/resolve/main/images/speed.png
