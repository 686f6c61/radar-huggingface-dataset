# Phoonnx/vits-ar_ae-emirati_female

## Resumen

vits-ar_ae-emirati_female es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por vadimbelsky y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo genera voz femenina en árabe del Golfo, concretamente en la variante dialectal de los Emiratos Árabes Unidos (ar-AE), a partir de texto convertido previamente a fonemas IPA mediante espeak-ng.

La relevancia de este modelo radica en su formato: al estar distribuido como ONNX y empaquetado para phoonnx, puede ejecutarse tanto en Python como en el navegador mediante phoonnx.js, y se integra con el ecosistema de asistentes de voz OVOS a través del plugin ovos-tts-plugin-phoonnx. El repositorio ocupa apenas 0,1 GB, lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados.

Se trata de un modelo especializado y de nicho: cubre un único idioma y dialecto, no soporta clonación de voz ni control de estilo, y su entrada no es texto crudo sino fonemas generados por espeak-ng. Su licencia MIT facilita la integración en productos comerciales sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con encoder de texto, decoder acústico y vocoder integrados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | árabe, variante ar-AE (Emiratos Árabes Unidos) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un predictor de duración basado en alineamiento monotónico, un decoder generativo condicionado por variables latentes y un vocoder integrado (típicamente basado en HiFi-GAN). Esta combinación permite generar audio de forma directa desde fonemas sin necesidad de un vocoder externo, lo que simplifica el despliegue.

El modelo original proviene de vadimbelsky/arabic-emirati-female-piper, un checkpoint de Piper adaptado al árabe emiratí. Phoonnx lo ha reempaquetado para su propia librería, manteniendo la arquitectura y los pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino supervisado más allá del entrenamiento estándar de Piper. Tampoco se documentan innovaciones técnicas adicionales en la model card.

## Capacidades

- Síntesis de voz femenina en árabe emiratí (ar-AE) a partir de fonemas IPA.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Integración con el ecosistema OVOS como plugin de TTS.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta clonación de voz, control de emoción ni cambios de estilo.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta otros idiomas distintos del árabe emiratí.
- No dispone de modo thinking ni capacidades de visión o audio de entrada.

## Casos de uso

- Asistentes de voz para el hogar en OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx y permite respuestas habladas en árabe emiratí dentro de un asistente doméstico, con un consumo de recursos reducido gracias a su tamaño de 0,1 GB.
- Aplicaciones de accesibilidad para hablantes de árabe del Golfo: lectura de texto en pantalla o de documentos con una voz femenina natural en el dialecto local, desplegable en dispositivos de gama baja al ejecutarse en ONNX.
- Sistemas de información al ciudadano en Emiratos Árabes Unidos: anuncios automatizados en aeropuertos, estaciones o edificios públicos donde se requiera la variante dialectal local en lugar del árabe estándar.
- Interfaces de voz en navegador: mediante phoonnx.js, se puede ofrecer síntesis de voz en aplicaciones web sin depender de servicios en la nube, manteniendo la privacidad del texto introducido por el usuario.
- Prototipado de productos de audio en árabe: investigadores y desarrolladores pueden generar corpus de audio sintético o pruebas de concepto de interfaces conversacionales en ar-AE con una licencia MIT permisiva.
- Integración en pipelines de generación de contenido: creación de audiolibros, avisos o narraciones en árabe emiratí dentro de flujos automatizados, siempre que el texto se normalice y se convierta a fonemas con espeak-ng antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB en ONNX), la huella de memoria es muy reducida y cabe holgadamente en GPUs de gama baja.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU y en navegador, por lo que no requiere GPU dedicada.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU; el cuello de botella es la CPU y la disponibilidad de espeak-ng.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-ar_ae-emirati_female (este modelo) | VITS | ar-AE | MIT | ONNX | 0,1 GB |
| vadimbelsky/arabic-emirati-female-piper | VITS (Piper) | ar-AE | MIT | Piper/ONNX | no disponible |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | MIT (según modelo) | ONNX | variable |

La comparativa se limita al modelo upstream del que deriva y a la colección de modelos VITS empaquetados por Phoonnx, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre árabe emiratí (ar-AE); no es multilingüe y no debe usarse para otros dialectos árabes sin evaluar la calidad.
- La entrada debe ser texto normalizado y convertido a fonemas espeak; un texto mal normalizado o fuera de dominio puede producir pronunciaciones incorrectas.
- Si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, tal como advierte la model card.
- No se documentan sesgos específicos, pero al ser una voz sintética entrenada con un dataset desconocido, puede reflejar sesgos prosódicos o de pronunciación del corpus original.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o entonaciones extrañas en textos largos o atípicos.
- La licencia MIT del upstream permite uso comercial, pero conviene verificar la procedencia del dataset de entrenamiento original, no documentada en la model card.
- No soporta control de emoción, velocidad ni estilo; la variabilidad expresiva es limitada.
- El modelo no es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-ar_ae-emirati_female
- Modelo upstream: https://huggingface.co/vadimbelsky/arabic-emirati-female-piper
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
