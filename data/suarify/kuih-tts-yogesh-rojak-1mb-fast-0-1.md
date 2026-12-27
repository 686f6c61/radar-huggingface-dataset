# Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.1

## Resumen

Kuih TTS Yogesh Rojak 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Su rasgo distintivo es el tamano: el grafo ONNX del locutor ocupa 987.449 bytes (menos de 1 MB), lo que lo hace apto para despliegues con restricciones severas de almacenamiento y memoria. Genera audio mono a 24 kHz a partir de texto en ingles, malayo y mandarino, con soporte explicito para Singlish y Manglish (variantes coloquiales de ingles de Singapur y Malasia) y texto mezclado entre idiomas.

El modelo deriva de Suarify/kuih-tts-yogesh-rojak-1mb-v0.1 (commit a7b4c6c4) y la version "Fast" se centra en optimizar la inferencia sin reentrenar: sustituye un banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. La numeracion de la version Fast es independiente de la version de entrenamiento.

Su relevancia actual radica en demostrar que una voz TTS multilingue con marcadores locales (lah, meh, "already close meh?") puede caber en menos de un megabyte, lo que habilita sintesis en navegador, dispositivos embebidos o entornos edge donde los modelos neuronales habituales de decenas o cientos de MB no son viables. El runtime y los recursos de pronunciacion, no obstante, requieren almacenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX con pesos de locutor; banco armonico sustituido por suma en forma cerrada) |
| Parametros totales | no disponible en numero de parametros; el grafo ONNX pesa 987.449 bytes |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (text-to-speech) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | en, ms, zh (con Singlish y Manglish, y texto mezclado) |
| Licencia | Apache-2.0 (con excepciones por licencias upstream: CC BY-SA 4.0 de Wiktionary/lexicos hokkien, CC BY 4.0 de fuentes cantonés) |
| Formato de pesos | ONNX (.onnx), audio de salida 24 kHz mono |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que es un grafo ONNX con pesos de locutor. Respecto al modelo base Suarify/kuih-tts-yogesh-rojak-1mb-v0.1, la version Fast introduce tres cambios de inferencia: reemplazo del banco armonico explicito por una suma en forma cerrada, precalculo de la normalizacion de solapamiento y simplificacion de la interpolacion del limitador. Estos cambios afectan al coste computacional del grafo y no a los pesos del locutor, que se conservan.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor indica que el modelo cubre Singlish, Manglish, malayo, mandarino y texto mezclado, y referencia fuentes lexicas con licencias upstream (Wiktionary, lexicos hokkien, fuentes cantonés). La validacion publicada consiste en 60 comprobaciones de sintesis que produjeron salida finita y no silenciosa por debajo de escala completa, con longitudes de demo coincidentes con el modelo fuente compacto.

## Capacidades

