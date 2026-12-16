# void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt es un empaquetado en formato `.basalt` del checkpoint cuantizado EXL3 a 6,08 bits por peso (bpw) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones de parametros activos por token. Lo publica el usuario void-mckenzie a partir del checkpoint de turboderp y del pack oficial NVFP4 de jesdga, y esta pensado para inferencia local en GPUs NVIDIA Blackwell mediante el motor Basalt.

El pack combina los expertos EXL3 de 6 bits del checkpoint original con las secciones densas, cabezales y embeddings reempaquetados desde el pack NVFP4 oficial, y sustituye la tabla PLE (n-gram) por la tabla Q8_0 del pack base (20,3 GiB). El resultado es un unico archivo de 48,6 GiB que reduce aproximadamente a la mitad el error de cuantizacion respecto al pack NVFP4 a cambio de un 20 % menos de velocidad, segun las mediciones publicadas por el autor. Su relevancia radica en ofrecer una ruta de despliegue local de un MoE de 35B con ventana de contexto configurable hasta 256 000 tokens en tarjetas de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hyper-connections; cuantizacion EXL3 tipo 172 (trellis mul1, 6 bits) en expertos |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | 3B (3 mil millones) |
| Longitud de contexto | Hasta 256 000 tokens (flag `--max-context 256000`) |
| Tipos de cuantizacion | EXL3 6,08 bpw en expertos; Q6_K en tensores densos; Q8_0 en embedding de tokens; Q8_0 en tabla PLE (20,3 GiB); hyper-connections en `hc8`; KV cache int8 opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico de 48,6 GiB, 52 149 286 734 bytes, SHA-256 `64944d32479894adeda5712178a5b0e69a4e9c2a68cdc060cfe3c41cbd589891`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. El pack conserva los expertos en formato EXL3 tipo 172 (160 + 2·6), con trellises mul1 y escalas fp16 `suh`/`svh`, y las puertas gate, up y down a 6 bits, movidos byte a byte desde el checkpoint de turboderp. Los tensores densos, el experto compartido, las hyper-connections, el cabezal y los embeddings se dequantizan desde la forma EXL3 del checkpoint y se reguardan una sola vez (bloques Q6_K, embedding de tokens Q8_0, hyper-connections como `hc8`).

