# Phoonnx/vits-te_in-cmu_indic-low-epitran

## Resumen

vits-te_in-cmu_indic-low-epitran es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic 3. El modelo se distribuye empaquetado en formato ONNX por el proyecto phoonnx, una biblioteca de TTS en Python orientada a entornos OVOS (OpenVoiceOS). Su proposito es convertir texto en telugu (te-IN) en audio inteligible, con una calidad calificada como "low" por el propio autor del empaquetado, lo que indica un modelo compacto y ligero.

El modelo esta disenado para recibir fonemas en alfabeto IPA generados mediante Epitran (a traves de la libreria scriptconv), no texto plano directamente. Esta orientado a aplicaciones de asistencia por voz en entornos embebidos y de escritorio, donde el tamano reducido (repo de 0,1 GB) y la inferencia ONNX son prioritarios frente a la calidad de sintesis maxima.

Es relevante para desarrolladores que trabajen con OVOS o que necesiten un TTS offline para telugu con requisitos minimos de recursos, aunque su calidad y su cobertura idiomatica son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | telugu (te-IN) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Epitran en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multi-periodo para el entrenamiento. Permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. El modelo aqui presentado es la variante "low" de la voz cmu-indic para telugu, lo que sugiere una configuracion de menor capacidad que otras variantes de la misma familia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a TTS). El modelo original proviene del repositorio mimic3-voices de Mycroft AI, y phoonnx lo ha reempaquetado en ONNX para su uso con su libreria. La unica innovacion tecnica destacable en el empaquetado es el front-end de texto: se utiliza Epitran para convertir texto telugu a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz a partir de texto en telugu (te-IN), previa conversion a fonemas IPA.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Ejecucion offline en CPU mediante ONNX Runtime (no requiere GPU).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al telugu.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistente de voz offline en OVOS: el modelo se integra como plugin TTS y permite que un asistente domotico responda en telugu sin conexion a internet, gracias a su formato ONNX y su bajo consumo de recursos.
- Lectura de notificaciones y alertas en telugu: en sistemas embebidos o Raspberry Pi, el modelo puede sintetizar mensajes cortos del sistema con latencia baja y sin GPU.
- Accesibilidad para personas con discapacidad visual: lectura de texto en telugu en aplicaciones de escritorio, usando la API de phoonnx para generar WAV al vuelo.
- Pruebas de integracion en pipelines de CI: al ser un repo de 0,1 GB y ejecutarse en CPU, es adecuado para tests automatizados de sistemas de voz sin necesidad de infraestructura pesada.
- Prototipado de interfaces de voz para hablantes de telugu: permite validar flujos conversacionales antes de invertir en un modelo TTS de mayor calidad.
- Generacion de avisos pregrabados en aplicaciones de kiosco o punto de venta: sintesis bajo demanda de mensajes en telugu en entornos con recursos limitados.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en telugu a partir de texto, util para materiales didacticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU mediante ONNX Runtime.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo es muy ligero (repo de 0,1 GB).
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, ONNX Runtime.
- Latencia y throughput estimados: no disponibles; al ser un modelo "low" y ONNX, se espera latencia baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| vits-te_in-cmu_indic-low-epitran | VITS | telugu | ONNX | CC-BY-SA-4.0 | no aplica |
| Otras voces VITS de phoonnx (coleccion) | VITS | varios | ONNX | variable | no aplica |
| Voces Mimic 3 originales (Mycroft AI) | VITS | varios | varios | variable | no aplica |
| Piper TTS | VITS | varios | ONNX | MIT (segun proyecto) | no aplica |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de sintesis calificada como "low" por el propio autor del empaquetado; no apta para produccion con requisitos de calidad alta.
- El modelo solo acepta fonemas IPA generados por Epitran; no procesa texto plano directamente, lo que anade una dependencia (scriptconv[epitran]).
- Cobertura limitada a telugu (te-IN); no soporta otros idiomas ni cambio de voz.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario de entrenamiento o con grafias no estandar.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a atribuir y a compartir obras derivadas bajo la misma licencia; revisar implicaciones antes de integrar en productos propietarios.
- No hay informacion publica sobre sesgos del dataset de entrenamiento ni sobre el numero de hablantes utilizados.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requiere adaptar el pipeline ONNX manualmente.
- No dispone de benchmarks publicados que permitan evaluar su calidad objetivamente.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-te_in-cmu_indic-low-epitran
- Repositorio upstream (MycroftAI/mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/te_IN/cmu-indic_low
- phoonnx (libreria): https://github.com/TigreGotico/phoonnx
- scriptconv (front-end de texto): https://github.com/TigreGotico/scriptconv
- Coleccion VITS de phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
