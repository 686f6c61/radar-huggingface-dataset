# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 es una version cuantizada del modelo XHToken/Spark-X2.6-4B, publicada por Xylolabs para su ejecucion nativa en los aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La cuantizacion emplea formatos de bloque de punto flotante propietarios de Xylolabs (bfloat8_b y bfloat4_b) que se integran en el stack tt-metal/ttnn/tt-forge, en lugar de las cuantizaciones habituales orientadas a GPU (GPTQ, AWQ o GGUF).

El objetivo es doble: habilitar por primera vez inferencia optimizada de un LLM de 4.000 millones de parametros sobre hardware Tenstorrent de consumo y enterprise, y ofrecer una alternativa de cuantizacion de 8 y 4 bits con seguimiento de divergencia (KL) frente al modelo BF16 de referencia. La variante BFP8 ocupa 4,685 GB empaquetada y presenta una KL media de 0,00091 frente a BF16 sobre 16.288 posiciones de texto en ingles y coreano.

El modelo es un text-generation autoregresivo de 4B con soporte de ingles y chino, publicado bajo licencia Apache 2.0 bajo el modelo base de XHToken. Su relevancia reside en la combinacion de un formato de cuantizacion especifico para silicio Tenstorrent con una herramienta de ejecucion (tensix-runner) y un model zoo documentado, lo que permite desplegarlo en placas como el Blackhole p300c con un consumo de 63,2 W y una eficiencia de 1,307 J/token en decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (no detallada en la model card; corresponde a la arquitectura del modelo base XHToken/Spark-X2.6-4B) |
| Parametros totales | 4B (según nombre del modelo; valor exacto no disponible en la informacion proporcionada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en MLP y atencion, resto en bf16) y BFP4 (bfloat4_b en MLP y atencion, resto en bf16); formatos block-floating-point |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados en carpetas por formato (`bfp8/`, `bfp4/`) |
| Modelo base | XHToken/Spark-X2.6-4B |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Tamano del repositorio | 16,4 GB |
| Tamano empaquetado bfp8 | 4,685 GB |
| Tamano empaquetado bfp4 | 2,798 GB |
| KL media frente a BF16 (bfp8) | 0,00091 sobre 16.288 posiciones (WikiText-2 test, Wikipedia en coreano) |
| KL media frente a BF16 (bfp4) | 0,06221 sobre 16.288 posiciones |
| Libreria | transformers (metadatos); ejecucion via tensix-runner |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni el corpus de entrenamiento: no se indica numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion. Lo unico documentado es que se trata de un modelo de 4.000 millones de parametros (según el nombre comercial 4B) orientado a generacion de texto en ingles y chino, con una version de referencia en BF16 sobre la que se mide la divergencia de la cuantizacion.

La contribucion tecnica de esta publicacion es la cuantizacion BFP (block-floating-point) especifica para Tensix. En lugar de cuantizar todos los pesos, solo se convierten MLP y atencion a bfloat8_b (BFP8) o bfloat4_b (BFP4), manteniendo el resto en bf16. Para BFP8 la divergencia KL media frente al BF16 es de 0,00091, mientras que BFP4 sube a 0,06221 sobre el mismo conjunto de evaluacion. Los pesos se empaquetan en carpetas separadas y se consumen directamente con tensix-runner, que ejecuta grafo trazado sobre tt-metal/ttnn/tt-forge.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Inferencia sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Decodificacion trazada (traced single-user decode) con coincidencia codiciosa exacta 32/32 frente a modo eager.
- Soporte de prefill largo: medido hasta pp512 y mas alla (2.859,52 tok/s en prefill de 512 tokens).
- Razonamiento, codigo o matematicas: no documentados en la model card; no disponibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multimodales, audio o vision: no disponibles.

## Casos de uso

