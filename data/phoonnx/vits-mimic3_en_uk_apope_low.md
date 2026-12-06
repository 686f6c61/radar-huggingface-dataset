# Phoonnx/vits-mimic3_en_UK_apope_low

## Resumen

`Phoonnx/vits-mimic3_en_UK_apope_low` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con su librería homónima. El modelo original procede del proyecto Mycroft AI, concretamente de la colección de voces `mimic3-voices`, y corresponde a la voz `en_UK/apope_low`, una voz femenina en inglés británico de calidad baja (low). El autor del empaquetado es Phoonnx, mientras que el modelo subyacente fue entrenado por Mycroft AI.

El modelo resuelve la conversión de texto a audio en inglés británico mediante fonemas IPA generados por el fonemizador gruut. Su relevancia radica en que está pensado para entornos de asistente de voz ligeros (OVOS, Mycroft), donde el tamaño reducido y el formato ONNX permiten inferencia en CPU sin dependencias pesadas de GPU. El repositorio ocupa apenas 0,1 GB, lo que lo hace adecuado para dispositivos de recursos limitados.

La ficha se basa exclusivamente en la información pública disponible en Hugging Face y en la model card del autor; no se han publicado detalles sobre el número exacto de parámetros, la composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-GB (inglés británico) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Descargas | 97 |
| Fecha de creacion | 2026-11-14 |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador de audio basado en flujos normalizadores y un discriminador adversarial multiperiodo. El modelo genera audio directamente a partir de fonemas, sin necesidad de un vocoder externo. La variante `low` indica una configuracion reducida en tamano y calidad, pensada para entornos con recursos limitados.

El modelo original fue entrenado por Mycroft AI dentro del proyecto mimic3-voices y posteriormente empaquetado por Phoonnx como un artefacto ONNX para su libreria `phoonnx`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no habituales en TTS). La entrada de texto se procesa mediante el fonemizador gruut, que convierte el texto en fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz a partir de texto en inglés británico (en-GB).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Conversion de texto a fonemas IPA mediante gruut como front-end.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en CPU gracias al formato ONNX y al tamano reducido del modelo.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- No dispone de modo thinking ni capacidades multilingues mas alla del inglés británico.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en OVOS o Mycroft para sintetizar respuestas habladas en inglés británico en dispositivos de bajos recursos, gracias a su tamano de 0,1 GB y su formato ONNX.
- Lectura de notificaciones y alertas: adecuado para convertir mensajes cortos en audio en sistemas domoticos o de monitorizacion, donde la latencia y el consumo de CPU son criticos.
- Prototipado rapido de interfaces de voz: permite validar flujos de TTS en Python con pocas lineas de codigo usando `TTSModelManager` y la voz `mimic3/en_UK/apope_low`.
- Sistemas de accesibilidad: sintesis de texto a voz para lectura de contenido en aplicaciones de asistencia, con la ventaja de no requerir GPU.
- Pruebas de integracion en pipelines de CI: al ser un modelo pequeno y deterministico, puede usarse para tests automatizados de sintesis de audio sin coste de infraestructura elevado.
- Educacion y demos: ejemplo didactico de uso de VITS con fonemizacion gruut y empaquetado ONNX para quienes aprenden sobre TTS de extremo a extremo.
- Sustitucion de voces en entornos con licencia compatible: al ser CC-BY-SA-4.0, puede reutilizarse en proyectos que acepten compartir bajo la misma licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo es ONNX y de 0,1 GB, por lo que cabe en memoria RAM convencional.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime (por ejemplo, RTX 4090, A100) serviria, pero no es necesario.
- Cabe en GPU consumer: si, aunque su diseno esta orientado a CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/vits-mimic3_en_UK_apope_low | VITS | en-GB | 0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces mimic3 (p. ej. en_US) | VITS | en-US | variable | CC-BY-SA-4.0 | ONNX |
| Piper TTS (voces en_GB) | VITS | en-GB | variable | MIT / otras | ONNX |
| Coqui TTS (modelos VITS) | VITS | multi | variable | MPL-2.0 / otras | PyTorch |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas.

## Limitaciones y advertencias

- La licencia CC-BY-SA-4.0 exige compartir las obras derivadas bajo la misma licencia y atribuir al autor; puede no ser adecuada para productos comerciales cerrados.
- Es un modelo exclusivamente en inglés británico; no soporta otros idiomas ni acentos.
- La variante `low` implica menor calidad de audio y posiblemente artefactos en comparacion con variantes de mayor tamano.
- Al ser un modelo TTS, no genera texto ni razona; no es aplicable a tareas de lenguaje.
- No se dispone de informacion sobre sesgos en la voz generada (genero, edad, acento) mas alla de la etiqueta `apope_low`.
- Riesgo de alucinacion no aplica en el sentido de texto, pero puede producir pronunciaciones incorrectas ante texto no normalizado o fuera del dominio de entrenamiento.
- No hay datos publicados sobre el dataset de entrenamiento, lo que limita la evaluacion de sesgos y cobertura.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requiere conversion o carga manual del ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_en_UK_apope_low
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_UK/apope_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
