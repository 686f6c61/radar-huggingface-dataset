# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX es una build pre-cuantizada en formato MLX del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario sh0wie. El modelo original es un transformer de arquitectura Mixture-of-Experts (MoE) con 95.200 millones de parametros totales y 6.700 millones activos por token, disenado para ejecucion en Apple Silicon mediante los runtimes `chonkmetal`, `oMLX` y `mlx-lm`.

La particularidad de esta cuantizacion es selectiva: mantiene intactos al 100% los 512 expertos MoE enrutados en su formato nativo MXFP4 (4 bits), junto con los routers de mezcla en precision completa, y solo cuantiza el tronco denso (trunk) a 8 bits afines con `group_size=64`. Dado que los expertos enrutados representan el 90% del peso en disco pero solo el 17% del ancho de banda activo por token, reducir unicamente el tronco denso permite recortar el trafico de lectura por token un 42,5% respecto a BF16, con una perdida de calidad acotada.

La relevancia de esta build es practica: permite ejecutar un modelo de 95B parametros con ventana de contexto de hasta 512K tokens reales en Macs de 96 GB o 128 GB de memoria unificada, con decodificacion especulativa nativa mediante Multi-Token Prediction (MTP) y velocidades medidas de 68 a 77 tok/s en un M4 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (31 capas recurrentes GDP, 9 capas de atencion DSA, 4 capas FFN densas, 512 expertos enrutados, 10 activos por token) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 512K tokens verificados (12/12 multi-needle recall de 64K a 512K); configuracion de servicio por defecto a 32.768 tokens |
| Tipos de cuantizacion | Tronco denso en 8 bits afines (`group_size=64`); expertos MoE en MXFP4 nativo (4 bits); routers en precision completa |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (12 shards, 51,29 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 512 expertos enrutados de los cuales se activan 10 por token. El tronco combina 31 capas recurrentes GDP (probablemente un mecanismo de estado recurrente o hibrilo tipo SSM/linear attention), 9 capas de atencion DSA (atención dispersa o de tipo sparse), 4 capas FFN densas y expertos compartidos, con un `lm_head` de 262.000 entradas de vocabulario. Incluye una capa nativa de Multi-Token Prediction (`mtp.layer`) que habilita decodificacion especulativa sin modelo borrador externo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de esta build no altera los expertos MXFP4 originales ni los routers, evitando doble cuantizacion. El tronco denso, que representa solo el 10% del tamano en disco pero el 80% de los bytes leidos en cada paso de decodificacion, se reduce a 8 bits, lo que disminuye el ancho de banda activo de 9,61 GB/token (BF16) a 5,53 GB/token.

## Capacidades

- Generacion de texto en 10 idiomas (ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino).
- Razonamiento multi-paso con modo de esfuerzo configurable (`reasoning_effort`, con valores como `low`).
- Generacion y edicion de codigo, con pruebas de coding canary documentadas por el autor.
- Decodificacion especulativa nativa via MTP (hasta `mtp-depth 3` en las pruebas).
- Contexto largo verificado hasta 512K tokens reales con recall multi-needle 12/12.
- Cache de prefijo multi-turno con tasas de acierto del 99,4% al 99,7%.
- Ejecucion multi-lane en paralelo (4 a 8 lanes concurrentes) con fork de prefijo GPU zero-copy de 0,32 ms.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para Apple Silicon: con 68 a 77 tok/s en decodificacion single-stream y 122,6 tok/s en tareas de coding solo con `chonkmetal`, es adecuado para autocompletado, edicion de codigo (205,9 tok/s en code edit) y refactorizacion interactiva sin salir del Mac.
- Analisis de repositorios completos: la ventana verificada de hasta 512K tokens permite cargar codebases extensos y hacer preguntas multi-needle sobre ellos, con 12/12 de recall exacto entre 64K y 512K tokens.
- Servicio multi-usuario en estacion de trabajo: con 4 a 8 lanes concurrentes (259,3 tok/s agregados en 4 lanes y 290,4 tok/s en 8 lanes con `chonkmetal`), puede atender a un pequeno equipo de desarrollo con cache de prefijo compartida al 99,4-99,7%.
- Agentes de codigo con contexto persistente: el fork de prefijo GPU zero-copy de 0,32 ms y la cache multi-turno permiten mantener sesiones largas de agente sin recomputar el prefijo en cada paso.
- Traduccion y generacion multilingue: soporta 10 idiomas, incluido espanol, con contexto largo para documentos tecnicos completos.
- Prototipado de pipelines de razonamiento con MTP: la capa MTP nativa permite experimentar con decodificacion especulativa y ajustar la profundidad de borrador (`mtp-depth`) segun el compromiso velocidad/calidad.
- Inferencia offline en entornos sin GPU dedicada: al ejecutarse sobre Metal y Apple Neural Engine, es viable en portatiles y estaciones Mac sin acceso a CUDA.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad e infraestructura, no de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica (M4 Max, 128 GB, 546 GB/s) | Esta build (Q8 MLX) | BF16 stock (MLX) |
|---|---:|---:|
| Pesos en disco (12 shards) | 51,29 GiB | 59,0 GiB |
| Pesos activos en RAM | 51,25 GiB | 55,68 GiB |
| Memoria MLX pico medida (`mtp=3`) | 54,3 - 54,4 GiB | 58,79 GiB |
| Bytes activos leidos por token | 5,53 GB/tok (-42,5%) | 9,61 GB/tok |
| Decodificacion single-stream mediana (`mtp=3`) | 68,27 tok/s | 49,27 tok/s |
| Decodificacion single-stream pico (`mtp=3`) | 77,14 tok/s | 56,07 tok/s |

Comparativa de runtimes sobre checkpoint Q4 MLX de 49,0 GiB (temperatura 0, `reasoning_effort=low`, prefill en frio):

| Runtime | Coding solo (mediana 4 probes) | Code edit | 4 lanes | 8 lanes | Prefill en frio (3,6K a 28K) |
|---|---:|---:|---:|---:|---:|
| `chonkmetal` (lossless) | 122,6 tok/s (pico 135,6) | 205,9 tok/s | 259,3 tok/s | 290,4 tok/s | 1.038 - 1.087 tok/s |
| `chonkmetal --turbo` | 138,8 tok/s (pico 153,8) | 210,9 tok/s | 246,7 tok/s | 308,4 tok/s | 1.038 - 1.087 tok/s |
| `oMLX v0.8.8` | 100,7 tok/s | 129,7 tok/s | 118,6 tok/s | 171,2 tok/s | 622 - 683 tok/s |
| `llama.cpp` (Q8_0 GGUF + MTP-3) | 57,4 tok/s | no disponible | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

Comparativa por cuantizacion del tronco (M4 Max, `mtp=3`, mismos probes deterministas):

| Cuantizacion del tronco | RAM activa | Mediana | Pico | Coding canary |
|---|---:|---:|---:|---|
| `bf16` (stock) | 55,68 GiB | 49,27 tok/s | 56,07 tok/s | 4/5 |
| `Q8` MLX (esta build) | 51,25 GiB | 68,27 tok/s | 77,14 tok/s | 3/4 |
| `Q6` MLX | 50,13 GiB | 76,8 - 79,0 tok/s | 85,44 tok/s | 4/5 |
| `Q4` MLX | 48,96 GiB | 81,44 tok/s | 96,23 tok/s | 4/5 |

## Requisitos de hardware

- Memoria unificada: 51,25 GiB de pesos activos en RAM; pico medido de 54,3-54,4 GiB con `mtp=3`. Encaja en Macs de 96 GB o 128 GB; el autor la recomienda para 96 GB / 128 GB.
- Hardware de referencia: Apple M4 Max con 128 GB y 546 GB/s de ancho de banda de memoria.
- Contexto largo: 523.321 tokens reales consumieron 63,0 GB de RAM total en `chonkmetal`.
- GPU dedicadas (CUDA): no disponibles en esta build; el autor remite a las builds GGUF de la misma coleccion para `llama.cpp`/CUDA.
- Runtimes de despliegue: `chonkmetal` (recomendado, con carga zero-copy MLX, prefill en ANE y batching multi-lane), `oMLX`, `mlx-lm` y `llama.cpp` via las builds GGUF hermanas.
- Throughput estimado: 68-77 tok/s single-stream en Q8 con `mtp=3`; hasta 308,4 tok/s agregados en 8 lanes con `chonkmetal --turbo` sobre Q4; prefill en frio de 1.038-1.087 tok/s.
- Latencia: no se proporcionan valores de latencia por token en milisegundos mas alla de los tok/s indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX (esta build) | 95,2B totales / 6,7B activos | Hasta 512K verificados | 68,27 tok/s mediana (M4 Max, `mtp=3`) | mistral-5-ecosystem-open-weight-license | MLX safetensors, 51,29 GiB |
| NemoChonk-Nano-95B-A7B-Preview Q6 MLX | 95,2B / 6,7B | No disponible | 76,8-79,0 tok/s mediana | mistral-5-ecosystem-open-weight-license | MLX, 50,13 GiB activos |
| NemoChonk-Nano-95B-A7B-Preview Q4 MLX | 95,2B / 6,7B | No disponible | 81,44 tok/s mediana, 96,23 pico | mistral-5-ecosystem-open-weight-license | MLX, 48,96 GiB activos |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (BF16 stock) | 95,2B / 6,7B | No disponible | 49,27 tok/s mediana | mistral-5-ecosystem-open-weight-license | Safetensors, 59,0 GiB |

No se dispone de comparativas con modelos de otras familias (parametros, contexto y rendimiento de alternativas equivalentes) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con condiciones especificas; conviene revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- La cuantizacion del tronco a 8 bits reduce calidad frente a BF16: en la prueba coding canary de 4 probes, Q8 obtuvo 3/4 frente a 4/5 de BF16, Q6 y Q4.
- La opcion `--turbo` de `chonkmetal` introduce una aproximacion ligera del borrador MTP; el modo por defecto es lossless exacto, pero a menor velocidad.
- El rendimiento esta medido exclusivamente en Apple Silicon (M4 Max, 128 GB); no hay datos de throughput en CUDA ni en GPUs dedicadas para esta build concreta.
- El contexto de servicio por defecto es de 32.768 tokens; alcanzar 512K requiere configuracion explicita y 63 GB de RAM total, lo que excluye Macs de 64 GB.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- El recuento de parametros de la ficha de Hugging Face esta marcado como no verificado; los datos de tamano provienen de la model card.
- La build depende de runtimes especificos (`chonkmetal`, `oMLX`, `mlx-lm`) y de la libreria MLX; no es portable directamente a otros ecosistemas sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Q6 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX
- Build Q4 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
- Licencia: LICENSE.md (referenciado en la model card del repositorio)
