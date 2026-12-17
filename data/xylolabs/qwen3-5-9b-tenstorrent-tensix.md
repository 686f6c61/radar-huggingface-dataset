# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen/Qwen3.5-9B realizada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. El modelo base es un transformer multimodal de 9.000 millones de parametros con arquitectura hibrida que combina atencion clasica y capas DeltaNet, y esta especializado en tareas de imagen-texto-a-texto (pipeline image-text-to-text).

La relevancia de esta ficha radica en que ofrece pesos ya empaquetados en formato de tiles Tensix con cuantizacion block-floating-point (bfloat4_b y bfloat8_b), lo que permite desplegar el modelo en hardware Tenstorrent sin necesidad de conversion previa. Se distribuyen dos variantes: bfp4-packed (9,374 GB empaquetados, KL media de 0,03473 frente a BF16) y bfp8-packed (12,833 GB, KL media de 0,00074). La cuantizacion cubre atencion, DeltaNet y MLP, mientras el resto de tensores permanece en BF16/FP32.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion clasica y capas DeltaNet (multimodal imagen-texto-a-texto) |
| Parametros totales | 9B (heredado del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block-floating-point, tiles Tensix); resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (bfp4-packed/ y bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que mezcla capas de atencion tradicional con capas DeltaNet, un mecanismo de atencion lineal recurrente. Esta combinacion busca reducir el coste computacional del contexto largo manteniendo capacidad expresiva. Al ser un modelo image-text-to-text, incorpora un codificador visual junto al decoder de lenguaje. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada.

La contribucion tecnica de esta ficha es la cuantizacion a tiles Tensix con formatos block-floating-point bfloat4_b y bfloat8_b, realizada mediante el pipeline tensix-bfp-gptq. La cuantizacion afecta a los tensores de atencion, DeltaNet y MLP, dejando el resto en BF16/FP32. El proceso de empaquetado se puede revertir a BF16 con `python -m tensix_bfp.packed unpack`. La evaluacion de fidelidad se realizo sobre 16.312 posiciones en ingles y coreano (plantilla plana y de chat), obteniendo una KL media de 0,03473 para bfp4 y 0,00074 para bfp8 respecto a BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de lenguaje natural en contexto conversacional (soporte de plantilla de chat).
- Capacidades multilingues: la evaluacion cubre ingles y coreano; el resto de idiomas no esta documentado.
- Ejecucion en hardware Tenstorrent Tensix mediante tt-metal, ttnn y tt-forge.
- Compatibilidad con decodificacion greedy verificada contra Transformers (32/32 tokens coincidentes en 1, 2 y 4 chips).
- Soporte de tensor parallelism (TP2 y TP4) para escalar throughput en Blackhole.
- No se documenta soporte explicito de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia multimodal en edge con aceleradores Tenstorrent: el modelo puede procesar entradas de imagen y texto en dispositivos Blackhole p300c (180 W TDP por chip), lo que resulta adecuado para despliegues en entornos con restricciones de consumo energetico (1,214 J/token en bfp4 con 1 chip).
- Servicio de chat de baja latencia en un solo chip: con 60,48 tok/s en tg128 d=0 y 58,23 tok/s con contexto de 4096 tokens en bfp4, es viable para asistentes conversacionales en produccion sobre una unica tarjeta Blackhole.
- Escalado horizontal con tensor parallelism: en configuracion TP4 se alcanzan 124,11 tok/s en tg128 d=0 y 5.667,33 tok/s en prefill pp512, adecuado para cargas de trabajo con muchos usuarios concurrentes.
- Procesamiento por lotes de documentos con imagenes: el pipeline image-text-to-text permite extraer descripciones o respuestas sobre capturas, diagramas o documentos escaneados en pipelines offline.
- Evaluacion de fidelidad de cuantizacion en investigacion: las dos variantes (bfp4 y bfp8) con sus metricas KL publicadas sirven para estudiar el compromiso entre tamano (9,374 GB frente a 12,833 GB) y precision (KL 0,03473 frente a 0,00074).
- Prototipado en hardware alternativo a GPU: al ejecutarse sobre tt-metal/ttnn, permite validar modelos Qwen3.5-9B en infraestructura Tenstorrent sin depender de CUDA.
- Despliegue con presupuesto de memoria ajustado: la variante bfp4-packed reduce el peso empaquetado a 9,374 GB, lo que facilita la carga en dispositivos con memoria limitada.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP/chip, relojes de stock, batch 1, decodificacion de texto trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| bfp8-packed | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| bfp4-packed | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| bfp4-packed | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |

Fidelidad de cuantizacion (KL media frente a BF16 sobre 16.312 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| bfp4-packed | 9,374 | 0,03473 |
| bfp8-packed | 12,833 | 0,00074 |

Verificacion de correccion: en 1 chip (tensix-runner ce67aea) las capas 0, 16 y 31 alcanzan PCC >= 0,999994 y la decodificacion greedy coincide con Transformers en 32/32 tokens para ambas carpetas; en TP2 (f80b900) coincidencia 32/32 con PCC >= 0,999993; en TP4 (c8ea506) la decodificacion trazada coincide con eager en 32/32 tokens.

## Requisitos de hardware

- VRAM/memoria: 9,374 GB empaquetados para bfp4-packed y 12,833 GB para bfp8-packed; el repo completo ocupa 16,7 GB.
- Hardware objetivo: aceleradores Tenstorrent Blackhole (p300c, 180 W TDP por chip) y, segun las etiquetas, tambien Tensix/Wormhole. No esta pensado para GPU NVIDIA/AMD.
- Escalado: soporta 1, 2 (TP2) y 4 chips (TP4) con tensor parallelism.
- Despliegue: tensix-runner (commit ce67aea o posterior) para carga directa; tt-metal, ttnn y tt-forge como stack subyacente; utilidad `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq para desempaquetar a BF16.
- Throughput y latencia: ver tabla de benchmarks (por ejemplo, 60,48 tok/s en tg128 d=0 con 1 chip en bfp4; 124,11 tok/s en TP4).
- Eficiencia energetica: 1,214 J/token en bfp4 con 1 chip; 1,625 J/token en bfp8 con 1 chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Tenstorrent-Tensix (bfp4-packed) | 9B | no disponible | bfloat4_b en tiles Tensix, 9,374 GB | Apache 2.0 | Hugging Face, 95 descargas |
| Qwen3.5-9B-Tenstorrent-Tensix (bfp8-packed) | 9B | no disponible | bfloat8_b en tiles Tensix, 12,833 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BF16/FP32 sin cuantizar | Apache 2.0 | Hugging Face |
| Modelos Qwen3.x 8B-9B en GGUF | ~8-9B | no disponible | Q4/Q5/Q8 GGUF para CPU/GPU | Apache 2.0 (segun variante) | Hugging Face, Ollama |

La ventaja diferencial de esta ficha frente al modelo base es la disponibilidad de pesos ya empaquetados para Tensix, con metricas KL publicadas y verificacion de coincidencia greedy. Frente a cuantizaciones GGUF orientadas a GPU/CPU, esta version esta ligada al ecosistema tt-metal/ttnn y no es portable a CUDA.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al heredar el modelo base Qwen3.5-9B, arrastra los sesgos de este.
- Alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion.
- Contexto e idiomas: la longitud de contexto no esta documentada; la evaluacion de fidelidad solo cubre ingles y coreano, por lo que el comportamiento en castellano u otros idiomas no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y citar Qwen/Qwen3.5-9B; los cambios respecto al base se documentan en NOTICE.
- Hardware: los pesos estan empaquetados como tiles Tensix y no son directamente utilizables en GPU NVIDIA/AMD sin desempaquetado a BF16.
- Precision: la variante bfp4 introduce una KL media de 0,03473 frente a BF16, mayor que la de bfp8 (0,00074); para tareas sensibles a precision conviene bfp8.
- Estado del proyecto: iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Madurez: 95 descargas y 0 likes en el momento de la consulta; el soporte depende de commits concretos de tensix-runner (ce67aea o posterior).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
