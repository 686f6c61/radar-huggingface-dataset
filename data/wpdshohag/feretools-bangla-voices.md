# wpdshohag/feretools-bangla-voices

## Resumen

FereTools Bangla Voices es una coleccion de modelos ONNX orientados a sintesis de voz (text-to-speech) y conversion de voz que se ejecutan integramente en el navegador del usuario mediante ONNX Runtime Web. No se trata de un modelo unico, sino de un paquete de artefactos independientes: un modelo VITS para bangla masculino, un sistema FastPitch + HiFi-GAN derivado de AI4Bharat Indic-TTS y dos modulos de conversion de tono de voz (clonacion) basados en OpenVoice V2. El autor del repositorio es wpdshohag, que lo publica como infraestructura del generador de voz gratuito FereTools.

El interes del paquete reside en su planteamiento de despliegue: pesos en float16 convertidos a float32 dentro del grafo, entrada de audio mediante espectrograma STFT lineal y ejecucion en cliente sin servidor. Esto lo hace util para aplicaciones web que necesitan TTS en bangla e ingles sin enviar texto a un backend. El repositorio ocupa 0,3 GB y no registra descargas ni interacciones en el momento de la consulta.

La relevancia es limitada pero concreta: cubre un nicho poco atendido (TTS bangla en navegador) y combina licencias Apache-2.0 y MIT, lo que facilita su reutilizacion comercial con atribucion. No hay informacion publicada sobre volumen de entrenamiento, evaluacion objetiva ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (bn_male); FastPitch + HiFi-GAN (bn_fastpitch, bn_hifigan); convertidor de timbre estilo OpenVoice V2 (clone_se, clone_vc) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto textual extenso) |
| Tipos de cuantizacion | pesos almacenados en float16, convertidos a float32 en el grafo; no se documentan otras cuantizaciones |
| Idiomas soportados | bn (bangla), en (ingles) |
| Licencia | mixta: Apache-2.0 y MIT (mixed-apache-2.0-and-mit) |
| Formato de pesos | ONNX (.onnx) con ficheros de tokens auxiliares (.txt, .json) |
| Frecuencia de muestreo del vocoder | 22,05 kHz (HiFi-GAN de Indic-TTS) |
| Entradas de bn_fastpitch | x, sid, pace[T], pitch_shift[T], pitch_scale[1] |
| Entradas de clone_vc | spec[1,513,F] (STFT lineal, n_fft 1024, hop 256, reflect pad 384, sin centrado), g_src[1,256], g_tgt[1,256], noise[1,192,F] |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El paquete agrupa cuatro componentes con arquitecturas distintas. El modelo `bn_male` es un VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura end-to-end que combina codificador de texto, predictor de duracion, flujo normalizador y decodificador generativo con discriminadores adversarios en entrenamiento. Procede de Coqui TTS, concretamente del checkpoint `tts_models/bn/custom/vits_male` de mobassir94, bajo licencia Apache-2.0.

El segundo bloque es un sistema en dos etapas: `bn_fastpitch` es un modelo acustico FastPitch que recibe texto tokenizado, un identificador de hablante (`sid`, con femenino id 1 y masculino id 2) y controles explicitos de ritmo y tono (`pace`, `pitch_shift`, `pitch_scale`), y produce un mel-espectrograma; `bn_hifigan` es el vocoder HiFi-GAN que lo convierte en onda de audio a 22,05 kHz. Ambos derivan de AI4Bharat Indic-TTS para bangla, con licencia MIT. El tercer bloque son los modulos de clonacion `clone_se` (extraccion de embedding de hablante) y `clone_vc` (conversion de timbre), basados en OpenVoice V2 de MyShell.ai (MIT), que operan sobre magnitud STFT lineal con parametros de ventana explicitos.

No se dispone de informacion sobre volumen de tokens, composicion del dataset, ni sobre si se aplico RLHF, DPO o ajuste fino adicional por parte del publicador. El autor solo documenta la procedencia de los checkpoints originales y la conversion a ONNX con cast interno de float16 a float32.

## Capacidades

