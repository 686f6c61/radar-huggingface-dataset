# raahemnabeel/muse-glimmer-1.5-30b

## Resumen

Muse-Glimmer-1.5-30B es un modelo de lenguaje multimodal de 30 000 millones de parametros desarrollado por meta-models. Combina un transformer de 52 capas con atencion hibrida (sliding window de 2048 tokens y atencion global) y una ventana de contexto nativa de 1 048 576 tokens, ademas de un codificador visual ViT-G/14 de 50 capas que admite imagen y video nativo.

Este paquete concreto, publicado por raahemnabeel, no es una version nueva de los pesos, sino un port nativo para aceleradores Tenstorrent Blackhole. Solo proporciona un binario C++20 precompilado (`bin/muse-tt`) con el firmware RISC-V embebido y los pesos convertidos en local a partir de los checkpoints originales (`meta-models/Muse-Glimmer-1.5-30B` y su modelo borrador `meta-models/Muse-Glimmer-1.5-30B-assistant`).

Su relevancia actual es doble: por un lado, demuestra la ejecucion de un modelo multimodal de 30B con decodificacion especulativa DFlash-2 sobre hardware dedicado no-GPU; por otro, los perfiles de servicio declarados alcanzan 163,5 tok/s en un p300 y 286,1-309,5 tok/s en p300x2, con un 97,0 % en MMLU-100 y un 98,0 % en GSM8K-50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de 52 capas con atencion hibrida (sliding window de 2048 tokens + atencion global) y codificador visual ViT-G/14 de 50 capas |
| Parametros totales | 30 000 millones (segun el nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1 048 576 tokens en p300, p300x2 y p150; 131 072 tokens en p100 (probado hasta 32K) |
| Tipos de cuantizacion | BFP8 completo (perfil por defecto) y BFP4 en MLP y KV global (perfiles `-fast`); el modelo borrador DFlash-2 usa BFP4-MLP |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el paquete y el runtime; las licencias de los pesos dependen de los repositorios originales |
| Formato de pesos | Pesos de Hugging Face originales descargados y convertidos en local a imagenes de pesos de dispositivo cacheadas bajo `~/.cache/tt-model/muse-glimmer-1.5-30b/`; el paquete se distribuye como binario nativo `x86_64` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 52 capas con dos mecanismos de atencion combinados: una sliding window attention de 2048 tokens y atencion global completa. Esa ventana global es la que permite un contexto nativo de 1 048 576 tokens. El modelo es multimodal de extremo a extremo: incorpora un codificador ViT-G/14 de 50 capas que procesa imagen y video nativo, con salida de texto.

La inferencia se acelera con decodificacion especulativa DFlash-2 y un modelo borrador separado, `meta-models/Muse-Glimmer-1.5-30B-assistant`, activado por defecto. El port a Tenstorrent usa propagacion de tensor TP=2 en p300, TP=1 en p150 y p100, y ejecucion sobre la topologia P300 de dos chips Blackhole por dispositivo. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan declarados en la informacion disponible y remiten a las model cards originales.

## Capacidades

- Generacion de texto, razonamiento y matematicas (el paquete reporta 97,0 % en MMLU-100 y 98,0 % en GSM8K-50 en el perfil por defecto).
- Programacion y salida JSON estructurada.
- Comprension de imagen y video nativo mediante el codificador ViT-G/14 en los perfiles p300x2, p300x2-fast, p150 y p100; en los perfiles p300 unicamente texto.
- Llamada a funciones y herramientas (function/tool calling) mediante las APIs OpenAI Chat Completions y Anthropic Messages.
- Conversacion multimodal de varios turnos y generacion de texto de proposito general.
- Decodificacion especulativa DFlash-2 con modelo borrador; se puede desactivar con `--no-dflash`.
- Ventana de contexto de hasta 1 048 576 tokens (salvo en p100, limitada a 131 072).

## Casos de uso

- Atencion al cliente automatizada: con 1M de tokens de contexto, el modelo puede mantener hilos de conversacion muy largos con historial completo, politicas de empresa extensas y catalogos, sin fragmentar el contexto.
- Analisis de documentos extensos: informes tecnicos, expedientes o normativa de cientos de miles de tokens donde la respuesta debe apoyarse en secciones dispersas del documento.
- Comprension de video para monitorizacion: el codificador de video nativo permite generar descripciones, resumenes o alertas sobre secuencias visuales en despliegues con p300x2, p150 o p100.
- Agentes de codigo dentro de pipelines de CI/CD: el soporte de tool calling y la salida JSON estructurada lo hacen apto para invocar herramientas, analizar resultados de compilacion y encadenar pasos multi-turno.
- Despliegue en entornos sin GPU: al ejecutarse como binario nativo sin Python, PyTorch, Docker ni tt-metal en tiempo de servicio, encaja en instalaciones de borde o centros de datos con aceleradores Blackhole.
- Clasificacion y extraccion sobre imagenes: lectura de documentacion escaneada, formularios o tickets con salida JSON validable, aprovechando el modo `-fast` para volumen alto.
- Asistencia con razonamiento matematico en copilotos internos: los resultados de GSM8K-50 y la decodificacion especulativa permiten respuestas interactivas con baja latencia en p300x2.

## Benchmarks y rendimiento

Los datos disponibles corresponden a evaluaciones declaradas por el autor del paquete en cada perfil de servicio.

| Perfil | Hardware | Cuantizacion | Decode (tok/s) | Decode/chip | MMLU-100 | GSM8K-50 |
|---|---|---:|---:|---:|---:|---:|
| default / p300 | 1x p300 (2 chips) | All-BFP8 + DFlash-2 BFP4-MLP | 163,5 | 81,7 | 97,0 % | 98,0 % |
| p300-fast | 1x p300 (2 chips) | BFP4-MLP + BFP4-GlobalKV | 180,1 | 90,0 | 96,0 % | 98,0 % |
| p300x2 | 2x p300 | All-BFP8 | 286,1 | 71,5 | 97,0 % | 98,0 % |
| p300x2-fast | 2x p300 | BFP4-MLP + BFP4-GlobalKV | 309,5 | no disponible | 96,0 % | 98,0 % |
| p150 | 1x p150 (TP=1) | All-BFP8 | 66,7 | 66,7 | no disponible | no disponible |
| p100 | 1x p100 (TP=1, 7 bancos DRAM) | All-BFP8, sin DFlash-2 | 18 | 18 | no disponible | no disponible |

Los perfiles `-fast` declaran un +8-10 % de velocidad de decodificacion y un +35-49 % de mejora en prefill de 2K respecto al perfil completo, a cambio de 1 punto de MMLU-100. No se han publicado resultados de HumanEval, MMMU u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica, el modelo se ejecuta sobre aceleradores Tenstorrent Blackhole; el checkpoint original ocupa ~59,6 GB y el modelo borrador DFlash-2 ~5,5 GB.
- Almacenamiento: ~110 GiB libres (checkpoints upstream mas 35-45 GB de imagenes de pesos de dispositivo cacheadas).
- Memoria del host: 32 GiB de RAM recomendados; 64 GiB durante la primera conversion de pesos.
- Aceleradores soportados: p300 (por defecto), p300x2 / QuietBox 2, p150 y p100.
- Requisitos del host: Linux `x86_64` con AVX2 (`x86-64-v3`) y `tt-kmd >= 2.11.0`.
- No cabe en GPU de consumo como RTX 4090: el paquete es especifico para Blackhole y no distribuye pesos GGUF ni safetensors listos para llama.cpp, Ollama, vLLM o TGI.
- Despliegue: CLI `tt` (`tt serve raahemnabeel/muse-glimmer-1.5-30b`), servidor escuchando en `http://127.0.0.1:20000`, con APIs compatibles con OpenAI Chat Completions y Anthropic Messages.
- Throughput y latencia declarados: de 18 tok/s en p100 a 309,5 tok/s en p300x2-fast; la mejora de prefill de 2K en modo fast es del 35-49 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (paquete Tenstorrent) | 30B | 1 048 576 (131 072 en p100) | Texto + imagen + video | Apache-2.0 (runtime); pesos segun upstream | Binario nativo para Blackhole p300/p300x2/p150/p100 |
| meta-models/Muse-Glimmer-1.5-30B (upstream) | 30B | 1 048 576 | Texto + imagen + video | No disponible | Checkpoint de pesos |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | Modelo borrador | No disponible | Checkpoint de pesos para decodificacion especulativa |

No se dispone de datos de rendimiento publicados de estos modelos sobre GPU ni de otros modelos comparables de 30B multimodales con 1M de contexto, por lo que la comparativa de benchmarks no disponible.

## Limitaciones y advertencias

- El paquete es una distribucion de inferencia ligada a hardware Tenstorrent Blackhole; no sirve como sustituto drop-in en infraestructura NVIDIA/AMD.
- Los perfiles p300 (2 chips) y p300x2 funcionan en modo solo texto; la vision requiere p300x2, p300x2-fast, p150 o p100.
- El perfil p100 limita el contexto a 131 072 tokens (probado hasta 32K) y desactiva DFlash-2, con 18 tok/s, lo que reduce su idoneidad para cargas interactivas.
- Los modos `-fast` cuantizan a BFP4 y bajan MMLU-100 del 97,0 % al 96,0 %; hay que valorarlo en tareas sensibles a precision.
- La licencia Apache-2.0 cubre el paquete y el runtime, pero la licencia de los pesos debe consultarse en los repositorios originales de meta-models.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de seguridad; conviene validar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que indica que los pesos no se distribuyen en el propio repo y se descargan en el primer arranque.
- La primera ejecucion exige ~110 GiB de disco, conectividad a Hugging Face y una conversion que puede consumir 64 GiB de RAM; el arranque inicial no es inmediato.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/muse-glimmer-1.5-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Gestor de paquetes Tenstorrent: https://github.com/tenstorrent/tt-model-manager
