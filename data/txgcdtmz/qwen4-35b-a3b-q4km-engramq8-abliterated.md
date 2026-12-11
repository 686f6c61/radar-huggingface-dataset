# txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros totales y 3 mil millones activos por token, al que se anade una tabla PLE (per-layer embedding) de 20,5 mil millones de parametros. Esta ficha concreta, publicada por el usuario txgcdtmz, es una cuantizacion GGUF de un unico archivo construida a partir de la version abliterated (sin rechazo) de SC117 y de la tabla engram Q8_0 oficial de Unsloth.

El modelo resuelve el problema de desplegar un MoE de gran contexto en hardware modesto: combina pesos UD-Q4_K_M (mezcla de Q4_K, Q5_K y Q8_0) con una tabla PLE en Q8_0 de 21,76 GB, lo que eleva el archivo a 45,42 GB pero mejora la precision de la consulta de la tabla frente a la version IQ4_NL de 11,5 GB del repositorio original. Soporta hasta 1.048.576 tokens de contexto segun el autor, con configuraciones probadas a 512K, 416K, 256K y 128K.

Su relevancia actual radica en que integra en un solo GGUF todos los componentes necesarios (incluida la tabla engram), simplifica el despliegue en llama.cpp y en el motor Strata, e incorpora decodificacion especulativa DFlash2 con mediciones reales en una RTX 4060 Laptop de 8 GB. La licencia Apache-2.0 facilita su uso comercial, aunque la naturaleza abliterated elimina las salvaguardas de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla PLE / n-gram (engram) y soporte de decodificacion especulativa DFlash2 y MTP |
| Parametros totales | 56.376.690.560 (~56,4 mil millones, incluyendo tabla PLE) |
| Parametros activos | 3 mil millones (MoE, 35B totales de tronco + 20,5B PLE) |
| Longitud de contexto | 1.048.576 tokens (modelo); probado a 512K, 416K, 256K y 128K |
| Tipos de cuantizacion | Pesos UD-Q4_K_M (Q4_K / Q5_K / Q8_0 mixtos); tabla PLE en Q8_0; KV cache int8, q4_0 o fp16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 45,42 GB, 912 tensores) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35 mil millones de parametros en el tronco y 3 mil millones activos por token, a la que se suma una tabla PLE (per-layer embedding) de 20,5 mil millones de parametros almacenada como tensor `per_layer_token_embd.weight` con forma 128 x 160003584. Esta tabla funciona como memoria n-gram por capas que se consulta durante la inferencia; en esta ficha se sustituye la tabla IQ4_NL de 11,5 GB del repositorio de SC117 por la tabla engram Q8_0 oficial de Unsloth de 21,76 GB, con mayor precision de consulta.

Los pesos provienen de la cuantizacion Unsloth Dynamic UD-Q4_K_M de la version abliterated de SC117, sin modificacion de los valores numericos: la fusion con `llama-gguf-split --merge` solo reescribe la cabecera del contenedor y los offsets de los tensores. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo base original. La innovacion tecnica destacable es la integracion de la tabla engram en el mismo archivo y el soporte de decodificacion especulativa DFlash2 (verificada por el modelo objetivo, con texto identico bajo los mismos parametros de muestreo) y de MTP como runtime heredado.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno en chino e ingles.
- Generacion de codigo, incluida la produccion de proyectos completos: el autor documenta la generacion de una escena Three.js funcional en una sola peticion.
- Modo de razonamiento con etiquetas think, que incrementa el consumo de tokens en tareas de codigo.
- Contexto largo de hasta 1.048.576 tokens, con configuraciones practicas entre 128K y 512K.
- Consulta de tabla PLE / n-gram por capas para mejorar la coherencia en secuencias largas.
- Decodificacion especulativa DFlash2 con capa borrador externa (no incluida en el repositorio).
- Soporte de MTP (multi-token prediction) como runtime opcional heredado.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de aplicaciones web completas: el modelo puede producir proyectos autocontenidos (HTML y JavaScript) a partir de una sola peticion, como demuestra el ejemplo de la escena Three.js generada con 1,548 millones de tokens de entrada y 59.000 de salida en unos 21 minutos.
- Analisis de documentos extensos: con 512K tokens de contexto y la configuracion de calidad baseline, puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion.
- Asistentes conversacionales de dominio especifico en chino e ingles: la tabla PLE Q8_0 mejora la consulta de memoria n-gram, lo que resulta util en dialogos largos con terminologia recurrente.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar el comportamiento sin rechazo y comparar con la version alineada en entornos controlados.
- Evaluacion de tecnicas de decodificacion especulativa: las configuraciones DFlash2 a 128K, 256K, 416K y 512K permiten medir el impacto de la capa borrador en velocidad y aceptacion sobre hardware de gama media.
- Despliegue en estaciones de trabajo con GPU de 8 GB: las mediciones del autor en una RTX 4060 Laptop con 32 GB de RAM muestran 68,1 tok/s a 18K y 65,2 tok/s a 90K con la configuracion de 128K y DFlash2, lo que habilita prototipado local de agentes de codigo.
- Procesamiento por lotes de textos largos en servidores con llama.cpp: la tabla PLE puede residir en CPU (`-ot per_layer_token_embd=CPU`) mientras los pesos se descargan en GPU, lo que reduce los requisitos de VRAM.

