# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` es una cuantizacion del modelo IBM `granite-3.0-8b-instruct` (8.000 millones de parametros, transformer denso, licencia Apache 2.0) adaptada especificamente para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack `tt-metal`, `ttnn` y `tt-forge`. El publicador es la cuenta comunitaria Xylolabs, no afiliada a Tenstorrent Inc., y distribuye los pesos en dos variantes de precision reducida orientadas al formato block floating point propio del hardware Tensix: BFP4 y BFP8.

La relevancia de esta publicacion esta en que permite desplegar un modelo instructivo de 8.000 millones de parametros en un NPU de bajo consumo (chips Blackhole `p300c` con TDP de 180 W) sin necesita GPUs NVIDIA ni una pila CUDA, con cuantizaciones empaquetadas de 5,292 GB (BFP4) y 9,277 GB (BFP8). El modelo base resuelve tareas de generacion de texto e instrucciones en ingles principalmente, y esta version anade el formato empaquetado, kernels precompilados y metricas de fidelidad frente al modelo original.

Al tratarse de una redistribucion cuantizada y no de un entrenamiento nuevo, sus capacidades y limitaciones son las heredadas de `granite-3.0-8b-instruct`; el valor anyadido es de portabilidad hardware, no de calidad del modelo. Es un proyecto reciente (creado el 11 de noviembre de 2026, actualizado el 29 de diciembre de 2026) y con muy poca traccion en el Hub (12 descargas, 0 likes), por lo que es un artefacto a evaluar con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de granite-3.0-8b-instruct), cuantizada a block floating point (formato Tensix) |
| Parametros totales | 8.000 millones (aprox., segun modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (BFP8, capas de atencion y MLP; resto en BF16) y `bfloat4_b` (BFP4, capas de atencion y MLP; resto en BF16); pesos empaquetados con `tensix_bfp.packed`, descomprimibles a BF16 |
| Idiomas soportados | No disponible (la evaluacion de KL se hizo sobre ingles y coreano, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados (`bfp8-packed/`, `bfp4-packed/`), unpack a BF16 mediante `python -m tensix_bfp.packed unpack` |

Otros datos del repositorio: tamano total de 13,8 GB, pipeline `text-generation`, tags `tenstorrent`, `tensix`, `tt-metal`, `ttnn`, `tt-forge`, `block-floating-point`, `quantized`.

## Arquitectura y entrenamiento

El modelo es una transformacion de cuantizacion del base `ibm-granite/granite-3.0-8b-instruct`, un transformer denso de 8.000 millones de parametros. El proceso aplicado por Xylolabs (`tensix-bfp-gptq`) cuantiza a block floating point las matrices de atencion y MLP, manteniendo el resto en BF16. El formato `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) aprovecha el soporte nativo del hardware Tensix para operaciones en bloque con exponente compartido, minimizando el coste de desescalado. No hay informacion proporcionada sobre el corpus de entrenamiento original, el numero de tokens, ni sobre si el modelo base paso por SFT, RLHF o DPO.

La informacion disponible si documenta la fidelidad respecto al base medidandistribuciones para las dos variantes: BFP4 con un KL medio de 0,06716 y BFP8 con un KL medio de 0,00120, calculados sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. BFP8 se comporta practicamente como el modelo original; BFP4, como es de esperar por su mayor agresividad, introduce mas deriva pero reduce el tamano empaquetado a 5,292 GB frente a 9,277 GB.

En cuanto a la precision numerica evaluada en hardware: con 4 chips Blackhole `p300c` y tensor paralelismo TP4 (usando `FABRIC_1D_RING`), el modelo coincide con FP32 en las 32/32 etapas greedy con un PCC minimo por capa de 0,999976; con 1 chip y TP2 la coincidencia es tambien de 32/32 frente a ejecucion eager. No se describe decodificacion especulativa ni atencion lineal; se menciona que MTP (multi-token prediction) estaba desactivado en las mediciones.

## Capacidades

- Generacion de texto y seguimiento de instrucciones conversacionales (heredado del modelo `instruct` base).
- Generacion de codigo y respuesta a preguntas de conocimiento general (capacidades del base granite-3.0-8b-instruct; no hay datos especificos en la informacion proporcionada).
- Razonamiento multi-turno con plantilla de chat (la evaluacion de KL incluye el uso con chat template).
- Ejecucion sobre NPU Tenstorrent Wormhole y Blackhole con `tensix-runner` (v0.4.0 o posterior).
- Integracion con `oTensix` bajo el identificador corto `granite3.0:8b`.
- Multilingue: la evaluacion de calidad incluye ingles y coreano; la lista oficial de idiomas no esta disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think), vision o audio: no disponible en la informacion proporcionada.
- Trazado de ejecucion (`--trace`) y ejecucion multi-chip (TP2, TP4) como capacidades de despliegue.

## Casos de uso

- **Inferencia local en Blackhole/Wormhole sin GPU**: desplegar un modelo instructivo de 8.000 millones en un sistema Tenstorrent (por ejemplo, TT-QuietBox 2 con chips `p300c`) usando `tensix-runner run ... --chips 4 --trace`. Adecuado porque el formato BFP8 esta cuantizado para el datapath Tensix y el consumo medido es de 182,5 W a 4 chips, frente a los cientos de vatios de una GPU equivalente.
- **Prototipado en entornos de bajo consumo energetico**: con BFP4 (5,292 GB empaquetados) se puede cargar el modelo en nodos con memoria muy ajustada y medir el equilibrio precision/energia; la energia medida con BFP8 y 1 chip es de 2,372 J/tok, un dato objetivo para decisiones de despliegue.
- **Chatbot de asistencia en ingles para documentacion tecnica**: el modelo base granite-3.0-8b-instruct es un `instruct` afinado, y la evaluacion de KL con chat template confirma que el comportamiento conversacional se preserva; el throughput de decodificacion (28,62 tok/s en 1 chip, 33,51 tok/s en 4 chips a d=0) es suficiente para interfaces de chat interactivas, aunque no para alta concurrencia.
- **Pipelines de evaluacion de cuantizacion de modelos**: usar este repo como referencia reproducible para comparar BFP4 y BFP8 frente al BF16 original en WikiText-2 y Wiki coreana, con KL por posicion y PCC por capa, y decidir que formato usar en produccion.
- **Desarrollo de extensiones para el stack Tenstorrent**: al estar empaquetado con `tensix_bfp.packed` y ser compatible con `tensix-runner` y `oTensix`, sirve como banco de pruebas para kernels `ttnn`/`tt-metal`/`tt-forge` y para validar paralelismo tensorial con `FABRIC_1D_RING`.
- **Generacion multilingue limitada (ingles/coreano)**: si se confirma que el base mantiene calidad en coreano (fue uno de los idiomas de evaluacion), puede usarse para clasificacion o resumen de textos en esos idiomas; no hay datos para afirmar calidad en castellano.
- **Investigacion academica sobre block floating point**: analizar el impacto de `bfloat4_b` en la perdida de calidad (KL 0,06716 frente a 0,00120 en BFP8) y servir de evidencia para trabajos sobre cuantizacion en NPUs de bajo TDP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos son las metricas de fidelidad frente a FP32 y las de rendimiento medido en Blackhole.

| Metrica | Valor |
|---|---|
| KL medio BFP4 (16.248 posiciones, ingles y coreano) | 0,06716 |
| KL medio BFP8 (16.248 posiciones, ingles y coreano) | 0,00120 |
| Coincidencia greedy con FP32, TP4 | 32/32 pasos, PCC minimo por capa 0,999976 |
| Coincidencia con eager, 1 chip y TP2 | 32/32 |

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decode trazado sin MTP):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

Observacion: el escalado de 1 a 4 chips mejora poco la generacion (28,62 a 33,51 tok/s) pero multiplica la potencia (68 a 182,5 W), de modo que la energia por token empeora de 2,372 a 5,492 J/tok.

## Requisitos de hardware

- **Hardware objetivo**: NPUs Tenstorrent Tensix de las familias Wormhole y Blackhole; las mediciones se han hecho en chips Blackhole `p300c` (180 W TDP), con configuraciones de 1, 2 y 4 chips y tensor paralelismo TP2/TP4.
- **Memoria de los chips**: no disponible en la informacion proporcionada. Los pesos empaquetados ocupan 5,292 GB (BFP4) y 9,277 GB (BFP8) en disco; la memoria residente en el dispositivo debe acomodar los tensores desempaquetados y el cache KV, pero no se especifican cifras.
- **GPU consumer / NVIDIA**: el artefacto no esta pensado para GPUs CUDA; solo consta la ruta Tenstorrent. No hay datos de ejecucion en RTX 4090, A100 o H100.
- **Software**: `tensix-runner` v0.4.0 o posterior, `ttnn 0.83.0` (version usada en las mediciones), `tt-metal` y `tt-forge`, ademas de `hf download` para obtener los directorios `bfp8-packed/` o `bfp4-packed/`, y `python -m tensix_bfp.packed unpack` para convertir a BF16.
- **Despliegue**: no se documenta vLLM, llama.cpp, Ollama ni TGI. Las opciones indicadas son `tensix-runner` y `oTensix` (identificador `granite3.0:8b`).
- **Tiempo de compilacion**: la primera ejecucion compila kernels y tarda mas; no se da una cifra concreta.
- **Latencia y throughput**: ver tabla de benchmarks; el prefill a 512 tokens alcanza 4.314-5.310 tok/s y la generacion entre 26,77 y 33,51 tok/s segun chips y longitud de contexto (d=0 a d=4096).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` (BFP8 / BFP4) | 8.000 M (denso) | No disponible | KL 0,00120 (BFP8) y 0,06716 (BFP4); 28-34 tok/s en Blackhole | Apache-2.0 | Hugging Face, 12 descargas, 0 likes |
| `ibm-granite/granite-3.0-8b-instruct` (modelo base) | 8.000 M (denso) | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (referenciado como base) |
| Otros modelos de 8.000 M para NPU o GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de modelos comparables alternativos para Tenstorrent ni benchmarks de calidad del modelo base, por lo que la comparativa se limita a la relacion con su modelo de origen.

## Limitaciones y advertencias

- **Calidad intrínseca no verificada en esta ficha**: no se publican resultados de MMLU, HumanEval, GSM8K ni similares; cualquier evaluacion de calidad debe partir del modelo base y de las metricas KL aqui reportadas.
- **Deriva de cuantizacion**: BFP4 presenta un KL medio de 0,06716, unas 56 veces mayor que BFP8 (0,00120); en tareas sensibles a exactitud conviene usar `bfp8-packed/`.
- **Idiomas no declarados**: la model card no lista idiomas soportados; las pruebas de KL solo cubren ingles y coreano. No hay evidencia de calidad en castellano.
- **Dependencia de un proyecto comunitario de baja traccion**: 12 descargas y 0 likes, etiqueta de autor no oficial (Xylolabs declara no estar afiliada, respaldada ni patrocinada por Tenstorrent Inc.); la continuidad de los repos `tensix-runner`, `tensix-bfp-gptq` y `oTensix` es un riesgo operativo.
- **Fragmentacion de versiones**: requiere `tensix-runner` >= 0.4.0 y se midio con `ttnn 0.83.0` y codigo de 2026-12-19; cambios de version pueden romper la reproducibilidad.
- **Eficiencia energetica no monotona**: escalar de 1 a 4 chips casi no mejora la generacion (28,62 a 33,51 tok/s) mientras la potencia pasa de 68 a 182,5 W; el coste por token empeora mas del doble.
- **MTP desactivado y batch 1 en las mediciones**: no hay datos de rendimiento con decodificacion especulativa, batch mayor ni concurrencia, por lo que las cifras no sirven para planificar cargas de servidor de alto trafico.
- **Ausencia de soporte documentado en stacks mainstream**: no hay informacion sobre vLLM, llama.cpp, Ollama o TGI; el despliegue queda ligado al ecosistema Tenstorrent.
- **Riesgo de alucinacion**: como cualquier modelo generativo de 8.000 M sin datos de evaluacion de factibilidad publicados en la informacion disponible, no debe usarse en dominios criticos sin validacion.
- **Licencia**: Apache-2.0 permite uso comercial, pero deben conservarse las notas de la licencia y `NOTICE` con los cambios realizados respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `oTensix`: https://github.com/XylolabsInc/oTensix
- Benchmark detallado: `BENCHMARKS.md` (en el repositorio del modelo)
- Aviso de marcas y licencia: `LICENSE` y `NOTICE` (en el repositorio del modelo)
