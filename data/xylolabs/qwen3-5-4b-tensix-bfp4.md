# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.5-4B realizada por Xylolabs para el acelerador Tensix de Tenstorrent. El modelo original es un modelo multimodal de tipo image-text-to-text con arquitectura que combina atencion estandar, DeltaNet y capas MLP, y esta adaptado para ejecutarse sobre hardware Blackhole mediante la pila tt-metal/ttnn.

La cuantizacion emplea formatos de bloque flotante propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), almacenados como tiles nativos del acelerador. Se distribuyen dos variantes empaquetadas: `bfp4-packed/` (5,474 GB) con una divergencia KL media de 0,04447 frente a BF16, y `bfp8-packed/` (7,258 GB) con una KL de 0,00084, ambas medidas sobre 16.312 posiciones en ingles y coreano.

Su relevancia radica en que permite desplegar un modelo de 4B parametros en hardware Tenstorrent con decodificacion trazada y precision numerica verificada (PCC >= 0,999966 en las capas 0, 16 y 31), ofreciendo una alternativa de inferencia de bajo consumo (69,6 W en un solo chip) frente a GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion estandar, DeltaNet y MLP (segun carpetas de cuantizacion) |
| Parametros totales | 4B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point de Tensix); tensores restantes en BF16/FP32 |
| Idiomas soportados | no disponible (evaluacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles de Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B emplea una arquitectura hibrida que combina capas de atencion estandar con capas DeltaNet (mecanismo de atencion lineal recurrente) y capas MLP. La cuantizacion de Xylolabs se aplica especificamente a las matrices de atencion, DeltaNet y MLP, manteniendo el resto de tensores en BF16 o FP32. Los pesos se almacenan como tiles nativos de Tensix en lugar de tensores convencionales, lo que requiere el runtime `tensix-runner` o el desempaquetado previo con `tensix_bfp.packed unpack`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta variante es el uso de formatos de bloque flotante (`bfloat4_b`, `bfloat8_b`) especificos del acelerador Tensix, que permiten reducir el tamano de los pesos a 5,474 GB (bfp4) o 7,258 GB (bfp8) con una degradacion controlada medida en KL frente a BF16. El modelo soporta decodificacion especulativa con MTP (multi-token prediction) desactivada por defecto en las mediciones publicadas.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes junto con texto (`--image` en tensix-runner).
- Razonamiento multi-paso y modo thinking (etiquetas think en el modelo base).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.5-4B).
- Soporte multilingue (evaluacion KL sobre ingles y coreano; lista completa de idiomas no disponible).
- Inferencia en hardware Tenstorrent Blackhole con decodificacion trazada.
- Compatibilidad con Transformers para verificacion de salidas (greedy decode coincidente 32/32).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos Tenstorrent Blackhole: el modelo esta optimizado para ejecutarse en TT-QuietBox 2 con 1, 2 o 4 chips, alcanzando hasta 178 tok/s en decodificacion sostenida con bfp4 y 4 chips, lo que lo hace adecuado para entornos con restricciones de consumo energetico (69,6 W por chip).
- Procesamiento de imagenes y texto en el borde: al soportar el pipeline image-text-to-text, puede emplearse en tareas de descripcion de imagenes o VQA sobre hardware de bajo consumo.
- Servicio de chat con contexto moderado: con una ventana de contexto no especificada pero orientada a conversaciones multi-turno, puede gestionar dialogos en ingles y coreano con calidad verificada frente a BF16.
- Evaluacion y prototipado en investigacion: la disponibilidad de dos niveles de cuantizacion (bfp4 y bfp8) permite comparar el impacto de la precision numerica en tareas downstream, con metricas KL publicadas.
- Despliegue en entornos con restricciones de memoria: la variante bfp4 (5,474 GB) reduce el espacio de almacenamiento frente a bfp8 (7,258 GB), facilitando la carga en dispositivos con memoria limitada.
- Generacion de codigo y razonamiento en pipelines locales: las capacidades del modelo base Qwen3.5-4B (codigo, matematicas, razonamiento) se preservan tras la cuantizacion, segun la coincidencia de decodificacion greedy 32/32 con Transformers.
- Integracion en flujos de CI/CD para validacion de modelos cuantizados: el runtime tensix-runner y las herramientas de desempaquetado permiten automatizar pruebas de regresion numerica.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| bfp4-packed | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| bfp4-packed | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| bfp8-packed | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |

Metricas de fidelidad numerica:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| bfp4-packed | 5,474 | 0,04447 |
| bfp8-packed | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion KL cubre 16.312 posiciones en ingles y coreano (plantilla simple y de chat). Las capas 0, 16 y 31 alcanzan PCC >= 0,999966 y la decodificacion greedy coincide 32/32 con Transformers.

## Requisitos de hardware

- VRAM/almacenamiento estimado: 5,474 GB (bfp4-packed) o 7,258 GB (bfp8-packed) en disco; el modelo esta disenado para memoria del acelerador Tensix, no para VRAM de GPU convencional.
- GPU recomendadas: no aplica; el modelo esta cuantizado para Tenstorrent Tensix (Blackhole p300c). No se documenta ejecucion en GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible; los formatos `bfloat4_b` y `bfloat8_b` son especificos de Tensix y requieren unpack a BF16 para otros destinos.
- Opciones de despliegue: `tensix-runner` (commit ce67aea o posterior) sobre tt-metal/ttnn; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde tensix-bfp-gptq; verificacion con Transformers.
- Latencia y throughput: ver tabla de benchmarks; en un chip bfp4 se alcanzan 92,52 tok/s sostenidos con 69,6 W y 0,752 J/tok. En 4 chips, 178,04 tok/s con 207 W y 1,163 J/tok.
- Configuraciones soportadas: 1 chip, 2 chips (TP2) y 4 chips (TP4); la imagen y texto (`--image`) requiere tensix-runner 75a66da o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tensix-BFP4 | 4B | no disponible | bfloat4_b / bfloat8_b (Tensix) | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | BF16/FP32 | Apache 2.0 | GPU/CPU genericos |
| Otras cuantizaciones de Qwen3.5-4B (GPTQ, AWQ, GGUF) | 4B | no disponible | 4/8 bits estandar | Apache 2.0 | GPU consumer / CPU |

La ventaja diferencial de esta variante es la integracion nativa con Tensix y las metricas de fidelidad numerica publicadas (KL 0,04447 en bfp4 y 0,00084 en bfp8). Frente a cuantizaciones GGUF o GPTQ, no es portable a GPUs sin desempaquetado previo. No se dispone de datos comparativos de rendimiento frente a otras variantes cuantizadas del mismo modelo base.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos estan empaquetados como tiles de Tensix; no son directamente utilizables en GPUs o CPUs sin desempaquetado a BF16.
- Divergencia numerica: la variante bfp4 presenta una KL media de 0,04447 frente a BF16, notablemente superior a la de bfp8 (0,00084); puede degradar tareas sensibles a la precision.
- Idiomas: la evaluacion KL solo cubre ingles y coreano; el rendimiento en otros idiomas no esta verificado.
- Contexto: la longitud de contexto del modelo base no se especifica en la informacion disponible.
- Sesgos y alucinacion: no se documentan analisis de sesgos ni tasas de alucinacion para esta variante; se heredan las limitaciones del modelo base Qwen3.5-4B.
- Licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y citar Qwen/Qwen3.5-4B; los cambios respecto al base se detallan en NOTICE.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Runtime: requiere tensix-runner ce67aea o posterior; versiones anteriores pueden no cargar los tiles empaquetados.
- MTP desactivado en las mediciones publicadas; el rendimiento con MTP activado no esta documentado.
- Recuento de parametros sin verificar: el tamano de 4B proviene del nombre del modelo base, no de un recuento auditado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
