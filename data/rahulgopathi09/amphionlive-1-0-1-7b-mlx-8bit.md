# RahulGopathi09/AmphionLive-1.0-1.7B-MLX-8bit

## Resumen

AmphionLive-1.0-1.7B-MLX-8bit es una distribucion cuantizada en 8 bits para el framework MLX del modelo AmphionLive-1.0-1.7B, un agente de interaccion por voz full-duplex desarrollado por el equipo AmphionTeam. El modelo original combina un encoder de voz, un nucleo de razonamiento (Thinker) basado en Qwen3-1.7B afinado por AmphionTeam y unas cabezas duplex que permiten escuchar y hablar simultaneamente, una capacidad que los pipelines clasicos de turnos alternos no ofrecen.

Esta version concreta ha sido empaquetada por RahulGopathi09 para ejecutarse en un iPhone, concretamente probado en un iPhone Air con 12 GB de memoria, consumiendo entre 5,0 y 5,3 GB con la voz incluida. La voz corre a cargo de Qwen3-TTS 0.6B en 4 bits, un componente separado del bundle. El Thinker se ha recuantizado a 8 bits porque la version de 4 bits del bundle original mostraba deriva en las mismas entradas.

El interes de esta ficha radica en que ejemplifica el despliegue de agentes de voz full-duplex completamente on-device en hardware movil de consumo, con licencia Apache 2.0 (salvo el encoder, bajo OpenMDW-1.1), lo que abre la puerta a asistentes conversacionales de baja latencia sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de voz full-duplex: encoder de voz (Nemotron-3.5-ASR-Streaming 0.6B) + Thinker (Qwen3-1.7B afinado) + cabezas duplex + TTS externo (Qwen3-TTS 0.6B 4-bit) |
| Parametros totales | 1.7B en el Thinker (mas encoder 0.6B y TTS 0.6B como componentes separados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (Thinker y encoder); cabezas duplex sin cuantizar; TTS en 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0, excepto el encoder de voz bajo OpenMDW-1.1 |
| Formato de pesos | safetensors (bundle MLX) |

## Arquitectura y entrenamiento

El sistema se organiza en tres bloques funcionales: el "oido" (encoder de voz Nemotron-3.5-ASR-Streaming 0.6B, en 8 bits), el "cerebro" (Thinker basado en Qwen3-1.7B afinado por AmphionTeam, en 8 bits con group size 64) y las cabezas duplex que gestionan el comportamiento full-duplex, almacenadas sin cuantizar. La sintesis de voz se delega a Qwen3-TTS 0.6B en 4 bits, un modelo separado del bundle principal.

La cuantizacion se ha realizado con el conversor propio de AmphionTeam a partir del modelo base AmphionLive-1.0-1.7B. El autor indica que se eligio 8 bits en lugar de 4 bits porque la version de 4 bits del bundle original presentaba deriva en las mismas entradas, lo que sugiere que la precision de cuantizacion afecta de forma medible a la estabilidad del comportamiento duplex. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Interaccion de voz full-duplex: escucha y habla de forma simultanea, sin esquema estricto de turnos.
- Reconocimiento de voz en streaming mediante el encoder Nemotron-3.5-ASR-Streaming 0.6B.
- Razonamiento y generacion de texto a traves del Thinker basado en Qwen3-1.7B.
- Sintesis de voz mediante Qwen3-TTS 0.6B 4-bit (componente externo al bundle).
- Ejecucion completamente on-device en hardware movil (probado en iPhone Air de 12 GB).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en aplicaciones iOS: el bundle esta disenado para ejecutarse en un iPhone con 5,0-5,3 GB de memoria, lo que permite integrar un asistente conversacional nativo sin conexion a la nube y con baja latencia percibida.
- Interaccion manos libres en movilidad: la naturaleza full-duplex permite al usuario interrumpir al agente y ser escuchado mientras este habla, adecuado para conduccion, ejercicio o uso con auriculares.
- Prototipado de agentes de voz privados: al ejecutarse integramente en el dispositivo, los datos de audio no salen del terminal, lo que resulta apropiado para entornos con requisitos de privacidad estrictos.
- Investigacion en interaccion conversacional: el modelo permite experimentar con dinamicas full-duplex (barge-in, solapamiento de turnos) en un entorno reproducible y de bajo coste.
- Demos y validacion de producto en movil: el script `run.sh amphionlive` del repositorio permite desplegar el modelo en un iPhone para pruebas de concepto sin infraestructura de servidor.
- Educacion y accesibilidad: un asistente de voz local puede servir como interfaz para personas con movilidad reducida o como herramienta de practica de conversacion en ingles, dado que el modelo solo soporta ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado es el consumo de memoria en inferencia: 5,0-5,3 GB en un iPhone Air de 12 GB, incluyendo el modelo de voz.

## Requisitos de hardware

- VRAM/memoria estimada: 5,0-5,3 GB en el dispositivo probado (iPhone Air de 12 GB), incluyendo el TTS.
- Tamano del repositorio: 3,1 GB (pesos cuantizados).
- GPU recomendadas: hardware Apple con soporte MLX; el caso validado es un iPhone Air de 12 GB. No se especifican otros dispositivos probados.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon mediante MLX; no hay informacion sobre GPUs NVIDIA.
- Opciones de despliegue: MLX (libreria declarada), con el repositorio `on-device-voice` y el script `run.sh amphionlive`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Despliegue movil |
|---|---|---|---|---|---|
| AmphionLive-1.0-1.7B-MLX-8bit | 1.7B (Thinker) + 0.6B encoder + 0.6B TTS | no disponible | Si | Apache 2.0 (encoder OpenMDW-1.1) | Si (iPhone Air 12 GB) |
| AmphionLive-1.0-1.7B (4-bit) | 1.7B (Thinker) + componentes | no disponible | Si | Apache 2.0 | Si, pero con deriva observada en las mismas entradas |
| Qwen3-1.7B | 1.7B | no disponible | No | Apache 2.0 | Si, via MLX |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se han encontrado datos de benchmarks que permitan una comparacion cuantitativa con otras alternativas de voz full-duplex.

## Limitaciones y advertencias

- Solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin trabajo adicional.
- El autor reporta deriva en la version de 4 bits del bundle original; la version de 8 bits mitiga el problema a costa de mayor consumo de memoria.
- El encoder de voz esta bajo licencia OpenMDW-1.1, distinta de la Apache 2.0 del resto del bundle; es necesario revisar sus terminos para uso comercial.
- El TTS es un componente externo (Qwen3-TTS 0.6B 4-bit) con su propia licencia y caracteristicas.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni robustez en dominios especificos.
- El despliegue validado se limita a un iPhone Air de 12 GB; no se garantiza el funcionamiento en dispositivos con menos memoria.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- No se dispone de informacion sobre tool calling, agentes multi-paso ni modo thinking, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RahulGopathi09/AmphionLive-1.0-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Repositorio del proyecto AmphionLive: https://github.com/AmphionTeam/AmphionLive
- Repositorio de despliegue on-device: https://github.com/RahulGopathi/on-device-voice
- Script de construccion del bundle 8-bit: https://github.com/RahulGopathi/on-device-voice/blob/main/setups/amphionlive/tools/make_8bit_bundle.sh
- Modelo TTS: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-4bit
- Encoder de voz: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper: https://arxiv.org/abs/2612.13684
