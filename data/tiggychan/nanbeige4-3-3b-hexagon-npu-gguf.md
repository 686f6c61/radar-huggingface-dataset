# tiggychan/Nanbeige4.3-3B-Hexagon-NPU-GGUF

## Resumen

Nanbeige4.3-3B-Hexagon-NPU-GGUF es una coleccion de cuantizaciones GGUF del modelo Nanbeige4.3-3B (Nanbeige LLM Lab, licencia Apache-2.0) optimizadas especificamente para la NPU Hexagon HTP de los SoC Qualcomm Snapdragon. El trabajo lo publica el usuario tiggychan y esta calibrado con una importance matrix bilingue chino/ingles que cubre codigo, HTML y tool calling de agentes, pensada para su uso con el runtime Bako sobre `ggml-hexagon`.

El modelo base es un transformer de tipo "looped": 22 capas fisicas ejecutadas dos veces, lo que da 44 capas logicas, con 4.169.800.704 parametros totales. La cuantizacion busca reducir la huella en memoria DDR de la NPU y alinear los tensores QKV al mismo tipo para habilitar la fusion 3-way `MUL_MAT_NX` en las 44 capas logicas, evitando la expansion de escalas de los K-quants estandar (`Q4_K`/`Q6_K`) en tiles de 32x32 en la memoria del DSP.

