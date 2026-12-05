# Phoonnx/vits-ne_np-ne_google-low-espeak

## Resumen

vits-ne_np-ne_google-low-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado por Phoonnx en formato ONNX para su biblioteca de TTS homónima. El modelo convierte texto en nepalí (locale ne-NP) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. No es un modelo de lenguaje generativo: es un sintetizador acústico neuronal de dominio específico.

Su relevancia es práctica y acotada: proporciona una voz nepalí de calidad "low" (ligera) que puede ejecutarse localmente dentro del ecosistema OVOS/Mycroft, con un repositorio de apenas 0,1 GB y licencia CC-BY-SA-4.0. Es útil para quien necesite TTS offline en nepalí sin depender de servicios en la nube, integrable mediante Python o en el navegador a través de phoonnx.js.

El modelo no dispone de parámetros de lenguaje natural ni de contexto textual: su "entrada" son fonemas, no tokens de texto libre. La ficha siguiente refleja únicamente los datos disponibles en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (síntesis acústica neuronal end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por fonemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | nepalí (ne-NP) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial para entrenamiento. Genera waveform directamente a partir de fonemas, sin necesidad de un vocoder externo separado en tiempo de inferencia. En este caso el modelo procede de la voz `ne_NP/ne-google_low` del repositorio mimic3-voices de Mycroft AI, lo que sugiere que fue entrenado o adaptado a partir de datos de voz de Google para nepalí en una variante ligera ("low").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables en TTS). El empaquetado de Phoonnx convierte los pesos a ONNX para su ejecución con la librería phoonnx, y el front-end de texto delega en scriptconv (`EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`) para normalizar y fonemizar la entrada. Un detalle técnico relevante: los fonemas deben provenir de espeak-ng; si se usa el port espyak, algunos fonemas difieren y pueden producir palabras mal pronunciadas.

## Capacidades

- Síntesis de voz (text-to-speech) en nepalí (ne-NP) a partir de texto.
- Fonemización mediante espeak-ng en alfabeto IPA.
- Generación directa de waveform en formato WAV mediante `synthesize_wav`.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un sintetizador acústico.

## Casos de uso

- Asistentes de voz offline en nepalí: el modelo permite dotar a un asistente OVOS/Mycroft de una voz local sin conexión, seleccionándolo en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`; su tamaño de 0,1 GB lo hace adecuado para dispositivos con recursos limitados.
- Lectura de contenido en nepalí en aplicaciones web: mediante phoonnx.js se puede sintetizar texto en el navegador sin backend, útil para portales de noticias o documentación en nepalí.
- Accesibilidad para hablantes de nepalí: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad donde no hay servicios TTS en la nube disponibles para ese idioma.
- Sistemas de anuncios y avisos automatizados: generación de mensajes hablados pregrabados o dinámicos en nepalí para transporte, salud o administración pública, ejecutando el modelo localmente.
- Prototipado de aplicaciones de voz en investigación: al ser un modelo ligero y de licencia abierta, sirve como línea base para experimentos de TTS en nepalí o para comparar con otras voces VITS del catálogo de Phoonnx.
- Integración en pipelines de Python: mediante `TTSModelManager` se puede cargar la voz y sintetizar a WAV dentro de scripts de procesamiento por lotes, por ejemplo para generar audiolibros o material educativo en nepalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) es previsible que quepa en GPU de gama baja, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo, aunque no se especifica en la model card.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador; requiere espeak-ng instalado (o el extra `phoonnx[espeak]`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano repo | Licencia | Formato |
|---|---|---|---|---|---|
| vits-ne_np-ne_google-low-espeak | VITS | ne-NP | 0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS del catálogo Phoonnx | VITS | variable | variable | variable | ONNX |
| Voces Mimic3 originales (Mycroft AI) | VITS | variable | variable | variable | varios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros estructurales y de licencia.

## Limitaciones y advertencias

- Calidad "low": la variante `ne-google_low` está pensada para ser ligera, no para máxima fidelidad de voz.
- Dependencia estricta de espeak-ng: usar espyak puede provocar pronunciaciones incorrectas porque algunos fonemas difieren.
- Cobertura lingüística única: solo nepalí (ne-NP); no soporta otros idiomas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- Sin datos de sesgos, alucinación (no aplica en el sentido de LLM) ni robustez ante texto ruidoso; no se documentan en la model card.
- Repositorio con pocas descargas (123) y ningún "like": ecosistema pequeño, soporte comunitario limitado.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-ne_np-ne_google-low-espeak
- Upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/ne_NP/ne-google_low
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
