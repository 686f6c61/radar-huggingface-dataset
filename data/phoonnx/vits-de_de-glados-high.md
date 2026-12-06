# Phoonnx/vits-de_de-glados-high

## Resumen

vits-de_de-glados-high es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por systemofapwne y empaquetado por Phoonnx para su libreria de inferencia ONNX. Convierte texto en aleman (de-DE) en audio, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto plano. El modelo procede del repositorio upstream piper-de-glados, en la variante de calidad "high" para la voz GLaDOS en aleman.

El modelo esta pensado para integrarse en el ecosistema phoonnx, que ofrece inferencia en Python, en el asistente de voz OVOS y en el navegador mediante phoonnx.js. Su licencia MIT y su formato ONNX lo hacen especialmente adecuado para despliegues ligeros, incluidos entornos de borde y aplicaciones web, sin necesidad de GPU dedicada.

Se trata de un modelo de un solo idioma y de un unico hablante, con un tamano de repositorio de aproximadamente 0,1 GB. No es un modelo de proposito general: es una voz concreta empaquetada para un runtime concreto, lo que condiciona tanto sus capacidades como sus casos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor original | systemofapwne |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Genera audio de forma directa a partir de fonemas, sin necesidad de un vocoder externo en el momento de la inferencia.

El modelo concreto es una reempaquetacion del checkpoint upstream systemofapwne/piper-de-glados, en la ruta de/de_DE/glados/high, exportado a ONNX para su uso con phoonnx. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia arquitectura VITS y del front-end fonemico basado en espeak-ng.

El front-end de texto lo aporta la libreria scriptconv, que normaliza el texto y lo convierte en fonemas mediante EspeakPhonemizer. Es importante senalar que los fonemas de espeak-ng y los del port espyak pueden diferir, lo que puede provocar errores de pronunciacion en algunas palabras si se usa espyak en lugar de espeak-ng.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto, con salida en fichero WAV.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite un control preciso de la pronunciacion si se generan los fonemas manualmente.
- Un unico hablante (voz GLaDOS en aleman), sin soporte de cambio de voz ni de multiples locutores.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Inferencia en navegador mediante phoonnx.js, con entrada espeak o unicode.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es exclusivamente un modelo TTS.
- No dispone de capacidades de vision, audio de entrada ni modo de razonamiento.
- No es multilingue: solo aleman.

## Casos de uso

- Asistente de voz en OVOS: el modelo se instala como plugin de TTS y se selecciona la voz piper_community/systemofapwne/de-DE_glados_high en mycroft.conf, de modo que el asistente responde en aleman con una voz concreta y consistente.
- Lectura de textos en aleman en aplicaciones de escritorio: mediante la API de phoonnx en Python, se puede sintetizar cualquier frase o parrafo a WAV para su reproduccion o almacenamiento, con una dependencia ligera y sin GPU.
- Accesibilidad web: usando phoonnx.js, se puede ofrecer lectura en voz alta de contenido en aleman directamente en el navegador, sin enviar el texto a un servidor externo.
- Generacion de avisos y locuciones pregrabadas: util para producir ficheros de audio con mensajes fijos (avisos de sistema, notificaciones) en procesos por lotes, dado el reducido tamano del modelo.
- Prototipado de interfaces conversacionales en aleman: permite validar flujos de voz en entornos de desarrollo con un coste de infraestructura minimo, antes de invertir en voces comerciales.
- Demostraciones y proyectos personales: la licencia MIT y el formato ONNX facilitan su inclusion en repositorios publicos y demos, incluida la demo de phoonnx.js en tigregotico.pt/demo.
- Pruebas de integracion en pipelines de CI: al ser un modelo pequeno y determinista en su interfaz, se puede usar para verificar que el front-end de fonemas y el runtime producen audio valido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,1 GB, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con unos pocos GB de memoria es suficiente, e incluso la inferencia en CPU es viable.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual, aunque no se detallan requisitos minimos.
- Opciones de despliegue: phoonnx en Python, plugin ovos-tts-plugin-phoonnx para OVOS, y phoonnx.js en el navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-de_de-glados-high (este modelo) | VITS | de-DE | ONNX | MIT | Hugging Face, via phoonnx |
| piper-de-glados (upstream, systemofapwne) | VITS | de-DE | Piper | no disponible en la informacion | Hugging Face |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | ONNX | MIT (segun la coleccion) | Hugging Face, via phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (aleman) y un unico hablante; no admite cambio de voz ni otros idiomas.
- La calidad de pronunciacion depende del front-end fonemico: usar espyak en lugar de espeak-ng puede producir errores en algunas palabras.
- Requiere instalar espeak-ng (o el extra phoonnx[espeak]) para obtener los fonemas; sin esta dependencia el modelo no funciona correctamente.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si puede producir pronunciaciones incorrectas o prosodia poco natural en textos fuera de dominio.
- La licencia MIT permite uso comercial, pero la model card remite a los terminos del release upstream; conviene verificar las condiciones del repositorio original antes de un despliegue comercial.
- No se dispone de informacion sobre sesgos del hablante ni sobre la composicion del dataset de entrenamiento.
- El modelo esta empaquetado para phoonnx; su uso fuera de ese runtime (por ejemplo, con otros motores VITS) no esta documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-glados-high
- Repositorio upstream: https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados/high
- phoonnx (GitHub): https://github.com/TigreGotico/phoonnx
- scriptconv (GitHub): https://github.com/TigreGotico/scriptconv
- phoonnx.js (GitHub): https://github.com/TigreGotico/phoonnx.js
- Demo de phoonnx.js: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
