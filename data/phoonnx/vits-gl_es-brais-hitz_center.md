# Phoonnx/vits-gl_es-brais-hitz_center

## Resumen

vits-gl_es-brais-hitz_center es un modelo de sintesis de voz (text-to-speech) en gallego, empaquetado por Phoonnx a partir del modelo original HiTZ/TTS-gl_brais desarrollado por el centro HiTZ. El modelo emplea la arquitectura VITS, un sistema de sintesis neuronal de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador generativo basado en flujos normalizadores y un discriminador adversarial, lo que permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder externo.

El paquete que nos ocupa no es un reentrenamiento, sino una conversion a formato ONNX del modelo original, integrada en la libreria phoonnx, que actua como motor de inferencia y gestor de voces. El modelo trabaja sobre fonemas y alfabeto Cotovia, el estandar de normalizacion fonetica para gallego, y esta pensado para su uso en asistentes de voz y sistemas de sintesis dentro del ecosistema OVOS (Open Voice OS).

Su relevancia actual radica en que cubre una lengua de bajos recursos como el gallego con un modelo ligero (0,1 GB de repositorio) y licencia Apache 2.0, lo que facilita su despliegue en produccion y su integracion en pipelines de TTS sin depender de servicios propietarios. El modelo esta etiquetado para la variante gl-ES y su entrada de texto se procesa mediante el fonemizador Cotovia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech neuronal de extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | gallego (gl, variante gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura que integra en un unico sistema el codificador de texto, el modelado de duracion, el prior variacional y el decodificador de audio. VITS emplea flujos normalizadores para modelar la distribucion acustica condicionada al texto y un discriminador adversarial multiperiodo para mejorar la calidad del audio generado, evitando la necesidad de un vocoder separado. La entrada textual se convierte a fonemas mediante el fonemizador Cotovia, incluido en la libreria scriptconv.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni sobre el uso de tecnicas de RLHF o ajuste fino preferencial en la informacion proporcionada. El modelo original procede de HiTZ/TTS-gl_brais y este paquete se limita a su conversion a ONNX y su integracion en phoonnx, por lo que las decisiones de entrenamiento corresponden al autor upstream. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, ya que no aplican a este tipo de arquitectura TTS.

## Capacidades

- Sintesis de voz a partir de texto en gallego (gl-ES), con salida en formato WAV.
- Conversion de texto a fonemas mediante el fonemizador Cotovia (scriptconv), con normalizacion de texto previa.
- Generacion de audio de extremo a extremo sin vocoder externo, gracias a la arquitectura VITS.
- Integracion como plugin de TTS en el ecosistema OVOS mediante ovos-tts-plugin-phoonnx.
- Uso programatico en Python a traves de TTSModelManager y la API de phoonnx.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades de vision, audio de entrada ni modo de razonamiento (thinking).
- Cobertura multilingue limitada exclusivamente al gallego.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS como modulo TTS para responder a los usuarios en gallego con una voz neuronal, configurandose mediante mycroft.conf y el plugin ovos-tts-plugin-phoonnx.
- Lectura de contenido web y articulos: dado un texto en gallego, el modelo lo normaliza, lo convierte a fonemas Cotovia y genera audio, lo que permite crear servicios de lectura por voz para personas con discapacidad visual o para consumo en movilidad.
- Audiolibros y narracion automatizada: la sintesis de extremo a extremo de VITS produce audio continuo adecuado para narrar textos largos en gallego sin intervencion manual.
- Sistemas de megafonia y avisos automatizados: en entornos como transporte publico o edificios, el modelo puede generar anuncios pregrabados o dinamicos en gallego a partir de plantillas de texto.
- Localizacion de interfaces y videojuegos: el modelo permite generar voces en gallego para dialogos o elementos de interfaz, cubriendo una lengua con poca oferta comercial de TTS.
- Investigacion en TTS para lenguas de bajos recursos: al ser un modelo ligero en ONNX con licencia Apache 2.0, sirve como linea base reproducible para experimentos de sintesis en gallego y para comparaciones con otros sistemas.
- Prototipado rapido de aplicaciones de voz: la instalacion via pip y la API sencilla de phoonnx permiten incorporar sintesis en gallego en un proyecto Python en pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en GPUs de gama baja e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; el modelo puede ejecutarse en CPU sin problemas dada su reducida huella.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual e incluso en sistemas embebidos, al tratarse de un modelo ONNX de 0,1 GB.
- Opciones de despliegue: phoonnx (Python y OVOS mediante ovos-tts-plugin-phoonnx); al estar en ONNX, puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| vits-gl_es-brais-hitz_center (este modelo) | VITS | Gallego (gl-ES) | Apache 2.0 | ONNX | no aplica |
| HiTZ/TTS-gl_brais (upstream) | VITS | Gallego (gl-ES) | Apache 2.0 | no disponible | no aplica |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Varios | Apache 2.0 (segun cada modelo) | ONNX | no aplica |

La comparacion con alternativas de otros autores no esta disponible en la informacion proporcionada. El modelo upstream HiTZ/TTS-gl_brais es la referencia directa, del que este paquete es una conversion a ONNX para phoonnx.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con voces de un unico hablante (Brais), la voz generada estara limitada a ese timbre y estilo.
- Riesgo de alucinacion: en TTS el riesgo se traduce en errores de pronunciacion o prosodia ante textos fuera de dominio, especialmente con neologismos, siglas o extranjerismos no cubiertos por el fonemizador Cotovia.
- Limitaciones de contexto o idioma: el modelo solo soporta gallego (gl-ES); no admite otros idiomas ni cambios de voz.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream HiTZ/TTS-gl_brais y las condiciones del corpus de entrenamiento original.
- Caveats para produccion: el modelo depende de la libreria phoonnx y del fonemizador Cotovia de scriptconv, por lo que la calidad final depende de la normalizacion textual previa; ademas, la informacion sobre calidad objetiva (MOS, WER) no esta disponible.
- El modelo se distribuye en formato ONNX, lo que limita su uso a entornos compatibles con ONNX Runtime o con phoonnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-gl_es-brais-hitz_center
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_brais
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
