# Phoonnx/vits-te_in-cmu_indic-low

## Resumen

vits-te_in-cmu_indic-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI dentro del proyecto mimic3-voices y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo sintetiza voz en télugu (te-IN) a partir de texto convertido previamente a fonemas IPA mediante epitran. Su relevancia radica en que ofrece una via ligera y ejecutable en local para generar voz en télugu dentro de ecosistemas como OVOS y phoonnx, sin depender de servicios en la nube.

El repositorio pesa aproximadamente 0,1 GB y contiene los pesos en formato ONNX, lo que facilita su despliegue en entornos con recursos limitados. La variante "low" hace referencia a una configuracion de menor calidad o tamano dentro del catalogo de voces de mimic3. No se dispone de informacion publica sobre el numero exacto de parametros ni sobre el volumen de datos de entrenamiento.

Se trata de un modelo de nicho: una unica voz para un unico idioma, con una licencia CC-BY-SA-4.0 que condiciona su uso comercial. Es adecuado para prototipos, asistentes de voz de codigo abierto y aplicaciones de accesibilidad en télugu, no para produccion a gran escala sin evaluacion previa de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de LLM) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX (precision original no documentada) |
| Idiomas soportados | télugu (te-IN) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas epitran en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Autor upstream | Mycroft AI (mimic3-voices) |
| Empaquetado | Phoonnx (libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado con aprendizaje adversarial, junto con un modelado normalizing flow para alinear texto y audio sin necesidad de alineamientos explicitos. Esta arquitectura permite generar audio de forma rapida y con calidad razonable en un solo paso, a diferencia de pipelines en cascada (Tacotron + vocoder).

El modelo procede del catalogo mimic3-voices de Mycroft AI, que entrena voces sobre corpus publicos como CMU Indic (de ahi el sufijo "cmu_indic" en el nombre). No se dispone de informacion detallada sobre el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El empaquetado de Phoonnx anade una capa de normalizacion de texto y fonemizacion mediante scriptconv y epitran, de modo que el usuario final introduce texto en télugu y el sistema lo convierte a fonemas IPA antes de pasarlo al modelo.

## Capacidades

- Sintesis de voz en télugu (te-IN) a partir de texto escrito en dicho idioma.
- Conversion de texto a fonemas IPA mediante epitran, integrada en el pipeline de phoonnx.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable en `mycroft.conf`.
- Ejecucion en local sobre runtime ONNX, sin dependencia de servicios externos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es un modelo multilingue: unicamente télugu.
- No dispone de modo thinking ni capacidades conversacionales propias.

## Casos de uso

- Asistentes de voz de codigo abierto en télugu: integracion como motor TTS en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionando la voz `mimic3/te_IN/cmu-indic_low` en `mycroft.conf` para dar respuesta hablada a comandos y consultas.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos en télugu (noticias, documentos, interfaces) ejecutandose en local sobre CPU, sin enviar contenido a la nube.
- Prototipado rapido de aplicaciones de voz: al pesar ~0,1 GB y usar ONNX, permite iterar en equipos de desarrollo modestos y validar flujos de TTS en télugu antes de invertir en voces de mayor calidad.
- Sistemas embebidos y edge computing: el reducido tamano del repositorio y el runtime ONNX facilitan su despliegue en dispositivos con recursos limitados donde no cabe un modelo TTS de mayor envergadura.
- Generacion de audiolibros o contenido educativo en télugu: sintesis por lotes de fragmentos de texto mediante la API de phoonnx, con revision manual posterior dado el caracter "low" de la voz.
- Investigacion en TTS de bajos recursos: punto de partida para comparar calidad, latencia y naturalidad frente a otras voces VITS del catalogo de mimic3 o frente a modelos multilingues.
- Pruebas de integracion en pipelines de agentes conversacionales: uso como capa de salida de voz en un asistente cuyo backend de lenguaje sea otro modelo, siempre que el texto final este en télugu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas MOS (mean opinion score), WER de sintesis, latencia ni throughput documentados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (~0,1 GB) es esperable que quepa holgadamente en GPUs de gama baja e incluso en CPU, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible. Cualquier GPU con soporte ONNX Runtime deberia poder ejecutarlo; no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: probablemente si, dado el reducido tamano, pero no confirmado por el autor.
- Opciones de despliegue: runtime ONNX a traves de la libreria phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-te_in-cmu_indic-low (este modelo) | VITS | télugu (te-IN) | ~0,1 GB | CC-BY-SA-4.0 | Hugging Face (Phoonnx) |
| Otras voces VITS de mimic3-voices | VITS | multiples idiomas | variable | variable segun voz | GitHub MycroftAI/mimic3-voices |
| Modelos TTS multilingues de gran tamano (p. ej. familia XTTS) | no disponible en esta ficha | multiples | varios GB | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparacion se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Calidad de voz limitada: la variante "low" del catalogo de mimic3 prioriza tamano reducido frente a naturalidad, por lo que la prosodia y claridad pueden ser inferiores a voces de mayor calidad.
- Un solo idioma: solo télugu (te-IN); no admite otros idiomas ni cambio de voz.
- Entrada restringida: el texto debe pasar por el fonemizador epitran; texto mal normalizado o con caracteres no soportados puede producir errores de pronunciacion.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion, pero obliga a compartir las obras derivadas bajo la misma licencia (copyleft). Conviene revisar implicaciones antes de integrarlo en productos propietarios.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos, ruidos o pronunciaciones incorrectas en entradas atipicas.
- Sin datos publicos de evaluacion: no hay benchmarks ni MOS que permitan estimar la calidad objetiva; se recomienda evaluacion propia antes de produccion.
- Mantenimiento incierto: el modelo depende de proyectos upstream (mimic3-voices, phoonnx, scriptconv) cuya continuidad y actualizaciones no estan garantizadas.
- Sin soporte de funcionalidades de LLM: no sirve para razonamiento, codigo, tool calling ni tareas conversacionales; su unico proposito es la sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-te_in-cmu_indic-low
- Repositorio upstream (mimic3-voices, voz te_IN/cmu-indic_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/te_IN/cmu-indic_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx en Hugging Face: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
