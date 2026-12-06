# Phoonnx/vits-piper_en_US-hfc_male-medium

## Resumen

vits-piper_en_US-hfc_male-medium es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo original procede del proyecto Piper de Rhasspy, concretamente de la voz `en_US/hfc_male/medium`, y se distribuye como un artefacto listo para su uso con la librería `phoonnx` en Python y en el ecosistema OVOS (Open Voice OS). Se trata, por tanto, de un reempaquetado de una voz ya existente, no de un modelo entrenado desde cero por Phoonnx.

El modelo resuelve el problema de la conversión de texto a voz en inglés estadounidense con una voz masculina de calidad media, ofreciendo una alternativa ligera (repositorio de 0,1 GB) y ejecutable sobre ONNX Runtime. Su relevancia radica en la integración con el pipeline de Phoonnx y OVOS, que facilita su despliegue en asistentes de voz locales y sistemas embebidos sin depender de servicios en la nube.

La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por espeak-ng a través de la librería `scriptconv`. Esto condiciona tanto el uso como la calidad de la síntesis: el modelo espera una representación fonémica concreta y depende de la disponibilidad de espeak-ng en el entorno de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Autor del empaquetado | Phoonnx |
| Autor upstream | Rhasspy (proyecto Piper) |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador generativo y un discriminador adversarial entrenado con aprendizaje adversarial, junto con un modelado de duración estocástico. Este diseño permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. El modelo aquí presentado es la variante "medium" de la voz `hfc_male` del proyecto Piper, que a su vez se apoya en espeak-ng para la fonemización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de un reempaquetado de un modelo upstream cuya model card original no detalla estos aspectos en la información proporcionada. La innovación destacable en este empaquetado es la integración con `scriptconv` para la normalización de texto y la fonemización, y la exportación a ONNX para su ejecución multiplataforma, incluyendo el navegador mediante `phoonnx.js`.

## Capacidades

- Síntesis de voz en inglés estadounidense (en-US) con voz masculina de calidad media.
- Generación de audio WAV a partir de texto mediante la API `synthesize_wav` de phoonnx.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite un control fonético preciso si se proporcionan fonemas directamente.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecución en Python a través de la librería `phoonnx` y en navegador mediante `phoonnx.js`.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo de texto a voz.
- No soporta visión, audio de entrada ni modo "thinking".
- Capacidad multilingüe limitada a en-US; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS en Open Voice OS, permitiendo respuestas habladas en inglés estadounidense sin conexión a la nube, gracias a su tamaño reducido (0,1 GB) y su formato ONNX.
- Lectura de notificaciones y alertas en sistemas domóticos: se puede invocar `synthesize_wav` para convertir mensajes cortos en audio y reproducirlos en altavoces conectados, con latencia baja al no requerir vocoder separado.
- Generación de audiolibros o contenido narrado en inglés: la voz masculina media es adecuada para narración de textos largos, siempre que se realice la fonemización previa con espeak-ng y se gestionen las pausas mediante el texto de entrada.
- Pruebas de integración en pipelines de CI/CD: al ser un modelo pequeño y determinista en su formato ONNX, se puede usar para validar flujos de TTS en tests automatizados sin depender de servicios externos.
- Prototipado de interfaces de voz en navegador: mediante `phoonnx.js` y la demo en tigregotico.pt/demo, se puede integrar la síntesis en aplicaciones web para experimentar con la voz antes de desplegarla en producción.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o web en inglés, con la ventaja de ser ejecutable localmente y con licencia MIT.
- Desarrollo de skills para asistentes: los desarrolladores de OVOS pueden usar esta voz como base para probar nuevas skills de voz sin necesidad de entrenar un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; dado el tamaño del repositorio (0,1 GB), se estima un consumo de memoria muy bajo, inferior a 1 GB en la mayoría de configuraciones, aunque no se confirma en la documentación.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, puede ejecutarse en CPU sin GPU dedicada. Cualquier GPU consumer moderna (por ejemplo, GTX 1060 o superior) sería más que suficiente si se desea aceleración.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con al menos 1 GB de memoria, aunque no se dispone de cifras oficiales.
- Opciones de despliegue: `phoonnx` (Python), `phoonnx.js` (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-piper_en_US-hfc_male-medium (este) | VITS | en-US | 0,1 GB | MIT | ONNX | Hugging Face (Phoonnx) |
| Otras voces Piper en_US (p. ej. lessac, amy) | VITS | en-US | variable, tipicamente < 0,1 GB | MIT | ONNX | Hugging Face (rhasspy/piper-voices) |
| Coqui TTS (voces VITS) | VITS | multiidioma | variable | MPL 2.0 / otros | PyTorch, ONNX | GitHub / Hugging Face |

La comparativa se limita a alternativas del ecosistema Piper y Coqui TTS, ya que no se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada. No se dispone de datos de rendimiento (MOS, latencia) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta inglés estadounidense (en-US); no es multilingüe.
- La calidad es "medium", no "high"; puede presentar artefactos o pronunciación imperfecta en palabras poco frecuentes o nombres propios.
- Depende de espeak-ng para la fonemización; si se usa el port espyak, algunos fonemas difieren y la voz puede pronunciar mal ciertas palabras, según advierte la model card.
- No se dispone de información sobre sesgos de género, acento o etnia en la voz; al ser una voz masculina concreta, puede no representar adecuadamente otras variantes.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir audio ininteligible o incorrecto si la entrada fonémica es errónea.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright original del upstream (Rhasspy/piper-voices).
- El modelo está empaquetado para `phoonnx`, una librería en estado "pre" (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- No se especifican limitaciones de longitud de texto; textos muy largos pueden requerir segmentación manual para evitar degradación de la prosodia.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-piper_en_US-hfc_male-medium
- Upstream Piper voices: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/hfc_male/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
