# Scicom-intl/Clearline-NC-CPU

## Resumen

Clearline-NC-CPU es un modelo de supresion de ruido y mejora de voz orientado a agentes conversacionales de LiveKit, desarrollado por Scicom-intl. Se presenta como un reemplazo directo de GTCRN y resuelve un problema concreto: limpiar la senal de audio que recibe el reconocedor de voz de un agente sin degradar la tasa de error de palabra (WER) del ASR. Frente a filtros agresivos que introducen artefactos, Clearline prioriza que el reconocedor entienda mejor, no que el audio suene mas bonito.

El modelo opera a 16 kHz con un retardo de 32 ms, procesa audio de banda ancha y telefonia, y esta disenado para ejecutarse en un unico hilo de CPU mediante onnxruntime y numpy, sin torch ni GPU. Se distribuye en formato ONNX con grafos fusionados y ofrece dos modos: `asr` (por defecto, pensado para el reconocedor) y `quality` (para un oyente humano).

La relevancia actual radica en su coste: en modo ASR consume el 1,22 % de un nucleo por flujo a 16 kHz con 8 flujos, frente al 5,71 % de GTCRN, y mantiene el WER de Whisper large-v3 igual al de la senal sin procesar (ratio 1,00 sobre ocho condiciones). La model card indica que el paper asociado esta pendiente de publicacion (preprint).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para mejora de voz en dominio espectral; grafo ONNX fusionado. Modo quality con nucleo de 384 unidades y camino compartido por 257 bins; modo ASR con nucleo de 128 unidades |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por tramas de 20 ms; retardo de 32 ms) |
| Tipos de cuantizacion | Pesos de 8 bits en las matrices grandes del modo quality; modo ASR en el grafo fusionado. No se detallan mas esquemas |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | ONNX (grafos fusionados `clearline_nc_asr.onnx` y `clearline_nc.onnx`; version `plain/`), PyTorch `.pt` en float |
| Frecuencia de muestreo | 16 kHz (acepta cualquier tasa de sala; 16 kHz evita remuestreo) |
| Retardo | 32 ms |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La model card describe un modelo de mejora de voz que opera sobre el espectro (257 bins) con un nucleo de 128 unidades en modo ASR y de 384 unidades en modo quality, este ultimo con un camino pequeno compartido por todos los bins. El modo quality se destila desde Clearline-NC-GPU y mantiene sus matrices grandes en 8 bits. Ambos modos se distribuyen como grafos fusionados con dos quintos de los operadores de un grafo plano; el grafo ASR es funcionalmente identico a su version plana (`plain/`), coincidiendo hasta el ultimo digito en cada metrica.

El modo ASR se ajusto para mantener el ruido 20 dB por debajo y reinyectar el 70 % de la entrada, el punto donde el WER de Whisper fue minimo en datos de desarrollo. No se detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento, pero la model card afirma explicitamente que no se entreno con VoiceBank, VCTK ni DEMAND. Tampoco se especifica si hubo RLHF/DPO (no aplica a una tarea de audio) ni innovaciones como decodificacion especulativa. La estabilidad numerica del grafo quality es identica muestra a muestra en CPUs x86 con AVX2, con o sin VNNI; en x86 mas antiguos difiere 59 dB por debajo de la senal.

## Capacidades

- Supresion de ruido de fondo en tiempo real con retardo de 32 ms.
- Mejora de voz para reconocimiento automatico (modo `asr`) y para escucha humana (modo `quality`).
- Procesamiento de audio de banda ancha (16 kHz) y de telefonia (8 kHz, codecs G.711, GSM, Opus, AMR-NB, G.723.1).
- Integracion como plugin de LiveKit mediante `NoiseCancellation(...)` o `ClearlineNC()` desde STT-API.
- Ejecucion en un unico hilo de CPU con onnxruntime y numpy, sin dependencia de torch ni GPU.
- Coste de CPU constante a lo largo de una llamada, a cualquier tasa de sala.
- Una instancia por flujo de audio; admite multiples flujos concurrentes.
- No es un modelo generativo: no realiza ASR, traduccion ni sintesis; es un preprocesador de audio.