## Benchmarks y rendimiento

El autor publica mediciones de decodificacion en una RTX 4060 Laptop de 8 GB con 32 GB de RAM, cuantizacion Q4_K_M, tabla PLE Q8_0, KV cache int8 y Strata 0.1.77:

| Configuracion | Cache de expertos | Decodificacion 18K (tok/s) | Decodificacion 90K (tok/s) | Lectura en frio 90K | Codigo corto (tok/s) |
|---|---:|---:|---:|---:|---:|
| 512K sin DFlash2 | 1152 | 51,0 | no disponible | no disponible | 51,0 |
| 512K con DFlash2 | 648 | 60,3–61,1 | 50,1 | 247,7 s | 91,8 |
| 416K con DFlash2 | 760 | 65,8 | 59,7 | 57,4 s | 80,0 |
| 256K con DFlash2 (rope nativo) | 880 | 67,4 | 62,1 | 52,4 s | 73,6 |
| 128K con DFlash2 (rope nativo) | 1080 | 68,1 | 65,2 | 45,6 s | 78,3 |

Notas del autor: las configuraciones de 512K y 416K emplean YaRN con factor 2; las de 256K y 128K usan la longitud nativa de entrenamiento. La KV cache `q4_0` resulta mas lenta (57,5 tok/s a 18K y 61,3 tok/s a 90K) y `fp16` tambien (65,2 tok/s a 18K, con el doble de memoria KV). El runtime MTP rinde 46–51 tok/s a 18K con una tasa de aceptacion en codigo de 0/239, por debajo de DFlash2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 45,42 GB; con `-ngl 99` y la tabla PLE en CPU, los pesos del tronco cuantizados rondan los 23,66 GB, por lo que se recomienda un minimo de 24 GB de VRAM para descarga completa en GPU.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB), RTX 3090 (24 GB) para descarga completa; RTX 4060 Laptop de 8 GB funciona con descarga parcial y tabla PLE en CPU, segun las mediciones del autor.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con descarga completa; en tarjetas de 8 GB solo con descarga parcial y PLE en CPU o memoria mapeada.
- Opciones de despliegue: llama.cpp (version con soporte del tokenizador qwen4, b12971 o PR #33626 en adelante), motor Strata 0.1.77 o superior con layout `qwen4exp`, y conversion previa con `tools/qwen4_split_gguf.py` para separar el tronco de 40 capas.
- Latencia y throughput: 68,1 tok/s a 18K y 65,2 tok/s a 90K con la configuracion de 128K y DFlash2 en RTX 4060 Laptop; lectura en frio de 90K en 45,6 s con esa misma configuracion. La configuracion de 512K con DFlash2 tarda 247,7 s en la lectura en frio de 90K bajo presion de memoria del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated | 56,4B totales (3B activos + 20,5B PLE) | 1.048.576 | GGUF unico Q4_K_M + PLE Q8_0 | Apache-2.0 | Hugging Face, 776 descargas |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (3B activos) + PLE IQ4_NL 11,5 GB | 1.048.576 | GGUF por shards | Apache-2.0 (segun modelo base) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (3B activos) | 1.048.576 | GGUF, incluye tabla engram Q8_0 separada | Apache-2.0 (segun modelo base) | Hugging Face |

La diferencia principal frente a SC117 es la tabla PLE en Q8_0 (21,76 GB frente a 11,5 GB en IQ4_NL), que mejora la precision de consulta a costa de 10,24 GB adicionales de almacenamiento. Frente a unsloth, esta ficha integra la tabla engram en el mismo archivo y aplica la ablacion de rechazo. No se dispone de datos de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que no cuenta con alineacion de seguridad y puede generar contenido inapropiado. El autor lo restringe a investigacion y evaluacion.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de tasa de alucinacion en la informacion disponible.
- Idiomas: solo chino e ingles; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Contexto: las configuraciones de 512K y 416K requieren YaRN con factor 2, lo que puede degradar la calidad frente a la longitud nativa; la configuracion de 128K no admite sesiones de 136K tokens.
- Hardware: la tabla PLE Q8_0 de 21,76 GB debe residir en CPU o mapearse desde disco, lo que incrementa la latencia de lectura en frio y la presion sobre la memoria del sistema.
- Dependencia de herramientas: requiere llama.cpp con soporte del tokenizador qwen4 (b12971 o superior) o el motor Strata 0.1.77 o posterior; la capa borrador DFlash2 no se distribuye en el repositorio y debe descargarse por separado.
- Integridad: la verificacion debe hacerse con `checksums.sha256`; el proceso de fusion no altera los valores de los pesos, pero el archivo combina dos fuentes distintas.
- Licencia: Apache-2.0 permite uso comercial, pero la ausencia de alineacion traslada al desplegador la responsabilidad sobre el filtrado de salidas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/txgcdtmz/qwen4-35b-a3b-q4km-engramq8-abliterated
- Modelo base abliterated de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cuantizaciones oficiales de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Capa borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pull request del tokenizador qwen4 en llama.cpp: PR #33626 (referenciado en la model card, sin URL directa disponible)
