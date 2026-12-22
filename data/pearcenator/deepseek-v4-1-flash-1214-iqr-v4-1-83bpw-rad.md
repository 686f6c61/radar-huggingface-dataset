# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD es una cuantización de muy baja precisión (1,83 bits por peso) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Pearcenator bajo el formato propietario Radiance (`.rad`). El paquete combina un tronco de 40 bloques cuantizados en IQR-V4 de tasa mixta con un drafter especulativo nativo MXFP4 (bloques 40 a 42), cabezal de lenguaje en IQ8R, torre de visión en BF16 completa y una tabla Engram en IQ4_NL, todo dentro de un contenedor de 236,09 GiB.

Su relevancia radica en que demuestra que un modelo de la familia DeepSeek V4.1 puede servirse íntegramente en VRAM y RAM de consumo profesional: el autor lo verifica en 4 GPU RDNA4 de 32 GiB (128 GiB de VRAM, 256 GiB de RAM) y en 2 GPU de 32 GiB (64 GiB de VRAM, 128 GiB de RAM), sin derrame a NVMe. Incluye receta de cuantización reproducible, perfiles de enrutamiento de expertos por capa, configuración YAML probada y benchmarks BetterBench.

El modelo base es un MoE de DeepSeek; el autor no publica en esta ficha el número de parámetros totales ni activos, ni la longitud de contexto nativa, aunque las configuraciones verificadas operan con 400K y 128K tokens de contexto respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base DeepSeek-V4.1-Flash-1214) con tronco cuantizado IQR-V4, MLA y expertos compartidos en INT8 rotado (i8a8h), torre de visión BF16 y drafter especulativo DSpark nativo MXFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 400K tokens en config TP4 (4x32 GiB); 128K tokens en config TP2 (2x32 GiB) |
| Tipos de cuantizacion | 1,83 bpw en tronco (IQR-V4 de tasa mixta ponderada por tráfico), MXFP4 nativo en drafter, INT8 rotado (i8a8h) en MLA y expertos compartidos, IQ8R en cabezal LM, IQ4_NL en tabla Engram, BF16 en torre de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), contenedor de 236,09 GiB; incluye `dspark-conf.bin` y plantilla de chat minja `.jinja` |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: cuantiza el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) y atención multi-cabezal latente (MLA), más una torre de visión que se conserva en BF16 sin cuantizar. La cuantización divide el modelo en bloques: los bloques 0 a 39 forman el tronco en IQR-V4 a 1,83 bpw de tasa mixta, mientras que los bloques 40 a 42 constituyen un drafter especulativo DSpark en MXFP4 nativo, descrito por el autor como sin pérdida. El cabezal de lenguaje usa IQ8R y la tabla Engram (memoria de contexto extendido) se cuantiza a IQ4_NL y reside en RAM.

La innovación técnica principal es el uso de decodificación especulativa con un drafter cuantizado en MXFP4 y un cabezal de confianza estático entrenado (`dspark-conf.bin`, 526 KB) que ajusta la profundidad de verificación por token. Se acompaña de cinco optimizaciones para RDNA4 habilitadas por defecto en RadianceTP4-Lab (`PREFETCH_KB=16384`, `CHAIN_MAX_ROWS=64`, `DEC_MAP_MIN=64`, `ENGRAM_AHEAD`, `EP_BALANCE`) y de un perfil de enrutamiento de expertos por capa (43 capas) usado para fijar expertos en VRAM. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento configurable mediante `reasoning_effort` (niveles low, medium, high y max; por defecto medium y high se mapean ambos a 75, y con `RADIANCE_DS41_EFFORT_TIERS=1` se desbloquean cuatro niveles distintos: 25, 50, 75 y 100).
- Razonamiento multi-paso y modo de pensamiento extendido, con etiquetas think gestionadas por la plantilla de chat minja incluida.
- Generación y edición de código, matemáticas y edición de ficheros, medidos en los benchmarks BetterBench (categorías code, math, file_edit, json).
- Capacidades de visión mediante la torre BF16 conservada sin cuantizar.
- Memoria de contexto extendido mediante la tabla Engram residente en RAM, con ventanas verificadas de hasta 400K tokens en TP4.
- Decodificación especulativa integrada mediante DSpark y cabezal de confianza adaptativo.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de inferencia local en estaciones de trabajo con GPU RDNA4: el paquete está verificado en 4x Radeon AI PRO R9700 (128 GiB VRAM) y 2x R9700 (64 GiB VRAM) con configuraciones YAML listas, lo que permite desplegar un modelo de la familia DeepSeek V4.1 sin GPU de centro de datos.
- Procesamiento de documentos largos: con 400K tokens de contexto en TP4 y Engram residente en RAM, el modelo puede resumir, extraer y razonar sobre contratos, informes o bases de código completas en una sola pasada; el benchmark de summarization rinde 130,4 t/s en TP4.
- Generación y edición de código asistida: las categorías code (123,9 t/s) y file_edit (163,0 t/s) en TP4 muestran un rendimiento adecuado para asistentes de edición de ficheros en IDE o pipelines de revisión de código.
- Razonamiento matemático y resolución de problemas: la categoría math alcanza 150,6 t/s en TP4 y 70,6 t/s en TP2, útil para tutores automáticos o verificación de cálculos.
- Atención al cliente multi-turno con contexto largo: la categoría chat rinde 104,8 t/s en TP4 y 46,3 t/s en TP2, con TTFT p50 de 114 ms en TP4, suficiente para conversaciones interactivas con historial extenso.
- Servicio concurrente en producción: con 16 peticiones simultáneas el throughput agregado es de 277,8 t/s en TP4 (32/32 ok), adecuado para backends de API con varias sesiones activas.
- Procesamiento de imágenes con descripción textual: la torre de visión en BF16 permite tareas de visión-lenguaje sin degradación por cuantización en esa parte del modelo.
- Evaluación de cuantizaciones de baja precisión: el paquete incluye receta reproducible, JSON de KLD a 16K y benchmarks crudos, útil para investigadores que comparan esquemas de cuantización sub-2 bpw.

