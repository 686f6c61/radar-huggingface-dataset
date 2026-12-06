# Phoonnx/vits-de_de-m_ailabs-low-gruut

## Resumen

vits-de_de-m_ailabs-low-gruut es un modelo de sintesis de voz (text-to-speech) en aleman, empaquetado en formato ONNX para la libreria phoonnx. El modelo original es un VITS desarrollado por Mycroft AI dentro del proyecto mimic3-voices, concretamente la variante de calidad baja para aleman (de_DE) del corpus M-AILABS. Phoonnx se limita a reempaquetar y distribuir el modelo para su uso en Python y en el asistente OVOS.

La relevancia de este modelo es practica: ofrece sintesis de voz en aleman con un peso muy reducido (el repositorio completo ocupa unos 0,1 GB) y una latencia baja, lo que lo hace apto para entornos embebidos, asistentes de voz locales y despliegues sin GPU. No es un modelo de altas prestaciones ni compite con los TTS neuronales de gran escala actuales, sino que cubre el nicho de la sintesis offline ligera.

La entrada de texto no es texto plano directo: el modelo espera fonemas IPA generados por el fonemizador gruut, que phoonnx invoca a traves de la libreria scriptconv. Esto condiciona su integracion, ya que el pipeline debe normalizar el texto y convertirlo a fonemas antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye como modelo ONNX |
| Idiomas soportados | aleman (de-DE) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. El objetivo es generar audio de forma directa a partir de la secuencia de fonemas, sin un vocoder separado ni un modelo acustico intermedio clasico. La variante "low" de mimic3-voices se diseno para reducir el coste computacional y el tamano del modelo a costa de calidad de audio.

No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El modelo procede del corpus M-AILABS y fue entrenado por Mycroft AI; phoonnx solo lo ha convertido a ONNX y lo ha empaquetado. La entrada se realiza mediante fonemas IPA producidos por gruut, lo que implica que la calidad de la sintesis depende directamente de la precision del fonemizador.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante gruut (a traves de scriptconv).
- Inferencia en CPU sin necesidad de GPU, gracias al formato ONNX y al reducido tamano del modelo.
- Integracion con el asistente OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Uso programatico en Python a traves de la API de TTSModelManager de phoonnx.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades propias de modelos de lenguaje.
- No dispone de modo thinking, vision ni audio de entrada; es exclusivamente TTS.
- No soporta otros idiomas distintos del aleman.

## Casos de uso

- Asistentes de voz locales en aleman: el modelo puede generar respuestas habladas en un asistente OVOS sin conexion a Internet, gracias a su tamano reducido y a la inferencia en CPU con ONNX.
- Sistemas embebidos y dispositivos de bajo consumo: al ocupar 0,1 GB y no requerir GPU, es adecuado para Raspberry Pi u otros dispositivos con recursos limitados que necesiten locucion en aleman.
- Lectura de notificaciones y alertas: integrado en un pipeline de monitorizacion, puede convertir mensajes de texto en audio para alertas en aleman con baja latencia.
- Accesibilidad: lectura en voz alta de contenido textual en aleman para personas con discapacidad visual, en entornos donde no se dispone de servicios TTS en la nube.
- Prototipado rapido de interfaces de voz: permite validar flujos de interaccion hablada en aleman sin incurrir en costes de API ni en dependencias de red.
- Generacion de audio para pruebas automatizadas: util para crear ficheros WAV de referencia en tests de pipelines de audio o de integracion de asistentes, dada su naturaleza determinista y ligera.
- Educacion y aprendizaje de aleman: sintesis de frases para ejercicios de pronunciacion, aunque con la limitacion de calidad propia de la variante "low".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para inferencia en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es su objetivo; el modelo es tan pequeno que podria ejecutarse en cualquier GPU, pero el despliegue tipico es en CPU.
- Opciones de despliegue: phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS; al ser ONNX, podria ejecutarse con ONNX Runtime de forma directa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la variante "low" y el tamano del modelo, se espera una latencia baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-de_de-m_ailabs-low-gruut | VITS | de-DE | 0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras variantes de mimic3-voices para de_DE | VITS | de-DE | no disponible | CC-BY-SA-4.0 (upstream) | no disponible |
| Modelos TTS neuronales de gran escala (p. ej. familias tipo XTTS) | no disponible | multilingue | varios GB | variable | safetensors, etc. |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a aspectos de tamano, licencia y formato.

## Limitaciones y advertencias

- Calidad de audio limitada: se trata de la variante "low" del corpus M-AILABS, disenada para reducir coste, por lo que la naturalidad y prosodia son inferiores a las de modelos TTS de mayor tamano.
- Dependencia del fonemizador: la calidad de la sintesis depende de gruut y de scriptconv; errores en la conversion a fonemas IPA se traducen directamente en errores de pronunciacion.
- Un solo idioma: solo aleman (de-DE); no admite otros idiomas ni cambios de voz mas alla de las voces empaquetadas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Sin datos de benchmarks ni de latencia publicados: la evaluacion de rendimiento en produccion debe hacerse por cuenta del integrador.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio, aunque no genera contenido textual inventado.
- Modelo de nicho con pocas descargas (100) y sin likes: no hay una comunidad amplia que valide su comportamiento en escenarios diversos.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-m_ailabs-low-gruut
- Repositorio upstream (mimic3-voices, de_DE/m-ailabs_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/de_DE/m-ailabs_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion de modelos VITS empaquetados para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
