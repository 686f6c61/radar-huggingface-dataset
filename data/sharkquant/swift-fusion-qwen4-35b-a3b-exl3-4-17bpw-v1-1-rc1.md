# SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1

## Resumen

Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1 es un checkpoint cuantizado en EXL3 a 4,17 bits por peso de un modelo de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica SharkQuant como release de investigacion (v1.1-rc1) sobre el modelo base SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16, con la etiqueta experimental.

El modelo deriva de la receta Mako Pro, que fusiona adaptadores de Fable 5, DeepSeek V4.1 Flash y Kimi K3 con peso equitativo y fuerza de merge 1,00, elimina el adaptador GLM de la receta Speed e incrusta la mezcla en 90 proyecciones Gated DeltaNet de Swift sin tocar pesos de atencion ni de expertos, de modo que no requiere LoRA en tiempo de ejecucion.

Su relevancia es de infraestructura local: el checkpoint completo pesa 20,28 GB y esta pensado para ejecutarse con xe-serve 0.16.0 sobre una unica GPU Intel Arc Pro B70, incluyendo un kernel EXL3 nativo para Arc. El autor reporta, frente al baseline Swift en el mismo formato, un +3,45 % de precision en codigo, +2,70 % en depuracion multiarchivo y un -7,45 % de tokens de razonamiento, a costa de un -0,17 % relativo de precision global (intervalo de confianza que incluye cero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con proyecciones Gated DeltaNet; cuantizacion EXL3 de 4,17 bpw |
| Parametros totales | 35B (denominacion del modelo) |
| Parametros activos | 3B (denominacion A3B del modelo) |
| Longitud de contexto | No especificada de forma individual; la configuracion de prueba usa 8 slots compartiendo 524.288 tokens de contexto (65.536 por slot) y chunks de prefill de 4.096 tokens |
| Tipos de cuantizacion | EXL3, 4,17 bits por peso (unica version publicada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (seis archivos indexados), tokenizer, configuracion y metadatos de cuantizacion; 20,28 GB comprimidos |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de la familia Qwen4 (35B-A3B) que incorpora proyecciones Gated DeltaNet, es decir, mecanismos de atencion lineal con estado recurrente combinados con atencion clásica y capas de expertos. La variante EXL3 aplica cuantizacion de pesos a 4,17 bits por peso mediante el formato EXL3, gestionado por el runtime xe-serve y compatible con kernels especificos para Intel Arc.

Sobre el entrenamiento original del modelo base no hay informacion en la documentacion disponible (ni numero de tokens, ni composicion del dataset, ni metodos de alineamiento como RLHF o DPO). Lo que si se documenta es el proceso de fusion: se parte del BF16 SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16, se elimina el adaptador GLM de la receta Speed, se conceden pesos iguales a Fable 5, DeepSeek V4.1 Flash y Kimi K3 y se reduce la fuerza de merge de 1,50 a 1,00; el blend resultante se integra en 90 proyecciones Gated DeltaNet de Swift mientras los pesos de atencion y de expertos permanecen intactos, con lo que no hace falta cargar LoRA en inferencia.

## Capacidades

- Generacion de texto y razonamiento en modo de esfuerzo bajo ("low reasoning effort" en las pruebas del autor), evaluado en siete dominios: codigo, depuracion multiarchivo, matematicas, ciencia, finanzas cuantitativas, planificacion y uso exacto de herramientas.
- Generacion y depuracion de codigo en escenarios de varios archivos; es el ambito donde el autor reporta la mayor mejora frente a Swift (+3,45 % en codigo y +2,70 % en depuracion).
- Razonamiento encadenado con conteo de tokens de razonamiento; el modelo gasta un 7,45 % menos que el baseline en la tarea medida.
- Uso de herramientas (tool use) en modo exacto, aunque ligeramente por debajo de Swift (-1,07 %).
- Planificacion multietapa y matematicas, con precision relativa algo inferior al baseline (-2,31 % y -1,70 %).
- Decodificacion especulativa compatible con el runtime: las pruebas usan un techo de borrador de 7 tokens ("Glimpse adaptativo").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo "thinking" explicito: no disponibles.

## Casos de uso

- Asistente de programacion local: con 35B-A3B en EXL3 y 20,28 GB de peso cabe en una sola Intel Arc Pro B70, lo que permite autocompletar y revisar codigo sin depender de API externa; el punto de partida medido es su ventaja en codigo y depuracion.
- Depuracion de repositorios multiarchivo: el modelo se capacito y evaluo en depuracion entre archivos con contexto compartido de 524.288 tokens en ocho slots, util para pipelines que analizan un proyecto completo y cruzan referencias entre ficheros.
- Agentes con llamada a herramientas: el soporte de tool use en modo exacto se puede emplear en agentes de shell o de API internas, aunque el autor advierte de revisar las llamadas generadas antes de usarlas.
- Generacion de codigo en CI/CD: el runtime xe-serve con chunks de prefill de 4.096 tokens y slots concurrentes permite atender varias peticiones de revisión de parches en paralelo sobre la misma GPU.
- Analisis tecnico con presupuesto energetico: la receta prioriza respuestas correctas por minuto y consumo de GPU por respuesta, adecuada para despliegues donde la electricidad y la latencia importan tanto como la precision.
- Prototipado de investigacion sobre fusion de modelos: al publicarse BF16 base, Swift y Mako Speed en el mismo formato, sirve para reproducir experimentos de merge de adaptadores sin entrenamiento adicional.
- Generacion asistida en entornos aislados: al ser Apache-2.0 y distribuirse en un unico directorio de 20,28 GB, se puede desplegar en estaciones de trabajo con Intel Arc sin acceso a Internet.

## Benchmarks y rendimiento

Los resultados publicados son relativos al baseline SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw y medidos con xe-serve 0.16.0, Glimpse adaptativo, esfuerzo de razonamiento bajo, temperatura 0, semilla 472, limite de 512 tokens, KV INT8 y ocho slots. No son benchmarks estandar (MMLU, HumanEval, GSM8K), sino una evaluacion interna sobre prompts sinteticos en siete dominios con igual peso.

| Metrica relativa frente a Swift | Mako Pro | Mako Speed |
|---|---:|---:|
| Respuestas correctas por minuto | +7,16 % | +9,13 % |
| Energia de GPU por respuesta correcta | -6,51 % | -8,26 % |
| Tokens de razonamiento | -7,45 % | -9,53 % |
| Precision en codigo y depuracion | +3,03 % | 0,00 % |
| Precision global | -0,17 % | -1,11 % |

| Precision relativa por dominio frente a Swift | Mako Pro | Mako Speed |
|---|---:|---:|
| Codigo | +3,45 % | -1,38 % |
| Depuracion multiarchivo | +2,70 % | +1,08 % |
| Matematicas | -1,70 % | -3,41 % |
| Ciencia | 0,00 % | +3,85 % |
| Finanzas cuantitativas | -2,52 % | -1,68 % |
| Planificacion | -2,31 % | -3,47 % |
| Uso exacto de herramientas | -1,07 % | -3,21 % |

El autor aclara que el intervalo de confianza al 95 % de la diferencia de precision global frente a Swift (-1,64 a +1,43 puntos porcentuales) incluye el cero, por lo que esta ejecucion no determina ganador de precision; si lo hace en respuestas por minuto (+3,47 % a +10,93 %) y en energia por acierto (-9,64 % a -3,23 %). Frente a Mako Speed, Pro logra +0,95 % de precision relativa con algo menos de respuestas por minuto y mas energia por resolucion, diferencia de precision de +0,79 puntos (intervalo -0,64 a +2,29). Las ganancias en codigo y depuracion se califican como exploratorias y Pro no supero el criterio preespecificado para sustituir a Speed.

## Requisitos de hardware

- Tamano del checkpoint: 20,28 GB en disco, mas aproximadamente 22,5 GB de activos externos del runtime segun el autor; se recomiendan al menos 21 GB libres solo para el peso.
- VRAM estimada: el modelo completo en EXL3 cabe en los 32 GB de una Intel Arc Pro B70; con KV en INT8 y 524.288 tokens de contexto repartidos en ocho slots, el consumo adicional de cache no esta cuantificado.
- GPU recomendadas: Intel Arc Pro B70 (entorno de medida oficial), con soporte mediante kernels EXL3 de xe-serve 0.16.0. Otras GPU consumer o de centro de datos: no disponibles en la documentacion.
- Opciones de despliegue: xe-serve 0.16.0 con decoder EXL3 para Arc. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la decodificacion mejora menos del 1 % frente a Swift; en el conjunto de la prueba se registran +7,16 % de respuestas correctas por minuto y -6,51 % de energia de GPU por acierto frente a Swift. Los tiempos absolutos por token no se publican.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de referencia | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1 (este) | 35B totales, 3B activos | No especificado (pruebas con 65.536 por slot) | -0,17 % relativo frente a Swift; +3,45 % en codigo | Apache-2.0 | EXL3 4,17 bpw, safetensors, 20,28 GB, publico en HF |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales, 3B activos | No disponible | Receta Pro original en EXL3 | Apache-2.0 en la coleccion (segun model card) | EXL3 4,17 bpw |
| SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales, 3B activos | No disponible | -1,11 % relativo global; +9,13 % de respuestas por minuto frente a Swift | Apache-2.0 en la coleccion (segun model card) | EXL3 4,17 bpw |
| SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales, 3B activos | No disponible | Baseline de la comparacion | Apache-2.0 en la coleccion (segun model card) | EXL3 4,17 bpw |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16 | 35B totales, 3B activos | No disponible | Sin cuantizar; modelo base del fine-tuning | Apache-2.0 en la coleccion (segun model card) | BF16, safetensors |

No hay comparativa publicada frente a modelos externos a la familia SharkQuant/Qwen4 en la informacion disponible.

## Limitaciones y advertencias

- Release de investigacion (v1.1-rc1) y etiqueta experimental: no esta indicado para produccion sin validacion propia.
- La precision global frente a Swift no es concluyente: el intervalo al 95 % incluye el cero (-1,64 a +1,43 puntos porcentuales) y el modelo pierde en matematicas, finanzas cuantitativas, planificacion y uso exacto de herramientas.
- El autor califica las mejoras en codigo y depuracion como exploratorias y recomienda revisar codigo y llamadas a herramientas antes de usarlas.
- Las pruebas se realizaron con prompts sinteticos, temperatura 0, esfuerzo de razonamiento bajo y limite de 512 tokens; el comportamiento con otras cargas, runtimes o precisiones puede variar.
- Idiomas soportados no disponibles: no se puede asumir calidad en castellano sin evaluacion.
- Runtime especifico: depende de xe-serve 0.16.0 y de activos externos de unos 22,5 GB; la compatibilidad con otros motores no esta documentada.
- No se establece idoneidad para decisiones de alto riesgo, como operativa de trading, en las pruebas del autor.
- Licencia Apache-2.0: permite uso comercial, pero los derechos sobre los modelos cuyos adaptadores se fusionaron (Fable 5, DeepSeek V4.1 Flash, Kimi K3) no se detallan en la informacion proporcionada.
- Sesgos conocidos y riesgo de alucinacion: no se han publicado analisis especificos.

## Enlaces

- Repositorio principal: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1
- Modelo base en BF16: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Mako Pro EXL3 4.17 bpw: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Mako Speed EXL3 4.17 bpw: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Baseline Swift EXL3 4.17 bpw: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Coleccion SharkQuant Mako Qwen4 Fusion Series: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Carpeta del checkpoint (seis safetensors indexados): https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw/tree/main/SharkQuant-Swift-Fusion-v1.1-rc1/model
