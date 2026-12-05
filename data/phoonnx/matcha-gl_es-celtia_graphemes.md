# Phoonnx/matcha-gl_es-celtia_graphemes

## Resumen

matcha-gl_es-celtia_graphemes es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nos y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo esta especializado en la sintesis de voz en gallego (codigo de idioma `gl`, variante `gl-ES`) y toma como entrada directamente los caracteres del texto (front end basado en grafemas), sin necesidad de una conversion fonetica previa.

El modelo resuelve el problema de la sintesis de voz en gallego de forma ligera y desplegable en entornos locales: el repositorio ocupa aproximadamente 0,1 GB y se distribuye como pesos ONNX, lo que facilita su integracion en pipelines de Python y en el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. Es relevante para desarrolladores que necesitan un motor TTS en gallego con licencia permisiva (Apache 2.0) y baja huella de recursos.

La ficha se basa exclusivamente en la model card publicada por el autor y en los metadatos de Hugging Face; no se dispone de informacion sobre el proceso de entrenamiento ni de resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acustico no autorregresivo basado en flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | gallego (`gl`, variante `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo acustico de sintesis de voz no autorregresivo que emplea flow matching para generar espectrogramas mel de forma eficiente, habitualmente combinado con un vocoder neuronal para producir la forma de onda final. El modelo original fue entrenado por Proxecto Nos (upstream `proxectonos/Nos_TTS-celtia-matcha-graphemes`) y Phoonnx lo ha empaquetado y exportado a ONNX para su ejecucion con su libreria.

El front end de texto es de tipo grapheme: phoonnx entrega el texto a la libreria scriptconv, que lo normaliza y lo convierte en la entrada del modelo mediante el `GraphemePhonemizer` de `scriptconv.phonemizers.base`. Esto implica que el modelo opera directamente sobre caracteres del texto en lugar de sobre una representacion fonetica intermedia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz en gallego (`gl-ES`) a partir de texto plano.
- Entrada directa por grafemas: no requiere un fonemizador externo especifico del idioma, ya que el front end convierte los caracteres en la entrada del modelo.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el asistente de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en Python mediante la libreria phoonnx (instalacion con `pip install --pre phoonnx`).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento, al tratarse de un modelo TTS.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS configurando el plugin `ovos-tts-plugin-phoonnx` y seleccionando la voz `proxectonos/celtia-matcha-graphemes`, lo que permite respuestas habladas en gallego en un asistente domestico local.
- Lectura de contenido web o documentos: dado que acepta texto plano por grafemas, puede conectarse a un pipeline que extraiga texto de articulos o PDF y lo convierta en audio para accesibilidad o consumo en movilidad.
- Audiolibros y narracion automatizada: su tamano reducido (0,1 GB) permite generar narraciones por lotes en servidores modestos sin depender de servicios en la nube.
- Senalizacion y avisos en aplicaciones: sintesis de mensajes cortos para transporte publico, comercio o administracion publica en gallego, con latencia baja al ser un modelo no autorregresivo.
- Prototipado de interfaces conversacionales: desarrolladores que construyen un chatbot de voz en gallego pueden usar el modelo como capa TTS durante el desarrollo, gracias a su licencia Apache 2.0 y a la instalacion sencilla via pip.
- Investigacion en TTS de lenguas de bajos recursos: el modelo sirve como referencia reproducible para experimentos con Matcha-TTS en gallego, al estar empaquetado en ONNX y disponible publicamente.
- Generacion de voces para videojuegos o contenido multimedia en gallego: integracion en motores que consuman ONNX para producir dialogos pregrabados de forma dinamica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que la huella de memoria es muy reducida y compatible con CPU.
- GPU recomendadas: no se documentan; al ser un modelo ONNX de pequeno tamano, puede ejecutarse en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se aportan requisitos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime subyacente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| matcha-gl_es-celtia_graphemes | Matcha-TTS | gallego (gl-ES) | Apache 2.0 | ONNX | Hugging Face (Phoonnx) |
| proxectonos/Nos_TTS-celtia-matcha-graphemes | Matcha-TTS | gallego | Apache 2.0 | no disponible en la informacion | Hugging Face (Proxecto Nos) |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | varios | segun modelo | ONNX | Hugging Face (Phoonnx) |

La comparativa se limita a las variantes documentadas en la informacion disponible; no se dispone de datos de rendimiento para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en gallego (`gl-ES`); no soporta otros idiomas.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas en nombres propios, siglas o palabras extranas al gallego, especialmente al usar un front end basado en grafemas.
- No se documentan sesgos especificos, pero al derivar de un corpus de voz concreto (voz CELTIA) puede reproducir las caracteristicas y limitaciones de dicho corpus.
- No se dispone de informacion sobre el proceso de entrenamiento, por lo que no puede evaluarse la robustez ante dominios o estilos alejados de los datos originales.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de cualquier voz o dato subyacente.
- La version empaquetada depende de la libreria phoonnx en version preliminar (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- No se documentan requisitos de hardware oficiales ni metricas de calidad (MOS u otras).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-gl_es-celtia_graphemes
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-celtia-matcha-graphemes
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