## Casos de uso

- Agentes de voz en LiveKit: se inserta como `noise_cancellation` en `RoomOptions` para limpiar la entrada del agente antes del ASR, con 32 ms de retardo y sin GPU.
- Reconocimiento de voz en produccion: en modo ASR mantiene el WER de Whisper large-v3 en 1,55 % en banda ancha y 2,90 % en G.711, frente a 1,45 % y 2,95 % sin procesar, lo que permite desplegar ASR en entornos ruidosos sin reentrenar el reconocedor.
- Atencion al cliente telefonica: con codecs de telefonia el modo ASR queda a la par de la senal sin procesar (G.711 3,20 % frente a 3,25 %; GSM 6,96 % frente a 7,41 %), adecuado para centralitas y call centers.
- Transcripcion de reuniones y grabaciones: el modo quality mejora la inteligibilidad para un oyente humano (PESQ 2,597 en VoiceBank+DEMAND y 2,550 en DNS 2020 sintetico), util para actas o subtitulado revisado por personas.
- Despliegue masivo en CPU: con 1,22 % de un nucleo por flujo a 16 kHz y 8 flujos, permite decenas de flujos concurrentes en un solo servidor Xeon sin GPUs.
- Preprocesado en pipelines de STT-API: se integra como `ClearlineNC()` para limpiar audio antes de enviarlo a un servicio de transcripcion, reduciendo el WER en condiciones ruidosas.
- Agentes embebidos o edge: al no requerir torch ni GPU y usar onnxruntime, puede ejecutarse en dispositivos con CPU modesta para asistentes de voz locales.

## Benchmarks y rendimiento

Resultados de la model card. WER de Whisper large-v3 sobre 824 utterances de VoiceBank test y 150 clips sinteticos DNS, comparado con su propia transcripcion de la senal limpia.

| Metrica | GTCRN | ASR mode | Quality mode |
|---|---:|---:|---:|
| VoiceBank+DEMAND PESQ | 2,535 | 2,135 | **2,597** |
| VoiceBank+DEMAND SI-SDR | 14,6 dB | 10,5 dB | **16,8 dB** |
| DNS 2020 sintetico PESQ | 2,293 | 1,697 | **2,550** |
| DNS 2020 real, DNSMOS overall | 2,75 | 2,34 | **2,77** |
| Whisper WER banda ancha / G.711 (sin procesar 1,45 % / 2,95 %) | 2,65 % / 4,26 % | **1,55 % / 2,90 %** | 2,45 % / 5,93 % |
| Whisper WER DNS 2020 sintetico (sin procesar 5,38 %) | 5,30 % | **5,02 %** | 6,07 % |
| Whisper WER sobre 8 condiciones, ratio medio vs sin procesar | 2,17 | **1,00** | 1,46 |

Telefonia (824 utterances a traves de cinco codecs a 8 kHz, luego filtro, luego Whisper):

| Whisper WER | Sin procesar | GTCRN | ASR mode | Quality mode |
|---|---:|---:|---:|---:|
| G.711 | 3,25 % | 10,72 % | **3,20 %** | 4,88 % |
| GSM | 7,41 % | 15,60 % | **6,96 %** | 9,10 % |
| Opus | 4,94 % | 13,46 % | **4,81 %** | 6,86 % |
| AMR-NB* | 4,83 % | 13,66 % | 5,24 % | 6,69 % |
| G.723.1* | 7,72 % | 16,62 % | 7,78 % | 10,11 % |

(*) codecs nunca vistos en entrenamiento.

Coste de CPU (un nucleo de un servidor Xeon, menor es mejor):