Es relevante porque demuestra que un modelo de ~4.000 millones de parametros puede ejecutarse integramente en una unica sesion HTP de un Snapdragon 8 Gen 3 con velocidades de prefill superiores a 900 tok/s, lo que abre la puerta a agentes locales en dispositivos moviles sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas fisicas ejecutadas 2x = 44 capas logicas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (benchmarks medidos con `c=4096`) |
| Tipos de cuantizacion | IQ4_NL (recomendada), MXFP4, con tensores Q5_0/Q8_0 sensibles |
| Idiomas soportados | no disponibles (imatrix calibrada en chino/ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (optimizado para Hexagon HTP / `ggml-hexagon`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con reutilizacion de capas ("looped"): 22 capas fisicas se ejecutan dos veces para formar 44 capas logicas, lo que reduce el numero de pesos almacenados manteniendo la profundidad efectiva. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion reside en la cuantizacion para Hexagon HTP. Los K-quants estandar expanden sus escalas y minimos comprimidos a tiles de 32x32 en memoria DSP (640 B o 896 B por tile), lo que fragmenta el espacio de direcciones y obliga a usar multiples sesiones FastRPC. Esta version emplea formatos nativos de Hexagon sin expansion (`IQ4_NL`, `Q5_0`, `Q8_0`, `MXFP4`), mantiene `attn_q`, `attn_k` y `attn_v` en el mismo tipo por capa para permitir la fusion 3-way QKV en todas las 44 capas logicas y consigue que el modelo completo, junto con la cache KV y el scratchpad de computo, quepa en una unica ventana de direcciones virtuales de HTP0.

## Capacidades

- Generacion de texto conversacional en chino e ingles (idiomas confirmados por la calibracion de la imatrix; no se detallan mas idiomas).
- Tool calling y function calling para agentes, segun la composicion de la imatrix (Agent tool-calling).
- Generacion de codigo y HTML, cubiertos explicitamente en el dataset de calibracion.
- Ejecucion local en NPU Hexagon de Snapdragon con el runtime Bako / `ggml-hexagon`.
- Verificacion por Prompt-Lookup N-gram sin consumo de RAM para acelerar la decodificacion.
- Soporte de FlashAttention en `ggml-hexagon`.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales en movil: el modelo cabe en una unica sesion HTP de un Snapdragon 8 Gen 3 con 583 ms de carga en frio y decodificacion de 9-15 tok/s, adecuado para chatbots locales sin conexion.
- Agentes de tool calling en dispositivo: la imatrix incluye ejemplos de Agent tool-calling, por lo que el modelo puede invocar funciones locales (calendario, contactos, APIs del sistema) en un telefono.
- Generacion de codigo asistida en IDE movil o terminal: el modelo esta calibrado con codigo y HTML y puede completar snippets en herramientas de desarrollo ligeras.
- Procesamiento de documentos y HTML en el dispositivo: util para resumir o transformar paginas HTML capturadas en el telefono sin enviar datos a la nube.
- Razonamiento multi-turno con contexto de 4096 tokens: los benchmarks se midieron con `c=4096`, suficiente para conversaciones largas o analisis de documentos moderados.
- Prototipado de aplicaciones de IA en Android: la velocidad de prefill (935 tok/s con KV en F16) permite iterar rapidamente sobre prompts largos en pruebas de integracion.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en la NPU local, no requiere conexion externa ni envio de datos.

## Benchmarks y rendimiento

Mediciones en dispositivo Snapdragon 8 Gen 3 / Hexagon HTP v75 con `ggml-hexagon` (`1x HTP0`, FlashAttention activada, modo de energia `burst`, `b=512`, `c=4096`):

| Metrica | HEX-IQ4_NL | HEX-MXFP4 | Referencia |
|---|---|---|---|
| Tamano del fichero | ~2,50 GiB | ~2,10 GiB | — |
| Perplejidad held-out | 23,20 | no disponible | BF16: 23,51; Q4_K_M oficial: 23,31 |
| Prefill (KV F16) | 935,2 tok/s | 887,4 tok/s | CPU: 14,2 tok/s (65,7x) |
| Prefill (KV Q8_0) | 491,2 tok/s | no disponible | — |
| Decodificacion bruta | 9,19 tok/s | 10,15 tok/s (+20% vs Q4_K_M) | — |
| Decodificacion con Prompt-Lookup N-gram | hasta 15,5+ tok/s | no disponible | — |
| Carga en frio | 583 ms | no disponible | — |
| Ahorro de memoria HTP | ~311 MiB frente a Q4_K_M | no disponible | — |

## Requisitos de hardware

- VRAM/RAM: ~2,50 GiB para HEX-IQ4_NL y ~2,10 GiB para HEX-MXFP4, mas cache KV y scratchpad de computo (deben caber en la ventana de direcciones de HTP0).
- Hardware objetivo: NPU Hexagon HTP v75 de Qualcomm Snapdragon 8 Gen 3; no se han publicado pruebas en otras generaciones de Hexagon.
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090); es un formato especifico de NPU movil.
- Despliegue: runtime Bako sobre `ggml-hexagon` (fork de llama.cpp para Hexagon). No se indica compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: ver tabla de benchmarks (prefill 887-935 tok/s, decodificacion 9-15 tok/s segun configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Hexagon-NPU-GGUF (IQ4_NL) | 4,17 B | no disponible | GGUF Hexagon | Apache-2.0 | Optimizado para HTP, PPL 23,20 |
| Nanbeige4.3-3B-Hexagon-NPU-GGUF (MXFP4) | 4,17 B | no disponible | GGUF Hexagon | Apache-2.0 | 4,25 bpw, +20% decode vs Q4_K_M |
| Nanbeige4.3-3B (base, BF16) | 4,17 B | no disponible | safetensors | Apache-2.0 | PPL 23,51, sin optimizacion NPU |
| Q4_K_M oficial de Nanbeige4.3-3B | 4,17 B | no disponible | GGUF | Apache-2.0 | PPL 23,31, no cabe en una sesion HTP |

## Limitaciones y advertencias

- Solo se han publicado mediciones en Snapdragon 8 Gen 3 (Hexagon HTP v75); el rendimiento en otras generaciones de Hexagon o en CPU no esta documentado.
- La imatrix esta calibrada en chino e ingles; el rendimiento en castellano u otros idiomas no se ha evaluado.
- La longitud de contexto no se declara en la model card; los benchmarks usan 4096 tokens, por lo que no hay garantia de comportamiento por encima de esa cifra.
- El modelo base tiene 4.169.800.704 parametros, por encima de los 3 B que sugiere el nombre; conviene tenerlo en cuenta al planificar memoria.
- No se han publicado evaluaciones de sesgos, alucinacion ni seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el runtime Bako y `ggml-hexagon` pueden tener sus propias condiciones que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- Requiere el runtime especifico Bako / `ggml-hexagon`; no es un GGUF estandar ejecutable directamente con llama.cpp generico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiggychan/Nanbeige4.3-3B-Hexagon-NPU-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Runtime Bako: https://github.com/Tiggy-Chan/bako