## Benchmarks y rendimiento

Calidad de cuantización (KLD a 16K frente a E4M3 nativo, 16.812 posiciones de token en 13 documentos):

| Metrica | Valor |
|---|---|
| KLD medio | 0,011615 |
| KLD mediano | 0,005215 |
| KLD p99 | 0,089795 |
| Acuerdo top-1 | 94,71% |
| Perplejidad | 6,0148 (0,99789x frente a E4M3 nativo) |

BetterBench 26.12.2.2 en 4x R9700 (128 GiB VRAM, 256 GiB RAM, 20 pasadas por categoría, 360/360 ok):

| Metrica | Resultado |
|---|---|
| Decode combinado | 125,4 t/s (+10,1 t/s frente a V1) |
| Update p99 | 25,3 ms |
| TTFT p50 | 114 ms (-65 ms frente a V1) |
| Agregado a 16 concurrentes | 277,8 t/s (+18,0% frente a baseline de dic. 18) |
| Prefill en frío a 64.000 tok | 6.404,7 t/s (+29,7% frente a baseline) |

Desglose por categoría en TP4: json 171,3; file_edit 163,0; math 150,6; summarization 130,4; code 123,9; chat 104,8; reasoning 100,5; prose 87,2 t/s.

BetterBench en 2x R9700 (64 GiB VRAM, 128 GiB RAM, 5 pasadas, 120/120 ok, sin derrame a NVMe):

| Metrica | Resultado |
|---|---|
| Decode combinado | 58,3 t/s (+24,5% en prose frente a V1 TP2) |
| Prefill en frío a 16K | 3.040,0 t/s (+32,6% frente a V1 TP2) |
| Concurrencia c=1 / c=2 / c=4 | 56,7 / 64,6 / 60,4 t/s |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 128 GiB en configuración TP4 (4x32 GiB) para 400K de contexto y 16 secuencias; 64 GiB en configuración TP2 (2x32 GiB) para 128K de contexto y 4 secuencias; el contenedor `.rad` ocupa 236,09 GiB en disco.
- RAM del sistema: 256 GiB en TP4 (Engram residente en RAM); 128 GiB en TP2; la matriz de presets cubre tp1 a tp4 con 64, 96, 128, 192 y 256 GiB de RAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, 32 GiB), verificadas en configuraciones de 2 y 4 unidades. No hay datos de compatibilidad con NVIDIA (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: no disponible; el paquete está orientado a GPU RDNA4 de 32 GiB, no a tarjetas de consumo de 24 GiB o menos.
- Despliegue: motor Radiance v2.12.0 (build recomendado `bf947001` en la rama main) dentro del repositorio Pearcenator/RadianceTP4-Lab, con configuraciones YAML listas para TP4 y TP2 y una matriz de 20 celdas para otros niveles de RAM. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 114 ms y update p99 de 25,3 ms en TP4; decode combinado de 125,4 t/s en TP4 y 58,3 t/s en TP2; prefill en frío de 6.404,7 t/s a 64K en TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD (este) | no disponible | 400K (TP4) / 128K (TP2) | 125,4 t/s TP4; 58,3 t/s TP2; KLD medio 0,0116 | MIT | Hugging Face, formato `.rad` |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1214 V1 RAD (versión anterior del mismo autor) | no disponible | no disponible | 115,3 t/s TP4 (inferido de +10,1 t/s de V2); TTFT p50 179 ms | MIT | Hugging Face (referenciada en la model card) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,83 bpw introduce pérdida de calidad medible: KLD medio de 0,0116 y acuerdo top-1 del 94,71% frente a E4M3 nativo, con un p99 de KLD de 0,0898 que indica colas de degradación en algunos tokens.
- El formato `.rad` y el motor Radiance son específicos del autor; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere builds recientes de RadianceTP4-Lab: versiones anteriores a `bf947001` tienen errores en `reasoning_effort` que pueden rebajar silenciosamente los niveles max, xhigh o los valores por defecto de YAML a high (75), manejar mal valores enteros 1 a 100 o filtrar `RADIANCE_DS41_EFFORT_TIERS=1` a modelos que no son DeepSeek.
- La verificación se ha realizado exclusivamente en GPU RDNA4 (R9700); no hay datos de funcionamiento en NVIDIA u otras arquitecturas.
- El modelo base es un MoE de DeepSeek; no se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- La licencia MIT del paquete de cuantización no necesariamente cubre el modelo base; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación por la comunidad es mínima.
- Los benchmarks publicados son del autor (BetterBench propio) y no incluyen evaluaciones académicas estándar, lo que dificulta la comparación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor: https://github.com/Pearcenator/RadianceTP4-Lab
