# Phoonnx/vits-pl_pl-zenski

## Resumen

vits-pl_pl-zenski es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por WitoldG dentro del repositorio WitoldG/polish_piper_models y empaquetado por Phoonnx para su libreria ONNX de TTS llamada phoonnx. El modelo genera audio a partir de texto en polaco (pl-PL) y se distribuye en formato ONNX, lo que permite su ejecucion en entornos Python y en el asistente OVOS sin necesidad de frameworks de deep learning pesados.

La relevancia de este modelo radica en su caracter practico: es una voz concreta (zenski, es decir, voz masculina en polaco) lista para integrarse en pipelines de sintesis mediante la API de phoonnx, con un tamano de repositorio de 0,1 GB que lo hace ligero y desplegable en CPU. No se trata de un modelo de lenguaje generativo, sino de un sistema acustico especializado en una unica tarea y un unico idioma.

La informacion disponible sobre el modelo es limitada: la model card se centra en instrucciones de uso y no aporta detalles sobre datos de entrenamiento, numero de parametros ni resultados de benchmarks. Esta ficha refleja exclusivamente lo que el autor y el empaquetador han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl-PL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional y un decoder generativo basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS produce audio de forma directa desde fonemas, sin necesidad de un vocoder externo separado, lo que simplifica el despliegue.

El front-end de texto no forma parte del modelo: phoonnx delega la normalizacion y la conversion a fonemas en la libreria scriptconv, concretamente en el componente EspeakPhonemizer del modulo scriptconv_copyleft.phonemizers.mul, que requiere espeak-ng instalado en el sistema (o el puerto espyak incluido en el extra phoonnx[espeak]). No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento, el numero de horas de audio, el numero de tokens ni si se aplicaron tecnicas de RLHF o fine-tuning especificas.

## Capacidades

- Sintesis de voz a partir de texto en polaco (pl-PL) con salida en formato WAV.
- Generacion de audio basada en fonemas espeak en alfabeto IPA.
- Integracion como plugin de TTS en OVOS mediante ovos-tts-plugin-phoonnx.
- Ejecucion en Python a traves de la API TTSModelManager de phoonnx.
- Ejecucion en navegador mediante phoonnx.js (voces VITS con entrada espeak o unicode).
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en polaco: el modelo se integra en OVOS como plugin de TTS configurando la voz piper_community/WitoldG/pl-PL_zenski en mycroft.conf, lo que permite respuestas habladas en un asistente domestico sin depender de servicios en la nube.
- Lectura de articulos y notificaciones: dado su bajo peso (0,1 GB) y su ejecucion en CPU, puede sintetizar textos cortos en aplicaciones de accesibilidad o lectores de pantalla para usuarios polacos.
- Generacion de audiolibros o contenido narrado: la voz masculina zenski es adecuada para narracion de documentos largos procesados por fragmentos, encadenando llamadas a synthesize_wav.
- Pruebas de integracion en pipelines de CI: al ser un modelo ONNX ligero, se puede incluir en tests automatizados que verifiquen la generacion de audio sin requerir GPU.
- Prototipado de interfaces conversacionales: desarrolladores que construyen chatbots de voz en polaco pueden usar esta voz para validar el flujo completo (texto a fonemas a audio) antes de invertir en voces comerciales.
- Demos web de TTS: mediante phoonnx.js y la demo de tigregotico.pt, el modelo puede ejecutarse en el navegador para demostraciones de sintesis en polaco sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de 0,1 GB, es previsible que la inferencia se realice en CPU sin GPU dedicada, aunque el autor no lo especifica.
- GPU recomendadas: no disponible; no se requiere GPU para el formato ONNX segun la informacion publicada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto / notas |
|---|---|---|---|---|---|
| vits-pl_pl-zenski (este modelo) | VITS | pl-PL | ONNX | MIT | Voz masculina polaca empaquetada para phoonnx |
| Otras voces de WitoldG/polish_piper_models | VITS | pl-PL | Piper/ONNX | segun upstream | Mismo origen; voces adicionales del mismo autor |
| Voces de la coleccion VITS de Phoonnx | VITS | varios | ONNX | MIT (segun coleccion) | Empaquetado comun para phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo monoidioma: solo sintetiza polaco (pl-PL); no soporta otros idiomas.
- Dependencia de espeak-ng: sin espeak-ng instalado, phoonnx usa el puerto espyak, cuyos fonemas difieren y pueden provocar pronunciaciones incorrectas de algunas palabras.
- Sin datos de entrenamiento publicados: no es posible evaluar la cobertura del corpus, los sesgos de la voz ni la calidad en dominios especificos (nombres propios, siglas, numeros).
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones erroneas o artefactos en texto fuera de dominio; no hay benchmarks publicados que lo cuantifiquen.
- Licencia MIT: permite uso comercial segun los terminos del upstream, pero la model card remite a las condiciones del release original de WitoldG, que conviene revisar.
- Sin soporte de tool calling, agentes ni razonamiento: no debe emplearse como modelo de lenguaje.
- Popularidad muy baja (118 descargas, 0 likes): menor validacion comunitaria y soporte limitado ante incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-zenski
- Repositorio upstream: https://huggingface.co/WitoldG/polish_piper_models
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
