# neshtat/Qwen4-35B-A3B-ZUN-Q4-ExpertPack

## Resumen

Qwen4-35B-A3B-ZUN-Q4-ExpertPack es un paquete de datos experimentales (sidecar) publicado por NESHTAT para su runtime de investigacion ZUN en Apple Silicon. No contiene pesos de modelo: incluye un conversor en Python (`qwen4_zun_pack.py`), manifiestos y datos de benchmarks que reorganizan los pesos cuantizados a 4 bits de los expertos enrutados del checkpoint j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP (variante no censurada de Qwen4-35B-A3B, arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos).

El problema que aborda es el patron de acceso a memoria durante la decodificacion MoE: en la disposicion original, los pesos, escalas y sesgos de cada experto ocupan nueve porciones separadas por capa, lo que obliga a 72 lecturas para ocho expertos seleccionados. ExpertPack coloca las nueve porciones de forma contigua en un unico registro por experto, reduciendo las llamadas de lectura a 8 con los mismos 13,5 MiB solicitados.

Es relevante porque documenta de forma reproducible una optimizacion de E/S especifica para inferencia MoE en memoria unificada de Apple Silicon, con mediciones calidas en un M5 Max (36 GiB), verificacion byte a byte de 256 registros y comparacion de decodificacion CPU en Rust. El alcance es de vista previa de investigacion: el beneficio medido es marginal y no se demuestra una aceleracion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4-35B-A3B); formato ExpertPack de registros contiguos por experto |
| Parametros totales | 35B (según nomenclatura del checkpoint de origen) |
| Parametros activos | 3B (8 expertos enrutados por token y capa de texto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (pesos de expertos ya cuantizados a 4 bits, preservados sin recuantizar); origen oQ4e |
| Idiomas soportados | no disponible |
| Licencia | MIT para el conversor; los pesos de origen quedan sujetos a los terminos upstream |
| Formato de pesos | Binario propio (`experts.bin`, 432 MiB para capa 0) mas `manifest.json` con claves, formas, offsets y SHA-256; el checkpoint de origen usa safetensors en MLX |

## Arquitectura y entrenamiento

El modelo de origen pertenece a la familia Qwen4-35B-A3B, un transformer de mezcla de expertos: en cada capa de texto se seleccionan 8 expertos por token, y cada experto tiene tres proyecciones (gate, up y down). ExpertPack no modifica la arquitectura ni entrena nada: reordena en disco las nueve porciones (pesos, escalas y sesgos de las tres proyecciones) de cada experto seleccionado en un unico registro contiguo, ordenado por ID de experto.

El conversor necesita solo la biblioteca estandar de Python 3.11+, compara los 256 registros contra la fuente y mide 32 rutas aleatorias por modo de E/S. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion disponible. La innovacion tecnica documentada es la reduccion de lecturas dispersas por capa de 72 a 8, verificada con salidas identicas (mismos token IDs en 8 ejecuciones emparejadas) en la referencia CPU.

## Capacidades

- Generacion de texto autoregresiva mediante el checkpoint fuente (no incluido en este repositorio).
- Decodificacion codiciosa verificada en la referencia CPU en Rust de ZUN (4 tokens por ejecucion).
- Ejecucion de kernels de expertos en Metal con desviacion maxima de 9,54e-7 frente a CPU para un token en las tres capas probadas.
- Empaquetado y verificacion de capas MoE mediante el conversor Python (`--layer`, manifiestos con SHA-256).
- Medicion de E/S emparejada por ruta aleatoria (lecturas con buffer, tiempos en milisegundos).
- Soporte de multiples capas: el benchmark cubre las capas 0, 19 y 39 de 40.
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de E/S para inferencia MoE en Apple Silicon: usar el conversor y los scripts de medicion para reproducir la comparativa de lecturas (72 frente a 8 llamadas) en un Mac con 6 GB libres, aislando el efecto del layout de pesos.
- Desarrollo de runtimes de inferencia: integrar el formato `experts.bin` y el manifiesto como sidecar experimental en el runtime Rust de ZUN, validando identidad de token IDs frente al layout original.
- Estudio de optimizacion de kernels Metal: emplear las capas empaquetadas para comprobar la correccion numerica de los kernels de expertos (tolerancia observada de 9,54e-7) antes de medir rendimiento completo.
- Formacion y auditoria tecnica: el par de scripts de benchmark y los CSV (`io.csv`, `decode.csv`) sirven como material didactico para explicar costes de lectura dispersa en decodificacion MoE.
- Evaluacion de cuantizacion Q4 sin recuantizar: el repositorio permite inspeccionar como se preservan escalas y sesgos de un checkpoint oQ4e al reorganizarlos, util para pipelines de cuantizacion propios.
- Pruebas de regresion en CI: el conversor compara los 256 registros contra la fuente y calcula SHA-256, por lo que puede encadenarse en un pipeline que valide la integridad de checkpoints repackeados.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M5 Max (36 GiB de memoria unificada, macOS 27.2.1), lecturas con buffer y datos calidos:

| Capa | Original (ms) | ExpertPack (ms) |
|---|---:|---:|
| Capa 0 | 0,800 | 0,673 |
| Capa 19 | 0,826 | 0,716 |
| Capa 39 | 0,693 | 0,604 |

Comparativa de layout para ocho expertos seleccionados (sonda del autor):

| Metrica | Layout original | ExpertPack v1 |
|---|---:|---:|
| Llamadas de lectura | 72 | 8 |
| Bytes solicitados | 13,5 MiB | 13,5 MiB |
| Tiempo mediano de lectura, capa 0 | 0,800 ms | 0,673 ms |

Decodificacion CPU con tres capas empaquetadas (referencia Rust experimental de ZUN, cuatro pares por prefijo, 4 tokens codiciosos, se temporizan los 3 ultimos):

| Prefijo | Original (tok/s) | ExpertPack (tok/s) |
|---|---:|---:|
| `Привет` | 0,479 | 0,490 |
| `def` | 0,491 | 0,491 |

Cambio mediano emparejado: +1,44%. Las ocho ejecuciones ahorraron 1,83 s frente a 2,56 s necesarios para verificar y adjuntar los tres ficheros una vez, con 1.296 MiB de disco adicionales. No hay datos de MMLU, HumanEval, GSM8K ni de generacion completa en Metal; no obstante, no se han publicado resultados de benchmarks de calidad del modelo en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el benchmark se ejecuto en un Apple M5 Max con 36 GiB de memoria unificada; el experimento de capa 0 requiere 6 GB libres en disco (432 MiB de `experts.bin` mas los ficheros fuente descargados).
- GPU recomendadas: Apple Silicon (chip M5 Max probado); el checkpoint de origen es MLX, orientado a macOS. No hay datos para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el checkpoint Q4 completo; no hay cifras exactas de VRAM para el modelo completo en la informacion disponible.
- Opciones de despliegue: runtime Rust experimental de ZUN y kernels Metal en macOS; el formato no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: lecturas por capa entre 0,604 y 0,716 ms con ExpertPack; decodificacion CPU de aproximadamente 0,49 tok/s en la configuracion parcial probada. No hay datos de throughput en Metal ni de generacion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZUN-Q4-ExpertPack | 35B totales / 3B activos (checkpoint origen) | no disponible | E/S por capa 0,604-0,716 ms; +1,44% en decodificacion CPU parcial | MIT (conversor) | Hugging Face, sin pesos |
| j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP | 35B totales / 3B activos | no disponible | Layout original: 72 lecturas, 0,693-0,826 ms por capa | sujeta a terminos upstream | Hugging Face, con pesos MLX |
| Qwen4-35B-A3B oficial | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

Alternativas fuera de la familia Qwen4: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No distribuye pesos: es un conversor y unos datos de layout; para inferir hay que usar el checkpoint de origen.
- Vista previa de investigacion: los ficheros generados son sidecars experimentales para el runtime ZUN.
- Beneficio marginal: +1,44% mediano en decodificacion CPU con tres capas; el coste de verificar y adjuntar los ficheros (2,56 s) supero el ahorro en las ejecuciones cortas (1,83 s) y se anaden 1.296 MiB de disco.
- Mediciones calidas: los ficheros se leyeron durante la verificacion y las llamadas de lectura no equivalen a transacciones fisicas del SSD.
- No se midio generacion completa en Metal; solo un token con kernel de expertos (diferencia maxima de 9,54e-7 frente a CPU).
- El modelo de origen es una variante "uncensored"; los sesgos y riesgos de alucinacion del checkpoint fuente no estan documentados en esta informacion.
- Idiomas y contexto del modelo base: no disponibles; el unico indicio de multilingue es un prefijo de prueba en ruso (`Привет`).
- Licencia: MIT cubre el conversor, pero los pesos repackeados siguen sujetos a los terminos upstream del checkpoint de origen, lo que condiciona el uso comercial de los pesos.
- El aviso de la model card recuerda que no es una publicacion oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neshtat/Qwen4-35B-A3B-ZUN-Q4-ExpertPack
- Checkpoint de origen (MLX oQ4e MTP, variante uncensored): https://huggingface.co/j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP
- Revision concreta del checkpoint: https://huggingface.co/j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP/tree/7cd8c5a2bcc18fb296def020330fd8b92bdf484c
- Proyecto ZUN: https://zun.neshtat.ru/?lang=en
- Repositorio del runtime ZUN: https://github.com/NESHTAT/zun
- Coleccion ZUN Models for Apple Silicon: https://huggingface.co/collections/neshtat/zun-models-for-apple-silicon
- Perfil del autor: https://huggingface.co/neshtat
- Ficheros de benchmark en el repositorio: `io.csv`, `decode.csv`, `METHODS.md`, `qwen4_zun_pack.py`, `LICENSE`, `README.ru.md`
