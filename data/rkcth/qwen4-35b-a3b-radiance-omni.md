# rkcth/Qwen4-35B-A3B-Radiance-Omni

## Resumen

Qwen4-35B-A3B-Radiance-Omni es una distribucion cuantizada y empaquetada del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales con 3.000 millones activos), publicada por el usuario rkcth dentro del proyecto Radiance Omni v3.2.0. No es un modelo entrenado desde cero, sino un paquete de inferencia autocontenido en formato propietario `.omni` v1.0 que integra los pesos SuperQuant RCO-4.3 del modelo base, la variante multimodal DFlash2 (vision) y una capa de herramientas nativas en C++ (`omni_5`).

El problema que resuelve es el despliegue eficiente de un modelo multimodal de 35B en GPUs de consumo y en aceleradores AMD RDNA4 y NVIDIA Ada/Blackwell: reduce el repositorio a ficheros unicos de 41,64 GiB (FP8-PLE) o 60,71 GiB (BF16-PLE), aplica una KV cache asimetrica `i6-4r` de 3,79 KiB por token y tarjeta, y anade perfiles de generacion (auto, auto_uncensored, prose_en, prose_de) y actualizaciones delta de 7,37 MiB.

Es relevante ahora porque demuestra cuantizacion agresiva con perdida de calidad medida (KLD True-BF16 de 0,000254 en AMD y 0,000280 en NVIDIA, con 6/6 aciertos en NIAH de 32K, 64K y 128K) y porque elimina procesos Python intermedios en las llamadas a herramientas, lo que permite despliegues con menor sobrecoste de latencia. El modelo se publico el 20 de diciembre de 2026 y se actualizo el 26 de diciembre de 2026; cuenta con 0 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; cuantizacion SuperQuant RCO-4.3; KV asimetrica `i6-4r`; decodificacion especulativa DFlash2 |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo base Qwen/Qwen4-35B-A3B |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks y pruebas NIAH cubren 16K, 32K, 64K y 128K; la KV cache soporta 1.048.744 tokens en 4,30 GiB por tarjeta |
| Tipos de cuantizacion | SuperQuant RCO-4.3 con dos variantes de PLE (BF16-PLE y FP8-PLE); pesos en formato propietario `.omni` v1.0 con cuantizacion IQ4R-v4 / GPTQ / TRELLIS; KV cache `i6-4r` (asimetrica) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; incluye perfiles de prosa en ingles y aleman: `prose_en`, `prose_de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.omni` v1.0 (bundle unico autocontenido de 41,64 GiB o 60,71 GiB) y `.omnipatch` (actualizador delta de 7,37 MiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE del base Qwen4-35B-A3B, con 35B de parametros totales y 3B activos por token, y anade la torre de vision de la variante RadixArk/Qwen4-35B-A3B-Dflash2. Sobre ese base, el autor aplica una capa de cuantizacion SuperQuant RCO-4.3 que comprime los pesos a formato `.omni` y sustituye la cache KV estandar por una variante asimetrica `i6-4r` que reduce el consumo a 3,79 KiB por token y tarjeta, un factor de 2,80x respecto a BF16.

La innovacion tecnica principal es el *runtime* Radiance Omni v3.2.0: implementa las herramientas internas `omni_5` en C++ nativo (0 procesos proxy en Python y 38.416 KB de documentacion asociada), incorpora decodificacion especulativa DFlash2 con una tasa de aceptacion del 68,19 %, y anade una cache de prefijos de KV en GPU con un 75,36 % de aciertos. El paquete incluye cuatro perfiles de generacion por peticion (auto, auto_uncensored, prose_en, prose_de) y actualizaciones delta sin redescargar los 41-61 GiB completos. No se detalla en la informacion la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; estos datos pertenecen al modelo base y no se han publicado en esta ficha.

## Capacidades

- Generacion de texto, razonamiento y matematicas: obtiene 88,33 % en AIME en la certificacion sealed-vault de 1.324 preguntas.
- Codigo y seguimiento de instrucciones: 84,10 % estricto / 88,17 % laxo en IFEval.
- Vision e imagen-a-texto: pipeline declarado `image-text-to-text`, con torre de vision integrada.
- Llamada a herramientas (*tool calling*) nativa con `omni_5` en C++, sin procesos proxy en Python y sin descriptores de fichero filtrados (0 leaked FDs en las 3 pruebas).
- Razonamiento multi-paso y uso como agente: soporta llamadas encadenadas a herramientas dentro del runtime.
- Contexto largo verificado: 6/6 aciertos en pruebas NIAH de 32K, 64K y 128K.
- Multilingue parcial: perfiles especificos de prosa en ingles y aleman, ademas del perfil por defecto.
- Decodificacion especulativa DFlash2 activa por defecto, con 68,19 % de aceptacion.
- Modos de generacion configurables por peticion (`auto`, `auto_uncensored`, `prose_en`, `prose_de`), con el objetivo de ajustar estilo y filtrado.
- Ejecucion verificada en doble proveedor: AMD ROCm/RDNA4 y NVIDIA Blackwell sm_120.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 128K verificados) y KV cache de 1.048.744 tokens en 4,30 GiB por tarjeta, lo que permite mantener sesiones extensas con historial completo y varias conversaciones concurrentes (hasta 8 en las pruebas de throughput).
- Generacion de codigo en produccion con agentes: soporta tool calling nativo en C++ con 0 procesos proxy, de modo que puede integrarse en pipelines de CI/CD y en flujos de parcheo automatico sin capas intermedias de Python que anadan latencia.
- Asistentes sobre documentos e imagenes: el pipeline `image-text-to-text` permite extraer y razonar sobre tablas, capturas y PDFs escaneados, combinando vision con llamadas a herramientas para consultar bases de datos o APIs internas.
- Razonamiento matematico supervisado: con 88,33 % en AIME, es adecuado para tutoria de problemas de competicion y para verificacion de pasos con trazas intermedias.
- Soporte a la investigacion en modelos MoE cuantizados: el repositorio incluye certificacion de calidad (1.324 preguntas, KLD True-BF16 de 0,000254-0,000280) y comparativa de velocidad, lo que permite reproducir experimentos de cuantizacion en RDNA4 y Blackwell.
- Servidores de codigo o chat en hardware de gama alta de consumo: con la variante FP8-PLE (41,64 GiB) se despliega en configuraciones de 2x R9700 o en GPUs de 48 GB, y el perfil auto mantiene el comportamiento por defecto sin ajustes manuales.
- Procesamiento por lotes con alta concurrencia: las metricas de 775,37 tok/s con concurrencia 4 y 984,36 tok/s con concurrencia 8 lo hacen apto para generacion masiva de resumenes o clasificacion de contenido.
- Flujos editoriales en ingles y aleman: los perfiles `prose_en` y `prose_de` permiten seleccionar estilo de redaccion por peticion sin cargar un modelo distinto.

