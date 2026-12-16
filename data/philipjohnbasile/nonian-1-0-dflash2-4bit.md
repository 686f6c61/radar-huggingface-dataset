# philipjohnbasile/Nonian-1.0-DFlash2-4bit

## Resumen

Nonian 1.0 DFlash2 4-bit es un modelo borrador (*draft model*) de decodificacion especulativa cuantizado a 4 bits para MLX, publicado por philipjohnbasile bajo la marca Wisp Science Lab. No es un modelo de texto autonomo: su unica funcion es acelerar la generacion de un modelo principal (Nonian 1.0 Turbo o los builds Fovea-EN `oQh v2`) mediante verificacion especulativa. Deriva de `incoai/Qwen4-35B-A3B-DFlash2` (Apache-2.0), a su vez un fine-tune de `RadixArk/Qwen4-35B-A3B-Dflash2`.

El repositorio pesa 0,4 GB y contiene 416,8 MiB de pesos en formato safetensors para la libreria MLX, con cuantizacion de 4 bits y `group_size=32`. El entrenamiento consistio en 160 pasos de adaptador sobre trazas del propio modelo (autodestilacion), fusion posterior del adaptador y cuantizacion de 36 tensores a 4 bits, manteniendo 45 tensores en BF16. La similitud coseno en espacio de pesos entre los tensores cuantizados y los BF16 fusionados es de 0,9968 en agregado (peor tensor: 0,9960), una medida de fidelidad de cuantizacion, no de precision.

Su relevancia es practica: en las mediciones publicadas por el autor sobre un Apple M5 Max con 128 GB, el conjunto Turbo + DFlash2 alcanza 228,0 tok/s en MBPP y 257,1 tok/s en HumanEval, frente a 78,8 y 78,1 tok/s del Qwen4-35B-A3B 4-bit de serie. El modelo esta etiquetado solo para ingles y requiere Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo borrador de decodificacion especulativa DFlash2, derivado de Qwen4-35B-A3B) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el autor advierte de no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con `group_size=32`; 36 tensores cuantizados y 45 en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 0,4 GB (416,8 MiB de pesos) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa integrado en el ecosistema DFlash2, disenado para emparejarse con Nonian 1.0 Turbo y con los builds Fovea-EN `oQh v2` trellis. La arquitectura subyacente corresponde a la familia Qwen4-35B-A3B, pero la informacion disponible no detalla la configuracion interna del borrador ni su numero de capas o dimensiones.

El proceso de entrenamiento publicado comprende 160 pasos locales de entrenamiento de adaptador sobre trazas del modelo (autodestilacion), la fusion del adaptador resultante y la cuantizacion de 36 tensores de pesos a 4 bits con `group_size=32`, dejando 45 tensores en BF16. La fidelidad de la cuantizacion se midio con similitud coseno en espacio de pesos: 0,9968 en agregado y 0,9960 en el peor tensor. El autor acompana un `quant_audit.json` con el detalle de la auditoria.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos que un modelo principal verifica, acelerando la inferencia del modelo objetivo.
- Integracion con MLX y Apple Silicon: disenado para ejecutarse en el framework MLX sobre chips de Apple.
- Compatibilidad con el runtime Nonian: funciona con `nonian_cli.py mlx-serve` mediante el flag `--dflash2-dir`.
- Soporte de cascada especulativa amplia (`--wide-spec`, `M=8..128`) en el tier opt-in Wide-Spec Fast-Apply Tier-2.
- No es un modelo de texto autonomo: no genera respuestas por si mismo ni soporta tool calling, agentes, vision o audio.
- Solo ingles; no hay capacidades multilingues declaradas.

## Casos de uso

- Aceleracion de inferencia local en Mac: emparejado con Nonian 1.0 Turbo en un Apple M5 Max, eleva la velocidad de decodificacion de 78,8 a 228,0 tok/s en MBPP, reduciendo el tiempo por respuesta correcta de 18,97 s a 4,34 s.
- Generacion de codigo asistida en estaciones de trabajo Apple Silicon: con HumanEval se miden 257,1 tok/s frente a 78,1 tok/s del modelo de serie, adecuado para bucles de autocompletado interactivo.
- Reduccion de respuestas truncadas por limite de salida: en seis suites (1.720 items) las respuestas cortadas bajan de 151 a 8, util en tareas de generacion larga donde el limite de tokens es restrictivo.
- Servicio local con MetalBar: el servidor `mlx-serve` en el puerto 8097 se puede consumir desde el cliente de barra de menu MetalBar en macOS 15 o superior, para prototipado de asistentes de codigo en ingles.
- Evaluacion de decodificacion especulativa: util como banco de pruebas para medir tasas de aceptacion (por ejemplo 79,34% en `code1_lru` y 54,18% en `code2_rust`) y comparar runtimes Python y Rust.
- Despliegue con requisitos de memoria ajustados: el borrador ocupa 416,8 MiB, por lo que anadir la aceleracion especulativa apenas incrementa el consumo frente al modelo principal (23,24 GiB de RSS pico en las ejecuciones emparejadas, con carga en frio de 33 a 34 GiB).

## Benchmarks y rendimiento

