# ProprietaryLegal/Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-GGUF

## Resumen

Volta sPLIt · DeepSeek-V4.1-Flash-1017-8xV100-GGUF es un kit de despliegue (serving kit) publicado por PLI Labs, el brazo de investigación abierta de Proprietary Legal Intelligence, para ejecutar el modelo DeepSeek-V4.1-Flash-1017 en ocho GPU NVIDIA V100-SXM2 de 32 GB con paralelismo de pipeline 2 y tensorial 4 (PP2 x TP4). El repositorio no contiene pesos propios: reutiliza sin modificar los ficheros GGUF de ISTA-DASLab y añade la configuración de servidor, los parches y las mediciones necesarias para servir el modelo en hardware Volta (sm70), una arquitectura que las pilas de inferencia modernas suelen dejar fuera de soporte.

El modelo base es un Transformer de mezcla de expertos (MoE) con capacidad de razonamiento extendido (etiquetas think) y modo de pensamiento configurable. El interés de esta publicación es práctico: demuestra que un modelo de esta categoría puede servirse en V100 con decodificación especulativa, manteniendo los expertos enrutados en memoria de GPU y las tablas Engram en memoria de host, con velocidades de lectura de prompt de hasta 2.222 tokens por segundo y decodificación de 80 a 215 tokens por segundo según el tipo de texto.

Es relevante ahora porque buena parte de la infraestructura instalada en organizaciones (y en el sector legal, nicho de su autor) sigue siendo Volta, y este kit documenta con cifras reproducibles qué rendimiento cabe esperar en ese parque de hardware. El proyecto está en evolución: la model card indica que el repositorio de GitHub apunta ya a una versión de reemplazo (Volta 8X AmPLIfy, en formato EXL3) y que la build de noviembre de 2026 queda en una rama archivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capacidad de razonamiento y tablas Engram en memoria de host |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens (medido en barrido de 1K a 256K) |
| Tipos de cuantizacion | GGUF cuantizado (la build de reemplazo usa EXL3); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros de ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente, DeepSeek-V4.1-Flash-1017, es un Transformer de mezcla de expertos con modo de pensamiento activable (etiquetas think) y un parámetro de esfuerzo de razonamiento. En este kit de despliegue, los expertos enrutados residen en la memoria de las ocho GPU V100-SXM2 (32 GB cada una) y las tablas Engram permanecen en memoria de host. La topología de servicio combina paralelismo de pipeline en dos etapas (PP2) con paralelismo tensorial de grado cuatro (TP4), y la decodificación especulativa se usa para acelerar la generación: con pensamiento desactivado se aceptan del orden de 4,70 tokens por ronda en salida de código con decodificación greedy.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF, DPO u otras técnicas de alineación: la model card de este repositorio documenta exclusivamente la configuración de servicio y las mediciones de rendimiento, no el entrenamiento. La innovación destacable de esta publicación es de ingeniería: la adaptación a sm70 (Volta), el reparto de memoria entre GPU y host y la decodificación especulativa calibrada por tipo de texto, con un registro de mediciones reproducible en el repositorio.

## Capacidades

- Generación de texto en modo conversacional y de instrucciones.
- Modo de razonamiento configurable (pensamiento activado o desactivado, con parámetro de esfuerzo/effort).
- Generación de código: evaluada sobre el código fuente Python de vLLM como prompt de referencia.
- Salida estructurada: generación de JSON, evaluada con elementos de LegalBench como líneas JSON.
- Texto legal y prosa textual de gran longitud: procesa documentos de hasta 256K tokens de contexto.
- Decodificación especulativa integrada en el servidor de inferencia.
- Soporte de integración con vLLM como motor de servicio.
- Multilingüe y tool calling: no confirmado en la información disponible.
- Visión y audio: no consta soporte en la información disponible.

## Casos de uso

- Análisis de contratos y expedientes judiciales: con una ventana de 256K tokens, el modelo puede ingerir un contrato completo o un expediente extenso en una sola petición; en las pruebas, la lectura de documentos legales de 256K alcanza 2.197-2.222 tokens por segundo y la decodificación hasta 103,1 tokens por segundo, suficiente para resúmenes y respuestas en cuestión de minutos.
- Aprovechamiento de hardware V100 ya instalado: organizaciones con servidores de 8x V100-SXM2 pueden servir un modelo MoE moderno sin migrar a A100/H100, gracias a la topología PP2xTP4 y al reparto de las tablas Engram en memoria de host.
- Generación de código en pipelines internos: con pensamiento desactivado el modelo produce código a 194-215 tokens por segundo en prompts de 1K-128K, y con pensamiento activado a 125-143 tokens por segundo, adecuado para asistentes de código con latencia interactiva.
- Extracción y estructuración de datos: la salida JSON alcanza 195-212 tokens por segundo (pensamiento desactivado) en prompts de hasta 128K tokens, útil para convertir documentos legales o corporativos en registros estructurados a gran escala.
- Concurrencia con decodificación especulativa: el modelo de reemplazo (Volta 8X AmPLIfy, EXL3) incorpora "amplificación" de la decodificación especulativa, pensada para mejorar el rendimiento en escenarios de servicio con especulación.
- Conversación y asistencia sobre documentación larga: con prompts de chat sobre novelas completas (Les Misérables) el sistema sostiene 80-110 tokens por segundo hasta 256K de contexto, lo que permite asistentes sobre corpus documentales propios.
- Referencia de ingeniería para portar modelos MoE a hardware antiguo: los parches y el registro de mediciones sirven a equipos que necesiten reproducir el despliegue o adaptarlo a otras configuraciones de V100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio publica medidas de rendimiento del servidor, no de precisión de la tarea. Se resume a continuación lo medido el 2026-11-05 en 8x V100-SXM2 32 GB (150 W por tarjeta, reloj máximo 1.522 MHz, greedy, 1.024 tokens de salida, pensamiento desactivado salvo indicación):