La tabla PLE (n-gram) procede del pack NVFP4 oficial de jesdga, parcheado localmente a Q8_0 con `convert.py --ple-q q8_0`; la tabla `ng8` del checkpoint EXL3 no se usa porque tiene filas de 128 valores donde el motor lee 160. El pack no incluye drafter MTP: al ser el pack base `--one-copy`, sus hyper-connections solo existen como copia FP8 no copiada y la capa de draft no puede ejecutarse; el borrador es DFlash 2, el valor por defecto del motor. Las 15 secciones se verificaron con SHA-256 contra la cabecera del archivo tras la conversion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B parametros activos.
- Capacidades de vision: el pack incluye el vision tower heredado del pack base NVFP4.
- Protocolo de chat y tokenizer heredados del pack base.
- Decodificacion especulativa mediante DFlash 2 (drafter por defecto del motor Basalt).
- Ventana de contexto configurable hasta 256 000 tokens con KV cache int8.
- Soporte de concurrencia mediante `--max-running N`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU Blackwell de 16 GB: el pack esta disenado para ejecutarse con Basalt en tarjetas como la RTX 5060 Ti 16 GB, con la mayoria de expertos en RAM del sistema y la tabla PLE en streaming desde disco o en RAM con `--ple-io ram` (20,3 GiB) para acelerar las busquedas.
- Procesamiento de documentos largos: la ventana de hasta 256 000 tokens con KV cache int8 permite resumir o analizar contratos, informes o repositorios completos en una sola pasada, algo inviable en modelos de 35B con contexto estandar.
- Asistente de codigo con vision: al incluir vision tower, el modelo puede describir capturas de pantalla, diagramas o interfaces y generar codigo asociado en un flujo local sin enviar datos a la nube.
- Evaluacion de calidad frente a cuantizaciones mas agresivas: con un KLD de 0,0321 frente a la referencia Q8_0 GGUF y un top-1 de ~92,5 %, sirve para comparar rutas de cuantizacion en investigacion de precision.
- Generacion de texto en produccion con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial sin restricciones de atribucion adicionales mas alla de las del modelo base.
- Inferencia por lotes en una unica tarjeta: con `--max-running N` y 4 490 t/s de prefill a 16 384 tokens, es adecuado para servir peticiones concurrentes de longitud media en un rig de una sola GPU.
- Prototipado de agentes con decodificacion especulativa: el drafter DFlash 2 eleva la velocidad de decodificacion en modo estructurado hasta 286 t/s, util para bucles de razonamiento multi-paso con salida JSON.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| KLD wikitext (100 chunks) | 0,0321 ± 0,0021 | Referencia: Q8_0 GGUF de Unsloth; metrica de wikitext-gate, no comparable con KLD de quality-suite |
| Top-1 agreement | ~92,5 % | Ruta con tabla Q8_0 |
| Prefill pp16384 | 4 490 t/s | RTX 5060 Ti 16 GB a 180 W, basalt `5ba399386b`, suite por defecto de `basalt-bench` |
| Decode conversacional | 125 t/s (63,4 % aceptacion) | Mismo rig |
| Decode estructurado | 286 t/s (93,8 % aceptacion) | Mismo rig |
| Decode prosa | 121 t/s (61,8 % aceptacion) | Mismo rig |
| Memoria cargada | 25,5 GiB | READY en 16 s |
| Comparacion con pack NVFP4 oficial | 5 815 / 159 / 368 / 135 t/s | El pack EXL3 sacrifica ~20 % de velocidad por aproximadamente la mitad de error de cuantizacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,5 GiB cargados en el rig de referencia; el archivo ocupa 48,6 GiB en disco y la tabla PLE 20,3 GiB adicionales en RAM si se usa `--ple-io ram`.
- GPU recomendadas: NVIDIA Blackwell (el motor Basalt esta orientado a esta arquitectura); el autor midio en una RTX 5060 Ti 16 GB a 180 W.
- Cabe en consumer GPU: si, en tarjetas Blackwell de 16 GB, con la mayoria de expertos en RAM del sistema.
- Opciones de despliegue: Basalt 0.7.2 o superior (`basalt serve --model Qwen4-35B-A3B-EXL3-6.08.basalt --kv int8 --max-context 256000`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill 4 490 t/s a 16 384 tokens; decode 121-286 t/s segun modo; carga completa en 16 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt | 35B totales / 3B activos | Hasta 256 000 tokens | KLD 0,0321; decode 121-286 t/s | Apache-2.0 | Hugging Face, formato `.basalt` |
| Pack NVFP4 oficial (jesdga/Qwen4-35B-A3B-Basalt) | 35B totales / 3B activos | Hasta 256 000 tokens | KLD 0,072 frente a BF16; decode 135-368 t/s | Apache-2.0 | Hugging Face, formato `.basalt` |
| Checkpoint EXL3 de turboderp (6.08 bpw) | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face, formato ExLlamaV3 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Referencia de calidad | Apache-2.0 | Hugging Face, safetensors |

## Limitaciones y advertencias

- El pack no incluye drafter MTP; `--drafter mtp` no funciona y la decodificacion especulativa depende de DFlash 2.
- La tabla `ng8` del checkpoint EXL3 no es compatible (filas de 128 valores frente a 160 que lee el motor); no debe descargarse ni usarse.
- En tarjetas de 16 GB la mayoria de expertos residen en RAM del sistema, lo que limita el throughput frente a configuraciones con mas VRAM.
- El KLD de 0,0321 es una metrica de wikitext-gate y no es comparable con numeros de quality-suite como el 0,072 del pack NVFP4 frente a BF16.
- La cuantizacion a 6 bits introduce error respecto al modelo base; el pack EXL3 reduce ese error a la mitad frente al NVFP4, pero no lo elimina.
- El formato `.basalt` requiere el motor Basalt 0.7.2 o superior y GPUs NVIDIA Blackwell; no hay soporte documentado en otros motores.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la documentacion proporcionada.
- La licencia Apache-2.0 se hereda de Qwen/Qwen4-35B-A3B a traves de la cuantizacion de turboderp y del pack base de jesdga; conviene verificar las condiciones del modelo base para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Pack NVFP4 oficial: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md#exl3-packs
