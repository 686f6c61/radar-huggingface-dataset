# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix es una distribucion cuantizada del modelo zai-org/GLM-4.7-Flash preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent con arquitectura Tensix (Blackhole y Wormhole). El repositorio publica pesos empaquetados en formato de coma flotante por bloques de 4 bits (`bfloat4_b`, etiqueta `bfp4`), obtenidos mediante cuantizacion post-entrenamiento, junto con utilidades para desempaquetar las tiles a BF16 y ejecutar el modelo con el runtime `tensix-runner`.

El modelo base pertenece a la familia GLM-4.7 Flash, una arquitectura MoE ligera (`glm4_moe_lite`) con atencion latente (MLA) orientada a generacion de texto en ingles y chino. La cuantizacion reduce el peso del repositorio a 20,7 GB empaquetados, una cifra que permite colocar el modelo en configuraciones de 1, 2 o 4 chips Blackhole `p300c`, con un KL medio frente al BF16 original de 0,093059 sobre 16.288 posiciones de WikiText-2 e Wikipedia en coreano.

Su relevancia actual radica en que es una de las pocas conversiones verificadas de un MoE de ultima generacion a silicio abierto de Tenstorrent, con trazas de decodificacion medidas en el propio hardware (hasta 56,52 tok/s en generacion en TP4). Para equipos que desarrollan sobre hardware no NVIDIA es una pieza experimental pero publica, con licencia MIT heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo `glm4_moe_lite` con MLA (multi-head latent attention), MLP denso, MLP enrutado y MLP compartido |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo base; las mediciones del runner usan `max_seq=4224` |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en MLA, MLP denso, MLP enrutado y MLP compartido; resto de tensores en `bf16`/`float32` |
| Idiomas soportados | ingles (en), chino (zh); la evaluacion KL incluye tambien coreano |
| Licencia | MIT (segun el modelo original; `NOTICE` documenta revision y cambios) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/`, desempaquetables a BF16 para Transformers >= 5.22.2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `glm4_moe_lite` de zai-org/GLM-4.7-Flash: una mezcla de expertos con atencion latente (MLA), capas MLP densas, expertos enrutados y expertos compartidos. La conversion de Xylolabs no reentrena los pesos: aplica cuantizacion post-entrenamiento en bloque sobre los modulos de mayor coste (atencion MLA y todas las proyecciones MLP) con el formato `bfloat4_b`, manteniendo el resto en `bf16`/`float32`. El proceso de empaquetado reorganiza los tensores en tiles alineados con el flujo de datos de Tensix, de forma que el hardware los consuma sin transposiciones adicionales.

La evaluacion de la cuantizacion reportada en la model card mide una divergencia KL media de 0,093059 frente a los pesos BF16 de referencia en 16.288 posiciones de texto de WikiText-2 y Wikipedia en coreano. No se publican en la informacion disponible detalles sobre corpus de entrenamiento, numero de tokens, uso de RLHF o DPO, ni innovaciones propias del modelo base. La parte de inferencia incluye soporte de decodificacion trazada (traced decode) en `tensix-runner` v0.2.0 o superior, con paridad 32/32 entre ejecucion eager y trazada segun el autor, y una PCC minima de 0,999957 en 1 chip y 0,999934 en TP4.

## Capacidades

- Generacion de texto autoregresiva por lotes de tamano 1 (batch 1) en el pipeline medido; soporte de prompts largos hasta `max_seq=4224` en las pruebas del autor.
- Modelo multilingue: ingles y chino declarados, con evaluacion adicional en coreano.
- Razonamiento y codigo: capacidades propias del modelo base GLM-4.7-Flash, no verificadas de forma independiente en la cuantizacion.
- Ejecucion en aceleradores Tenstorrent Tensix (Blackhole `p300c`) mediante `tt-metal`, `ttnn` y `tt-forge`.
- Paralelismo de tensor a 1, 2 y 4 chips (TP2 y TP4) con trazas de decodificacion.
- Desempaquetado a BF16 para su uso en Transformers (>= 5.22.2) cuando no se dispone de hardware Tenstorrent.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Prototipado sobre hardware no NVIDIA: equipos que trabajan con Blackhole o Wormhole pueden ejecutar un MoE de ultima generacion en 1, 2 o 4 chips `p300c` usando `tensix-runner`, algo imposible en estas placas con pesos BF16 completos.
- Servicio de generacion de texto en ingles y chino en despliegues de baja concurrencia: con 56,52 tok/s en TP4 trazado y 46,78 tok/s a 4096 tokens de contexto, encaja en asistentes internos de una peticion concurrente.
- Evaluacion energetica de alternativas a GPU: el autor publica consumo por token (2,926 J/token en TP4 trazado a 164,3 W; 18,341 J/token en 4x eager a 149,8 W), lo que permite comparar con baselines disponibles.
- Investigacion en cuantizacion de MoE: el repositorio establece una referencia reproducible de `bfloat4_b` con KL 0,093059, util para validar tecnicas de cuantizacion en bloque sobre MLA y MLP.
- Despliegue embebido controlado: 20,691 GB empaquetados caben en 1 chip Blackhole `p300c`, habilitando prototipos en laboratorio sin infraestructura de datacenter.
- Conversion y reempaquetado: usar `python -m tensix_bfp.packed unpack` para obtener BF16 y ejecutar en Transformers, por ejemplo para probar el modelo en entornos CI antes de mover la carga a Tenstorrent.
- Benchmarking interno de kernels: las trazas eager frente a trazadas documentadas sirven como referencia para validar builds de `tensix-runner` y parches de kernel propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos publicados son de rendimiento en hardware Tenstorrent Blackhole `p300c` a 180 W TDP con `--kernels`, batch 1, `max_seq=4224`:

| Carpeta | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | traced, `--kernels` | 350,83 | 44,23 | 38,67 | - | - |
| `bfp4-packed/` | 2 | traced, `--kernels` | 470,90 | 49,89 | 44,38 | - | - |
| `bfp4-packed/` | 1 | eager, `--kernels` | 353,56 | 6,74 | 7,81 | 35,2 | 3,403 |
| `bfp4-packed/` | 2 | eager, `--kernels` | 474,48 | 8,71 | 8,59 | - | - |
| `bfp4-packed/` | 4 | eager, `--kernels` | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced, `--kernels` | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

Calidad de la cuantizacion: KL media de 0,093059 frente a BF16 sobre 16.288 posiciones (WikiText-2 y Wikipedia en coreano). Paridad eager/traced 32/32; PCC minima 0,999957 (1 chip) y 0,999934 (TP4).

## Requisitos de hardware

- VRAM/DRAM: pesos empaquetados de 20,691 GB; el modelo requiere repartirse en SRAM/DRAM entre 1 y 4 chips Tensix segun configuracion.
- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2). No se documentan pruebas en Wormhole ni en GPU NVIDIA.
- En GPU de consumo: no soportado de forma nativa; solo via desempaquetado a BF16 en Transformers, sin cifras de VRAM para configuraciones de GPU publicadas.
- Despliegue: `tensix-runner` (v0.2.0 o superior), `tt-metal`, `ttnn`, `tt-forge`; Transformers >= 5.22.2 tras `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: 44,23 tok/s (1 chip trazado), 49,89 tok/s (TP2 trazado), 56,52 tok/s (TP4 trazado a d0) y 46,78 tok/s a 4096 tokens de contexto; pp512 de 350,83 a 616,40 tok/s segun configuracion.
- Energia: 2,926 J/token en TP4 trazado (164,3 W); 3,403 J/token en 1 chip eager (35,2 W); 18,341 J/token en 4 chips eager (149,8 W).

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix | MoE `glm4_moe_lite` con MLA, `bfloat4_b` en MLA/MLP | safetensors empaquetados + BF16 desempaquetable | MIT | Tensix (Blackhole `p300c`), 1-4 chips | Hugging Face, 33 descargas, 0 likes |
| zai-org/GLM-4.7-Flash | MoE `glm4_moe_lite` con MLA, pesos BF16 | safetensors | MIT | GPU NVIDIA / otros, no especificado en esta ficha | Referencia upstream |
| Otros MoE cuantizados 4 bits para hardware alternativo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas de rendimiento con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce una divergencia de KL 0,093059 frente al BF16 original; no hay evaluacion publicada de tareas de razonamiento, codigo o matemáticas bajo cuantizacion.
- Las mediciones son para batch 1 en decodificacion simple; no hay datos de concurrencia, ni de throughput con batching, ni de streaming.
- El contexto evaluado es de `max_seq=4224`; la ventana real del modelo base no se documenta en esta ficha.
- Los idiomas declarados son ingles y chino; el coreano aparece en la evaluacion de KL, pero no hay garantia de calidad fuera de estos tres.
- Solo probado en Blackhole `p300c`; Wormhole no tiene resultados publicados.
- La decodificacion trazada depende de `tensix-runner` v0.2.0+; versiones antiguas (por ejemplo, la usada en `bfp4` TP4 de 2026-12-13) muestran cifras distintas.
- El proyecto es independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Aunque la licencia es MIT, el despliegue en produccion requiere auditar el `NOTICE` y la revision de origen del modelo base, dado que es un proyecto comunitario con 33 descargas y 0 likes.
- El uso en Transformers exige version avanzada del paquete (>= 5.22.2); entornos fijados a versiones anteriores no podran abrir los pesos.
- Riesgo de alucinacion y sesgos del modelo base no cuantificados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: ./BENCHMARKS.md (dentro del repositorio)
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio
