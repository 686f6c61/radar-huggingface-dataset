# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn7 es un derivado del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje multimodal (image-text-to-text) de arquitectura MoE (Mixture of Experts) con 35 000 millones de parametros totales y 3 000 millones de parametros activos, desarrollado por el equipo de Qwen (Alibaba). Tyne-kor aplica sobre los pesos BF16 originales una modificacion con la herramienta Heretic 2.1.0 (ARA) para reducir drasticamente la tasa de rechazos (refusals) ante peticiones consideradas dañinas, preservando la distribucion de salida del modelo original mediante restricciones de divergencia KL en tres posiciones de la respuesta.

La version publicada es una cuantizacion de 4 bits en formato GGUF (Q4_K_M) de 35,18 GB de archivos principales, pensada para ejecutarse en GPU con apoyo de memoria RAM del sistema. El modelo conserva la capacidad vision-language del original, soporta ingles y coreano, y se distribuye bajo licencia Apache 2.0. La relevancia actual reside en que la reduccion de rechazos se ha realizado con controles mas estrictos que la version anterior (KL medido al inicio, mitad y final de la respuesta, cada uno por debajo de 0,04), lo que busca minimizar el deterioro del comportamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal vision-language |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4-bit (Q4_K_M); la familia incluye tambien 2-bit GGUF, Basalt NVFP4 y Basalt MXFP8 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de arquitectura Mixture of Experts con 35B parametros totales y 3B activos por token, lo que permite un coste computacional de inferencia cercano al de un modelo denso de 3B pese a la capacidad de representacion de un modelo de 35B. Es multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text) y genera texto. Los detalles concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La modificacion aplicada por Tyne-kor emplea Heretic 2.1.0 en modo ARA (Adaptive Refusal Ablation) sobre los pesos BF16 originales. Se busca un adaptador LoRA de rango 24 sobre las capas 20 a 38 (19 capas), afectando a 32 matrices de pesos (un 23,8 % menos que la version anterior). El proceso de seleccion recorrio 319 ensayos de busqueda completados en diez estudios con configuraciones variadas, de los cuales nueve cumplieron los criterios finales con el modo thinking desactivado. Los criterios de calificacion fueron: divergencia KL media inferior a 0,04 en tres posiciones (inicio, mitad y final de la respuesta) y como maximo 10 rechazos de 100 prompts dañinos. Tras la busqueda, el adaptador se fusiona en los pesos BF16 y posteriormente se cuantiza a GGUF 4-bit.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Procesamiento de imagen y texto (vision-language, pipeline image-text-to-text).
- Generacion de codigo y matematicas (heredadas del modelo base Qwen4-35B-A3B).
- Soporte de tool calling / function calling (heredado del modelo base).
- Razonamiento agente y multi-step (heredado del modelo base).
- Capacidades multilingues limitadas a ingles y coreano segun la model card.
- Modo thinking (etiquetas think) presente en el modelo base; la evaluacion de rechazos de esta version se realizo con el modo thinking desactivado.
- Reduccion sustancial de rechazos: de 88/100 a 7/100 en los 100 prompts dañinos de Heretic (medido antes de fusionar y cuantizar).

## Casos de uso

