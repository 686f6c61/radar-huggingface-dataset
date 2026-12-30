# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo base Mistral 7B v0.3 de Mistral AI, redistribuida por Xylolabs con pesos convertidos al formato de bloques de coma flotante de Tenstorrent (block floating point, `bfloat4_b` y `bfloat8_b`) y almacenados como tiles Tensix. El objetivo no es servir como checkpoint generico de transformers, sino ejecutarse de forma nativa sobre aceleradores Tenstorrent Blackhole y Wormhole mediante el stack `tt-metal`/`ttnn` y el lanzador `tensix-runner`.

El modelo hereda la arquitectura transformer decoder-only de Mistral 7B v0.3, con aproximadamente 7.240 millones de parametros en el modelo base y una ventana de contexto de 32.768 tokens segun las especificaciones publicas de Mistral 7B v0.3. La cuantizacion afecta a las capas de atencion y MLP, que pasan a `bfloat4_b` o `bfloat8_b`, mientras que el resto de tensores permanece en BF16. El repo incluye dos carpetas: `bfp4-packed/` (4,466 GB empaquetados, KL media de 0,01882 frente a BF16) y `bfp8-packed/` (7,956 GB, KL media de 0,00040).

Es relevante porque demuestra una via practica de llevar un LLM de 7B a silicio no-NVIDIA con pesos ya empaquetados y kernels listos para compilar, con throughput medido en Blackhole p300c de hasta 134,58 tokens/s en decodificacion sostenida con 4 chips. Su publico es muy especifico: desarrolladores de hardware de Tenstorrent y quienes despliegan sobre TT-QuietBox 2. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3), pesos cuantizados a tiles Tensix en block floating point |
| Parametros totales | ~7.240 millones en el modelo base (forma exacta del repo no verificada; el recuento de la model card no es fiable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Mistral 7B v0.3; no se explicita en la model card de este repo) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point de Tensix) en atencion y MLP; resto de tensores en BF16 |
| Idiomas soportados | No disponible en la model card (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 (declarada por el modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), no safetensors estandar; etiquetados como safetensors en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B v0.3: un transformer decoder-only con Grouped-Query Attention, sliding window attention en el modelo base y 32.768 tokens de contexto. Xylolabs no reentrena el modelo: parte de los pesos de `mistralai/Mistral-7B-v0.3` y aplica cuantizacion post-entrenamiento a bloques (`bfloat4_b` y `bfloat8_b`) orientada a las unidades Tensix de Tenstorrent. Los tensores de atencion y MLP son los cuantizados; el resto se conserva en BF16. Los pesos resultantes se empaquetan como tiles Tensix, de ahi que no sean directamente cargables con `transformers` pese a la libreria declarada.

La innovacion diferencial es de despliegue, no de entrenamiento: el repo distribuye dos niveles de precision listos para el stack `ttnn` y `tt-forge`, con kernels acompanantes en `XylolabsInc/tensix-kernels` (tag `v0.4.0`) y un ejecutor (`tensix-runner`) que compila los kernels en el primer arranque. La evaluacion de la cuantizacion se mide con divergencia KL frente al modelo BF16 sobre 8.184 posiciones de texto plano en ingles y coreano. La decodificacion voraz coincide con `transformers` 32/32 en todas las configuraciones probadas, y la decodificacion especulativa (MTP) esta desactivada en las mediciones.

## Capacidades

- Generacion de texto autoregresiva con el comportamiento del modelo base Mistral 7B v0.3 (razonamiento, codigo y matematicas segun el entrenamiento original, cuyos detalles no se reproducen en esta model card).
- Inferencia de precision variable: version BFP4 (mayor velocidad, mayor error de cuantizacion) y BFP8 (casi sin perdida frente a BF16).
- Ejecucion sobre hardware Tenstorrent Blackhole (p300c) y, segun las etiquetas del repo, tambien entradas de Tenstorrent Wormhole/Tensix, siempre via `tensix-runner`.
- Despliegue tensorial paralelo: TP2 y TP4 con topologia `FABRIC_1D_RING` en Blackhole.
- Integracion con `oTensix` bajo el nombre corto `mistral-base:7b`.
- Soporte de agentes de codigo via prompt de arranque rapido en la model card; no se documentan tool calling, agentes multi-paso ni modo de razonamiento extendido en esta ficha.
- Capacidades visionarias, de audio o de imagen: no disponibles (modelo de solo texto).

## Casos de uso

- Banco de pruebas de compilacion de kernels: usar `bfp4-packed/` para validar el pipeline `tensix-runner` + `tensix-kernels` en una maquina Blackhole; el primer arranque compila kernels y sirve para medir tiempos de compilacion y correccion contra `transformers`.
- estudio de error de cuantizacion block floating point: comparar las dos carpetas (KL 0,01882 vs 0,00040) en tareas de generacion controlada para decidir el nivel de precision aceptable en produccion sobre Tensix.
- Despliegue de bajo consumo en borde: con un chip Blackhole p300c a 180 W TDP se obtienen 89,21 tokens/s sostenidos en BFP4, adecuado para aplicaciones en tiempo real donde no hay GPU NVIDIA y el presupuesto electrico es el criterio principal.
- Servicio de chat de baja latencia con contexto largo: la ventana de 32.768 tokens del modelo base permite conversaciones multi-turno y resumen de documentos extensos; conviene medir con `tg128 d=4096` (111,72 tokens/s con 4 chips en BFP4) para estimar el impacto del contexto.
- Demostraciones de hardware en ferias y evaluaciones internas: TT-QuietBox 2 con 2 o 4 chips permite ensenar un LLM de 7B nativo en silicio Tenstorrent con cifras de rendimiento y consumo publicadas.
- Pipelines de investigacion con procesado por lotes: usar `bfp8-packed/` (KL 0,00040) cuando la fidelidad frente a BF16 importa mas que el throughput, p. ej. en generacion de datos sinteticos que no pueden permitirse deriva de distribucion.
- Integracion en `oTensix`: cargar el modelo como `mistral-base:7b` dentro de esa aplicacion para prototipar flujos de inferencia locales sobre Tenstorrent sin escribir integracion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta divergencia KL y rendimiento de inferencia en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decod. sostenida (tok/s) | Potencia (W) | Energia (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 | 0,01882 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 | 0,01882 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 | 0,01882 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 | 0,00040 |
| `bfp8-packed/` | 2 | 4.988,53 | 90,56 | 80,93 | 94,26 | 155,7 | 1,652 | 0,00040 |
| `bfp8-packed/` | 4 | 7.214,97 | 106,16 | 95,27 | 113,33 | 249,5 | 2,201 | 0,00040 |

Observaciones: escalar de 1 a 2 chips mejora el throughput de forma tangible en ambas carpetas, pero de 2 a 4 chips el rendimiento de decodificacion satura (134,58 vs 133,35 tok/s en BFP4; 113,33 vs 94,26 tok/s en BFP8) mientras la potencia sube. La coincidencia con `transformers` en decodificacion voraz es 32/32 en todas las configuraciones. La KL cubre 8.184 posiciones de texto plano en ingles y coreano.

## Requisitos de hardware

- Hardware obligatorio: aceleradores Tenstorrent Blackhole (medido en p300c, TT-QuietBox 2). El repo tambien declara soporte Wormhole en sus etiquetas; no hay cifras de rendimiento para ese hardware.
- No ejecutable en GPU NVIDIA ni en CPU a traves de este repo: los pesos estan en tiles Tensix empaquetados y requieren `tensix-runner` v0.4.0 o superior. No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Tamanos empaquetados: 4,466 GB por carpeta `bfp4-packed/` y 7,956 GB por `bfp8-packed/`; el repo completo ocupa 11,9 GB, por lo que conviene descargar solo la carpeta elegida (`--include "bfp4-packed/*"`).
- Configuraciones probadas: 1, 2 y 4 chips con tensores paralelos TP2/TP4 sobre `FABRIC_1D_RING`.
- Rendimiento y potencia (ver tabla anterior): con 1 chip BFP4, 89,21 tok/s sostenidos y 86,4 W; con 1 chip BFP8, 57,57 tok/s y 78,7 W. La mejor eficiencia energetica es con 1 chip BFP4 (0,969 J por token).
- Coste de arranque: la primera ejecucion compila los kernels (`tensix-kernels` v0.4.0) y es mas lenta que las siguientes.
- Desempaquetado opcional: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` convierte los tiles empaquetados a BF16, util si se necesita manipular los pesos fuera de `tensix-runner`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 (este repo) | ~7.240 M (base) | 32.768 (base; no explicitado en la card) | Tiles Tensix BFP4/BFP8; Blackhole/Wormhole | Apache 2.0 | Hugging Face, 15 descargas, 0 likes |
| mistralai/Mistral-7B-v0.3 | ~7.240 M | 32.768 | Safetensors BF16; GPU NVIDIA/AMD, CPU | Apache 2.0 | Repo oficial del modelo base |
| Mistral-7B-Instruct-v0.3 | ~7.240 M | 32.768 | Safetensors BF16; requiere fine-tuning de instrucciones | Apache 2.0 | Repo oficial |
| Cuantizaciones GGUF de Mistral 7B v0.3 (p. ej. Q4_K_M, Q5_K_M) | ~7.240 M (cuantizado) | 32.768 | GGUF; llama.cpp, Ollama, CPU/GPU | Apache 2.0 (segun el derivado) | Amplia disponibilidad en HF |

La comparativa con otras cuantizaciones de Mistral 7B v0.3 debe leerse con cautela: este repo no es un reemplazo generico, sino un artefacto atado al stack Tenstorrent. No hay datos de benchmarks de calidad (MMLU, HumanEval) para comparar directamente.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base Mistral 7B v0.3 (no documentados ni medidos en esta model card). Riesgo de alucinacion propio de un LLM de 7B sin fine-tuning de instrucciones segun lo declarado; el repo se presenta como modelo base cuantizado.
- Fragilidad por hardware: sin un dispositivo Tenstorrent Blackhole o Wormhole con el stack `ttnn`/`tensix-runner` v0.4.0, el repo no es utilizable. No debe usarse con `transformers`, vLLM, llama.cpp, TGI ni Ollama.
- Riesgo de cuantizacion en BFP4: KL media de 0,01882 frente a BF16 sobre 8.184 posiciones; para tareas sensibles a fidelidad conviene BFP8 (KL 0,00040) o el modelo BF16 original.
- Datos incompletos: la model card no documenta idiomas soportados, tiempo de entrenamiento, datos de entrenamiento ni resultados de calidad. La ventana de contexto de 32.768 tokens proviene del modelo base, no de una afirmacion explicita del repo.
- Rendimiento de decodificacion saturado a partir de 2 chips: TP4 no mejora apenas el throughput de generacion y aumenta el consumo (227,7 W frente a 151,3 W en BFP4).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los cambios de Xylolabs estan en `NOTICE`; conviene conservar atribucion a Mistral AI y no atribuir afiliacion a Tenstorrent Inc.
- Marcas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el proyecto es comunitario e independiente.
- Madurez del ecosistema: el repositorio tiene 15 descargas y 0 likes, y las mediciones se hicieron con una version concreta del stack (`ttnn 0.83.0` y `tensix-runner` de diciembre de 2026); el comportamiento puede variar con actualizaciones.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `oTensix`: https://github.com/XylolabsInc/oTensix
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md (ruta relativa citada en la model card)
