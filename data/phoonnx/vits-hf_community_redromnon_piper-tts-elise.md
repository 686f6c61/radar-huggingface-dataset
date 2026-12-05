# Phoonnx/vits-hf_community_redromnon_piper-tts-elise

## Resumen

vits-hf_community_redromnon_piper-tts-elise es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original, denominado vits-en_us-elise-espeak, fue creado por el usuario redromnon a partir de su release piper-tts-elise. Phoonnx se limita a adaptar y distribuir los pesos en formato ONNX para que puedan ejecutarse con su ecosistema, que incluye integracion con OVOS (Open Voice OS) y ejecucion en navegador mediante phoonnx.js.

El modelo esta especializado en sintesis de voz en ingles estadounidense (en-US) y toma como entrada fonemas generados por espeak-ng en alfabeto IPA, no texto plano directo. Esto implica que el pipeline de inferencia requiere un front-end fonemizador (scriptconv con el extra de espeak) que normalice y convierta el texto antes de alimentar la red. Es, por tanto, una voz concreta dentro de una coleccion mas amplia de voces VITS empaquetadas por Phoonnx.

Con un tamano de repositorio de 0,1 GB y licencia MIT, el modelo esta pensado para despliegues ligeros: asistentes de voz embebidos, lectores de pantalla, sistemas domoticos con OVOS o aplicaciones web que necesiten sintesis local sin depender de servicios en la nube. Su relevancia actual reside en la combinacion de una licencia permisiva, un formato ONNX portable y una integracion directa con un stack de voz open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python) / phoonnx.js (navegador) |
| Pipeline | text-to-speech |
| Autor original | redromnon |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional condicionado por alineamiento monotonico y un decodificador generativo basado en redes adversarias generativas (GAN), junto con un discriminador multiperiodo. Este diseno permite generar audio de forma directa desde fonemas sin necesidad de un modelo acustico y un vocoder separados, lo que reduce la latencia y simplifica el despliegue.

En este caso concreto, la informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF (no habitual en TTS) o fine-tuning sobre una base Piper. Lo que si se documenta es el front-end: el texto se normaliza mediante scriptconv y se convierte a fonemas con el EspeakPhonemizer de scriptconv_copyleft.phonemizers.mul, usando espeak-ng como motor de fonemizacion. La model card advierte que si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y pueden producirse errores de pronunciacion en ciertas palabras.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) a partir de fonemas espeak en IPA.
- Generacion de audio WAV mediante la API de phoonnx (metodo synthesize_wav).
- Integracion como plugin de TTS en OVOS (ovos-tts-plugin-phoonnx) configurable desde mycroft.conf.
- Ejecucion en navegador mediante phoonnx.js, con demo publica en tigregotico.pt/demo.
- Normalizacion y conversion de texto a fonemas a traves de scriptconv.
- Modelo ligero (repositorio de 0,1 GB) apto para entornos con recursos limitados.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de sintesis de voz.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz embebidos con OVOS: el modelo se instala como plugin de TTS y se selecciona la voz piper_community/redromnon/en-US_elise en mycroft.conf, permitiendo respuestas habladas locales sin conexion a servicios externos.
- Lectura de pantalla y accesibilidad: aplicaciones de escritorio o web pueden sintetizar texto de interfaz y documentos en ingles con una voz ligera y licencia MIT, integrandola mediante phoonnx en Python.
- Domotica y altavoces inteligentes: al ejecutarse en ONNX con un repositorio de 0,1 GB, cabe en dispositivos de borde (Raspberry Pi y similares) para anuncios y confirmaciones por voz.
- Aplicaciones web de sintesis en el navegador: mediante phoonnx.js se puede generar voz en cliente sin enviar texto a un servidor, util para privacidad y para reducir costes de infraestructura.
- Generacion de audiolibros o contenido narrado en ingles: el pipeline scriptconv + phoonnx permite procesar lotes de frases y volcar el resultado a WAV para su posterior ensamblaje.
- Prototipado de interfaces conversacionales: equipos que desarrollan agentes de voz pueden usar esta voz como componente TTS de referencia antes de invertir en modelos comerciales, gracias a su licencia permisiva.
- Pruebas de integracion en pipelines de CI: al ser un artefacto ONNX pequeno, se puede incluir en tests automatizados que verifiquen la sintesis de frases de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del repositorio (0,1 GB) se trata de un modelo muy ligero, apto para CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de pequeno tamano, la inferencia en CPU es viable y no requiere GPU dedicada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador) y el plugin ovos-tts-plugin-phoonnx para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles.
- Dependencia adicional: es necesario instalar espeak-ng en el sistema (por ejemplo, apt install espeak-ng) o el extra phoonnx[espeak] para disponer del fonemizador.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-hf_community_redromnon_piper-tts-elise (este) | VITS | en-US | MIT | ONNX | Empaquetado para phoonnx; entrada por fonemas espeak |
| redromnon/piper-tts-elise (upstream) | VITS (Piper) | en-US | MIT (segun release original) | Piper/ONNX | Release original del que deriva este modelo; misma voz |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable | variable | ONNX | Mismo pipeline de inferencia; distintas voces e idiomas |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo (MOS, latencia) con alternativas como Piper estandar, Coqui TTS o modelos comerciales. La comparacion disponible se limita a aspectos de empaquetado y licencia.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- Requiere espeak-ng instalado; con el port espyak pueden producirse errores de pronunciacion por diferencias en los fonemas.
- La entrada debe ser texto que scriptconv pueda normalizar y fonemizar correctamente; textos con simbolos, siglas o idiomas mezclados pueden generar pronunciaciones incorrectas.
- No hay informacion sobre sesgos de voz (genero, acento, edad) ni sobre la diversidad del corpus de entrenamiento original.
- Riesgo de alucinacion acustica: como todo modelo generativo de voz, puede producir artefactos o entonaciones anomalas en frases largas o atipicas.
- Licencia MIT: permite uso comercial, pero la model card remite a los terminos del release upstream (redromnon/piper-tts-elise), que conviene revisar antes de un despliegue en produccion.
- El modelo esta empaquetado por un tercero (Phoonnx) a partir de un release de la comunidad; no hay garantias de mantenimiento ni de actualizaciones.
- No dispone de control de estilo, emocion ni velocidad documentado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_redromnon_piper-tts-elise
- Modelo upstream: https://huggingface.co/redromnon/piper-tts-elise
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
