# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen
GLM-4.7-Flash-Tensix-BFP4 es una cuantizacion del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs, empaquetada especificamente en el formato de tiles de Tenstorrent Tensix (`bfp4-packed/`) para ejecutarse sobre hardware Blackhole mediante la pila `tt-metal`/`ttnn`/`tt-forge`. No es un modelo nuevo: es una redistribucion de pesos cuantizados en punto flotante de bloque `bfloat4_b` (BFP4) con un ligero remanente en `bf16`/`float32`, orientada a inferencia de bajo consumo en aceleradores de Tenstorrent.

La relevancia actual radica en que demuestra una ruta practica de cuantizacion a 4 bits con empaquetado de tiles nativo para hardware no-GPU, con una degradacion medida de 0.093059 de KL medio frente a BF16 sobre 16.288 posiciones de texto en ingles y coreano. El modelo base pertenece a la familia GLM-4.7 y se etiqueta con la arquitectura `glm4_moe_lite`, es decir, un transformer con mezcla de expertos (MoE).

El repo ocupa 20,7 GB y esta bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. Su publico objetivo son desarrolladores que despliegan modelos de lenguaje sobre TT-QuietBox 2 o chips Blackhole `p300c`, no usuarios de GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (`glm4_moe_lite`), segun la etiqueta del repo |
| Parametros totales | no disponible (el recuento del repo no es verificable y no se infiere el tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; las pruebas de rendimiento usan `max_seq=4224` |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en MLA, MLP denso, MLP enrutado y MLP compartido; resto en `bf16`/`float32` |
| Idiomas soportados | ingles (en), chino (zh); la evaluacion de KL incluye ademas coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 para Transformers >= 5.22.2 |
| Tamano del repo | 20,7 GB |
| Modelo base | zai-org/GLM-4.7-Flash |
| Libreria | transformers (con `tensix_bfp.packed unpack` para desempaquetar) |
| Hardware objetivo | Tenstorrent Blackhole (`p300c`), TT-QuietBox 2 |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo MoE (`glm4_moe_lite`) con atencion multi-cabeza latente (MLA, por las referencias a `q_b_proj` y `kv_a_proj_with_mqa` en la model card) y capas MLP densas, enrutadas y compartidas. Esta ficha no documenta el numero de capas, la dimension de los expertos ni el regimen de entrenamiento del modelo original; la model card solo describe el proceso de cuantizacion posterior.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion BFP4 con empaquetado de tiles para Tensix. Los pesos de MLA y de las MLP se almacenan en `bfloat4_b` con bloques de punto flotante, mientras que el resto de tensores permanece en `bf16`/`float32`. El empaquetado respeta la organizacion de tiles del hardware Tensix y requiere un orden especifico (par-antes-que-impar) en las ultimas 64 filas de sufijo rotatorio de cada cabeza de `q_b_proj` y de `kv_a_proj_with_mqa`. La fidelidad numerica se reporta como PCC minimo de 0.999957 frente a referencia float32 en CPU para decodificacion eager en una sola chip, con KL medio de 0.093059 frente a BF16.

## Capacidades
- Generacion de texto autoregresiva en ingles y chino, con evaluacion adicional en coreano.
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.7-Flash (no se detallan capacidades especificas en la model card).
- Inferencia en decodificacion eager (una chip) y decodificacion trazada con paralelismo de tensor TP4 (cuatro chips).
- Ejecucion con kernels optimizados (`--kernels`) sobre Blackhole `p300c` a 180 W TDP.
- Desempaquetado a BF16 para su uso en Transformers >= 5.22.2, lo que permite ejecutar el modelo en pilas estandar tras la conversion.
- Soporte de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue en TT-QuietBox 2: el modelo esta empaquetado para tiles Tensix y se ejecuta con `tensix-runner`, por lo que es adecuado para entornos con aceleradores Blackhole donde no hay GPU disponible.
- Inferencia de bajo consumo: con 39,3 W y 3,885 J/token en una chip, encaja en escenarios con restricciones termicas o de energia, como estaciones de trabajo silenciosas o equipos embebidos de laboratorio.
- Servicio de chat en ingles y chino: el modelo cubre ambos idiomas y puede atender conversaciones multi-turno, aunque la longitud de contexto real no esta documentada y las pruebas se limitan a `max_seq=4224`.
- Evaluacion de cuantizacion: sirve como referencia reproducible para medir el impacto de BFP4 frente a BF16 (KL 0.093059) en pipelines de investigacion sobre compresion de modelos.
- Prototipado en Transformers: tras `python -m tensix_bfp.packed unpack`, los pesos en BF16 pueden cargarse en Transformers >= 5.22.2 para pruebas funcionales o comparativas en GPU.
- Escalado horizontal con TP4: la configuracion de cuatro chips trazada alcanza 56,52 tok/s en `tg128 d0`, util para servir cargas concurrentes en un nodo TT-QuietBox 2.
- Validacion de kernels y grafos: el repo incluye referencias de PCC y commits de `tensix-runner`, lo que lo hace util para verificar la correccion numerica de nuevas versiones de `tt-metal`/`ttnn`.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole `p300c` a 180 W TDP con `--kernels`, batch 1, decodificacion simple y `max_seq=4224`:

| Configuracion | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | eager | 352,73 | 8,53 | 7,22 | 10,12 | 39,3 | 3,885 |
| `bfp4` (TP4) | 4 | traced | 616,40 | 56,52 | 46,78 | no disponible | 164,3 | 2,926 |

Metricas de fidelidad:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,093059 |
| Posiciones evaluadas | 16.288 (WikiText-2 test y Wikipedia en coreano) |
| PCC minimo (capa 0/23/46, eager, 1 chip) | 0,999957 frente a referencia float32 en CPU |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica; el modelo se ejecuta sobre aceleradores Tenstorrent Tensix, no sobre GPU. El repo empaquetado ocupa 20,691 GB.
- GPU recomendadas: no disponible; no hay soporte documentado para CUDA. El uso en GPU solo es posible tras desempaquetar a BF16, y en ese caso el requisito de VRAM no esta documentado.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Hardware objetivo: Blackhole `p300c` en TT-QuietBox 2, con configuracion de una chip (eager) o cuatro chips con TP4 (traced).
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs), pila `tt-metal`/`ttnn`/`tt-forge`, y Transformers >= 5.22.2 tras desempaquetar con `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: 352,73 tok/s de prefill (pp512) y 8,53 tok/s de generacion en una chip; 616,40 tok/s de prefill y 56,52 tok/s de generacion con TP4 en cuatro chips.
- Consumo: 39,3 W en una chip y 164,3 W en cuatro chips, con 3,885 y 2,926 J/token respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-4.7-Flash-Tensix-BFP4 (este) | no disponible | no disponible (`max_seq=4224` en pruebas) | BFP4 (`bfloat4_b`) + `bf16`/`float32` | Tenstorrent Blackhole | MIT | Hugging Face, 115 descargas |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | BF16 original | GPU/CPU generica | MIT (segun el repo derivado) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparativa relevante es frente al modelo base: esta version reduce el tamano empaquetado a 20,691 GB con una KL media de 0,093059 respecto a BF16, a cambio de quedar ligada al formato de tiles Tensix.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al ser una cuantizacion del modelo base, hereda los sesgos de zai-org/GLM-4.7-Flash, no evaluados aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion a 4 bits puede incrementar la deriva numerica respecto a BF16 (KL 0,093059).
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada y las mediciones se hicieron con `max_seq=4224`.
- Restricciones de licencia: MIT, sin restricciones para uso comercial; el archivo `NOTICE` lista la revision de origen y los cambios.
- Dependencia de hardware: los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner` o desempaquetado previo; no son cargables directamente en pilas GPU estandar.
- Requisito de version: el desempaquetado a BF16 para Transformers exige la version 5.22.2 o superior.
- Orden de filas rotatorias: las ultimas 64 filas de sufijo de cada cabeza de `q_b_proj` y de `kv_a_proj_with_mqa` usan orden par-antes-que-impar; ignorarlo produce resultados incorrectos.
- Estado del proyecto: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Madurez: 115 descargas y 0 likes en el momento de la consulta; el soporte de cuatro chips usa decodificacion trazada y no reporta cifra de `tg512` sostenido.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Benchmarks detallados: `./BENCHMARKS.md` dentro del repositorio de Hugging Face
