# rankknar/VoxCPMBib

## Resumen

VoxCPM2 es un modelo de texto a voz (TTS, *text-to-speech*) de codigo abierto desarrollado por OpenBMB, publicado en el Hub bajo el identificador `rankknar/VoxCPMBib`. Su propuesta tecnica es un modelo autorregresivo de difusion *tokenizer-free* de 2B parametros, con salida de audio a 48 kHz y cobertura de 30 idiomas (incluidos el espanol, el chino, el ingles, el arabe y el hindi, ademas de varios dialectos del chino).

El modelo aborda tres problemas habituales en TTS: la dependencia de un tokenizador de audio que limita la calidad y la expresividad, la necesidad de audio de referencia para clonar una voz y la baja fidelidad de la salida en modelos ligeros. VoxCPM2 incorpora diseno de voz a partir de una descripcion en lenguaje natural, clonacion controlable con guia de estilo y clonacion de alta fidelidad con transcripcion de referencia, todo con salida nativa a 48 kHz mediante un VAE de audio con superresolucion integrada.

Es relevante ahora porque combina una licencia Apache-2.0 (uso comercial libre), un tamano de 2B parametros que cabe en unos 8 GB de VRAM y capacidad de streaming en tiempo real con RTF en torno a 0,30 en una RTX 4090. El repositorio pesa 5,0 GB y el checkpoint se publica en `safetensors` con precision `bfloat16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoregresiva de difusion sin tokenizador (LocEnc -> TSLM -> RALM -> LocDiT), backbone basado en MiniCPM-4 |
| Parametros totales | 2.290.004.544 (~2,29B) segun los metadatos del Hub |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | 8192 tokens (secuencia maxima); tasa de tokens de LM de 6,25 Hz |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en bfloat16) |
| Idiomas soportados | 30: arabe, birmano, chino, danes, neerlandes, ingles, finlandes, frances, aleman, griego, hebreo, hindi, indonesio, italiano, japones, jemer, coreano, lao, malayo, noruego, polaco, portugues, ruso, espanol, suajili, sueco, tagalo, tailandes, turco y vietnamita; mas dialectos chinos (sichuanes, cantonés, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Muestreo de salida | 48 kHz (entrada de referencia a 16 kHz con superresolucion integrada en AudioVAE V2) |
| Libreria | voxcpm |
| Tamano del repositorio | 5,0 GB |

## Arquitectura y entrenamiento

La arquitectura es una pila autorregresiva de difusion sin tokenizador, organizada en cuatro modulos: LocEnc (codificador local), TSLM (modelo de lenguaje de la parte de texto/semantica), RALM (modelo autoregresivo de la parte de audio) y LocDiT (difusion local). El backbone se basa en MiniCPM-4 y suma un total de 2B parametros, con un VAE de audio llamado AudioVAE V2 que aplica codificacion y decodificacion asimetricas: acepta referencias de 16 kHz y genera audio de 48 kHz gracias a una superresolucion incorporada, sin necesidad de un sobremuestreador externo.

El entrenamiento se realizo sobre mas de 2 millones de horas de voz multilingue. La model card no detalla la composicion del corpus, el numero exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO, por lo que esos datos figuran como no disponibles. La tasa de tokens del modelo de lenguaje es de 6,25 Hz, lo que reduce la longitud de secuencia necesaria para representar audio y explica en parte el bajo coste computacional por segundo generado.

Entre las innovaciones destacables estan la eliminacion del tokenizador de audio (lo que evita perdidas de fidelidad en la cuantizacion discreta), la generacion en streaming con RTF de aproximadamente 0,30 en una RTX 4090 y 0,13 con el acelerador Nano-vLLM, y el control de estilo mediante descripciones en lenguaje natural entre parentesis al inicio del texto.

## Capacidades

- Sintesis de voz multilingue en 30 idiomas sin necesidad de etiqueta de idioma: el modelo infiere el idioma del texto de entrada.
- Diseno de voz (*voice design*): genera una voz nueva a partir de una descripcion en lenguaje natural (genero, edad, tono, emocion, ritmo) sin audio de referencia.
- Clonacion de voz basica a partir de un clip corto de referencia.
- Clonacion controlable: combina audio de referencia con guia de estilo para modular emocion, ritmo y expresion manteniendo el timbre.
- Clonacion de alta fidelidad (*ultimate cloning*): requiere audio de referencia y su transcripcion exacta, reproduciendo matices vocales.
- Salida de audio a 48 kHz con superresolucion integrada desde referencias de 16 kHz.
- Sintesis consciente del contexto: infiere prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real mediante `generate_streaming`.
- Soporte de dialectos del chino (sichuanes, cantonés, wu, dongbei, henan, shaanxi, shandong, tianjin, minnan).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Audiolibros y narracion larga: con 8192 tokens de contexto y una tasa de 6,25 Hz, el modelo puede sintetizar pasajes extensos manteniendo coherencia prosodica, y la salida a 48 kHz evita posteriores procesos de remasterizado.
- Atencion al cliente con voz de marca: el diseno de voz permite crear una voz corporativa unica a partir de una descripcion textual, sin depender de locutores ni de grabaciones de referencia.
- Doblaje y localizacion multilingue: los 30 idiomas soportados permiten generar pistas de voz en espanol, ingles, frances, aleman, arabe, hindi, etc., a partir del mismo flujo de produccion.
- Clonacion de voz para accesibilidad: pacientes que pierden el habla pueden conservar su timbre mediante clonacion con audio de referencia y transcripcion, usando la modalidad de alta fidelidad.
- Asistentes de voz en tiempo real: el streaming con RTF de 0,30 en RTX 4090 (0,13 con Nano-vLLM) hace viable la respuesta hablada de baja latencia en agentes conversacionales.
- Videojuegos y animacion: el control de estilo por descripcion (ritmo, emocion, tono) permite generar dialogos de personajes con variaciones expresivas sin regrabar.
- Contenido educativo y podcasts sinteticos: la sintesis consciente del contexto ajusta la prosodia segun el texto, util para materiales formativos largos en varios idiomas.
- Prototipado de voces para produccion audiovisual: el diseno de voz acelera la exploracion de opciones de casting antes de contratar locucion humana.

## Benchmarks y rendimiento

La model card no incluye cifras concretas de benchmarks; remite al repositorio de GitHub para las tablas completas (Seed-TTS-eval, CV3-eval, InstructTTSEval y MiniMax Multilingual Test). Los unicos datos de rendimiento publicados en la informacion disponible son los de velocidad:

| Metrica | Valor |
|---|---|
| RTF en NVIDIA RTX 4090 (estandar) | ~0,30 |
| RTF en NVIDIA RTX 4090 con Nano-vLLM | ~0,13 |
| Tasa de tokens del LM | 6,25 Hz |
| VRAM estimada | ~8 GB |

No se han publicado resultados numericos de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni equivalentes de TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB segun la model card, en bfloat16.
- GPU recomendadas: NVIDIA RTX 4090 para el RTF de referencia (~0,30); con Nano-vLLM se reporta ~0,13 en la misma GPU. No se detallan resultados para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con ~8 GB de VRAM encaja en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti/3070 de 8 GB en adelante, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: paquete `voxcpm` (Python >= 3.10, PyTorch >= 2.5.0, CUDA >= 12.0) con `VoxCPM.from_pretrained`; aceleracion mediante Nano-vLLM (`nanovllm-voxcpm`). No se mencionan vLLM estandar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF ~0,30 (estandar) y ~0,13 (Nano-vLLM) en RTX 4090, lo que implica generacion mas rapida que el tiempo real en ambos casos. No se publican cifras de latencia de primer chunk.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, benchmarks o licencia de alternativas como XTTS, CosyVoice o F5-TTS), por lo que la comparativa cuantitativa figura como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM2 (`rankknar/VoxCPMBib`) | ~2,29B | 8192 tokens | Apache-2.0 | Hub de Hugging Face, libreria `voxcpm` |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al entrenarse con 2M+ horas de voz multilingue, es previsible que herede sesgos de los corpus de origen, pero no hay datos publicados al respecto.
- Riesgo de alucinacion en TTS: no se ha publicado una evaluacion de errores de pronunciacion ni de omision de texto en la informacion disponible.
- La clonacion de voz puede utilizarse para suplantacion; aunque la licencia es Apache-2.0, el uso responsable exige consentimiento del hablante y controles legales en produccion.
- Las cifras de rendimiento (RTF) solo estan verificadas en RTX 4090; no hay datos de latencia en CPU ni en GPU de gama baja.
- El repositorio `rankknar/VoxCPMBib` no es el oficial de OpenBMB (la model card referencia `openbmb/VoxCPM2`); conviene verificar la procedencia y la integridad de los pesos antes de usarlo en produccion.
- El modelo no publica cifras de benchmarks en esta ficha; cualquier afirmacion de calidad debe contrastarse con las tablas del repositorio oficial.
- No se detallan restricciones adicionales a la licencia Apache-2.0 para uso comercial.
- El idioma de la model card es el ingles y algunos terminos tecnicos de la interfaz estan en ese idioma.

## Enlaces

- Hugging Face: https://huggingface.co/rankknar/VoxCPMBib
- Repositorio GitHub oficial: https://github.com/OpenBMB/VoxCPM
- Documentacion: https://voxcpm.readthedocs.io/en/latest/
- Quick start: https://voxcpm.readthedocs.io/en/latest/quickstart.html
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Pagina de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Wiki de MiniCPM: https://openbmb.cn/docs/
- Acelerador Nano-VLLM: https://github.com/a710128/nanovllm-voxcpm
- Paper (arXiv 2509.24650): https://arxiv.org/abs/2509.24650
