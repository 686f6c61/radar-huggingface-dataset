# Phoonnx/coqui-vits-hr-cv-vits

## Resumen

Phoonnx/coqui-vits-hr-cv-vits es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de su toolkit TTS y empaquetado posteriormente por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en croata (hr-HR) en audio inteligible y se distribuye como un artefacto ligero de aproximadamente 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

El modelo esta entrenado sobre el corpus Common Voice en croata, lo que lo hace adecuado para aplicaciones de lectura en voz alta, asistentes de voz y sistemas embebidos que requieran sintesis en ese idioma. Su licencia BSD-3-Clause permite uso comercial sin restricciones significativas, y su integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx` lo posiciona como una opcion practica para asistentes de voz de codigo abierto.

La relevancia actual del modelo radica en su caracter ligero y su empaquetado ONNX, que permite ejecucion en CPU sin necesidad de GPU, algo poco habitual en modelos TTS de calidad razonable. No obstante, la informacion publica es escasa: no se detallan hiperparametros, tamano exacto de parametros ni resultados de benchmarks, lo que limita una evaluacion cuantitativa rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos empaquetados en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | croata (hr-HR) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multi-periodo. El modelo genera directamente la forma de onda a partir de la secuencia de entrada sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. En este caso, la entrada de texto se procesa mediante un `GraphemePhonemizer` de la libreria scriptconv, es decir, el modelo opera directamente sobre grafemas del croata sin conversion fonetica intermedia.

El entrenamiento se realizo sobre el corpus Common Voice en croata, segun indica la model card. No se especifican el numero de horas de audio, el numero de tokens de texto, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en TTS). Tampoco se detallan innovaciones tecnicas adicionales mas alla de las propias de VITS. La version distribuida por Phoonnx es una conversion del checkpoint original de Coqui TTS v0.8.0 a ONNX, sin reentrenamiento indicado.

## Capacidades

- Sintesis de voz a partir de texto en croata (hr-HR) con salida en formato WAV.
- Procesamiento de entrada a nivel de grafemas (sin fonemizacion previa) mediante scriptconv.
- Ejecucion en CPU gracias al formato ONNX, sin requerir GPU.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Carga y gestion de voces a traves de `TTSModelManager` de phoonnx.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al croata.

## Casos de uso

- Lectura en voz alta de articulos y documentos en croata: el modelo sintetiza texto plano a WAV con una latencia baja al ejecutarse en CPU, adecuado para pipelines de accesibilidad que convierten boletines o noticias a audio.
- Asistentes de voz para el hogar en OVOS: mediante `ovos-tts-plugin-phoonnx`, se puede configurar como voz por defecto en `mycroft.conf` para respuestas habladas en croata en dispositivos de domotica.
- Sistemas de navegacion o anuncios por voz en croata: al ser un modelo ligero (0,1 GB), puede desplegarse en dispositivos embebidos o Raspberry Pi para generar indicaciones habladas sin conexion.
- Generacion de audiolibros o podcasts automatizados: la sintesis por grafemas permite procesar textos largos por fragmentos y concatenar los WAV resultantes en un pipeline de postproduccion.
- Pruebas de integracion continua en aplicaciones TTS: el formato ONNX y la libreria phoonnx permiten incluir el modelo en tests automatizados de sintesis sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales en croata: investigadores pueden evaluar la calidad de la sintesis VITS sobre Common Voice antes de invertir en modelos comerciales o de mayor tamano.
- Educacion y aprendizaje de idiomas: generacion de ejemplos de pronunciacion en croata a partir de listas de vocabulario o frases, con la ventaja de funcionar localmente y sin coste por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta empaquetado en ONNX y disenado para ejecucion en CPU. El repo ocupa 0,1 GB, por lo que la memoria RAM necesaria es del orden de unos pocos cientos de MB.
- GPU recomendadas: no necesarias. En caso de usar GPU, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) podria acelerar la inferencia, aunque no se dispone de datos de rendimiento.
- Cabe en GPU de consumo: si, aunque su uso previsto es CPU; cualquier GPU consumer con ONNX Runtime es suficiente.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-hr-cv-vits | VITS | Croata (hr-HR) | no disponible | no aplica | BSD-3-Clause | ONNX |
| Coqui TTS VITS original (tts_models--hr--cv--vits) | VITS | Croata (hr-HR) | no disponible | no aplica | BSD-3-Clause | PyTorch checkpoint |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Multiples idiomas | no disponible | no aplica | BSD-3-Clause (segun modelo) | ONNX |

La comparativa se limita a variantes del mismo modelo original de Coqui y a otros empaquetados de la coleccion Phoonnx, ya que no se dispone de datos de benchmarks ni de especificaciones de parametros para comparar con alternativas como Piper o XTTS.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre Common Voice, el modelo puede reflejar los sesgos demograficos y de grabacion del corpus (acentos, calidad de microfono, distribucion de hablantes).
- Riesgo de alucinacion: en TTS, el equivalente es la generacion de audio ininteligible o artefactos en palabras fuera del vocabulario de entrenamiento; el uso de grafemas sin fonemizacion puede aumentar este riesgo en palabras extranjeras o siglas.
- Limitaciones de contexto o idioma: solo soporta croata (hr-HR); no hay soporte multilingue ni cambio de voz indicado.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, pero se debe conservar el aviso de copyright y la clausula de no endoso; conviene verificar la licencia del corpus Common Voice subyacente.
- Caveats para produccion: no se dispone de datos de calidad objetiva (MOS), latencia ni throughput; el modelo es una conversion ONNX de un checkpoint de 2022 (Coqui TTS v0.8.0) y no ha sido reentrenado, por lo que su calidad refleja la del modelo original.
- La informacion publica es muy limitada: no hay detalles sobre hiperparametros, tamano de parametros ni composicion exacta del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-hr-cv-vits
- Checkpoint original de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--hr--cv--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