- **Atencion al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo y entrada de imagenes (por ejemplo, capturas de pantalla o fotos de productos), aprovechando su naturaleza vision-language y su ventana de contexto del modelo base (longitud concreta no disponible).
- **Generacion de codigo en produccion**: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o explicar codigo, con la ventaja de que la reduccion de rechazos evita bloqueos innecesarios en tareas tecnicas legitimas.
- **Analisis de documentos con imagenes**: al aceptar image-text-to-text, es adecuado para extraer informacion de facturas, formularios o diagramas combinados con texto, en flujos de automatizacion documental.
- **Asistentes de investigacion sin filtros excesivos**: investigadores que necesitan explorar temas sensibles (seguridad, medicina, derecho) pueden usar el modelo sin que rechace sistematicamente consultas legitimas, gracias a la tasa de rechazo reducida a 7/100.
- **Despliegue en hardware consumer con cuantizacion**: el GGUF Q4_K_M de 35,18 GB permite ejecutar el modelo en una GPU con 24 GB de VRAM mas RAM del sistema, o en configuraciones con offload, usando llama.cpp y Ollama.
- **Prototipado de agentes multimodales**: su combinacion de MoE (3B activos, bajo coste por token), vision y tool calling lo hace apto para prototipos de agentes que interpretan imagenes y ejecutan herramientas en entornos de desarrollo.
- **Traduccion y asistencia bilingue ingles-coreano**: el soporte explicito de en y ko permite tareas de traduccion y generacion en esos dos idiomas.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los de la busqueda de Heretic (medidos sobre el modelo BF16 editado, antes de fusionar y cuantizar):

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Rechazos en 100 prompts dañinos (frases de rechazo, thinking cerrado) | 88 / 100 | 7 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inofensivos) | 0 (por definicion) | 0,0292 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0280 |
| Divergencia KL en el token final de respuesta | 0 | no disponible (el texto se corta en la model card) |
| Matrices de pesos modificadas | 0 | 32 (23,8 % menos que la version anterior) |
| Tamano del adaptador | no aplica | LoRA rango 24, capas 20-38 (19 capas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el GGUF Q4_K_M ocupa 35,18 GB de archivos principales; se necesita aproximadamente esa cantidad entre VRAM y RAM del sistema (el autor indica "para una GPU mas RAM del sistema"). La variante 2-bit GGUF reduce el tamano a 26,43 GB (24,9 % menos).
- **GPU recomendadas**: no disponibles de forma explicita; por tamano, se requiere una GPU con al menos 24 GB de VRAM (RTX 4090, RTX 3090) combinada con RAM del sistema, o GPUs de datacenter (A100 40/80 GB, H100) para carga completa en VRAM.
- **Cabe en consumer GPU**: si, en GPUs de 24 GB o mas con offload parcial a RAM del sistema; no cabe integramente en GPUs de 16 GB o menos sin cuantizacion adicional (2-bit) u offload agresivo.
- **Opciones de despliegue**: llama.cpp (formato GGUF nativo), Ollama, y en general cualquier runtime compatible con GGUF; las variantes Basalt NVFP4 y Basalt MXFP8 requieren el conversor oficial de Basalt v0.7.2.
- **Latencia y throughput estimados**: no disponibles. Al ser MoE con 3B parametros activos, el coste por token es inferior al de un modelo denso de 35B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo original con 88/100 rechazos en prompts dañinos |
| Este modelo (Dn7) | 35B totales / 3B activos | no disponible | Apache 2.0 | 7/100 rechazos, KL 0,029/0,028/0,027, GGUF 4-bit |
| Version anterior (trial 78, dic. 2026) | 35B totales / 3B activos | no disponible | Apache 2.0 | 5/100 rechazos, KL 0,0619 al primer token, 42 matrices modificadas |
| Qwen4-35B-A3B-Heretic-GGUF (Basalt/GGUF) | 35B totales / 3B activos | no disponible | Apache 2.0 | Release previa de la misma serie, 35,18 GB en 4-bit |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Aviso de carga en curso**: la model card indica explicitamente que la subida y verificacion de archivos esta en progreso y que algunos archivos pueden faltar; no se recomienda descargar ni usar hasta que desaparezca el aviso.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; la cuantizacion a 4 bits puede introducir degradacion adicional respecto al BF16.
- **Sesgos conocidos**: no disponibles en la informacion proporcionada; la eliminacion de rechazos puede incrementar la probabilidad de generar contenido sensible o inapropiado si no se aplican filtros externos.
- **Limitaciones de idioma**: solo ingles y coreano segun la model card; el rendimiento en castellano no esta verificado.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y hereda sus terminos; conviene revisar la licencia del modelo base.
- **Caveat de produccion**: el propio autor reconoce que las mejoras en conversaciones largas, codigo, uso de herramientas y estabilidad de agentes "quedan por establecer mediante uso practico"; no hay benchmarks estandar publicados.
- **Modo thinking**: las mediciones de rechazo se realizaron con thinking desactivado; el comportamiento con thinking activado no esta caracterizado.
- **Contexto**: la longitud de contexto no esta disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para tareas de contexto muy largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de reduccion de rechazos): https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de compatibilidad Basalt: https://github.com/jesdga95/basalt/issues/1540
