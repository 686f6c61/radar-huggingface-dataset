# ttsfree/mirror-sahilmahendrakar-paradee-8m-v1.3

## Resumen

Paradee-8M-v1.3 es un modelo de texto a voz (TTS) de aproximadamente 8 millones de parametros, destilado de Kokoro-82M por el usuario sahilmahendrakar. El repositorio analizado, ttsfree/mirror-sahilmahendrakar-paradee-8m-v1.3, es un espejo sin modificaciones de los ficheros de runtime que la aplicacion TTSFree4U descarga del repositorio original, creado para garantizar que las voces sigan funcionando si el repositorio origen desaparece o se mueve.

El paquete contiene un unico artefacto: `onnx/paradee_int8.onnx` (8.462.503 bytes), una version cuantizada en int8 del modelo exportada a ONNX. Su relevancia practica radica en que permite sintesis de voz en el navegador o en entornos con recursos muy limitados, con un peso inferior a 9 MB y sin necesidad de GPU, manteniendo la licencia Apache-2.0 del modelo original.

La informacion disponible sobre arquitectura interna, datos de entrenamiento e idiomas es limitada: la model card del espejo solo documenta la procedencia, los hashes SHA-256 y las notas de licencia del ecosistema TTSFree4U (que incluye eSpeak-NG como fonemizador y otros modelos en otras capas de calidad).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS destilado de Kokoro-82M, exportado a ONNX) |
| Parametros totales | ~8 millones (segun el nombre del modelo, Paradee-8M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico artefacto publicado: `paradee_int8.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que Paradee-8M-v1.3 es un modelo destilado de Kokoro-82M, con alrededor de 8 millones de parametros, y que el espejo distribuye exclusivamente una exportacion ONNX cuantizada en int8 de 8,46 MB. No se detalla la arquitectura concreta (tipo de backbone, mecanismo de generacion de audio, vocoder asociado, representacion fonetica empleada) ni la composicion del conjunto de datos de entrenamiento.

Tampoco hay datos sobre el numero de tokens o de horas de audio utilizadas, el proceso de destilacion (perdidas empleadas, profesor-alumno, posibles etapas de ajuste fino o si hubo RLHF/DPO, algo infrecuente en TTS) ni innovaciones tecnicas como decodificacion especulativa. La model card del espejo menciona que el ecosistema TTSFree4U emplea voces identificadas como `hf_alpha` y `hm_omega` para el nivel rapido y cuatro voces (`hf_alpha`, `hf_beta`, `hm_omega`, `hm_psi`) para el nivel de calidad con Kokoro-82M, pero no describe como se incorporan las voces al modelo Paradee.

## Capacidades

- Sintesis de voz (texto a audio) a partir de texto de entrada, mediante un modelo de 8 millones de parametros en formato ONNX.
- Inferencia sobre CPU: el artefacto int8 de 8,46 MB esta pensado para ejecutarse sin GPU, incluido en entornos de navegador o servidores pequenos.
- Voces disponibles en el ecosistema TTSFree4U: `hf_alpha` y `hm_omega` para el nivel rapido (segun la model card).
- Integracion con eSpeak-NG como fonemizador en el pipeline de TTSFree4U (componente externo, licencia GPL-3.0-or-later).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento: es exclusivamente un modelo de generacion de voz.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Lectura de contenido web en el cliente: el modelo ONNX de 8,46 MB puede cargarse en el navegador o en un service worker para leer articulos o avisos en voz alta sin enviar texto a un servidor, reduciendo latencia y costes de privacidad.
- Sistemas de accesibilidad en dispositivos sin GPU: al ejecutarse en CPU y ocupar menos de 9 MB, es adecuado para lectores de pantalla o interfaces de voz en equipos modestos, Raspberry Pi o moviles.
- Aplicaciones offline de bajo consumo: el modelo cabe junto al motor ONNX Runtime en distribuciones de escritorio o movil, permitiendo sintesis de voz sin conexion para menus, notificaciones y avisos del sistema.
- Prototipado rapido de interfaces conversacionales: permite anadir respuestas habladas a un chatbot o asistente en una demo sin infraestructura de inferencia GPU, con las voces `hf_alpha` y `hm_omega`.
- Generacion de audio para contenido educativo o microcontenido: anuncios, avisos de cola, mensajes de estado o clips cortos de locucion donde el tamano del modelo importa mas que la fidelidad de estudio.
- Respaldo de disponibilidad en producción: al ser un espejo con hashes SHA-256 verificados, permite a proyectos que dependen del repositorio original mantener un fallback estable si el autor retira o mueve el modelo.
- Integracion en pipelines de TTSFree4U: el fichero corresponde exactamente al runtime que consume esa aplicacion en su nivel rapido, por lo que sirve como referencia para reproducir o auditar dicho pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el artefacto publicado; la ejecucion con ONNX Runtime en CPU es viable dado el tamano (8,46 MB en int8, ~8 millones de parametros). Con activaciones y buffers de runtime, el consumo de memoria es del orden de decenas de MB, no de GB.
- GPU recomendadas: no disponibles; un modelo de este tamano no requiere GPU y puede ejecutarse en cualquier CPU moderna. Si se quisiera usar GPU, cualquier acelerador con soporte ONNX Runtime (CUDA o DirectML) seria suficiente.
- Consumer GPU: cabe sobradamente en cualquier GPU integrada o discreta; no es necesaria una RTX 4090 ni similares.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web, movil), navegadores mediante onnxruntime-web. No se publican pesos en GGUF, safetensors ni binarios para llama.cpp, Ollama, vLLM o TGI, que ademas no son el runtime natural para un modelo TTS.
- Latencia y throughput: no disponibles. La model card no aporta mediciones. La cuantizacion int8 y el tamano reducido sugieren tiempos de sintesis del orden de pocas centenas de milisegundos por frase en CPU moderna, pero se trata de una estimacion no verificada y no se debe tomar como dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto/idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Paradee-8M-v1.3 (este espejo) | ~8 M | ONNX int8 | Apache-2.0 | no disponible | Hugging Face, espejo de un unico fichero |
| Kokoro-82M (modelo original del que se destila) | 82 M | safetensors/ONNX | Apache-2.0 | no disponible en esta ficha | Hugging Face |
| Phonon 40M (Gradium) | 40 M | no disponible | CC BY-NC 4.0 | no disponible | Hugging Face; solo uso no comercial |
| Piper (family) | decenas de millones segun voz | ONNX | MIT (mayoria de voces) | multilingue | Hugging Face / GitHub |

La comparativa se limita a modelos del mismo nicho (TTS ligero en ONNX/CPU) porque no se dispone de datos de rendimiento de Paradee-8M-v1.3 frente a ellos. Kokoro-82M es el profesor directo del modelo; Phonon 40M se menciona en la model card porque aparece en el nivel premium de TTSFree4U, pero su licencia CC BY-NC 4.0 impide el uso comercial. Piper es la alternativa mas establecida para TTS ONNX en CPU, aunque la informacion disponible no permite cuantificar calidad o velocidad relativas.

## Limitaciones y advertencias

- Unico artefacto publicado: solo existe `onnx/paradee_int8.onnx`; no hay pesos originales, configuracion, tokenizer ni vocoder en el repositorio, por lo que la integracion requiere obtener el resto del pipeline (fonemizador, codificacion de voces, decodificador de audio) en otro sitio.
- Licencias del pipeline completo: aunque los pesos de Paradee-8M v1.3 son Apache-2.0, el ecosistema TTSFree4U usa eSpeak-NG (GPL-3.0-or-later) como fonemizador y, en su nivel premium, Phonon 40M con licencia CC BY-NC 4.0 (no comercial). Si se reutiliza ese pipeline para uso comercial hay que sustituir o relicenciar esos componentes.
- Atribucion: los derechos siguen siendo de los autores originales (sahilmahendrakar); este espejo no anade licencia propia y cualquier uso debe respetar la Apache-2.0 original.
- Idioma y contexto: la model card no documenta idiomas soportados ni longitud maxima de texto por inferencia, lo que impide garantizar el funcionamiento en castellano o en textos largos sin pruebas previas.
- Riesgo de alucinacion: no disponible; en TTS el riesgo tipico es de pronunciacion incorrecta o entonacion defectuosa, especialmente en texto fuera del dominio de entrenamiento.
- Sesgos: no se documentan sesgos de voz, hablante o idioma. El modelo solo expone dos voces en el nivel rapido (`hf_alpha`, `hm_omega`), por lo que la diversidad vocal es reducida.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, ventana de actualizacion de 10 segundos y autor sin otra actividad documentada. Conviene verificar los hashes SHA-256 y la revision fijada `b569f5efb789af5ba643a44af348427242ceb784` antes de confiar en el espejo.
- Entorno de produccion: no hay benchmarks, ni datos de latencia, ni pruebas de calidad subjetiva (MOS). Cualquier despliegue real deberia ir precedido de evaluacion propia de intelligibilidad y naturalidad.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-sahilmahendrakar-paradee-8m-v1.3
- Repositorio original: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Aplicacion que consume el modelo: https://ttsfree4u.vercel.app
- Articulo referenciado en los tags (arXiv:2610.06817): https://arxiv.org/abs/2610.06817
- Licencia Apache 2.0: http://www.apache.org/licenses/
- Kokoro-82M (modelo del que procede la destilacion): https://huggingface.co/hexgrad/Kokoro-82M
- eSpeak-NG (fonemizador, GPL-3.0-or-later): https://github.com/espeak-ng/espeak-ng
- gradium/phonon-voices (voces del nivel premium, Apache-2.0): https://huggingface.co/gradium/phonon-voices
