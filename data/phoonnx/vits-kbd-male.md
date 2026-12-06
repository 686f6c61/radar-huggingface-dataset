# Phoonnx/vits-kbd-male

## Resumen

vits-kbd-male es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con su librería de TTS. El modelo original fue entrenado por el usuario anzorq bajo el identificador `anzorq/kbd-vits-tts-male`, y Phoonnx lo redistribuye como un paquete listo para ejecutar dentro de su ecosistema, incluyendo integración con el asistente de voz OVOS.

El modelo está especializado en el idioma cabardiano (código ISO `kbd`), una lengua caucásica noroccidental hablada principalmente en Rusia y Turquía, y produce una voz masculina. Su entrada de texto es a nivel de grafemas: el front-end convierte los caracteres del texto directamente en la secuencia de entrada del modelo mediante el fonemizador `GraphemePhonemizer` de la librería scriptconv, sin pasar por un diccionario fonético específico.

Es relevante para desarrolladores que necesitan TTS en lenguas de bajos recursos: el modelo es pequeño (repo de 0,1 GB), se distribuye con licencia MIT y puede desplegarse en entornos con recursos limitados o embebidos gracias a su formato ONNX y a su integración como plugin de OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | cabardiano (`kbd`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (caracteres) mediante `GraphemePhonemizer` de scriptconv |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y plugin OVOS) |
| Autor del modelo original | anzorq |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y de coincidencia temporal. El resultado es un modelo que genera formas de onda directamente a partir de la secuencia de texto, sin necesidad de un vocoder separado.

En este caso, el modelo opera sobre grafemas del cabardiano en lugar de fonemas: el texto se normaliza y se convierte en la entrada del modelo mediante `GraphemePhonemizer`, incluido en scriptconv. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o ajuste fino adicional; la model card no detalla el proceso de entrenamiento del modelo original de anzorq. El empaquetado de Phoonnx se limita a la exportación a ONNX y a la integración con su pipeline de inferencia.

## Capacidades

- Síntesis de voz a partir de texto en cabardiano (`kbd`), con voz masculina.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Entrada basada en grafemas: no requiere diccionario fonético específico del idioma.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable mediante `mycroft.conf`.
- Ejecución sobre runtime ONNX, lo que permite desplegarlo en CPU y en entornos con recursos limitados.
- No soporta tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en cabardiano: el modelo puede integrarse en OVOS como motor TTS para responder oralmente a los usuarios en su lengua materna, seleccionándolo como voz en la configuración del asistente.
- Lectura de contenido textual en aplicaciones de accesibilidad: convierte artículos, noticias o documentos en audio para hablantes de cabardiano con discapacidad visual o dificultades de lectura.
- Sistemas de anuncios y avisos automatizados: generación de mensajes de voz dinámicos en cabardiano para transporte público, aeropuertos o servicios públicos en regiones donde se habla la lengua.
- Preservación lingüística y divulgación: producción de material audio en cabardiano para proyectos de documentación y enseñanza de lenguas minoritarias, aprovechando la licencia MIT para su redistribución.
- Prototipado de aplicaciones de voz de bajo coste: al ser un modelo pequeño en ONNX, puede ejecutarse en dispositivos embebidos o servidores modestos para validar productos de voz antes de invertir en modelos mayores.
- Integración en pipelines de generación de contenido multimedia: síntesis por lotes de narraciones en cabardiano para vídeos, podcasts o audiolibros, usando la API de Python de phoonnx dentro de un script de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; al ser un modelo VITS pequeño en ONNX, cualquier GPU con unos pocos GB de memoria es suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 20xx en adelante) e incluso en hardware integrado.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y runtime ONNX estándar (ONNX Runtime). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-kbd-male (este modelo) | VITS | cabardiano (`kbd`) | MIT | ONNX | Hugging Face, phoonnx, OVOS |
| anzorq/kbd-vits-tts-male | VITS | cabardiano (`kbd`) | MIT | no disponible | Hugging Face (modelo upstream) |
| Otros modelos VITS empaquetados por Phoonnx | VITS | varios idiomas | según modelo | ONNX | colección VITS de Phoonnx en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un único idioma (cabardiano); no es multilingüe y no debe esperarse calidad en otras lenguas.
- La entrada es a nivel de grafemas, sin fonemización específica del idioma; esto puede afectar a la pronunciación de palabras irregulares o préstamos léxicos.
- Solo se ofrece una voz masculina; no hay variantes de voz en este paquete.
- No se han publicado métricas objetivas (MOS, WER, latencia) ni detalles del corpus de entrenamiento, por lo que la calidad real debe validarse empíricamente antes de usarlo en producción.
- Riesgo de artefactos o pronunciaciones incorrectas en texto fuera del dominio de entrenamiento, algo habitual en modelos TTS de bajos recursos.
- La licencia MIT permite uso comercial y redistribución, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo upstream por posibles derechos sobre las grabaciones originales.
- El modelo depende del ecosistema phoonnx y scriptconv para el preprocesado de texto; cambios en esas librerías pueden afectar a la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-kbd-male
- Modelo upstream: https://huggingface.co/anzorq/kbd-vits-tts-male
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
