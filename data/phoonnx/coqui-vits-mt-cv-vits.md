# Phoonnx/coqui-vits-mt-cv-vits

## Resumen

coqui-vits-mt-cv-vits es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de su release v0.8.0 de Coqui TTS y empaquetado en formato ONNX por Phoonnx para su librería homónima de TTS. El modelo está entrenado específicamente para maltés (código `mt-MT`) usando el corpus Common Voice, y su entrada de texto se basa en grafemas, no en fonemas, lo que simplifica el pipeline de inferencia al eliminar la necesidad de un fonemizador específico del idioma.

El modelo resuelve el problema de la síntesis de voz en maltés, un idioma de bajos recursos con escasa cobertura en sistemas TTS comerciales. Su empaquetado para phoonnx y su integración con OVOS lo hacen directamente desplegable en asistentes de voz open source, y su tamaño de repositorio de aproximadamente 0,1 GB lo sitúa en el rango de modelos ligeros aptos para CPU y dispositivos de borde.

Es relevante ahora porque cubre un hueco de idioma poco atendido dentro del ecosistema open source de TTS, y porque el formato ONNX y la licencia BSD-3-Clause permiten su uso comercial sin las restricciones habituales de otros modelos de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | maltés (`mt-MT`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (GraphemePhonemizer de scriptconv) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python y plugin OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador de audio basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral. Este enfoque permite generar audio de forma directa desde texto sin etapas intermedias de alineamiento explícito, usando alineamiento monotónico aprendido (MAS) durante el entrenamiento. El modelo concreto fue entrenado por Coqui sobre el corpus Common Voice en maltés, según se desprende de la nomenclatura `mt-cv-vits` y de la tabla de licencias de la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o ajuste fino posteriores. La entrada de texto se resuelve mediante grafemas directos a través de `GraphemePhonemizer` de scriptconv, lo que evita la dependencia de un lexicón fonético específico del maltés. El empaquetado en ONNX realizado por Phoonnx permite ejecución sin el stack original de PyTorch/Coqui TTS.

## Capacidades

- Síntesis de voz en maltés (`mt-MT`) a partir de texto plano.
- Entrada basada en grafemas: acepta texto escrito directamente sin transcripción fonética manual.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración con asistentes de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en formato ONNX, lo que facilita despliegue en entornos sin GPU y en dispositivos de borde.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente TTS.
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz en maltés: integración en OVOS mediante `ovos-tts-plugin-phoonnx` para dotar de voz a un asistente doméstico open source en maltés, aprovechando que el modelo se carga como voz `coqui/mt-cv-vits` en la configuración de Mycroft.
- Lectura de contenido web en maltés: conversión de artículos, noticias o documentación a audio para accesibilidad o consumo en movilidad, usando la API de phoonnx para generar WAV por frase.
- Señalización y anuncios automatizados: generación de avisos de voz en maltés para transporte público, aeropuertos o comercios, donde el tamaño reducido del modelo permite desplegarlo en hardware embebido.
- Aplicaciones educativas de aprendizaje de maltés: síntesis de frases y vocabulario para herramientas de aprendizaje de idiomas, con pronunciación generada a partir de grafemas.
- Prototipado de interfaces de voz: al ser un modelo ligero (~0,1 GB) y con licencia BSD-3-Clause, sirve para validar productos de voz en maltés antes de invertir en modelos propietarios.
- Localización de contenidos multimedia: doblaje o generación de pistas de audio en maltés para vídeos y presentaciones dentro de pipelines automatizados que llamen a phoonnx.
- Investigación en TTS de bajos recursos: como referencia reproducible para comparar técnicas de síntesis en idiomas con pocos datos, dado que el modelo original y el empaquetado ONNX están disponibles públicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (~0,1 GB) se espera un consumo de memoria muy bajo, compatible con CPU.
- GPU recomendadas: no se especifican; el formato ONNX permite ejecución en CPU y en GPU de gama baja sin requisitos documentados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; el formato ONNX permite usar runtimes ONNX genéricos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| coqui-vits-mt-cv-vits | Maltés (`mt-MT`) | VITS | ~0,1 GB | BSD-3-Clause | ONNX |
| Otros modelos VITS de Coqui (p. ej. `en-cv-vits`) | Inglés y otros | VITS | variable | BSD-3-Clause | ONNX / PyTorch |
| Modelos TTS multilingües propietarios | Multilingüe | variable | no disponible | Propietaria | API |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma: maltés (`mt-MT`); no se debe esperar calidad en otras lenguas.
- Entrada por grafemas: la calidad de pronunciación depende de la correspondencia grafema-fonema del maltés y puede degradarse con palabras extranjeras, siglas o números no normalizados.
- No hay información pública sobre sesgos del corpus Common Voice en maltés ni sobre el equilibrio de voces (género, edad, acento) del dataset de entrenamiento.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar artefactos o pronunciaciones incorrectas en textos fuera de distribución.
- No se documentan límites de longitud de entrada; se recomienda sintetizar por frases.
- Licencia BSD-3-Clause: permite uso comercial y modificación con atribución, pero conviene revisar las condiciones del corpus Common Voice subyacente para usos concretos.
- El modelo depende de la librería phoonnx y de scriptconv para el front-end de texto; cambios en estas dependencias pueden afectar a la reproducibilidad.
- No apto para tareas de razonamiento, generación de texto, código ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-mt-cv-vits
- Modelo original de Coqui (release v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--mt--cv--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS empaquetada para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
