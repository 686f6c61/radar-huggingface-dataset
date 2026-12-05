# Phoonnx/matcha-gl_es-brais_graphemes

## Resumen

Phoonnx/matcha-gl_es-brais_graphemes es un modelo de síntesis de voz (text-to-speech) en gallego (gl-ES) basado en la arquitectura Matcha-TTS. Lo desarrolla Proxecto Nós (el repositorio original es proxectonos/Nos_TTS-brais-matcha-graphemes) y lo empaqueta Phoonnx como modelo ONNX para su uso con la librería phoonnx, que lo ejecuta en Python y en el ecosistema OVOS.

El modelo recibe texto en caracteres (front end de grafemas, sin fonemización explícita) y produce audio de voz. La voz empaquetada se identifica como "proxectonos/brais-matcha-graphemes" y está pensada para síntesis en gallego de España. El repositorio ocupa unos 0,1 GB, lo que refleja un modelo compacto orientado a inferencia eficiente en CPU o GPU modesta.

Su relevancia es doble: por un lado, cubre una lengua de bajos recursos como el gallego, para la que hay pocos sistemas TTS abiertos; por otro, su empaquetado ONNX y su integración con phoonnx y OVOS lo hacen directamente desplegable en asistentes de voz autoalojados sin depender de servicios en la nube. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acústico condicionado por texto, basado en flow matching; empaquetado como ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa la frase de entrada, no una ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes cuantizadas) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería phoonnx) |
| Tamano del repositorio | 0,1 GB |
| Front end de texto | grafemas (GraphemePhonemizer de scriptconv) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de síntesis de voz que combina un encoder de texto con un decoder generativo basado en flow matching (modelos de coincidencia de flujo), una alternativa a los modelos de difusión que permite síntesis de alta calidad con pocos pasos de muestreo. El modelo original fue entrenado por Proxecto Nós; esta ficha no dispone de información sobre el número de horas de audio, la composición del corpus ni si hubo ajuste fino adicional.

La innovación relevante en este empaquetado es el front end: el modelo consume grafemas directamente (GraphemePhonemizer de scriptconv), sin necesidad de un fonemizador específico del gallego. phoonnx normaliza el texto y lo convierte en la entrada del modelo, y el resultado se exporta a ONNX para inferencia portable. No se dispone de detalles sobre el proceso de exportación ni sobre posibles pérdidas de calidad respecto al modelo original.

## Capacidades

- Síntesis de voz a partir de texto en gallego (gl-ES), con salida en formato WAV.
- Entrada basada en grafemas: no requiere transcripción fonética previa.
- Ejecución mediante ONNX, lo que permite inferencia en CPU y GPU sin dependencias de frameworks de deep learning pesados.
- Integración con la librería phoonnx (Python) y con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Gestión de voces a través de TTSModelManager, con carga y mezcla de voces por defecto.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.
- No se documentan capacidades multilingües más allá del gallego.

## Casos de uso

- Asistentes de voz autoalojados en OVOS: el modelo se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y proporciona voz en gallego sin depender de APIs externas, lo que es adecuado para despliegues domésticos o de investigación con requisitos de privacidad.
- Lectura de contenido en gallego: integración en pipelines de accesibilidad que convierten artículos, documentos o notificaciones a audio, aprovechando el front end de grafemas para evitar errores de fonemización en palabras poco frecuentes.
- Sistemas de megafonía o avisos automatizados: generación de locuciones pregrabadas en gallego para transporte, comercio o administración, con la ventaja de que el modelo es pequeño (0,1 GB) y puede ejecutarse en hardware modesto.
- Prototipado de interfaces conversacionales: al ser un modelo ONNX ligero, permite iterar rápidamente en el diseño de flujos de voz en aplicaciones de escritorio o web sin infraestructura GPU dedicada.
- Investigación en TTS para lenguas de bajos recursos: sirve como base para experimentos de adaptación a otras variedades del gallego o para comparar el enfoque de grafemas frente a fonemas en la calidad de síntesis.
- Generación de audiolibros o pódcast automatizados: la síntesis por frases permite procesar textos largos por segmentos, y la licencia Apache 2.0 habilita su uso en productos comerciales de publicación de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se trata de un modelo muy ligero que probablemente cabe en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente. No se documentan pruebas en A100, H100 o RTX 4090.
- GPU consumer: es previsible que quepa en tarjetas de gama baja y media (por ejemplo, GTX 1650 o superiores), aunque no hay datos oficiales que lo confirmen.
- Despliegue: phoonnx (Python) y OVOS mediante ovos-tts-plugin-phoonnx; al ser ONNX, puede ejecutarse con ONNX Runtime en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/matcha-gl_es-brais_graphemes | Matcha-TTS | Gallego (gl-ES) | Apache 2.0 | ONNX | Hugging Face, phoonnx, OVOS |
| proxectonos/Nos_TTS-brais-matcha-graphemes | Matcha-TTS | Gallego (gl-ES) | Apache 2.0 | no disponible en esta ficha | Hugging Face (modelo original) |
| Otros modelos de la colección Matcha-TTS de Phoonnx | Matcha-TTS | Diversos idiomas | según modelo | ONNX | Hugging Face (colección Phoonnx) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta gallego (gl-ES); el texto en otros idiomas producirá una pronunciación incorrecta.
- Al utilizar un front end de grafemas, la pronunciación de palabras ambiguas o extranjerismos puede ser menos precisa que con un fonemizador específico.
- No se documentan sesgos de voz (género, acento o variedad dialectal) ni la composición del corpus de entrenamiento, lo que impide evaluar su representatividad.
- Riesgo de artefactos acústicos en frases muy largas o con puntuación atípica; se recomienda segmentar el texto.
- No hay información sobre el rendimiento en entornos de producción ni sobre latencia, por lo que debe validarse antes de un despliegue crítico.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo original de Proxecto Nós y los términos de los datos de entrenamiento.
- El modelo es de síntesis de voz: no realiza comprensión del lenguaje ni razonamiento, y no debe usarse para tareas distintas de TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-gl_es-brais_graphemes
- Modelo original: https://huggingface.co/proxectonos/Nos_TTS-brais-matcha-graphemes
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
