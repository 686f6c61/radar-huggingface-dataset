# SeniorGrandMaster/Nanbeige4.3-33B-Heretic-NVFP4-Basalt

## Resumen

Nanbeige4.3-33B-Heretic-NVFP4-Basalt es un paquete de inferencia (pack) para el motor Basalt que contiene el modelo Nanbeige4.3-33B en su variante Heretic (una abliteración del modelo base) cuantizado en NVFP4. Lo publica el usuario SeniorGrandMaster y deriva del checkpoint de sakamakismile/Nanbeige4.3-33B-Heretic-NVFP4, a su vez un fine-tune del Nanbeige4.3-33B original. El pack no recuantiza: traslada bit a bit los códigos FP4, sus escalas y el embedding de tokens tal como los guarda el checkpoint, y solo redondea una vez la cabeza de salida de BF16 a FP8 E4M3.

El modelo subyacente es un transformer denso de tipo LlamaForCausalLM con 52 capas de atención con grouped-query attention (56 cabezas de consulta frente a 8 de clave/valor, anchura 128), FFN SwiGLU densa de 22016, RoPE completo sobre las 128 dimensiones con theta 1.2e8 y un vocabulario Metaspace de 166.912 entradas. Su contexto nativo es de 524.288 tokens. La variante Heretic aplica ingeniería de representación sobre el flujo residual para reducir la tasa de rechazo.

