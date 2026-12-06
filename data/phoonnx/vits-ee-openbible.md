# Phoonnx/vits-ee-openbible

## Resumen

vits-ee-openbible es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ewe (idioma gbe hablado en Ghana y Togo, codigo ISO `ee`) en audio de voz sintetizada, y esta entrenado sobre el corpus OpenBible, un conjunto de grabaciones de lectura biblica.

El modelo resuelve la necesidad de sintesis de voz para un idioma de bajos recursos como el ewe, para el que existen pocos sistemas TTS disponibles. Su relevancia radica en que permite integrar voces en ewe en asistentes de voz y aplicaciones de accesibilidad sin necesidad de infraestructura propietaria, al estar empaquetado para ejecutarse en local mediante ONNX Runtime.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia CC-BY-SA 4.0. La entrada de texto se realiza a nivel de grafemas (caracteres), sin fonemizacion basada en diccionario, lo que simplifica el pipeline pero limita la precision en palabras fuera del dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ewe (`ee`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional condicionado por alineamiento monotono (MAS), un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo entrenado con perdida GAN. El modelo original fue entrenado por Coqui y publicado en la release v0.6.2 de su repositorio TTS; Phoonnx lo ha convertido a ONNX para inferencia sin dependencia del framework de entrenamiento.

El conjunto de datos de entrenamiento es OpenBible, un corpus de audio y texto alineado de lectura biblica en ewe. No se dispone de informacion sobre el numero de horas de audio, el numero de tokens de texto ni sobre si se aplicaron etapas de RLHF o ajuste fino adicional. La entrada de texto se procesa mediante `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte directamente en secuencias de grafemas, sin diccionario fonetico especifico del idioma.

## Capacidades

- Sintesis de voz a partir de texto en ewe, con salida en formato WAV.
- Entrada basada en grafemas: acepta texto escrito en caracteres del alfabeto ewe y lo convierte en audio.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- Normalizacion de texto y conversion de script a cargo de scriptconv.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al ewe; no se documentan otras lenguas.

## Casos de uso

- Lectura de contenido escrito en ewe para aplicaciones de accesibilidad: el modelo convierte articulos, avisos o textos religiosos en audio para personas con discapacidad visual o dificultades de lectura, usando la voz entrenada sobre OpenBible.
- Asistentes de voz en OVOS para hablantes de ewe: mediante el plugin `ovos-tts-plugin-phoonnx` se puede configurar la voz `coqui/ewe-openbible-vits` en `mycroft.conf` para que el asistente responda en ewe.
- Digitalizacion de material educativo en ewe: escuelas y ONG pueden generar narraciones de materiales didacticos sin necesidad de grabaciones humanas, reduciendo costes de produccion.
- Locucion automatizada de noticias o boletines en ewe: integrado en un pipeline de texto a audio, el modelo permite generar versiones habladas de contenido periodistico de forma rapida.
- Preservacion linguistica: el modelo contribuye a mantener una presencia digital del ewe con voz sintetica, util para proyectos de documentacion y revitalizacion de la lengua.
- Prototipado de interfaces de voz para comunidades gbe: desarrolladores pueden probar flujos conversacionales en ewe en local antes de invertir en voces comerciales o grabaciones profesionales.
- Generacion de audiolibros de dominio publico en ewe: el corpus de entrenamiento (textos biblicos) hace que el modelo sea especialmente adecuado para la lectura de pasajes religiosos y textos formales similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una GTX 1050 o superior deberia bastar.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos diez anos, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python y OVOS) con ONNX Runtime; tambien puede ejecutarse en CPU mediante ONNX Runtime sin GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-ee-openbible (este modelo) | ewe (`ee`) | VITS | ONNX | CC-BY-SA 4.0 | Hugging Face (Phoonnx) |
| coqui/ewe-openbible-vits (upstream) | ewe (`ee`) | VITS | Coqui TTS (checkpoint) | CC-BY-SA 4.0 | Release de Coqui TTS v0.6.2 |
| Otros VITS de la coleccion Phoonnx | varios | VITS | ONNX | segun modelo | Hugging Face (coleccion VITS) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre el corpus OpenBible: el dominio es religioso y formal, por lo que la calidad puede degradarse en vocabulario coloquial, terminos tecnicos o nombres propios.
- Entrada basada en grafemas sin fonemizacion especifica: la pronunciacion de palabras ambiguas o poco frecuentes puede ser incorrecta.
- Riesgo de alucinacion acustica: como todo modelo TTS generativo, puede producir artefactos, ruidos o prosodia incorrecta en entradas largas o atipicas.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- Idiomas: solo ewe; no se documenta soporte para otras lenguas ni mezcla de idiomas.
- Sin datos publicos de benchmarks ni evaluaciones subjetivas (MOS) en la informacion disponible.
- El modelo upstream procede de Coqui TTS v0.6.2, una version antigua del framework; el empaquetado ONNX de Phoonnx es la via recomendada de uso.
- No apto para tareas de razonamiento, codigo o comprension del lenguaje: es exclusivamente un sintetizador de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ee-openbible
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo upstream (Coqui TTS v0.6.2): https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--ewe--openbible--vits.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