## Benchmarks y rendimiento

Datos publicados en la model card (certificacion Sealed-Vault QualityBench, N = 1.324):

| Benchmark | Resultado |
|---|---|
| Macro-5 | 68,80 % |
| Micro-5 | 75,60 % (1.001/1.324) |
| AIME | 88,33 % |
| IFEval Strict | 84,10 % |
| IFEval Loose | 88,17 % |
| Truncamientos cliente 16K | 0 / 1.324 |
| Respuestas vacias (`vis=0`) | 0 / 1.324 |
| KLD True-BF16 (AMD RDNA4) | 0,000254 (1,0002x PPL) |
| KLD True-BF16 (NVIDIA Blackwell sm_120) | 0,000280 (1,0004x PPL) |
| NIAH 32K/64K/128K | 6 / 6 |
| Pruebas `omni_5` nativas | 3 / 3, 0 leaked FDs |

Rendimiento de inferencia (BetterBench 26.12.2.2, 2x R9700, TP=2, KV `i6-4r`, `checkpoint-interval=2048`):

| Metrica | Valor |
|---|---|
| Throughput `c=1` | 358,30 tok/s (+3,19 %) |
| Throughput `c=4` | 775,37 tok/s (+15,76 %) |
| Throughput `c=8` | 984,36 tok/s (+10,36 %) |
| Prefill 8K | 12.240 tok/s (+1,50 %) |
| Prefill 64K | 12.114 tok/s (+2,81 %) |
| Capacidad KV | 1.048.744 tokens en 4,30 GiB/tarjeta |
| Consumo KV | 3,79 KiB/token/tarjeta (2,80x menor que BF16) |
| Throughput sostenido del benchmark | 1.030,2 tok/s |
| Aceptacion DFlash2 | 68,19 % |
| Acierto cache de prefijos KV en GPU | 75,36 % |