Los datos publicados corresponden al conjunto completo (pesos Turbo, este borrador y el runtime de servicio); ningun test aisla la contribucion del borrador.

| Metrica | Qwen4-35B-A3B 4-bit de serie | Nonian 1.0 Turbo + DFlash2 |
|---|---|---|
| Velocidad en codigo, MBPP (257 tareas), tok/s medios | 78,8 | 228,0 (2,90x) |
| Tiempo por respuesta correcta, MBPP | 18,97 s | 4,34 s (4,37x menos) |
| Velocidad en codigo, HumanEval (164 tareas), tok/s medios | 78,1 | 257,1 (3,29x) |
| Respuestas cortadas por limite de salida, seis suites (1.720 items) | 151 | 8 |
| Memoria en Mac | 30,43 GiB RSS pico en ejecuciones emparejadas | 23,24 GiB en ejecuciones emparejadas; 33-34 GiB en carga en frio |

Mediciones adicionales del runtime en Apple M5 Max (128 GB, delta de swap 0,0 MiB):

| Prueba | Resultado |
|---|---|
| Python LRU (`code1_lru`) | 207,73 tok/s decodificacion (198,96 tok/s wall), 79,34% aceptacion (192/242), coincidencia exacta con baseline MTP |
| Rust benchmark (`code2_rust`) | 194,72 tok/s decodificacion (187,33 tok/s wall), 54,18% aceptacion (175/323), coincidencia exacta con baseline MTP |
| oMLX v0.8.6rc2 Step A (`k=7`, `lru_cache`) | 303,71 tok/s, 76,70% aceptacion, 18/18 exactos, 389 aciertos de argmax fusionado, 0 fallbacks, 20,93 GiB pico Metal |
| Pass 2 con `Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN` | 181,9 tok/s, 71,7% aceptacion DFlash2, pico 34,56 GiB |
| Cascada Tier-2 `--wide-spec` (`M=8..128`) | 2,64x, 2/2 coincidencia exacta SHA-256 greedy |

## Requisitos de hardware

- Plataforma: Apple Silicon exclusivamente (libreria MLX). El autor recomienda 48 GB de memoria o mas; solo se midio en un Apple M5 Max de 128 GB.
- VRAM/memoria estimada del borrador: 416,8 MiB de pesos. El consumo del conjunto completo es de 23,24 GiB de RSS pico en ejecuciones emparejadas y 33-34 GiB en carga en frio.
- GPU recomendadas: Apple M5 Max con 128 GB (medido). No hay datos para otras GPU; no es compatible con CUDA.
- Opciones de despliegue: runtime Nonian (`nonian_cli.py mlx-serve --model <turbo> --dflash2-dir <draft>`) y `oMLX v0.8.6rc2`; cliente opcional MetalBar para macOS 15 o superior.
- Latencia y throughput: 194,72 a 303,71 tok/s de decodificacion segun runtime y carga; tasas de aceptacion entre 54,18% y 79,34%.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| philipjohnbasile/Nonian-1.0-DFlash2-4bit | Borrador especulativo 4-bit MLX | 416,8 MiB | Apache-2.0 | Hugging Face, 85 descargas | Solo ingles, Apple Silicon |
| incoai/Qwen4-35B-A3B-DFlash2 | Borrador DFlash2 (base) | No disponible | Apache-2.0 | Hugging Face | Modelo base del que deriva |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash2 (origen) | No disponible | No disponible | Hugging Face | Fine-tune del que deriva incoai |
| mlx-community/Qwen4-35B-A3B-4bit-text | Modelo principal 4-bit MLX | No disponible | No disponible | Hugging Face | Baseline de las comparativas de velocidad |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador junto a un modelo principal compatible; no produce respuestas por si mismo.
- La salida no esta garantizada como identica a la decodificacion en serie: el servidor solicita verificacion especulativa exacta, pero una prueba con prompt separado mostro diferencias frente a respuestas seriales. El runtime distribuido reprodujo 40/40 respuestas de MBPP byte a byte frente a la ejecucion emparejada previa.
- Solo ingles: no debe usarse para otros idiomas. En el build Turbo, la restriccion de idioma en IFEval (31 prompts) cae a 9/31 frente a 24/31 del modelo de serie.
- Las cifras de rendimiento no aislan la contribucion del borrador: corresponden al conjunto Turbo + DFlash2 + runtime.
- Requiere Apple Silicon y MLX; no hay soporte para CUDA ni para despliegue con vLLM, llama.cpp, Ollama o TGI.
- La fidelidad de cuantizacion (coseno 0,9968) mide similitud de pesos, no precision de la tarea.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- Recomendacion de memoria de 48 GB o mas; solo se valido en un equipo de 128 GB, por lo que el rendimiento en configuraciones menores no esta medido.
- Licencia Apache-2.0: permite uso comercial, pero las condiciones de los modelos base y del runtime deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Origen del fine-tune: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Baseline de comparacion: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Repositorio Nonian 1.0 (runtime y requisitos): https://huggingface.co/philipjohnbasile/Nonian-1.0
- Coleccion Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Auditoria de cuantizacion: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit/quant_audit.json
- Ledger de ejecuciones emparejadas: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/gate1_paired_ledger.json
- Wisp Science Lab: https://wisp.science/
