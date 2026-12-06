# Phoonnx/vits-nl-rdh-low

## Resumen

vits-nl-rdh-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic 3 y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en neerlandes (`nl`) a audio, tomando como entrada fonemas generados por el fonemizador gruut en alfabeto IPA. Es un modelo de voz de baja calidad ("low"), pensado para entornos con recursos limitados donde prima la velocidad y el tamano reducido sobre la fidelidad acustica.

El modelo resuelve el problema de la sintesis de voz offline y ligera para asistentes de voz como OVOS (Open Voice OS), el ecosistema heredero de Mycroft. Al estar empaquetado en ONNX y con un repo de apenas 0,1 GB, puede ejecutarse en CPU y en dispositivos de bajos recursos sin GPU dedicada, lo que lo hace relevante para asistentes embebidos, domotica y aplicaciones de accesibilidad en neerlandes.

La relevancia actual radica en su integracion con el stack de Phoonnx y OVOS: se instala como plugin de TTS y se selecciona mediante configuracion, lo que permite a desarrolladores anadir voz neerlandesa a un asistente sin depender de servicios en la nube. No se dispone de informacion publica sobre el numero de parametros ni sobre el contexto, ya que no aplica a un modelo TTS de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; variante "low" de baja calidad) |
| Idiomas soportados | neerlandes (`nl`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut (alfabeto IPA) |
| Tamano del repo | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y discriminadores adversariales en un unico modelo entrenado de forma conjunta. Emplea normalizing flows para modelar la distribucion acustica y un decoder basado en HiFi-GAN para generar la forma de onda, lo que permite sintesis de alta calidad sin necesidad de un vocoder separado. La variante "low" de Mimic 3 corresponde a una configuracion reducida en tamano y calidad, optimizada para inferencia rapida.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no son habituales en model cards de voces Mimic 3. La innovacion destacable es el empaquetado en ONNX para phoonnx, que permite ejecutar el modelo en Python y en OVOS con un front-end de texto basado en scriptconv y el fonemizador gruut, normalizando el texto y convirtiendolo a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en neerlandes.
- Conversion de texto a fonemas gruut en alfabeto IPA mediante scriptconv.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en CPU mediante inferencia ONNX, sin requerir GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al neerlandes.

## Casos de uso

- Asistentes de voz offline en neerlandes: el modelo se integra en OVOS como plugin de TTS y permite que un asistente domestico responda en neerlandes sin conexion a internet, gracias a su inferencia ONNX en CPU.
- Domotica y dispositivos embebidos: con un repo de 0,1 GB y ejecucion en CPU, cabe en Raspberry Pi y dispositivos similares para anuncios de voz en sistemas de hogar inteligente.
- Accesibilidad: lectura en voz alta de textos en neerlandes para personas con discapacidad visual en aplicaciones de escritorio o moviles de bajos recursos.
- Sistemas de megafonia y avisos automatizados: generacion de mensajes pregrabados o dinamicos en neerlandes para estaciones, aeropuertos o comercios, donde la calidad "low" es suficiente y prima la latencia baja.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan un TTS neerlandes funcional para validar un producto antes de invertir en una voz de mayor calidad.
- Juguetes y dispositivos interactivos: sintesis de voz embebida en hardware con memoria limitada, donde el tamano reducido del modelo es determinante.
- Pruebas de pipeline TTS: uso como voz de referencia para comparar el rendimiento de otras voces VITS en la coleccion de Phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecucion en CPU mediante ONNX.
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU de consumo: si, aunque su diseno prioriza CPU; cabe en cualquier GPU moderna por su tamano reducido (repo de 0,1 GB).
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, ONNX Runtime.
- Latencia y throughput estimados: no disponibles; al ser una variante "low", se espera latencia baja en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Calidad | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| vits-nl-rdh-low | VITS | nl | low | CC-BY-SA-4.0 | ONNX | 0,1 GB |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | variable (low/medium/high) | segun upstream | ONNX | variable |
| Voces Mimic 3 originales | VITS | varios | variable | CC-BY-SA-4.0 | varios | variable |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales; para una evaluacion cuantitativa seria necesario consultar la coleccion VITS de Phoonnx y los repositorios de Mimic 3.

## Limitaciones y advertencias

- Calidad de voz baja ("low"): adecuada para avisos y prototipos, no para locucion profesional o aplicaciones donde la naturalidad sea critica.
- Solo neerlandes: no soporta otros idiomas ni cambio de idioma en la misma sintesis.
- Dependencia del front-end gruut: la calidad de la sintesis depende de la correcta fonemizacion del texto de entrada; texto mal normalizado puede producir pronunciaciones erroneas.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- Sin datos publicos de parametros ni de entrenamiento: dificulta la evaluacion tecnica previa a su adopcion.
- Modelo de voz, no de lenguaje: no debe usarse para tareas de razonamiento, codigo o generacion de texto.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la vigencia y el mantenimiento del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-nl-rdh-low
- Upstream (Mimic 3 voices, nl/rdh_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/rdh_low
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
