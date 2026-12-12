# SuperLogic/Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF es un empaquetado de inferencia listo para motor del modelo Swift-Qwen4-35B-A3B, un derivado de razonamiento eficiente de Qwen4-35B-A3B desarrollado por UkisAI. La aportacion de SuperLogic, autor de este repositorio, no es un modelo nuevo sino una integracion de motor: reorganiza los pesos cuantizados GSQ-RCO IQ3_XXS en el layout trunk-40 que lee de forma nativa el motor Strata/Flash2, y anade una cabeza draft DFlash2 para decodificacion especulativa mediante suffix-drafting orientada a edicion de codigo.

El modelo subyacente es un transformer con arquitectura Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos, afinado para reducir el consumo de tokens de razonamiento: segun la model card original, emplea un 54,2 % menos de tokens de pensamiento (mediana en Terminal-Bench 2.1) manteniendo o mejorando el rendimiento del modelo base en tareas de codigo, matematicas y agentes.

La relevancia practica de este release esta en el objetivo de despliegue: gracias a la cuantizacion IQ3_XXS, el layout trunk-40 y el uso de una tabla de memoria PLE/n-gram, el autor declara que el modelo puede ejecutarse en una GPU de portatil con 8 GB de VRAM, lo que situa un MoE de 35B en el rango de hardware de consumo. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen4-35B-A3B; layout trunk-40 para motor Strata/Flash2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (pesos trunk); IQ4_NL (tabla PLE / memoria n-gram); q4_0 (cabeza draft DFlash2); BF16 (proyector de vision mmproj) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (trunk40.gguf, pack de motor con index, tensores densos, tokenizer y chat template, pack DFlash2, mmproj-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token, lo que permite un coste de computo por token muy inferior al de un modelo denso del mismo tamano. Sobre esa base, UkisAI entreno Swift como derivado de razonamiento eficiente, optimizado para el nivel de esfuerzo `xhigh` y con el objetivo de reducir la verbosidad de la cadena de pensamiento sin degradar la precision. Segun la model card citada, el resultado es una reduccion del 54,2 % en tokens de pensamiento (mediana en Terminal-Bench 2.1) con mejoras de +7,0 pp en Terminal-Bench, +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026 respecto al modelo base. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion de este repositorio es de integracion de inferencia. Los pesos se reorganizan en el layout trunk-40 que el motor Strata lee de forma nativa, se incluye un pack de motor con indice, tensores densos, tokenizer y plantilla de chat, y se anade una cabeza draft DFlash2 (q4_0, `sel4.pack`) junto con un perfil de enrutamiento de expertos (`expert-profile-40x256.bin`) para la cache por capa. La decodificacion especulativa se plantea como suffix-drafting, una variante orientada a edicion de codigo en la que el draft propone continuaciones basadas en sufijos ya presentes en el contexto. La tabla PLE/n-gram IQ4_NL, la cabeza DFlash2, el perfil de expertos y el proyector de vision son identicos a los del release Dflash2 del modelo base y no son especificos de Swift.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), entrenado para esfuerzo `xhigh`.
- Razonamiento eficiente: menor numero de tokens de pensamiento que el modelo base, lo que reduce latencia y coste por respuesta.
- Codigo: mejoras declaradas en LiveCodeBench y Terminal-Bench respecto al base; soporte de edicion de codigo mediante suffix-drafting.
- Matematicas: mejora declarada en AIME 2026 (+1,3 pp sobre el base).
- Tareas agenticas: Terminal-Bench 2.1 como benchmark de referencia del ajuste.
- Vision: incluye proyector `mmproj-BF16.gguf` heredado del modelo base, lo que habilita entrada de imagenes si el motor lo soporta.
- Multilingue limitado a ingles y chino segun los metadatos del repositorio.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Edicion de codigo asistida en local: el suffix-drafting de DFlash2 esta disenado para proponer continuaciones a partir de sufijos del contexto, lo que encaja en tareas de reescritura y parcheo de ficheros sobre una GPU de 8 GB.
- Razonamiento agentico en estaciones de trabajo modestas: el MoE con 3B activos y la cuantizacion IQ3_XXS permiten ejecutar tareas de Terminal-Bench sobre hardware de consumo, util para agentes de terminal y automatizacion de shell.
- Prototipado de agentes de codigo en portatil: con 8 GB de VRAM y 32 GB de RAM recomendados, sirve para desarrollar y depurar pipelines agenticos antes de escalar a infraestructura mayor.
- Asistente de matematicas y razonamiento con presupuesto de tokens ajustado: la reduccion del 54,2 % en tokens de pensamiento abarata el coste por consulta en escenarios de alta concurrencia o facturacion por token.
- Procesamiento de documentacion tecnica bilingue ingles-chino: el soporte declarado de ambos idiomas cubre lectura de especificaciones y generacion de resumenes en entornos con documentacion mixta.
- Analisis de capturas y diagramas tecnicos: el proyector de vision BF16 permite incorporar imagenes al flujo de razonamiento si el motor expone la ruta multimodal.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye cabeza draft, perfil de expertos y pack de motor, lo que facilita reproducir y medir el efecto del suffix-drafting frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las variaciones relativas frente al modelo base declaradas por el autor del modelo original:

| Benchmark | Variacion frente a Qwen4-35B-A3B | Nota |
|---|---|---|
| Terminal-Bench 2.1 | +7,0 pp | Ademas, -54,2 % de tokens de pensamiento (mediana) |
| LiveCodeBench | +7,1 pp | Sin valor absoluto disponible |
| AIME 2026 | +1,3 pp | Sin valor absoluto disponible |

No se han publicado valores absolutos de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible, ni mediciones de latencia o throughput del motor Strata/Flash2.

## Requisitos de hardware

- VRAM: 8 GB o mas en GPU NVIDIA (sm_89 o superior probado segun la model card). La cuantizacion IQ3_XXS y el layout trunk-40 estan pensados para ese objetivo.
- RAM: 32 GB recomendados para cache K/V, expertos y page cache.
- Disco: aproximadamente 30 GB; el repositorio ocupa 12,6 GB.
- SO y runtime: Windows 10/11 o Linux, Python 3.12 o superior.
- GPU recomendadas: el autor cita GPUs de portatil con 8 GB; por arquitectura sm_89+ encajan tarjetas consumer recientes de NVIDIA. No se detallan modelos concretos ni resultados en A100/H100.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 8 GB de VRAM.
- Despliegue: el repositorio esta empaquetado para el motor Strata/Flash2, no para llama.cpp, Ollama, vLLM ni TGI; no se indica compatibilidad con esos runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (este release, GGUF trunk-40) | 35B | 3B | no disponible | Apache-2.0 | Motor Strata/Flash2, 8 GB VRAM |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 (heredada) | Multiples runners; requiere mas VRAM sin cuantizar |
| Swift-Qwen4-35B-A3B (original de UkisAI) | 35B | 3B | no disponible | Apache-2.0 | Pesos originales; sin layout de motor ni drafter |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B | 3B | no disponible | Apache-2.0 | GGUF estandar, sin integracion DFlash2 |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento de modelos alternativos de otros fabricantes. Las diferencias entre las filas son de empaquetado, cuantizacion y motor de inferencia, no de capacidades del modelo.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo nuevo: los pesos proceden de UkisAI/Swift-Qwen4-35B-A3B y, en ultima instancia, de Qwen/Qwen4-35B-A3B. Cualquier limitacion del base aplica aqui.
- El formato esta atado al motor Strata/Flash2; no se declara compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta verificado y previsiblemente sera inferior.
- La cuantizacion IQ3_XXS es agresiva: cabe esperar perdida de precision frente a pesos BF16 o cuantizaciones de 4-5 bits, especialmente en matematicas y codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en modo de razonamiento largo; la reduccion de tokens de pensamiento no elimina este riesgo.
- Los benchmarks citados son variaciones relativas declaradas por el autor del modelo original, sin valores absolutos ni evaluacion independiente en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de copyright de Alibaba Cloud y UkisAI y verificar las condiciones del modelo base.
- La fecha de creacion del repositorio (2026-12-12) y las referencias a Qwen4 y AIME 2026 deben tratarse con cautela hasta confirmar la disponibilidad publica de esos artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF
- Modelo base de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
