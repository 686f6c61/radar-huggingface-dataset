# Phoonnx/vits-mimic3_it_IT_riccardo-fasol_low

## Resumen

El modelo `vits-mimic3_it_IT_riccardo-fasol_low` es un sistema de síntesis de voz (text-to-speech) de tipo VITS, desarrollado originalmente por Mycroft AI como parte de su colección de voces para Mimic 3 y empaquetado por Phoonnx para su librería ONNX de TTS. Concretamente, se trata de una voz en italiano (it-IT) de calidad "low", pensada para inferencia ligera y despliegue en entornos con recursos limitados, como asistentes de voz embebidos o sistemas domésticos.

El modelo resuelve el problema de convertir texto en italiano a audio inteligible con un coste computacional bajo, lo que lo hace adecuado para dispositivos de gama baja y aplicaciones de asistencia por voz en tiempo real. Su empaquetado en formato ONNX y su integración con la librería phoonnx (y el plugin `ovos-tts-plugin-phoonnx` para OVOS) facilitan su uso tanto en Python como en el stack de asistentes de código abierto de OVOS.

Es relevante ahora porque forma parte del ecosistema de voces de código abierto para asistentes de voz, un área donde las alternativas comerciales dominan y donde la disponibilidad de voces italianas ligeras y con licencia abierta sigue siendo limitada. El tamaño del repositorio (0,1 GB) y su naturaleza ONNX lo convierten en una opción práctica para despliegues en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el modelo se distribuye ya optimizado) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. Este enfoque permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue.

El modelo es una voz de calidad "low" de la colección Mimic 3 de Mycroft AI, lo que implica un compromiso entre calidad de audio y eficiencia computacional. La entrada de texto se procesa mediante fonemas gruut en alfabeto IPA, gestionados por la librería scriptconv a través del fonemizador `GruutPhonemizer`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Síntesis de voz a partir de texto en italiano (it-IT) con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante gruut, lo que mejora la pronunciación en italiano.
- Inferencia en CPU gracias al formato ONNX, sin necesidad de GPU.
- Integración con la librería phoonnx para Python y con el plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Gestión de voces mediante `TTSModelManager`, incluyendo carga y fusión de voces por defecto.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS puro).
- No dispone de modo "thinking", visión ni audio de entrada; solo genera audio a partir de texto.

## Casos de uso

- Asistentes de voz domésticos: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, el modelo puede leer respuestas del asistente en italiano con baja latencia en dispositivos de gama baja.
- Lectura de notificaciones y alertas: en sistemas embebidos o Raspberry Pi, la voz ligera permite anunciar eventos del sistema sin consumir recursos excesivos.
- Accesibilidad para personas con discapacidad visual: conversión de texto en pantalla a voz italiana en aplicaciones de escritorio o móviles con recursos limitados.
- Audioguías y kioscos interactivos: generación de locuciones pregrabadas o dinámicas en italiano para terminales de información con hardware modesto.
- Prototipado rápido de aplicaciones TTS: gracias a la instalación vía `pip install --pre phoonnx "scriptconv[gruut]"`, se puede integrar en pocas líneas de Python para pruebas de concepto.
- Sistemas de megafonía automatizada: anuncios en italiano en entornos como estaciones, aeropuertos o comercios, donde la calidad "low" es suficiente y el coste por inferencia es mínimo.
- Desarrollo de skills para asistentes de voz: los desarrolladores de OVOS pueden usar esta voz como alternativa italiana sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecutarse en CPU mediante ONNX.
- GPU recomendadas: no necesarias; el modelo funciona en CPU. Cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada (Raspberry Pi, mini-PC, etc.).
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser una voz "low" y un modelo de 0,1 GB, se espera una latencia baja en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| vits-mimic3_it_IT_riccardo-fasol_low | VITS | it-IT | low | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 (it_IT) | VITS | it-IT | variable | CC-BY-SA-4.0 | ONNX |
| Piper (voces it_IT) | VITS | it-IT | variable | MIT / otras | ONNX |
| Coqui TTS (voces it) | VITS / otros | it | variable | MPL-2.0 / otras | varios |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Calidad de audio "low": adecuada para aplicaciones de asistente y notificaciones, pero no para locución profesional o doblaje.
- Solo soporta italiano (it-IT); no es multilingüe.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el hablante original (Riccardo Fasol), lo que puede influir en la naturalidad y en la representatividad de la voz.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir pronunciaciones incorrectas ante texto no normalizado o fuera del dominio de entrenamiento.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es importante revisar las implicaciones para uso comercial y para la distribución de audio generado.
- El modelo depende de la librería phoonnx y de scriptconv con el extra `gruut`, lo que añade dependencias al despliegue.
- No se dispone de información sobre el rendimiento en textos largos ni sobre la estabilidad de la prosodia en frases complejas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_it_IT_riccardo-fasol_low
- Repositorio upstream (MycroftAI/mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/it_IT/riccardo-fasol_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
