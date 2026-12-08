# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una version cuantizada del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs y optimizada especificamente para la ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo conserva la arquitectura transformer densa del Llama 3.1 original con 8.030.261.248 parametros, pero sustituye parte de los pesos en bf16 por formatos de bloque en coma flotante (bfloat4_b y bfloat8_b) propios del stack tt-metal/ttnn.

La variante BFP4 (identificada en el nombre como Down8) aplica bfloat4_b a las proyecciones de atencion y a las proyecciones gate y up del MLP, mientras que la proyeccion down del MLP se mantiene en bfloat8_b y el resto de pesos permanece en bf16. Esta combinacion reduce el peso empaquetado a 6,967 GB, frente a los 9,517 GB de la variante BFP8 completa, con un coste de calidad medido como divergencia KL media de 0,03860 frente a bf16 sobre 8.184 posiciones de texto en ingles y coreano.

El interes de esta publicacion es practico: permite desplegar un Llama 3.1 de 8B en hardware Tenstorrent con un formato de cuantizacion nativo del acelerador, algo que hasta ahora requeria conversion manual. No es un modelo nuevo ni reentrenado, sino un artefacto de despliegue que mantiene el tokenizador, la ventana de contexto de 128.000 tokens y las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y gate/up del MLP, bfloat8_b en down del MLP, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (empaquetado para tt-metal/ttnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), activacion SwiGLU en el MLP y normalizacion RMSNorm. No hay cambios estructurales respecto al modelo base; la intervencion de Xylolabs se limita al proceso de cuantizacion post-entrenamiento (PTQ) mediante su herramienta tensix-bfp-gptq, que produce pesos en formato block floating point empaquetados para el layout TILE_LAYOUT de ttnn.

No se dispone de informacion sobre el dataset de calibracion mas alla de la indicada para la evaluacion de KL: 8.184 posiciones de texto plano en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No hubo reentrenamiento ni ajuste fino adicional; el modelo es el checkpoint preentrenado de Llama 3.1 8B, sin plantilla de chat. La innovacion tecnica principal es el uso de bfloat4_b en las proyecciones de mayor coste computacional manteniendo bfloat8_b en la proyeccion down del MLP, lo que equilibra la reduccion de memoria con la preservacion de calidad.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo preentrenado, sin plantilla de chat).
- Razonamiento general y respuesta a instrucciones heredados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, segun las capacidades del checkpoint original.
- Soporte multilingue en los ocho idiomas declarados: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion nativa sobre NPU Tenstorrent Tensix mediante ttnn, con conversion directa a bfloat4_b y bfloat8_b.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para cargarse directamente en NPU Wormhole o Blackhole con ttnn, lo que permite ejecutar inferencia de Llama 3.1 8B en aceleradores Tensix sin conversion manual de pesos.
- Servicio de generacion de texto en produccion con restricciones de memoria: la variante BFP4 ocupa 6,967 GB empaquetados, lo que facilita alojar el modelo en memoria DRAM de la NPU y deja margen para el KV cache de contextos largos.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Traduccion y generacion multilingue: con soporte para ocho idiomas, resulta adecuado para pipelines de localizacion o atencion al cliente en espanol, portugues, frances, italiano y aleman.
- Prototipado de aplicaciones sobre Llama 3.1 en entornos de investigacion con hardware Tenstorrent, aprovechando la reduccion de huella de memoria frente a bf16.
- Evaluacion comparativa de calidad de cuantizacion: la metrica KL publicada (0,03860 frente a bf16) permite usar el modelo como referencia para medir el impacto de BFP4 en tareas de generacion.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| BFP4 (atencion y gate/up en bfloat4_b, down en bfloat8_b) | 6,967 | 0,03860 |
| BFP8 (atencion y MLP en bfloat8_b) | 9,517 | 0,00095 |

La divergencia KL se calculo sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,967 GB para la variante BFP4 empaquetada y 9,517 GB para BFP8, mas el espacio de KV cache segun la longitud de contexto utilizada.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), con el stack tt-metal/ttnn.
- No esta pensado para GPU consumer; la ejecucion en CUDA requeriria de-cuantizar los pesos a bf16 (aproximadamente 16 GB), lo que anula la ventaja del formato.
- Opciones de despliegue: ttnn (carga directa con `ttnn.as_tensor` y `ttnn.bfloat4_b`/`ttnn.bfloat8_b`), scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repositorio, y carga via `transformers` para inspeccion en bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 (este) | 8,03B | 128.000 | BFP4/BFP8 empaquetado | Llama 3.1 | Tenstorrent Tensix |
| meta-llama/Llama-3.1-8B (base) | 8,03B | 128.000 | bf16 | Llama 3.1 | GPU/CPU generico |
| Variante BFP8 del mismo repo | 8,03B | 128.000 | BFP8 empaquetado | Llama 3.1 | Tenstorrent Tensix |

No se dispone de datos de rendimiento de benchmarks estandar para comparar cuantitativamente con otras cuantizaciones (por ejemplo, Q4_K_M de llama.cpp) mas alla de la referencia de KL mencionada en la model card.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no responde de forma conversacional sin ajuste o prompt engineering adicional.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03860 frente a bf16, superior a la de BFP8 (0,00095); puede degradar tareas sensibles a precision como matematicas o generacion de codigo.
- El modelo esta empaquetado para tt-metal/ttnn; su uso fuera de hardware Tenstorrent requiere de-cuantizacion y pierde las ventajas de memoria.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales) y obligaciones de atribucion ("Built with Llama").
- Riesgo de sesgos y alucinaciones heredado del modelo base Llama 3.1 8B; no se documenta ninguna mitigacion adicional.
- La evaluacion de calidad se limita a texto en ingles y coreano; el comportamiento en el resto de idiomas declarados no esta verificado en la model card.
- Los scripts auxiliares (`pack_tensix.py`, `verify_grid.py`) se distribuyen bajo Apache-2.0, mientras que los pesos mantienen la licencia Llama 3.1.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmark completo: BENCHMARKS.md dentro del repositorio de Hugging Face