| Metrica | GTCRN | ASR mode | Quality mode |
|---|---:|---:|---:|
| CPU por flujo, 16 kHz, 8 flujos (% de nucleo) | 5,71 % | **1,22 %** | 2,79 % |
| CPU por flujo, 48 kHz, 8 flujos | 6,87 % | **2,30 %** | 3,91 % |
| CPU por trama de 20 ms a 16 kHz, un nucleo | 1109 µs | **194 µs** | 533 µs |

## Requisitos de hardware

- Inferencia en CPU exclusivamente; no requiere GPU ni VRAM.
- Un unico hilo de CPU por flujo; 1,22 % de un nucleo por flujo en modo ASR a 16 kHz (8 flujos), 2,79 % en modo quality.
- 194 µs por trama de 20 ms en modo ASR y 533 µs en modo quality sobre un nucleo Xeon, muy por debajo del presupuesto de tiempo real.
- Recomendado cualquier CPU x86 con AVX2; el grafo quality es numericamente identico con o sin VNNI. En x86 antiguos la salida difiere 59 dB por debajo de la senal.
- Cabe en cualquier hardware consumer, incluidos mini-PC y dispositivos edge, al no necesitar GPU.
- Despliegue via onnxruntime y numpy; plugin para LiveKit y STT-API. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia fija de 32 ms por el diseno de tramas; throughput escalable en paralelo por flujo.

## Comparativa con modelos similares

| Modelo | Tipo | Coste CPU (16 kHz, 8 flujos) | WER Whisper (ratio vs sin procesar) | PESQ VoiceBank+DEMAND | Licencia |
|---|---|---:|---:|---:|---|
| Clearline-NC-CPU (ASR) | Supresion de ruido | 1,22 % | 1,00 | 2,135 | no disponible |
| Clearline-NC-CPU (quality) | Supresion de ruido | 2,79 % | 1,46 | 2,597 | no disponible |
| GTCRN | Supresion de ruido | 5,71 % | 2,17 | 2,535 | no disponible |

Clearline-NC-CPU se posiciona como sustituto de GTCRN en agentes de voz: en modo ASR reduce el coste de CPU a menos de una cuarta parte y mantiene el WER del reconocedor, mientras que en modo quality supera a GTCRN en las tres metricas de calidad de audio. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de ASR, traduccion ni sintesis; solo preprocesa audio. Su utilidad depende del reconocedor que le siga.
- El modo quality degrada el WER de Whisper (ratio 1,46; 5,93 % en G.711 frente a 2,95 % sin procesar), por lo que no debe usarse delante de un ASR en produccion.
- En codecs no vistos en entrenamiento (AMR-NB, G.723.1) el modo ASR queda ligeramente por encima de la senal sin procesar (5,24 % frente a 4,83 %; 7,78 % frente a 7,72 %).
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no declarados; el procesamiento es independiente del idioma, pero no hay validacion multilingue publicada.
- Paper pendiente de publicacion (preprint), por lo que no hay revision por pares de los resultados.
- No entrenado con VoiceBank, VCTK ni DEMAND; el rendimiento en dominios muy distintos (musica, ruido industrial) no esta documentado.
- Antes del 2026-11-11 el plugin ralentizaba llamadas a tasas distintas de 16 kHz; versiones antiguas deben actualizarse.
- Riesgo de artefactos en condiciones extremas no cuantificado en la model card; conviene validar con audio propio antes de produccion.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere publicacion reciente y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Clearline-NC-CPU
- Version GPU: https://huggingface.co/Scicom-intl/Clearline-NC-GPU
- VAD: https://huggingface.co/Scicom-intl/Clearline-VAD
- Coleccion Clearline: https://huggingface.co/collections/Scicom-intl/clearline-6ae3f6e7cbdc1a74fc801725
- Plugin LiveKit en STT-API: https://github.com/Scicom-AI-Enterprise-Organization/STT-API/tree/main/stt_api/livekit_plugin/clearline
- Paper: Clearline: voice activity detection and noise cancellation for voice agents, on one CPU core (preprint pendiente; sin URL disponible)
