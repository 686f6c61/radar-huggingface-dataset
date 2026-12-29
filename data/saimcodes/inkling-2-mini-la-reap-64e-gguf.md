# saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF

## Resumen

Inkling-2-Mini-LA-REAP-64E-GGUF es una familia de cuantizaciones GGUF para llama.cpp derivada del modelo base multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el autor independiente Muhammad Saim (`@saimcodes`). El checkpoint aplica dos tecnicas de compresion descritas en el paper arXiv:2612.43567: poda de expertos estratificada por pasada (LA-REAP) sobre una arquitectura Mixture-of-Experts con bucles, y destilacion de escalas de bloque GGUF ancladas en L2 (LA-Quant). El resultado es un modelo de 64 expertos, multimodal (image-text-to-text) y con decodificacion especulativa DSpark, pensado para ejecutarse integramente en 12 GB de VRAM.

Su relevancia practica es inmediata: frente a las casi 14.000 millones de parametros del modelo base, la variante IQ4_XS ocupa 7,74 GB y la mezcla Loop-Aware `LA-Q4_Mix` 8,86 GB, manteniendo el proyector de vision (`mmproj-F16.gguf`, 0,639 GB) y un borrador especulativo DSpark Q8_0 (0,504 GB). El autor reporta 50,9 tok/s con DSpark y 1,29 GiB de RAM de host en una RTX 3060 de 12 GB bajo Windows 11, lo que convierte a este checkpoint en una opcion realista para desplegar un MoE multimodal en hardware de consumo.