- Despliegue local en placas Tenstorrent Blackhole p300c con bajo consumo: la cuantizacion BFP8 reduce el peso empaquetado a 4,685 GB y permite inferencia a 63,2 W y 1,307 J/token en decodificacion, adecuada para entornos con presupuesto termico o electrico limitado.
- Prototipado y evaluacion de silicio Tenstorrent: investigadores que necesiten medir rendimiento real (pp512, tg128, tg512) sobre Wormhole o Blackhole pueden usar el model zoo y tensix-runner como punto de partida reproducible.
- Inferencia en edge con BFP4: la variante de 2,798 GB permite mayores superficies de memoria en placas con mas restricciones, aceptando una KL media de 0,06221 frente a BF16.
- Chat multilingue ingles-chino: el modelo se publica con soporte de en y zh, lo que permite desplegar interfaces conversacionales basicas en esos dos idiomas sin depender de modelos occidentales.
- Servicio de generacion de texto de baja latencia en hardware dedicado: la coincidencia codiciosa 32/32 entre modos eager y trazado asegura reproducibilidad entre desarrollo y produccion.
- Evaluacion de pipelines de cuantizacion BFP: equipos que desarrollen sus propias cuantizaciones GPTQ/BFP pueden usar BENCHMARKS.md como referencia de KL frente a BF16 y de throughput en hardware real.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` y `tensix-kernels` del 2026-12-21, decode trazado para un usuario, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 2.859,52 | 47,06 | 45,09 | 48,33 | 63,2 W | 1,307 J/tok |

Consistencia frente a BF16:

| Formato | KL media frente a BF16 | Posiciones evaluadas | Corpus |
|---|---:|---:|---|
| BFP8 | 0,00091 | 16.288 | WikiText-2 test + Wikipedia coreano |
| BFP4 | 0,06221 | 16.288 | WikiText-2 test + Wikipedia coreano |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Tensix, arquitecturas Wormhole y Blackhole; probado en una placa Blackhole p300c (QuietBox 2).
- Superficie en disco: 4,685 GB para `bfp8/` y 2,798 GB para `bfp4/` empaquetados (el repositorio completo son 16,4 GB por incluir todas las variantes y ficheros).
- No se han indicado requisitos de VRAM ni de memoria HBM/DRAM de la placa en la informacion proporcionada.
- GPU consumer (RTX 4090, etc.): no disponible; los formatos bfloat8_b/bfloat4_b son especificos de Tensix y no estan soportados por runtimes CUDA habituales.
- Opciones de despliegue: tensix-runner (CLI, con `--trace`) sobre tt-metal/ttnn/tt-forge; descarga con `hf download` filtrando por carpeta `bfp8/*`.
- Latencia y throughput: 22,5 ms/token aprox. implicito en tg128 d0 de 47,06 tok/s; 45,09 tok/s con 4.096 tokens de contexto (d4096) y 48,33 tok/s en tg512.
- Consumo y eficiencia: 63,2 W en placa y 1,307 J/token en la configuracion BFP8 a un solo chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 (este) | 4B | no disponible | Tenstorrent Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face + tensix-runner |
| XHToken/Spark-X2.6-4B (base, BF16) | 4B | no disponible | GPU general (transformers) | Apache 2.0 (segun licencia base) | Hugging Face |
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP4 | 4B | no disponible | Tenstorrent Tensix | Apache 2.0 | Carpeta `bfp4/` del mismo repositorio |

Comparativa con otras alternativas de 4B cuantizadas para GPU (GPTQ/AWQ/GGUF): no disponible en la informacion proporcionada, ya que los formatos BFP de Xylolabs no son intercambiables con los de esos pipelines.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, arquitectura interna ni longitud de contexto; no es posible verificar su robustez fuera de los entornos evaluados.
- Idiomas soportados limitados a ingles y chino: no hay evaluacion de rendimiento en castellano.
- La variante BFP4 presenta una KL media de 0,06221 frente a BF16, sensiblemente mayor que BFP8 (0,00091); no se indican degradaciones concretas por tarea.
- La cuantizacion BFP es especifica de silicio Tensix; no puede cargarse en runtimes CUDA (vLLM, llama.cpp, Ollama, TGI) sin volver al modelo base BF16.
- El repositorio no esta afiliado ni patrocinado por Tenstorrent Inc.; Wormhole, Blackhole y Tensix son marcas de Tenstorrent Inc.
- El rendimiento publicado corresponde a un unico chip p300c en modo decode trazado para un usuario; no hay datos de concurrencia multi-usuario ni de escalado multi-chip.
- Licencia Apache 2.0 permite uso comercial; los cambios respecto al base se listan en NOTICE y deben respetarse.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo de 4B, se recomienda validacion humana en aplicaciones sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq (cuantizacion BFP): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