- Sintesis de voz en bangla con voz masculina mediante el modelo VITS end-to-end.
- Sintesis de voz en bangla con dos identidades de hablante (femenina y masculina) mediante FastPitch, con control independiente de ritmo y tono.
- Generacion de audio a 22,05 kHz mediante vocoder HiFi-GAN.
- Conversion de timbre de voz (clonacion) a partir de un embedding de hablante de origen y otro de destino, con inyeccion de ruido controlada.
- Ejecucion integra en navegador mediante ONNX Runtime Web, sin backend.
- Soporte de los idiomas bangla e ingles segun los metadatos del repositorio.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Lectura por voz de contenido web en bangla: el modelo VITS o el par FastPitch + HiFi-GAN pueden sintetizar articulos y notas directamente en el cliente, sin enviar el texto a un servidor y sin coste de inferencia por peticion.
- Accesibilidad para usuarios con discapacidad visual en comunidades bangla: integracion en lectores de pantalla o extensiones de navegador que necesitan una voz local con baja latencia y funcionamiento offline.
- Doctaje y control de prosodia en produccion de audio: los parametros `pace`, `pitch_shift` y `pitch_scale` de FastPitch permiten ajustar velocidad y tono por segmento, util para audiolibros o material educativo donde se requiere variacion expresiva.
- Clonacion de voz para doblaje y localizacion: los modulos `clone_se` y `clone_vc` permiten transferir el timbre de un hablante a una locucion sintetizada, aplicable a doblaje de bajo presupuesto o a la preservacion de una voz concreta en contenidos multiplataforma.
- Prototipado de asistentes de voz bilingues bangla-ingles: el paquete cubre ambos idiomas y puede integrarse en demos de interfaz conversacional sin infraestructura GPU dedicada, al ejecutarse en el dispositivo del usuario.
- Generacion de avisos y alertas automatizadas en aplicaciones civiles: mensajes de emergencia o notificaciones en bangla con sintesis local, lo que reduce la dependencia de conectividad en zonas con red limitada.
- Investigacion en TTS de bajos recursos: el repositorio sirve como referencia reproducible de conversion de checkpoints Coqui y AI4Bharat a ONNX con precision mixta, util para estudiar el impacto del cast float16 a float32 en calidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MOS (Mean Opinion Score), error de mel-cepstrum, WER de transcripcion inversa ni comparaciones objetivas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 0,3 GB, por lo que cada componente individual es sustancialmente menor y cabe en memoria de navegador.
- GPU recomendadas: no se especifican. El diseno apunta a ejecucion en CPU mediante ONNX Runtime Web o WebGPU en el navegador, no a GPU de servidor.
- Cabe en GPU consumer: si, cualquier GPU integrada o dedicada con soporte de WebGPU o WASM SIMD puede ejecutar los modelos; no se documentan requisitos minimos.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime nativo, y potencialmente otros runtimes compatibles con ONNX como TensorRT u OpenVINO previa conversion.
- Latencia y throughput: no disponibles. Al ejecutarse en cliente, la latencia dependera del dispositivo del usuario y del modelo concreto invocado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Contexto / notas |
|---|---|---|---|---|---|
| FereTools Bangla Voices | TTS + conversion de voz | bn, en | Apache-2.0 + MIT | ONNX | Paquete multi-componente para navegador |
| Coqui TTS (checkpoints originales) | TTS | multiidioma | MPL-2.0 / Apache-2.0 segun checkpoint | PyTorch | Requiere backend Python; el VITS bn_male procede de aqui |
| AI4Bharat Indic-TTS | TTS | lenguas indias | MIT | PyTorch | Origen de FastPitch e HiFi-GAN; no optimizado para navegador |
| OpenVoice V2 | Conversion de voz | multiidioma | MIT | PyTorch | Origen de los modulos de clonacion; orientado a servidor |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes, y fue creado en diciembre de 2026 segun los metadatos; no hay evidencia de uso en produccion ni de validacion por terceros.
- La licencia es mixta (Apache-2.0 y MIT) y el campo `license` figura como `other`; es necesario verificar la licencia de cada fichero por separado antes de un uso comercial, ya que los componentes tienen origenes distintos.
- El alcance linguistico real es el bangla, con el ingles presente en los metadatos pero sin documentacion sobre el modelo o componente que lo cubre; no se debe asumir calidad equivalente en ambos idiomas.
- No hay informacion sobre sesgos de hablante, prosodia o registro: los checkpoints originales probablemente reflejan la distribucion de sus datasets de entrenamiento, con cobertura limitada de acentos y variantes dialectales.
- Riesgo de artefactos acusticos y de pronunciacion incorrecta en palabras fuera del vocabulario o en neologismos, comun en modelos VITS y FastPitch con tokenizadores limitados.
- La clonacion de voz conlleva riesgos de suplantacion y uso indebido; no se documentan mecanismos de consentimiento, marcas de agua ni filtros de uso.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, razonamiento, tool calling ni contexto conversacional.
- La ejecucion en navegador impone limites practicos de memoria y de tiempo de sintesis en dispositivos de gama baja, no cuantificados en la documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wpdshohag/feretools-bangla-voices
- Coqui TTS (origen del checkpoint VITS bangla): https://github.com/coqui-ai/TTS
- AI4Bharat Indic-TTS (origen de FastPitch e HiFi-GAN): https://github.com/AI4Bharat/Indic-TTS
- OpenVoice V2 de MyShell.ai (origen de los modulos de clonacion): https://github.com/myshell-ai/OpenVoice
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
