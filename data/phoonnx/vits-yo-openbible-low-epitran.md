# Phoonnx/vits-yo-openbible-low-epitran

## Resumen

vits-yo-openbible-low-epitran es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo está especializado exclusivamente en yoruba (código ISO `yo`), una lengua nigero-congolesa hablada principalmente en el suroeste de Nigeria y Benín, y toma como entrada texto convertido a fonemas IPA mediante el fonemizador Epitran.

El modelo resuelve el problema de la síntesis de voz en yoruba, un idioma con escasa representación en el ecosistema TTS open source. Su empaquetado en ONNX y su integración con phoonnx y OVOS lo hacen directamente desplegable en asistentes de voz y pipelines de generación de audio sin necesidad de infraestructura de entrenamiento. Con un tamaño de repositorio de 0,1 GB, es un modelo ligero orientado a inferencia en CPU o GPU modesta.

La relevancia actual radica en su carácter de recurso lingüístico de bajos recursos: permite generar voz sintética en yoruba dentro de aplicaciones de accesibilidad, educación o asistentes conversacionales, con una licencia CC-BY-SA-4.0 que facilita su reutilización con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Epitran en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. Este diseño permite generar audio de forma directa desde texto sin necesidad de un modelo acústico separado ni de un vocoder externo, lo que simplifica el despliegue.

El modelo original fue entrenado por Mycroft AI para el voice pack `openbible_low` del proyecto mimic3-voices, orientado a la lectura de texto bíblico en yoruba. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino posteriores. La innovación principal del empaquetado de Phoonnx es la conversión a ONNX y la integración del front-end de texto mediante scriptconv y el fonemizador Epitran, que normaliza el texto y lo transforma a fonemas IPA antes de la inferencia.

## Capacidades

- Síntesis de voz (text-to-speech) en yoruba a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante Epitran como paso previo a la síntesis.
- Generación de audio en formato WAV a través de la API de phoonnx.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python con la librería phoonnx y pesos ONNX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multimodales más allá del audio de salida.
- Monolingüe: únicamente yoruba.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido textual en yoruba, permitiendo que hablantes de esta lengua accedan a información escrita mediante audio sintetizado.
- Asistentes de voz en OVOS: integrado mediante `ovos-tts-plugin-phoonnx`, permite dotar de voz en yoruba a asistentes domésticos open source basados en Mycroft/OVOS.
- Educación y alfabetización: generación de material audioeducativo en yoruba para escuelas o aplicaciones de aprendizaje de la lengua, con pronunciación fonética controlada vía Epitran.
- Lectura de textos religiosos y literarios: el voice pack original `openbible_low` está orientado a la lectura de la Biblia en yoruba, por lo que encaja en aplicaciones de lectura devocional o de textos largos.
- Localización de contenidos digitales: conversión de artículos, noticias o documentación escrita en yoruba a audio para distribución en pódcast o plataformas de audio.
- Investigación en lingüística computacional: recurso de referencia para experimentos de TTS en lenguas de bajos recursos, evaluación de fonemizadores Epitran o comparación de arquitecturas VITS.
- Prototipado de interfaces de voz: al ser un modelo ligero (0,1 GB) en ONNX, permite iterar rápidamente en demos y pruebas de concepto sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) se estima un consumo de memoria muy reducido, apto para CPU.
- GPU recomendadas: no se especifican; un modelo VITS de este tamaño puede ejecutarse en CPU y en GPUs consumer modestas (por ejemplo, GTX 1650 o superiores), aunque no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución ONNX Runtime subyacente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| vits-yo-openbible-low-epitran | yoruba | VITS | ONNX | CC-BY-SA-4.0 | fonemas Epitran (IPA) |
| Otros voice packs mimic3-voices | varios | VITS | ONNX | variable (CC-BY-SA-4.0 en el upstream) | texto/fonemas según voice pack |
| Modelos TTS multilingües genéricos (por ejemplo, Coqui TTS) | multilingüe | VITS / otros | varios | variable | texto directo |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación se limita a características estructurales.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza yoruba; no admite otros idiomas ni cambio de voz.
- Entrada restringida: requiere texto en yoruba convertido a fonemas IPA mediante Epitran; texto mal normalizado o con caracteres no soportados puede producir síntesis incorrecta.
- Calidad y naturalidad: al ser un voice pack de tipo `low`, la calidad de audio puede ser limitada en comparación con modelos TTS modernos de mayor tamaño.
- Sesgos: no se documentan sesgos específicos, pero el corpus de entrenamiento (texto bíblico) puede condicionar el estilo y el registro de la voz generada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir pronunciaciones erróneas en palabras fuera del dominio de entrenamiento.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribución y compartir igual; para uso comercial es necesario revisar las condiciones y mantener la misma licencia en obras derivadas.
- Sin datos de benchmarks ni de rendimiento publicados, lo que dificulta evaluar su calidad objetiva frente a alternativas.
- Dependencia de la librería phoonnx (en estado pre-release, `pip install --pre phoonnx`) y del extra `scriptconv[epitran]`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-yo-openbible-low-epitran
- Repositorio upstream (MycroftAI mimic3-voices, voice yo/openbible_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/yo/openbible_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
