# UGREENDEV/ASR-SeaCo-Paraformer-T20

## Resumen

ASR-SeaCo-Paraformer-T20 es un modelo de reconocimiento automatico del habla (ASR) en formato RKNN, derivado del modelo `iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch` publicado en ModelScope. Lo distribuye el usuario UGREENDEV en Hugging Face y esta orientado a la ejecucion en los aceleradores NPU RK1820 y RK1828 de Rockchip, con runtime RKNN v1.1.0.

El modelo resuelve la transcripcion de voz a texto en chino (el identificador del modelo original indica `zh-cn`, audio de 16 kHz y vocabulario de 8404 tokens) sobre hardware embebido, un escenario donde no siempre es viable ejecutar modelos ASR de gran tamano en GPU. La arquitectura subyacente es SeaCo-Paraformer, un sistema no autorregresivo con componentes de encoder, decoder, decoder de hotword, decoder SeaCo y un scorer ASF.

Su relevancia actual es de nicho: se trata de un artefacto de despliegue especifico para chips Rockchip, no de un modelo generalista. El repositorio ocupa 0,5 GB y contiene una unica configuracion cuantizada en fp16, con todos los submodelos asignados a un nucleo NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SeaCo-Paraformer (encoder-decoder no autorregresivo con decodificador de hotword y scorer ASF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | fp16 (todos los submodelos: `paraformer_encoder`, `paraformer_decoder`, `paraformer_decoder_hotword`, `seaco_decoder`, `asf_scorer`) |
| Idiomas soportados | no disponible en la ficha; el modelo origen indica chino mandarin (`zh-cn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), con manifiesto `config.json` y sumas SHA-256 |
| Chips soportados | RK1820, RK1828 (etiqueta de chip RK182X) |
| Nucleos NPU por submodelo | 1 en cada uno de los cinco submodelos |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es una conversion y cuantizacion a RKNN del checkpoint `iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch`. Paraformer es una familia de ASR no autorregresiva: en lugar de generar tokens de forma secuencial, predice la salida en paralelo, lo que reduce la latencia frente a modelos autoregresivos. La variante SeaCo anade un modulo de correccion semantica y un decodificador de hotword, que permite sesgar el reconocimiento hacia terminos o nombres propios definidos por el usuario.

La conversion RKNN descompone el sistema en cinco submodelos ejecutables en NPU: `paraformer_encoder`, `paraformer_decoder`, `paraformer_decoder_hotword`, `seaco_decoder` y `asf_scorer`, todos en fp16 y cada uno asignado a un nucleo NPU. Segun la documentacion del repositorio, los componentes CIF y BiasEncoder se ejecutan en CPU, por lo que el despliegue requiere coordinacion entre CPU y NPU.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original empleo tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino mandarin, segun el identificador del modelo origen (`zh-cn`, 16 kHz, vocabulario de 8404 tokens).
- Decodificacion no autorregresiva, con inferencia en paralelo sobre la secuencia de salida.
- Soporte de hotwords mediante el submodelo `paraformer_decoder_hotword`, que permite sesgar la transcripcion hacia vocabulario especifico.
- Componente de correccion semantica SeaCo (`seaco_decoder`) y scorer ASF (`asf_scorer`) para refinamiento de la salida.
- Ejecucion en NPU Rockchip RK1820 y RK1828 con runtime RKNN v1.1.0.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de voz en dispositivos embebidos con chip Rockchip RK1820 o RK1828: el modelo se ejecuta en NPU con fp16 y un nucleo por submodelo, lo que lo hace adecuado para equipos con recursos de computo limitados y sin GPU dedicada.
- Asistentes de voz locales en chino mandarin: el modelo transcribe audio de 16 kHz en el propio dispositivo, evitando enviar audio a la nube y reduciendo la latencia de respuesta en aplicaciones de control por voz.
- Dictado y notas de voz en aplicaciones de escritorio o moviles con SoC Rockchip: la decodificacion no autorregresiva de Paraformer reduce el tiempo de inferencia frente a modelos autoregresivos del mismo orden de tamano.
- Transcripcion con vocabulario especializado mediante hotwords: el submodelo `paraformer_decoder_hotword` permite sesgar el reconocimiento hacia nombres de productos, terminos tecnicos o entidades propias del dominio, util en atencion al cliente o documentacion tecnica.
- Pipelines de subtitulado o indexacion de audio en dispositivos de borde: el modelo puede integrarse en flujos que convierten audio en texto para busqueda o archivado, con verificacion de integridad mediante `SHA256SUMS` antes del despliegue.
- Evaluacion y prototipado de ASR sobre hardware Rockchip: el repositorio incluye configuracion, manifiesto y documentacion en ingles y chino, lo que facilita reproducir el despliegue en placas RK1820/RK1828 antes de llevarlo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1820 o RK1828 (etiqueta de chip RK182X). No se documenta ejecucion en GPU convencional.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; la version del dispositivo se comprueba con `rknn-smi -v` antes de ejecutar.
- Memoria: el repositorio ocupa 0,5 GB y todos los submodelos estan en fp16; no se especifica la VRAM o memoria NPU exacta necesaria.
- Reparto de computo: los cinco submodelos (`paraformer_encoder`, `paraformer_decoder`, `paraformer_decoder_hotword`, `seaco_decoder`, `asf_scorer`) se ejecutan en NPU con un nucleo cada uno; los componentes CIF y BiasEncoder se ejecutan en CPU.
- No cabe en GPU consumer (RTX 4090, etc.) en el sentido habitual: el artefacto es un binario RKNN especifico para NPU Rockchip, no un checkpoint en safetensors o GGUF.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1820/RK1828. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASR-SeaCo-Paraformer-T20 | ASR en RKNN para NPU Rockchip | no disponible | no aplica | Apache 2.0 | Hugging Face (UGREENDEV) |
| iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch | ASR Paraformer en PyTorch (modelo origen) | no disponible | no aplica | no disponible en la ficha | ModelScope |
| Otros modelos ASR chinos (p. ej. Whisper, FunASR) | ASR generalista | no disponible | no aplica | variable | Hugging Face / repositorios |

La comparativa se limita al modelo origen, ya que la informacion disponible no incluye datos de rendimiento ni de parametros de alternativas. La diferencia principal frente al modelo origen es el formato: RKNN cuantizado en fp16 para NPU Rockchip frente a PyTorch para ejecucion en CPU/GPU.

## Limitaciones y advertencias

- El artefacto solo es ejecutable en chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a GPU ni a CPU generica.
- Los componentes CIF y BiasEncoder se ejecutan en CPU, por lo que el despliegue exige coordinacion CPU-NPU y no es un pipeline puramente NPU.
- Los archivos de una configuracion deben usarse conjuntamente; mezclar versiones o configuraciones puede producir fallos.
- El modelo origen esta orientado a chino mandarin a 16 kHz; no se documenta soporte multilingue en la informacion disponible.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de precision (WER/CER) en la ficha.
- La licencia Apache 2.0 del modelo origen se mantiene, pero tambien aplican los terminos de licencia de RKNN Toolkit y RKNN Runtime; conviene revisar `LICENSE` y `Notice` antes de uso comercial.
- Al ser una conversion cuantizada a fp16, puede haber diferencias de precision respecto al modelo PyTorch original; no se documenta la magnitud de esa degradacion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; en ASR, los errores se manifiestan como transcripciones incorrectas, especialmente con vocabulario fuera del dominio o audio ruidoso.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/ASR-SeaCo-Paraformer-T20
- Modelo origen en ModelScope: https://modelscope.cn/models/iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch
- Documentacion de configuracion (ingles): `SeaCo-Paraformer-fp16-1/README.md` dentro del repositorio
- Documentacion de configuracion (chino): `SeaCo-Paraformer-fp16-1/README_CN.md` dentro del repositorio
- Licencia: `LICENSE` en la raiz del repositorio
- Aviso de licencia y atribucion: `Notice` en la raiz del repositorio