- Sintesis de voz a 24 kHz mono en formato WAV.
- Texto en ingles, malayo y mandarino, incluidas variantes Singlish y Manglish y mezcla de idiomas en una misma frase.
- Control de prosodia basico por parametros: pitch en semitonos, range (escala del movimiento de tono) y speed (acorta la lectura).
- Ejecucion local mediante script `synth.py` con dependencias listadas en `requirements.txt` y modelo spaCy `en_core_web_sm`.
- Demo en navegador con gestion de streaming independiente (segun la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis en navegador: con un grafo de menos de 1 MB, el modelo puede cargarse como activo web en aplicaciones de lectura en voz alta o avisos de UI sin penalizar el tiempo de carga inicial; el runtime ONNX queda en el cliente.
- Asistentes para entornos Singapur/Malasia: permite locuciones con marcadores locales ("Already close meh? Can wait lah.") en chatbots de atencion al cliente dirigidos a hablantes de Singlish y Manglish, algo que los TTS estandar en ingles rara vez cubren.
- Dispositivos embebidos y edge: en equipos con flash o RAM muy limitada (kioscos, altavoces inteligentes de bajo coste, sistemas de megafonia), el peso del locutor inferior a 1 MB deja margen para el runtime y los recursos de pronunciacion.
- Anuncios y senalizacion multilingue: generacion de avisos con texto mezclado en malayo, mandarino e ingles para transporte publico, comercios o aeropuertos donde conviven los tres idiomas.
- Accesibilidad y lectura de contenidos: incorporar voz en aplicaciones de lectura para personas con discapacidad visual en mercados del sudeste asiatico, aprovechando la latencia reducida del grafo Fast.
- Prototipado rapido de TTS: el control por parametros (pitch, range, speed) permite iterar sobre la prosodia sin reentrenar, util en pruebas de concepto de agentes conversacionales antes de pasar a un modelo mayor.
- Demos offline en documentacion o tutoriales: al no requerir token de Hugging Face ni acceso privado, el modelo se puede distribuir junto a guias de instalacion para ejecucion sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion publicada son 60 comprobaciones de sintesis con salida finita, no silenciosa y por debajo de escala completa, y la coincidencia de longitudes de demo con el modelo fuente compacto. El autor advierte explicitamente que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad dependiente del dispositivo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el grafo ONNX ocupa 987.449 bytes, por lo que el modelo cabe en CPU y en cualquier GPU con memoria practicamente despreciable, pero el pico de memoria depende del runtime ONNX y de los recursos de pronunciacion.
- GPU recomendadas: no se especifican; al ser un grafo sub-MB, no hay requisito de GPU de datacenter. Cualquier GPU consumer (incluso integradas) es suficiente segun el tamano, aunque no se publican mediciones.
- Cabe en GPU consumer: si, por tamano; no hay pruebas de latencia por dispositivo en la model card.
- Opciones de despliegue: ONNX Runtime en Python via `synth.py`; demo en navegador con streaming gestionado aparte. No se listan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a TTS).
- Latencia y throughput: no disponibles; el autor declara que las pruebas no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos TTS en la informacion disponible. Los modelos TTS neuronales habituales (por ejemplo, familias tipo Piper, VITS o XTTS) no aparecen referenciados en la model card ni en los metadatos, y no hay datos de parametros, contexto ni benchmarks para establecer una comparacion cuantitativa rigurosa. Unica referencia interna: el modelo fuente Suarify/kuih-tts-yogesh-rojak-1mb-v0.1, del que esta version Fast conserva los pesos del locutor y modifica el grafo de inferencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kuih TTS Yogesh Rojak 1MB Fast 0.1 | no disponible (grafo ONNX de 987.449 bytes) | no aplica | Apache-2.0 (excepciones upstream) | Hugging Face, publico |
| Suarify/kuih-tts-yogesh-rojak-1mb-v0.1 | no disponible | no aplica | Apache-2.0 (segun modelo base) | Hugging Face, publico |
| Alternativas TTS de referencia | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- La validacion publicada no acredita precision de pronunciacion ni equivalencia perceptual frente al modelo fuente; solo comprueba salida finita y no silenciosa.
- La latencia y el rendimiento dependen del dispositivo y no estan medidos; no conviene asumir cifras concretas en produccion sin medir en el hardware objetivo.
- El grafo de menos de 1 MB no incluye el runtime ni los recursos de pronunciacion, que requieren almacenamiento adicional; el despliegue no es un unico archivo.
- La cobertura linguistica se limita a en, ms, zh con Singlish/Manglish; no se documentan otros idiomas ni variantes regionales.
- Licencia Apache-2.0 con excepciones upstream (CC BY-SA 4.0 en lexicos Wiktionary/hokkien y CC BY 4.0 en fuentes cantonés): el uso comercial exige revisar `LICENSE` y `NOTICE` del repositorio GitHub suarify/kuih-tts para cumplir con atribucion y share-alike donde aplique.
- No hay informacion sobre sesgos del modelo, robustez ante texto fuera de dominio ni comportamiento con entradas muy largas.
- El repo figura con 0.0 GB y 0 descargas/likes en el momento de la consulta; se trata de un lanzamiento reciente (creado el 24 de diciembre de 2026) sin adopcion publica contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.1/tree/a7b4c6c42fbc11d2bbfb6dd9fbc205b64b0115cf
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Grafo ONNX: kuih-tts-yogesh-rojak-1mb-fast-0.1.onnx (en el repositorio del modelo)
- Muestras de audio: samples/preview.wav y samples/comparison.wav (en el repositorio del modelo)
- Validacion: validation.json (en el repositorio del modelo)
