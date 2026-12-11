# travis-moore/sema-chatterbox-nonverbal-v0

## Resumen

Sema Chatterbox Non-verbal v0 es un modelo de síntesis de voz (text-to-speech) construido por el desarrollador independiente travis-moore. Se trata de un fine-tune de travis-moore/sema-pidgin-v0, que a su vez deriva de la arquitectura Chatterbox, y su rasgo distintivo es la capacidad de emitir eventos no verbales (risas y respiraciones) insertados en linea dentro del texto mediante etiquetas como `[laughing]` y `[breath]`. La voz base es de pidgin nigeriano, aunque el autor indica que el evento acústico de la risa es agnóstico al idioma.

El modelo se entrena continuando un ajuste fino previo solo sobre el modulo T3, manteniendo congelados S3Gen y el codificador de voz. Esto preserva la calidad y el timbre de la voz pidgin original y añade la risa como una capa adicional. El repositorio ocupa 5,3 GB y se distribuye bajo licencia "other" con fines exclusivamente de investigacion.

Es relevante porque aborda una carencia habitual en los sistemas TTS: la expresividad no verbal. La mayoria de voces sinteticas generan habla neutra sin risas, suspiros ni respiraciones, lo que limita su naturalidad en dialogos. Este modelo demuestra que es posible inyectar esos eventos sin degradar la voz base, aunque su estado es de prueba de concepto y no apto para produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox (T3 para modelado de texto a tokens acusticos, S3Gen para generacion de forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (voz pidgin nigeriano; la risa es agnostica al idioma segun el autor) |
| Licencia | other (uso solo de investigacion, no comercial) |
| Formato de pesos | no disponible (repo de 5,3 GB, cargado via chatterbox con `from_local`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Chatterbox, compuesta por un modulo T3 que transforma el texto en representaciones acusticas y un modulo S3Gen que sintetiza la forma de onda final, junto con un codificador de voz. En este ajuste fino solo se entreno T3; S3Gen y el codificador de voz permanecieron congelados, lo que garantiza que la voz pidgin original y su calidad se conserven intactas.

El entrenamiento partio de travis-moore/sema-pidgin-v0 y utilizo exclusivamente clips de risa actuada y respiraciones del subconjunto Expresso acted-laugh de NonverbalTTS. Se empleo precision bf16 durante 4 epocas. La innovacion tecnica principal es el uso de etiquetas inline (`[laughing]`, `[breath]`) que el modulo T3 aprende a mapear a eventos acusticos concretos, los cuales S3Gen renderiza como eventos agnosticos al idioma. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz en pidgin nigeriano a partir de texto.
- Insercion de risas en linea mediante la etiqueta `[laughing]`, tanto aisladas como dentro de una frase (el modelo rie y despues habla).
- Insercion de respiraciones audibles mediante la etiqueta `[breath]`.
- Control de expresividad mediante los parametros `exaggeration` (cercano a 1.0 para la risa mas limpia) y `cfg_weight` (cercano a 0.3).
- Eventos no verbales transferibles entre idiomas gracias a que S3Gen renderiza un evento acustico agnostico.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Investigacion en TTS expresivo: permite estudiar como se comportan los eventos no verbales insertados en linea sin reentrenar el generador de forma de onda, gracias a la congelacion de S3Gen.
- Generacion de dialogos sinteticos con naturalidad: en la creacion de corpus de voz para entrenamiento de sistemas de reconocimiento, las risas y respiraciones añaden variabilidad realista que los TTS neutros no ofrecen.
- Prototipos de asistentes conversacionales en pidgin nigeriano: el modelo puede generar respuestas habladas con reacciones emocionales basicas, util para evaluar la aceptacion de usuarios en mercados de habla pidgin.
- Doblaje y contenido creativo experimental: la etiqueta `[laughing]` permite producir escenas con reacciones espontaneas sin grabar actores, adecuado para pruebas de concepto en podcast o video.
- Evaluacion de transferencia de eventos no verbales entre idiomas: al ser la risa agnostica al idioma, sirve para experimentar si el mismo evento funciona sobre otras voces derivadas de Chatterbox.
- Docencia y demostraciones de arquitecturas TTS modulares: el hecho de que solo se entrene T3 lo convierte en un ejemplo didactico de ajuste fino selectivo con modulos congelados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de uso emplea `device="cuda"`, lo que sugiere ejecucion en GPU.
- GPU recomendadas: no disponible. El autor no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. El tamano del repo (5,3 GB) sugiere que podria caber en GPUs consumer con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: la libreria chatterbox mediante `ChatterboxTTS.from_local` y `snapshot_download` de huggingface_hub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Eventos no verbales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sema Chatterbox Non-verbal v0 | no disponible | no disponible | Si (`[laughing]`, `[breath]`) | other (solo investigacion) | Hugging Face |
| travis-moore/sema-pidgin-v0 (modelo base) | no disponible | no disponible | No documentado | no disponible | Hugging Face |
| Chatterbox original | no disponible | no disponible | No documentado | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a capacidades y licencia.

## Limitaciones y advertencias

- Estado de prueba de investigacion: el autor indica explicitamente que no es para uso comercial.
- Restricciones de licencia: los datos de risa provienen de NonverbalTTS (anotaciones CC BY-NC-SA 4.0) y el audio sigue las licencias de origen de VoxCeleb y Expresso, lo que impide el uso comercial.
- Idioma limitado: la voz esta entrenada para pidgin nigeriano y el tag de idioma es solo "en"; no se documenta soporte multilingue mas alla de la transferencia del evento de risa.
- Riesgo de alucinacion acustica: no se documenta comportamiento del modelo ante texto fuera de distribucion ni la fidelidad de la risa en contextos no vistos.
- Sesgos: no se documentan sesgos conocidos, pero la voz deriva de un corpus concreto de pidgin nigeriano, lo que puede limitar su representatividad.
- Dependencia de la libreria chatterbox y de la carga local del checkpoint; no hay formatos alternativos documentados.
- Sin datos de latencia, throughput ni requisitos minimos de hardware, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/travis-moore/sema-chatterbox-nonverbal-v0
- Modelo base: https://huggingface.co/travis-moore/sema-pidgin-v0
- NonverbalTTS (deepvk): no disponible como enlace en la informacion proporcionada
- Expresso: no disponible como enlace en la informacion proporcionada