Comparativas internas declaradas: supera a Stock (66,78 % Macro-5, +2,02 pp) y a la version v3.1.0 Post-Fix Micro-5 (75,00 %, +8 aciertos), con empate exacto en AIME e IFEval Strict; frente a v3.1.0 70,46 % las diferencias no son significativas (McNemar exacto, p = 0,1957). No hay datos de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- Variante FP8-PLE: fichero `.omni` de 41,64 GiB; necesita aproximadamente 44-48 GB de memoria de GPU o reparto en tensor paralelo de 2 tarjetas.
- Variante BF16-PLE: fichero `.omni` de 60,71 GiB; requiere 64 GB o mas de VRAM o TP=2 en dos tarjetas de 32 GB o superior.
- GPUs verificadas: AMD RDNA4 (Radeon R9700 en configuracion 2x, TP=2) y NVIDIA Blackwell sm_120; las etiquetas del repositorio declaran compatibilidad con AMD ROCm/RDNA4 y NVIDIA Ada/Blackwell.
- GPU de consumo: no hay datos publicados de ejecucion en una RTX 4090 o similar; por tamano de pesos (41,64 GiB en FP8-PLE) no cabe en una tarjeta de 24 GB sin reparto.
- KV cache: 3,79 KiB por token y tarjeta, con 4,30 GiB de presupuesto por tarjeta para 1.048.744 tokens.
- Despliegue: runtime propio Radiance Omni v3.2.0 con instalador (`install.sh --native --version v3.2.0`) y binario C++ `omni_5`; actualizacion en caliente mediante `radiance-omni update --apply qwen4`.
- Opciones de servidores compatibles (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato `.omni` requere el runtime Radiance Omni.
- Latencia y throughput: 358,30 tok/s con concurrencia 1, 775,37 tok/s con concurrencia 4 y 984,36 tok/s con concurrencia 8 en 2x R9700; prefill de 12.240 tok/s a 8K y 12.114 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-Omni (este) | 35B totales / 3B activos | Hasta 128K verificados | Macro-5 68,80 %; Micro-5 75,60 %; AIME 88,33 % | Apache 2.0 | Hugging Face, formado `.omni` + runtime Radiance Omni |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Referencia de calidad; la version "Stock" comparada en la ficha obtiene 66,78 % Macro-5 | No disponible en esta ficha | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | Variante con vision y DFlash2 usada como base | No disponible en esta ficha | Hugging Face |

No se han publicado comparativas frente a alternativas de otros proveedores con el mismo tamano en la informacion disponible.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: la calidad depende del proceso SuperQuant RCO-4.3 y, aunque la KLD medida es baja (0,000254-0,000280), puede degradar tareas fuera de los benchmarks publicados.
- El formato `.omni` v1.0 es propietario y solo lo carga el runtime Radiance Omni; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue al proyecto del autor.
- La model card no declara lista de idiomas; el soporte multilingue esta documentado solo en forma de perfiles `prose_en` y `prose_de`, no como cobertura verificada de idiomas.
- No hay datos de sesgos, datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO) en la informacion disponible, lo que impide auditar el comportamiento etico del base.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones especificas de factualidad ni de tasas de alucinacion.
- La variante `auto_uncensored` relaja el filtrado de contenido; su uso en produccion exige politicas de moderacion propias.
- El repositorio pesa 219,8 GB y los ficheros individuales son de 41,64 y 60,71 GiB; el almacenamiento y la transferencia son considerables.
- El modelo se publico hace seis dias y tiene 0 descargas y 0 likes; no existe validacion independiente de la comunidad.
- El uso comercial esta amparado por Apache 2.0, pero la licencia del modelo base no se detalla en esta ficha y debe verificarse en Qwen/Qwen4-35B-A3B.
- El repositorio declara la modelo como `image-text-to-text`, pero no se publican benchmarks de vision en la informacion disponible.
- La ejecucion en GPU de consumo no esta verificada; no hay datos para tarjetas de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Radiance Omni: https://github.com/rkcth/radiance-omni
- Release v3.2.0: https://github.com/rkcth/radiance-omni/releases/tag/v3.2.0
- Notas de version v3.2.0: https://github.com/rkcth/radiance-omni/blob/v3.2.0/docs/RELEASE_NOTES_v3.2.0.md
- Proyecto upstream Radiance: https://codeberg.org/StillDeadcode/radiance
- Fichero BF16-PLE: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-Omni/resolve/main/qwen4-35b-a3b-superquant-rco43-bf16ple-df2-v4.omni
- Fichero FP8-PLE: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-Omni/resolve/main/qwen4-35b-a3b-superquant-rco43-df2-v4.omni
- Parche BF16-PLE: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-Omni/resolve/main/patches/qwen4-35b-a3b-superquant-rco43-bf16ple-df2-v3_to_v4.omnipatch
- Parche FP8-PLE: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-Omni/resolve/main/patches/qwen4-35b-a3b-superquant-rco43-df2-v3_to_v4.omnipatch
