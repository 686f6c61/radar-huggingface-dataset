# Phoonnx/vits-pl_pl-m_ailabs-low-espeak

## Resumen

vits-pl_pl-m_ailabs-low-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su conjunto de voces Mimic 3 y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en polaco (pl-PL) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA.

El modelo resuelve el problema de la sintesis de voz offline en polaco dentro del ecosistema OVOS (Open Voice OS), permitiendo a asistentes y aplicaciones generar habla sin depender de servicios en la nube. Su empaquetado en ONNX y su integracion con phoonnx lo hacen adecuado para despliegues ligeros en dispositivos con recursos limitados.

La relevancia actual del modelo radica en su caracter abierto (licencia CC-BY-SA-4.0), su tamano reducido (repo de 0,1 GB) y su integracion con un stack completo de TTS open source (phoonnx, scriptconv, phoonnx.js). No obstante, se trata de un modelo de nicho con bajo numero de descargas (69) y sin datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | polaco (pl-PL) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera waveforms directamente a partir de fonemas, sin necesidad de un vocoder separado. La entrada de texto se procesa mediante espeak-ng, que convierte el texto en polaco a fonemas en alfabeto IPA.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens o las tecnicas de ajuste (RLHF/DPO no aplican a modelos TTS). La model card indica que el modelo proviene del repositorio mimic3-voices de Mycroft AI, en la ruta voices/pl_PL/m-ailabs_low, lo que sugiere que se entreno sobre el corpus AILabs (Polish) con una configuracion de baja calidad (low). No se detalla la composicion del dataset ni el proceso de entrenamiento.

## Capacidades

- Sintesis de voz (text-to-speech) en polaco (pl-PL) a partir de texto.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que requiere la instalacion de espeak-ng o del extra espeak de phoonnx.
- Generacion de audio en formato WAV mediante la API de phoonnx (voice.synthesize_wav).
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni modos de razonamiento (es un modelo TTS puro).
- Capacidad multilingue limitada exclusivamente al polaco.

## Casos de uso

- Asistentes de voz offline en polaco: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx, permitiendo generar respuestas habladas en dispositivos sin conexion a internet, gracias a su formato ONNX ligero.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: se puede invocar la API de phoonnx para sintetizar mensajes cortos en polaco con baja latencia en CPU.
- Accesibilidad para personas con discapacidad visual: el modelo puede leer texto de pantalla o documentos en polaco, integrándose en lectores de pantalla mediante la libreria phoonnx.
- Sistemas de megafonia y anuncios automatizados: sintesis de avisos en polaco para estaciones, aeropuertos o comercios, con la ventaja de ser un modelo local y de licencia abierta.
- Prototipado rapido de interfaces de voz: desarrolladores que necesiten un TTS en polaco para pruebas de concepto pueden usar el modelo con phoonnx sin coste de API ni dependencia de la nube.
- Educacion y aprendizaje de idiomas: generacion de audio en polaco para materiales didacticos o aplicaciones de pronunciacion, aunque la calidad "low" del modelo puede limitar su uso en contextos que requieran alta fidelidad.
- Integracion en pipelines de CI/CD para pruebas de audio: el modelo puede generar audios de referencia en pruebas automatizadas de sistemas de voz, gracias a su formato ONNX y su bajo peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,1 GB, por lo que se espera un consumo de memoria muy bajo (inferencia en CPU viable).
- GPU recomendadas: no se especifican; al ser un modelo VITS pequeno en ONNX, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer puede ejecutarlo, aunque no es necesario.
- Opciones de despliegue: phoonnx (Python), OVOS con ovos-tts-plugin-phoonnx, phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-pl_pl-m_ailabs-low-espeak | VITS | pl-PL | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces Mimic 3 (Mycroft AI) | VITS | Multiples | Varía (CC-BY-SA-4.0 en general) | ONNX | GitHub MycroftAI/mimic3-voices |
| Modelos TTS de Coqui (p. ej. VITS) | VITS | Multiples | MPL-2.0 / CPML | Varios | Coqui (archivado) |
| Piper TTS | VITS | Multiples | MIT (segun modelo) | ONNX | GitHub rhasspy/piper |

No se dispone de datos de rendimiento comparativo (benchmarks) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con solo 69 descargas y 0 likes, lo que implica poca validacion por parte de la comunidad.
- Calidad "low" segun la ruta del modelo (m-ailabs_low), lo que puede afectar a la naturalidad y claridad del audio.
- Dependencia de espeak-ng: si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo soporta polaco (pl-PL); no es multilingue.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar implicaciones para productos propietarios.
- Riesgo de alucinacion no aplica en el sentido de texto, pero puede generar pronunciaciones incorrectas o artefactos de audio en palabras fuera del vocabulario entrenado.
- No hay informacion sobre sesgos en el dataset de entrenamiento (AILabs), que podria no representar toda la diversidad dialectal del polaco.
- No se han publicado benchmarks ni metricas objetivas (MOS, WER) en la informacion disponible.
- El modelo esta empaquetado para phoonnx; su uso fuera de ese ecosistema requiere conversion o adaptacion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-m_ailabs-low-espeak
- Repositorio upstream (MycroftAI/mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/pl_PL/m-ailabs_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
