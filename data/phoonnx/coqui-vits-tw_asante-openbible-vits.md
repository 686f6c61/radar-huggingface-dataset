# Phoonnx/coqui-vits-tw_asante-openbible-vits

## Resumen

El modelo `coqui-vits-tw_asante-openbible-vits` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de los modelos publicados en su release v0.6.2. Phoonnx lo ha empaquetado en formato ONNX para su uso con la librería `phoonnx`, una herramienta de inferencia TTS en Python que también se integra en el ecosistema OVOS (Open Voice OS). El modelo está entrenado para la variante lingüística tw-GH, correspondiente al idioma twi (akan) hablado en Ghana, y utiliza como corpus de entrenamiento el dataset OpenBible.

La relevancia de este modelo radica en su carácter especializado: cubre una lengua de bajos recursos (twi) para la que existen pocos sistemas TTS de calidad, y lo hace con un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) que puede desplegarse en entornos con recursos limitados. Al estar empaquetado en ONNX, la inferencia no depende del framework original de Coqui TTS, lo que simplifica su integración en producción.

El modelo forma parte de la colección de modelos VITS empaquetados por Phoonnx y se distribuye bajo licencia CC-BY-SA 4.0. Su entrada de texto es a nivel de caracteres (graphemes), gestionada por el fonemizador `GraphemePhonemizer` de la librería `scriptconv`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | twi de Ghana (tw-GH) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral. Este diseño permite generar audio de forma directa desde texto sin necesidad de un vocoder externo, con una calidad natural y una latencia relativamente baja. El modelo concreto fue entrenado por Coqui sobre el corpus OpenBible para la variante tw-GH, y posteriormente exportado a ONNX por Phoonnx para su distribución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de su origen en OpenBible, ni sobre si se aplicaron técnicas de RLHF o ajuste fino adicional. La entrada de texto se procesa a nivel de grafemas mediante `GraphemePhonemizer` de `scriptconv`, lo que implica que el modelo no requiere un diccionario fonético externo para el twi.

## Capacidades

- Síntesis de voz a partir de texto en twi de Ghana (tw-GH).
- Generación de audio WAV mediante la API `synthesize_wav` de `phoonnx`.
- Procesamiento de texto a nivel de grafemas, sin necesidad de fonemización manual.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución en formato ONNX, lo que permite despliegue sin el framework original de Coqui.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de los LLM; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para twi: el modelo puede integrarse en asistentes conversacionales que necesiten responder en twi, usando el plugin de OVOS o la API de `phoonnx` para generar respuestas habladas en tiempo real.
- Lectura de textos religiosos y documentos: dado que el corpus de entrenamiento es OpenBible, el modelo es adecuado para la lectura automatizada de pasajes bíblicos y textos similares en twi, con una pronunciación ajustada al dominio.
- Accesibilidad para hablantes de twi: permite convertir contenido escrito en audio para personas con discapacidad visual o dificultades de lectura, en una lengua con escasa cobertura TTS comercial.
- Localización de aplicaciones y contenidos: empresas o proyectos que desplieguen servicios en Ghana pueden generar locuciones en twi para interfaces, avisos o contenido educativo sin depender de grabaciones humanas.
- Investigación en lenguas de bajos recursos: sirve como línea base para experimentos de TTS en twi y para comparar con modelos multilingües de mayor tamaño.
- Prototipado rápido en entornos con pocos recursos: al ocupar aproximadamente 0,1 GB y ejecutarse en ONNX, puede desplegarse en dispositivos de gama baja o en contenedores ligeros para pruebas de concepto.
- Educación y aprendizaje de idiomas: puede emplearse para generar ejemplos de pronunciación en twi en aplicaciones de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB), el modelo es muy ligero y probablemente puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| coqui-vits-tw_asante-openbible-vits | VITS | tw-GH | CC-BY-SA 4.0 | ONNX | Hugging Face (Phoonnx) |
| Otros modelos VITS de Coqui (p. ej. en inglés) | VITS | varios | varía según modelo | Coqui TTS / ONNX | Coqui TTS releases |
| Modelos TTS multilingües (p. ej. MMS-TTS de Meta) | VITS / otros | más de 1000 | CC-BY-NC 4.0 (según variante) | PyTorch | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en twi de Ghana (tw-GH); no soporta otros idiomas ni variantes dialectales.
- Al estar entrenado sobre OpenBible, el dominio y el estilo del texto pueden estar sesgados hacia ese corpus, lo que puede afectar a la naturalidad en otros contextos.
- Riesgo de pronunciación incorrecta en palabras fuera del vocabulario o en nombres propios no vistos durante el entrenamiento.
- La licencia CC-BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es importante revisar las implicaciones para uso comercial.
- No se han publicado métricas objetivas de calidad (MOS, WER) en la información disponible.
- El modelo es TTS puro: no realiza comprensión semántica ni generación de texto.
- La integración depende de las librerías `phoonnx` y `scriptconv`, cuyo mantenimiento y compatibilidad futura no están garantizados.

## Enlaces

- [Hugging Face: Phoonnx/coqui-vits-tw_asante-openbible-vits](https://huggingface.co/Phoonnx/coqui-vits-tw_asante-openbible-vits)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Modelo original en Coqui TTS v0.6.2](https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--tw_asante--openbible--vits.zip)