El repositorio incluye ademas un imatrix propio (392 entradas) y una coleccion de cinco repositorios con la variante `Coder` y el modelo en safetensors. La licencia declarada es Apache-2.0 y el modelo es compatible con endpoints estilo OpenAI mediante `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bucles de pasada; multimodal image-text-to-text (proyector de vision incluido) |
| Parametros totales | 13.836.254.208 (13,84 B) segun metadatos del Hub; 64 expertos en el checkpoint podado (nº de expertos del modelo base: no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuracion recomendada (`-c 16384`); limite maximo del modelo base: no disponible |
| Tipos de cuantizacion | IQ4_XS (7,74 GB), LA-Q4_Mix (8,86 GB, mezcla 4/5 bits loop-aware), Q4_K_M (9,31 GB), Q8_0 (14,81 GB); proyector de vision en F16; borrador DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en `saimcodes/Inkling-2-Mini-LA-REAP-64E` |

Ficheros auxiliares del repo: `mmproj-F16.gguf` (0,639 GB), `dspark-Inkling-2-Mini-Q8_0.gguf` (0,504 GB) e `imatrix.gguf` (0,048 GB). Tamano total del repositorio: 41,9 GB.

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un Mixture-of-Experts con mecanismo de bucles (loop-aware), es decir, capas que se ejecutan repetidamente con distintos pesos o pasadas. Sobre esa base, el proceso de compresion de `saimcodes` consta de dos etapas documentadas en arXiv:2612.43567: (1) LA-REAP, una poda de expertos estratificada por pasada que elimina expertos de forma distinta segun la pasada del bucle, reduciendo el numero de expertos a una configuracion de 64; y (2) LA-Quant, una destilacion diferenciable de escalas de bloque GGUF anclada en L2 que ajusta las escalas del formato K-quant en lugar de cuantizar de forma uniforme.

La calibracion de la poda se realizo con una ejecucion independiente de 240 secuencias, con puntuaciones compuestas positivas en todas las capas. Segun el paper, la KL de validacion combinada baja un 10,4 % respecto a la masa de contribucion agrupada (0,5793 → 0,5193), impulsada por seis prompts sinteticos de interfaz (2,2585 → 1,6287), mientras que la KL en WikiText-2 sube ligeramente (0,3918 → 0,3954). El conjunto de evaluacion MMLU-Pro de n=200 se limita a preguntas de negocio y los perfiles `64E-Coder` v1.1.0 y los barridos de esparsidad quedaron fuera del paper por entradas de saliencia no finitas en las capas L6–L23. No se detalla en la informacion disponible el volumen de tokens de preentrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, tags `conversational`).
- Comprension de imagenes y texto multimodal mediante el proyector `mmproj-F16.gguf`, que se mantiene intacto tras la cuantizacion.
- Razonamiento multi-paso inherente a la arquitectura MoE con bucles.
- Decodificacion especulativa DSpark con un borrador dedicado (`dspark-Inkling-2-Mini-Q8_0.gguf`) y `--spec-type draft-dspark`.
- Servidor compatible con endpoints OpenAI via `llama-server` (`--jinja` para plantillas de chat).
- Gestion de contexto de hasta 16.384 tokens con cache K/V en q8_0.
- Variante `64E-Coder` separada, especializada en codigo y tooling, con 54,0 tok/s de media y 61,9 tok/s en edicion reportados en RTX 3060.

## Casos de uso

- Asistente multimodal en local: analizar capturas de pantalla o imagenes junto con texto en una RTX 3060 de 12 GB, usando IQ4_XS + `mmproj-F16.gguf` para mantener vision con un margen de VRAM de aproximadamente 3 GB.
- Atencion al cliente automatizada: conversaciones multi-turno con hasta 16.384 tokens de contexto servidas con `llama-server` en formato OpenAI, lo que permite sustituir el endpoint de una API en despliegues on-premise.
- Prototipado de agentes con decodificacion especulativa: activar el borrador DSpark aporta hasta 50,9 tok/s en RTX 3060, util para bucles de herramienta donde la latencia por paso condiciona el coste.
- Evaluacion/investigacion de tecnicas de compresion: el repo acompaña el paper arXiv:2612.43567 y el toolkit `inkling-prune`, de modo que se puede reproducir la poda LA-REAP y comparar LA-Q4_Mix frente a Q4_K_M e IQ4_XS con el imatrix incluido.
- Despliegue en portatiles o estaciones con 16 GB de RAM y GPU de 12 GB: la configuracion recomendada necesita menos de 3 GB de RAM de host (`--cache-ram 0`) y alrededor de 1,29 GiB en la prueba reportada, valida para entornos sin servidor dedicado.
- Documentos y PDF escaneados: la combinacion de vision y contexto largo permite resumir o extraer datos de paginas renderizadas en pipelines de extraccion de informacion.
- Generacion asistida de codigo y edicion: en la variante `Coder` del mismo autor, integrar el modelo en editores o pipelines CI/CD para sugerencias y reescritura de fragmentos con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento incluidos en la model card son de velocidad y memoria en una configuracion concreta, que se recogen a continuacion.

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad DSpark | 50,9 tok/s (media) | RTX 3060 12 GB, Windows 11, IQ4_XS + dspark Q8_0 |
| Velocidad DSpark (edicion) | 61,9 tok/s | Variante `64E-Coder`, RTX 3060 12 GB |
| RAM de host | 1,29 GiB | Configuracion recomendada IQ4_XS |
| Paso SoM | 3,01 s/step | Configuracion recomendada IQ4_XS |
| KL de validacion combinada | 0,5793 → 0,5193 (-10,4 %) | Paper arXiv:2612.43567, respecto a masa agrupada |
| KL WikiText-2 | 0,3918 → 0,3954 | Paper arXiv:2612.43567 |
| KL en 6 prompts de interfaz | 2,2585 → 1,6287 | Paper arXiv:2612.43567 |

## Requisitos de hardware

- VRAM por cuantizacion: IQ4_XS 7,74 GB; LA-Q4_Mix 8,86 GB; Q4_K_M 9,31 GB; Q8_0 14,81 GB. Sumar 0,639 GB del proyector de vision y, opcionalmente, 0,504 GB del borrador DSpark.
- GPU recomendadas segun la model card: RTX 3060 12 GB para IQ4_XS y LA-Q4_Mix, 12–16 GB para Q4_K_M y 24 GB (por ejemplo, RTX 4090 o A5000) para Q8_0. No se describen requisitos para A100 u H100.
- Cabe en GPU de consumo si se limita a IQ4_XS o LA-Q4_Mix (menos de 9 GB de pesos); en tarjetas de 8 GB no hay configuracion documentada.
- Despliegue: llama.cpp, en concreto `llama-server` con `-ngl 99`, `-ngld 99`, `-fa on`, cache K/V en q8_0, `--cache-ram 0` y `--jinja`; no se indica soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 50,9 tok/s de media con DSpark en RTX 3060 12 GB; 3,01 s/step en el paso SoM; la variante `Coder` reporta 54,0 tok/s de media y 61,9 tok/s en edicion.
- Nota de margen de VRAM: en Windows 11, con unos 550 MiB de sobrecoste del sistema operativo, el autor sugiere cambiar `LA-Q4_Mix` (8,86 GB) por `IQ4_XS` (7,74 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E-GGUF | 13,84 B (64 expertos, MoE) | 16.384 en la config recomendada | 50,9 tok/s DSpark en RTX 3060; sin benchmarks de calidad publicados | Apache-2.0 | GGUF en este repo; safetensors en `saimcodes/Inkling-2-Mini-LA-REAP-64E` |
| Inkling-2-Mini-LA-Quant-GGUF (`saimcodes`) | No disponible | No disponible | No disponible | Apache-2.0 | GGUF recomendado por el autor para servido en GPU de 12 GB |
| Inkling-2-Mini-LA-REAP-64E-Coder-GGUF (`saimcodes`) | No disponible | No disponible | 54,0 tok/s media / 61,9 tok/s en edicion en RTX 3060 | Apache-2.0 | GGUF, especializado en codigo y tooling |
| `thinkingmachines/Inkling-2-Mini` | No disponible | No disponible | No disponible (modelo base) | No disponible | No disponible |

El autor designa `saimcodes/Inkling-2-Mini-LA-Quant-GGUF` como la opcion recomendada para servido en 12 GB, frente a esta variante REAP, por lo que conviene comparar ambas antes de elegir. No se dispone de datos de modelos alternativos de terceros para esta categoria.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados para este checkpoint; las unicas cifras de evaluacion son las del paper sobre KL, con un subconjunto MMLU-Pro de n=200 limitado a preguntas de negocio.
- El procedimiento de compresion introduce una perdida medible: la KL de WikiText-2 empeora ligeramente (0,3918 → 0,3954) aunque mejore en los prompts de interfaz.
- Los perfiles `64E-Coder` v1.1.0 y los barridos de esparsidad quedaron excluidos del paper por entradas de saliencia no finitas en las capas L6–L23, lo que afecta a la trazabilidad de esas variantes.
- La cuantizacion IQ4_XS a 4 bits puede degradar el razonamiento numerico y la fidelidad factual; no hay evaluacion de alucinacion en la informacion disponible.
- La poda a 64 expertos se calibro con 240 secuencias; no se documenta el efecto en dominios alejados de esa calibracion.
- Idiomas soportados no disponibles: no se debe asumir cobertura multilingue fuera del ingles.
- La longitud de contexto se documenta solo como configuracion de ejecucion (16.384 tokens); no se indica el limite de entrenamiento ni si el modelo extrapola mas alla.
- Licencia Apache-2.0, sin restricciones adicionales para uso comercial segun la model card, pero dicha declaracion procede del autor del checkpoint y no del titular del modelo base.
- En Windows 11 el sobrecoste de VRAM del sistema (unos 550 MiB) puede forzar el descenso a IQ4_XS; un mal ajuste de `--cache-ram` o del contexto puede provocar desbordamiento a CPU y caida de throughput.
- El soporte de DSpark depende de una rama con `--spec-type draft-dspark` y de la pareja exacta de ficheros borrador/modelo; no se garantiza en otras versiones de llama.cpp.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF
- Pesos safetensors: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E
- Variante Coder: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Variante recomendada LA-Quant: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- Coleccion HF (5 repos): https://huggingface.co/collections/saimcodes/inkling-2-mini-loop-aware-compression-la-quant-and-la-reap-6b216e0be882b9463fb23586
- Codigo y benchmarks (`inkling-prune`): https://github.com/saim-x/inkling-prune
- Paper arXiv:2612.43567: https://arxiv.org/abs/2612.43567
- PDF del paper: https://arxiv.org/pdf/2612.43567
- AlphaXiv: https://www.alphaxiv.org/abs/2612.43567
- DOI arXiv: https://doi.org/10.48550/arXiv.2612.43567
- Preprint Zenodo: https://doi.org/10.5281/zenodo.25058774
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
- Perfil X del autor: https://x.com/saimcodes