| Prompt (tokens) | Primer token | Lectura de prompt (tok/s) | Código (tok/s) | Estructurado (tok/s) | Legal (tok/s) | Prosa (tok/s) | Chat (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1K | 1,22 s | 820-948 | 215,0 | 202,5 | 117,6 | 89,2 | 95,1 |
| 4K | 3,26 s | 1.245-1.264 | 194,9 | 195,6 | 111,6 | 92,9 | 103,4 |
| 16K | 10,4 s | 1.574-1.583 | 201,8 | 212,7 | 105,6 | 95,8 | 110,7 |
| 64K | 30,9 s | 2.111-2.132 | 194,1 | 196,3 | 108,3 | 92,1 | 94,7 |
| 128K | 59,2 s | 2.198-2.220 | 182,8 | 196,5 | 110,9 | 91,1 | 95,8 |
| 256K | 118,7 s | 2.197-2.222 | 160,0 | 179,7 | 103,1 | 84,1 | 80,5 |

Con pensamiento activado (esfuerzo 50), la decodificación en código baja a 106,3-143,6 tokens por segundo y el primer token se mantiene en el mismo orden (1,2 s a 1K; 119,0 s a 256K). En prompts cortos con pensamiento desactivado, la salida de código alcanza 213,1 tokens por segundo en greedy (rango 211,8-213,3) y 196,8 en muestreo con temperatura 1 (rango 188,3-203,8), con 4,70 tokens aceptados por ronda de especulación en greedy.

## Requisitos de hardware

- VRAM: el kit está diseñado para 8x V100-SXM2 de 32 GB (256 GB en total); los expertos enrutados caben en GPU y las tablas Engram quedan en memoria de host. La VRAM mínima para configuraciones menores no está documentada.
- GPU recomendadas: NVIDIA V100-SXM2 32 GB (sm70), 8 unidades; no se documentan configuraciones para A100, H100 ni GPUs de consumo.
- GPU de consumo: no disponible; el kit no documenta despliegue en RTX 3090/4090 ni similares.
- Despliegue: servidor compatible con vLLM con decodificación especulativa y topología PP2xTP4; los puntos de entrada, parches y pasos están en el repositorio de GitHub enlazado.
- Latencia y rendimiento: primer token entre 1,22 s (prompt de 1K) y 118,7 s (prompt de 256K); lectura de prompt de 820 a 2.222 tokens por segundo según longitud; decodificación de 80,5 a 215,0 tokens por segundo según tipo de texto y modo de pensamiento. Throughput concurrente no documentado (las medidas son con una petición a la vez).
- Consumo: las pruebas se realizaron con 150 W por tarjeta y techo de reloj de 1.522 MHz.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta sPLIt · DeepSeek-V4.1-Flash-1017-8xV100-GGUF | Kit de servicio / GGUF sobre DeepSeek V4.1 Flash | 256K tokens | 80-215 tok/s en 8x V100 (ver tabla) | Apache 2.0 | Hugging Face y GitHub (PLI Labs) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | Pesos GGUF del mismo modelo base | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | Hugging Face |
| Volta 8X AmPLIfy DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4 | Build de reemplazo, formato EXL3, con amplificación especulativa | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha | GitHub y Hugging Face (referenciado como nueva versión) |

No hay en la información disponible comparaciones frente a otros modelos MoE servidos en V100 ni frente a alternativas en A100/H100.

## Limitaciones y advertencias

- El repositorio "no contiene pesos": si los ficheros fuente de ISTA-DASLab se retiran o cambian, el kit deja de ser reproducible tal y como se documenta; las revisiones concretas se listan en la model card.
- Es una build de serving específica: las cifras se midieron con una petición en curso cada vez, greedy y 1.024 tokens de salida; no hay datos de concurrencia, latencias bajo carga ni throughput agregado.
- Todas las pruebas usan hardware V100-SXM2 con reloj limitado a 1.522 MHz y 150 W por tarjeta; otros perfiles de frecuencia o potencia pueden variar el rendimiento.
- La build está envejecida por diseño: el repositorio de GitHub apunta ya a una versión de reemplazo (1214, EXL3) y la de este repositorio (1017) reside en una rama archivada; nuevas instalaciones deberían evaluar la versión vigente.
- La licencia Apache 2.0 figura en los metadatos del repositorio y del modelo base, pero must be verified por el usuario contra la ficha del modelo base antes de uso comercial; no se documentan restricciones adicionales.
- No hay información sobre sesgos, idiomas soportados ni calidad en tareas concretas: las mediciones son de velocidad, no de precisión, y el riesgo de alucinación o de salida incorrecta no está caracterizado en la ficha.
- La ventana de 256K implica costes altos de prefill: un prompt de 256K tarda casi dos minutos en producir el primer token en esta configuración.
- El pensamiento activado reduce la velocidad de decodificación en código y JSON (106-144 tok/s frente a 160-215 tok/s desactivado) y, según la model card, acepta menos borradores por ronda de especulación.
- La ficha no documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-GGUF
- Repositorio GitHub (Volta sPLIt, enlazado como fuente completa): https://github.com/ProprietaryLegal/Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-SXM2-PP2xTP4
- Rama archivada de la build 1017 (enlace de la model card): https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4/tree/volta-split-1017
- Build de reemplazo Volta 8X AmPLIfy (EXL3): https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- PLI Labs (autor): https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
