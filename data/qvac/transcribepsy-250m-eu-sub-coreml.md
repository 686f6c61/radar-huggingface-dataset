# qvac/TranscribePsy-250M-EU-sub-coreml

## Resumen

TranscribePsy-250M-EU-sub-coreml es la compilación en formato Core ML del modelo de reconocimiento automático del habla TranscribePsy-250M-EU-sub, desarrollado por qvac. Está diseñado específicamente para ejecutarse en la Apple Neural Engine (ANE) de los dispositivos con chip de Apple, lo que permite transcripción de voz totalmente en el dispositivo (on-device) sin conexión a la nube. El modelo base cubre ocho idiomas europeos: neerlandés, inglés, francés, alemán, italiano, polaco, portugués y español.

La build emplea cuantización por paletas de 6 bits (lookup-table quantization) en todas las matrices de pesos, incluyendo la proyección de salida conjunta del decodificador, mientras que los tensores pequeños como sesgos y parámetros de normalización permanecen en Float16. El resultado es un paquete de 212,4 MB que combina un encoder y un decodificador en formato `.mlmodelc` junto con un GGUF auxiliar que contiene el vocabulario, el banco de filtros mel y los pesos del decodificador.

El modelo es relevante porque demuestra que un sistema ASR multilingüe de calidad puede ejecutarse en hardware de consumo Apple con latencias muy bajas: transcribe 40 minutos de audio en 32,8 segundos en un iPhone 17 Pro Max, superando a alternativas como desert-ant-labs/voz en todas las métricas medidas. Está pensado para aplicaciones de transcripción en tiempo real, asistentes de voz y procesamiento de audio privado en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (Parakeet engine), compilado a Core ML para Apple Neural Engine |
| Parámetros totales | 14.634.134 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Paletizada de 6 bits (lookup-table) en matrices de pesos; Float16 en sesgos y normalización |
| Idiomas soportados | nl, en, fr, de, it, pl, pt, es (8 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc para encoder y decodificador) + GGUF auxiliar (17,3 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder, ejecutada mediante el motor Parakeet de `qvac-fabric-speech.cpp`, que ejecuta tanto el encoder como un decodificador por lotes en la Neural Engine. La build Core ML procesa el audio en ventanas de tamaño fijo, ya que la ANE requiere formas de entrada fijas; cada utterance corta se rellena hasta una ventana completa, lo que penaliza ligeramente los clips cortos pero mantiene un throughput sostenido en grabaciones largas.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El modelo base TranscribePsy-250M-EU-sub deriva de la familia TranscribePsy-250M-EU, que emplea un diseño de adaptadores enrutados por idioma denominado CAFE, descrito en el paper arXiv:2610.19134. La variante `-sub` se restringe a los ocho idiomas de Multilingual LibriSpeech para minimizar el error. Esta build Core ML no reentrena el modelo, sino que cuantiza y compila los pesos del modelo base para su ejecución en la ANE.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en ocho idiomas europeos.
- Transcripción on-device en la Apple Neural Engine, sin necesidad de conexión a la nube.
- Procesamiento por lotes de audio mediante ventanas de tamaño fijo.
- Ejecución de encoder y decodificador en la ANE a través del motor Parakeet.
- Cuantización paletizada de 6 bits que reduce el tamaño del modelo a 212,4 MB.
- Integración con el motor `qvac-fabric-speech.cpp` para despliegue en dispositivos Apple.
- No se ha documentado soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en dispositivos Apple: el modelo procesa grabaciones largas con throughput sostenido (1,65 s para 10 minutos de audio en un iPhone 17 Pro Max), lo que lo hace adecuado para actas automáticas sin enviar audio a servidores externos.
- Asistentes de voz privados: al ejecutarse íntegramente en la ANE, permite dictado y comandos de voz sin conexión, cumpliendo requisitos de privacidad y RGPD al no salir el audio del dispositivo.
- Subtitulado en tiempo real de contenido multimedia: la latencia media de 207,3 ms por utterance facilita la generación de subtítulos casi instantáneos en aplicaciones de vídeo o streaming local.
- Aplicaciones de accesibilidad: transcripción de conversaciones para personas con discapacidad auditiva en un iPhone o iPad, con bajo consumo energético al usar la Neural Engine.
- Procesamiento de audio en el borde para investigación de campo: grabaciones multilingües en entornos sin conectividad, con soporte para ocho idiomas europeos y un paquete de solo 212,4 MB.
- Integración en pipelines de transcripción por lotes: el motor `qvac-fabric-speech.cpp` permite procesar colecciones de audio en dispositivos Apple, con un cold start de 12,4 s y memoria pico de 333,4 MiB.
- Aplicaciones de notas de voz multilingües: el enrutamiento por idioma del diseño CAFE del modelo base permite transcribir contenido en neerlandés, inglés, francés, alemán, italiano, polaco, portugués y español dentro de la misma aplicación.

## Benchmarks y rendimiento

Datos medidos en iPhone 17 Pro Max con Core ML sobre el mismo conjunto de audio. Menor es mejor.

| Métrica | TranscribePsy-250M-EU-sub-coreml | desert-ant-labs/voz |
|---|---|---|
| Transcripción de 40 min (160 utterances, sin cold start) | 32,8 s | 39,9 s |
| Cold start (conjunto de 160 utterances) | 12,4 s | 18,6 s |
| Latencia media por utterance | 207,3 ms | 253,4 ms |
| Transcripción de audio de 10 min (sin cold start) | 1,65 s | 2,34 s |
| Cold start (audio de 10 min) | 12,7 s | 18,4 s |
| Memoria pico | 333,4 MiB | 570 MiB |
| Tamaño del modelo | 212,4 MB | 488,8 MB |

El modelo base TranscribePsy-250M-EU-sub figura en la Open ASR Leaderboard (versión 26-10-2026) en la frontera de Pareto de tamaño y WER en la pista multilingüe, con WER promediado sobre seis idiomas (alemán, francés, italiano, español, portugués y neerlandés). Los valores numéricos de WER no están disponibles en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine de dispositivos Apple (iPhone 17 Pro Max medido en los benchmarks).
- Memoria pico medida: 333,4 MiB en la prueba de 10 minutos.
- Tamaño total del paquete: 212,4 MB (encoder 187,4 MB, decodificador 7,6 MB, GGUF 17,3 MB).
- No está pensado para GPU convencionales ni CPU: para uso en CPU existe la build GGUF del modelo base.
- Despliegue mediante el motor Parakeet de `qvac-fabric-speech.cpp`, que ejecuta encoder y decodificador en la ANE.
- Cold start de 12,4-12,7 s, que incluye la compilación única del modelo Core ML por parte de Apple.
- Latencia media por utterance: 207,3 ms; throughput sostenido de 40 minutos de audio en 32,8 s.
- No se dispone de datos de VRAM para GPU ni de soporte en vLLM, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Tamaño | Licencia | Uso |
|---|---|---|---|---|---|
| TranscribePsy-250M-EU-sub-coreml | 8 | Core ML | 212,4 MB | Apache 2.0 | Apple Neural Engine |
| desert-ant-labs/voz | no disponible | no disponible | 488,8 MB | no disponible | Apple Neural Engine |
| TranscribePsy-250M-EU-sub | 8 | PyTorch | no disponible | Apache 2.0 | CPU/GPU con PyTorch |
| TranscribePsy-250M-EU-sub-gguf | 8 | GGUF (Q8_0) | no disponible | Apache 2.0 | On-device vía qvac-fabric-speech.cpp |
| TranscribePsy-250M-EU | 25 | PyTorch | no disponible | Apache 2.0 | Cobertura europea amplia |

Frente a desert-ant-labs/voz, la build Core ML es un 56,6 % más pequeña, un 18 % más rápida en el conjunto de 160 utterances y usa un 41,5 % menos de memoria pico en la prueba de 10 minutos. Frente a la build GGUF del mismo modelo base, la versión Core ML está optimizada para la ANE y procesa audio en ventanas de tamaño fijo, mientras que la GGUF está pensada para CPU.

## Limitaciones y advertencias

- El modelo solo cubre ocho idiomas (los de Multilingual LibriSpeech); para cobertura de 25 idiomas europeos existe TranscribePsy-250M-EU.
- La ANE requiere formas de entrada fijas, por lo que los clips cortos se rellenan hasta una ventana completa, lo que reduce la eficiencia en utterances breves.
- El cold start de 12,4-12,7 s incluye la compilación única del modelo Core ML; en la primera ejecución la latencia es notablemente mayor.
- El GGUF incluido no es un modelo de CPU: contiene vocabulario, banco de filtros mel y pesos del decodificador, no el encoder.
- No se han documentado sesgos específicos, riesgos de alucinación ni limitaciones de contexto en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base y de las dependencias del motor.
- El rendimiento medido corresponde a un iPhone 17 Pro Max; en dispositivos con ANE de generaciones anteriores el throughput y la latencia pueden diferir.
- No se dispone de datos de WER numéricos para esta build en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-coreml
- Modelo base: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub
- Build GGUF: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-gguf
- Modelo TranscribePsy-250M-EU (25 idiomas): https://huggingface.co/qvac/TranscribePsy-250M-EU
- Motor qvac-fabric-speech.cpp: https://github.com/tetherto/qvac-fabric-speech.cpp
- Motor Parakeet: https://github.com/tetherto/qvac-fabric-speech.cpp/tree/master/engines/parakeet
- Paper CAFE (arXiv:2610.19134): https://arxiv.org/abs/2610.19134
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Modelo comparado desert-ant-labs/voz: https://huggingface.co/desert-ant-labs/voz
