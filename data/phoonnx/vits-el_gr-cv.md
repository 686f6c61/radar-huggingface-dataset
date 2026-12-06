# Phoonnx/vits-el_gr-cv

## Resumen

vits-el_gr-cv es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de su toolkit TTS (version 0.8.0) y empaquetado posteriormente por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en griego moderno (el-GR) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Se trata de un modelo de voz unico entrenado sobre el corpus Common Voice en griego.

El modelo resuelve el problema de la sintesis de voz para griego en entornos donde se prefiere una solucion ligera y ejecutable localmente, sin depender de servicios en la nube. Su empaquetado en ONNX y su integracion con phoonnx lo orientan a asistentes de voz embebidos, en particular el ecosistema OVOS (Open Voice OS), donde se instala como plugin de TTS. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues con recursos limitados.

La relevancia actual del modelo reside en su licencia permisiva BSD-3-Clause, que permite uso comercial, y en su integracion con un stack de codigo abierto para asistentes de voz. No obstante, se trata de un modelo de voz unica, sin control de hablante, y su calidad depende en gran medida del front-end de fonemizacion empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | griego moderno (el-GR) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotono y un decodificador generativo basado en redes adversarias, junto con un discriminador de multiple periodo y escala. El modelo produce audio directamente a partir de fonemas, sin necesidad de un vocoder separado. En este caso, la entrada son fonemas espeak en alfabeto IPA, generados por el fonemizador `EspeakPhonemizer` de la libreria scriptconv.

El modelo original fue entrenado por Coqui sobre el corpus Common Voice en griego, segun indica la propia model card y la lista de modelos de Coqui TTS. No se dispone de informacion sobre el numero de tokens, horas de audio, composicion exacta del dataset ni sobre el uso de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento. La innovacion principal del empaquetado de Phoonnx es la conversion a ONNX y la integracion con el pipeline de fonemizacion de scriptconv, que normaliza el texto y lo convierte a la representacion de entrada del modelo.

## Capacidades

- Sintesis de voz a partir de texto en griego moderno (el-GR), con salida en formato WAV.
- Generacion de audio a partir de fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciacion si se proporcionan fonemas directamente.
- Voz unica: no soporta seleccion de hablante ni clonacion de voz.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js, con demo disponible.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del griego moderno.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se instala como plugin de TTS y se selecciona en `mycroft.conf` con la voz `coqui/el-cv-vits`, permitiendo respuestas habladas en griego en dispositivos con recursos limitados.
- Lectura de notificaciones y alertas en griego: integrado en un sistema de notificaciones, el modelo convierte mensajes de texto en audio para su reproduccion en altavoces o auriculares, aprovechando su tamano reducido (0,1 GB).
- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido textual en griego dentro de aplicaciones de escritorio o web, siempre que se disponga del fonemizador espeak-ng.
- Prototipado rapido de interfaces de voz en griego: al ejecutarse localmente con ONNX, permite iterar sobre dialogos y guiones sin coste de API ni latencia de red.
- Demos web de sintesis de voz: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para demostraciones interactivas de TTS en griego, con la demo alojada en tigregotico.pt/demo.
- Generacion de audio para contenido educativo o de divulgacion en griego: narracion de materiales de aprendizaje, articulos o guiones, con la salvedad de que la voz es unica y la calidad depende del front-end de fonemizacion.
- Pruebas de integracion en pipelines de CI/CD para sistemas de voz: al ser un modelo ONNX ligero, puede incluirse en tests automatizados que verifiquen la sintesis de frases de referencia en griego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; dado el tamano del repositorio (0,1 GB), el modelo es muy ligero y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; tambien puede ejecutarse en CPU sin problemas por su reducido tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (por ejemplo, GTX 1050 o superior), asi como en CPU.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano del repo |
|---|---|---|---|---|---|
| vits-el_gr-cv (este modelo) | VITS | el-GR | BSD-3-Clause | ONNX | ~0,1 GB |
| Otros modelos VITS de Coqui para griego | VITS | el-GR | BSD-3-Clause | no disponible | no disponible |
| Modelos TTS multilingues genericos | no disponible | multiples | variable | variable | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en cuanto a parametros, contexto o rendimiento. La model card unicamente referencia la coleccion de modelos VITS empaquetados por Phoonnx, sin ofrecer datos comparativos.

## Limitaciones y advertencias

- Voz unica: no permite seleccionar ni clonar hablantes, lo que limita su uso en aplicaciones que requieran variedad de voces.
- Dependencia del fonemizador: la calidad de la sintesis depende de espeak-ng; si se usa espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la propia model card.
- Cobertura limitada a griego moderno (el-GR); no soporta otros idiomas ni code-switching.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones incorrectas o artefactos en palabras fuera del dominio de entrenamiento (Common Voice).
- No hay informacion publica sobre sesgos de genero, edad o acento en la voz entrenada.
- Licencia BSD-3-Clause: permite uso comercial, pero exige conservar el aviso de copyright y la clausula de exencion de responsabilidad; conviene revisar los terminos del modelo original de Coqui.
- No se documentan procesos de cuantizacion ni optimizaciones de latencia, por lo que el rendimiento en produccion debe medirse empiricamente.
- El modelo se distribuye como ONNX empaquetado por un tercero (Phoonnx); la trazabilidad del entrenamiento original depende de la documentacion de Coqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-el_gr-cv
- Modelo original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--el--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion de modelos VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Proyecto Coqui TTS: https://github.com/coqui-ai/TTS