La relevancia de este pack es doble: por un lado demuestra la viabilidad de ejecutar un modelo de 33B en cuantización NVFP4 sobre una única GPU consumer Blackwell (RTX 5090 de 32 GB) a 78 tokens por segundo; por otro, es el pack sobre el que se construyó y probó el soporte de arquitectura Llama plana del motor Basalt 0.7.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso LlamaForCausalLM (52 capas, GQA 56/8 cabezas, SwiGLU 22016, RoPE completo theta 1.2e8) |
| Parametros totales | 33B (aproximado, segun el nombre del modelo base; no se detalla cifra exacta) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens nativos; en la practica ~100K posiciones con KV int8 en 32 GB |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por grupo de 16 y FP32 por matriz) en pesos de atención y MLP; lm_head en FP8 E4M3; embedding en BF16; normas en F32; KV cache fp16 o int8 |
| Idiomas soportados | en, zh, tr (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PACK.basalt (formato propietario del motor Basalt); checkpoint origen NVFP4 |
| Tamano del repo | 20,9 GB (pack de 19,47 GiB, 836 tensores, 7 secciones) |
| Motor de inferencia | basalt 0.7.3 |
| Hardware de referencia | 1x RTX 5090 32 GB, CUDA 13.5, PCIe 5.0 x16 |
| SHA256 del pack | d1bf8fd1d498113b0aba16ea0cd94d1d0074d461888062e8a4d371ab56f9e587 |

## Arquitectura y entrenamiento

La arquitectura es la familia Llama plana: 52 capas con atención grouped-query (56 cabezas de consulta y 8 de clave/valor de 128 dimensiones, sin mitad de puerta), FFN SwiGLU densa de dimensión 22016, RoPE aplicado sobre las 128 dimensiones completas con theta 1.2e8 y sin q/k norm, sin puerta de atención, sin expertos enrutados, sin torre de visión ni capa MTP. El vocabulario es Metaspace de 166.912 entradas y la plantilla de chat es ChatML con bloque de razonamiento (etiquetas think) y llamadas a herramientas en XML y JSON.

El pack no entrena nada: convierte el checkpoint NVFP4 de forma bit a bit. Los tensores de atención (q, k, v, o) y de MLP (gate, up, down) se almacenan como NVFP4_PLANES con códigos E2M1, escala UE4M3 cada 16 elementos y escala FP32 por matriz; el lm_head se redondea una sola vez a filas F8_E4M3 con escala FP32 por fila; el embedding se mantiene en BF16 paginado en RAM del host (2,23 GiB); las normas se guardan en F32 exactas. Las activaciones de prompt se ejecutan en W4A4 con escalado por token.

La variante Heretic es una abliteración mediante ingeniería de representación sobre el flujo residual, dirigida a la dirección de rechazo, aplicada en las capas [12, 36) con rango ARA de 50 y peso preservado de 0,9. Segun la model card del checkpoint, la divergencia KL del primer token frente al modelo base es de 0,006947 y la tasa de rechazo baja de 99/100 a 12/100.

## Capacidades

- Generación de texto en inglés, chino y turco, con soporte de razonamiento explícito mediante etiquetas think.
- Llamadas a herramientas (tool calling) en formato XML y JSON, con plantilla ChatML.
- Razonamiento multi-paso con modo de pensamiento activable o desactivable.
- Capacidad multilingüe limitada a los tres idiomas declarados (en, zh, tr).
- Generación de código y matemáticas (capacidad esperable del modelo base, no verificada en los benchmarks del pack).
- Inferencia en una sola GPU consumer Blackwell a 78 tokens por segundo en decodificación densa.
- KV cache con cuantización int8 o fp16, con hasta ~100K posiciones en 32 GB.
- Sin visión, sin audio, sin capa MTP y sin drafter especulativo en este pack.

## Casos de uso

- Asistente de razonamiento local en una RTX 5090: el pack arranca en 7,4 segundos y decodifica a 78 tok/s, lo que permite desplegar un modelo de 33B en una estación de trabajo sin servidores dedicados.
- Generación de código asistida en el IDE: el soporte de tool calling en XML y JSON y la plantilla ChatML permiten integrarlo en pipelines de agente que invocan funciones del editor o del sistema de compilación.
- Atención al cliente automatizada multilingüe: cubre inglés, chino y turco con contexto de hasta ~100K posiciones en int8, suficiente para conversaciones multi-turno con historial largo.
- Procesamiento de documentos extensos: el contexto nativo de 524.288 tokens permite ingerir contratos, informes o bases de código completas, aunque en 32 GB el límite práctico ronda las 100K posiciones con KV int8.
- Investigación en seguridad y alineación: la variante Heretic con tasa de rechazo reducida (12/100 frente a 99/100) sirve para estudiar comportamientos de abliteración y su impacto en la calidad general.
- Prototipado de agentes con razonamiento explícito: el bloque think permite separar la traza de razonamiento de la respuesta final, útil en pipelines de evaluación y depuración de agentes.
- Evaluación de cuantización NVFP4: el pack traslada el checkpoint bit a bit, lo que lo convierte en referencia para medir el error introducido solo por la cabeza FP8 en la pila NVFP4 de Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del pack solo reporta métricas de ejecución y de la abliteración:

| Metrica | Valor |
|---|---|
| Carga del pack | 19,4 GiB leidos en 7,4 s (17,2 GiB VRAM + 2,2 GiB RAM paginada) |
| Decodificacion | 78 tok/s (densa, sin drafter) |
| Smoke tests | 6/6 (identidad, turco con thinking visible, ingles, chino, thinking off, tool call get_weather) |
| KV int8 | 107,2 KiB por posicion; 65.536 de contexto caben en 91.981 posiciones |
| KL primer token (Heretic vs base) | 0,006947 |
| Tasa de rechazo (Heretic) | 12/100 (frente a 99/100 del base) |
| KLD de referencia (Qwen3.8-27B, misma pila) | 0,024-0,032; top-1 92-93% |
| KLD de referencia (pack 8B Q8_0, misma familia) | 0,0044 ± 0,0002; top-1 98,35 ± 0,05% |

## Requisitos de hardware

- VRAM estimada: 17,2 GiB para pesos en VRAM mas 2,2 GiB de embedding en RAM del host paginada (total 19,4 GiB de lectura).
- GPU recomendada: RTX 5090 de 32 GB (Blackwell), la unica configuracion medida. Requiere soporte NVFP4 y CUDA 13.5.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB. No se documenta su comportamiento en GPUs de menor VRAM.
- Multi-GPU: no soportado; el motor rechaza los modos peer y split porque la ruta densa no tiene nada que repartir en una segunda tarjeta.
- Despliegue: exclusivamente mediante el motor Basalt 0.7.3 (`basalt serve <pack> --kv int8 --max-context 65536`). No hay pesos en safetensors ni GGUF, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78 tok/s en decodificacion densa; con `--kv-resident N` y desbordamiento a RAM paginada la velocidad cae a ~1 tok/s por el relectura de ~54,5 GB por token sobre PCIe 5.0 x16 (~55 GB/s medidos).
- Contexto practico: ~100K posiciones con KV int8 en 32 GB; ~50K con fp16. El contexto nativo de 524.288 requiere ~52 GiB solo de KV en int8, inalcanzable en una tarjeta de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Heretic-NVFP4-Basalt | 33B densos | 524.288 nativo; ~100K practico | NVFP4 + FP8 lm_head | Apache-2.0 | Solo Basalt 0.7.3 |
| Nanbeige4.3-33B (base) | 33B densos | 524.288 | BF16 (original) | Apache-2.0 | Multiples motores |
| sakamakismile/Nanbeige4.3-33B-Heretic-NVFP4 | 33B densos | 524.288 | NVFP4 | Apache-2.0 | Motores con soporte NVFP4 |
| Qwen3.8-27B (referencia de la misma pila Basalt) | 27B densos | no disponible | NVFP4 | no disponible | Basalt |

La comparativa se limita a variantes del mismo modelo base porque no se han publicado datos de benchmarks que permitan contrastar rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La calidad frente a la referencia BF16 no se ha medido todavia; el unico redondeo anadido por Basalt es la cabeza de salida FP8.
- La abliteración Heretic reduce la tasa de rechazo de 99/100 a 12/100, lo que puede degradar el alineamiento y la seguridad del modelo en produccion; el propio autor advierte que estas cifras no establecen la calidad general de razonamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- El contexto nativo de 524.288 tokens no es alcanzable en 32 GB: el limite practico es ~100K posiciones con KV int8 y ~50K con fp16.
- Solo se soportan los idiomas en, zh y tr; el rendimiento en castellano no esta verificado.
- El pack solo funciona con el motor Basalt 0.7.3; no hay formatos alternativos (safetensors, GGUF) para otros motores.
- Sin drafter especulativo ni capa MTP, por lo que no se puede activar decodificacion especulativa con este pack.
- Solo texto: no hay codificador de vision y la opcion de vision del motor no tiene nada que ejecutar.
- Restringido a una unica GPU; no hay soporte multi-GPU.
- El KV cache solo admite fp16 o int8; los modos nvfp4 y k8v5 se rechazan porque las cabezas Llama son de 128 dimensiones y esos modos esperan 256.
- Licencia Apache-2.0 permite uso comercial, pero la abliteracion puede contravenir politicas de uso aceptable en despliegues sensibles.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/SeniorGrandMaster/Nanbeige4.3-33B-Heretic-NVFP4-Basalt
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Checkpoint Heretic NVFP4 de origen: https://huggingface.co/sakamakismile/Nanbeige4.3-33B-Heretic-NVFP4
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de precision para arquitectura Llama: https://github.com/jesdga95/basalt/blob/main/docs/precision/llama.md
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
