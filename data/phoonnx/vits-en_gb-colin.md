# Phoonnx/vits-en_gb-colin

## Resumen

vits-en_gb-colin es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo original procede de nardocolin, concretamente del repositorio nardocolin-pipertts en su variante de calidad "high", y ha sido adaptado para funcionar dentro del ecosistema phoonnx, que incluye integracion con OVOS (Open Voice OS) y con la libreria de normalizacion de texto scriptconv.

El modelo genera audio a partir de texto en ingles britanico (en-GB), tomando como entrada fonemas en alfabeto IPA producidos por espeak-ng. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para despliegue en entornos con recursos limitados, incluidos dispositivos de borde y asistentes de voz embebidos.

La relevancia de este modelo radica en su empaquetado especifico para phoonnx: no es un modelo nuevo entrenado desde cero, sino una distribucion lista para produccion de una voz Piper comunitaria, con soporte para Python, OVOS y navegador mediante phoonnx.js. Esta orientado a desarrolladores que necesitan una voz sintetica en ingles britanico integrable en pipelines de asistentes de voz open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto basado en transformers, un prior variacional condicionado por alineamiento monotonico, un decoder generativo y un discriminador adversarial entrenado con aprendizaje adversarial. El resultado es un modelo que produce audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que simplifica el despliegue y reduce la latencia frente a pipelines en cascada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles del proceso de entrenamiento del modelo original de nardocolin. La model card unicamente indica la procedencia (variante "high" de nardocolin-pipertts) y el autor. El empaquetado de Phoonnx anade una capa de integracion con espeak-ng para la fonemizacion y con scriptconv para la normalizacion de texto, pero no modifica los pesos del modelo subyacente.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico (en-GB).
- Generacion de audio WAV mediante la API de phoonnx (`synthesize_wav`).
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fino de la pronunciacion.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js, con demo disponible en tigregotico.pt/demo.
- Soporte de normalizacion de texto previa mediante scriptconv.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos: el modelo se integra en OVOS mediante el plugin oficial, permitiendo dotar de voz en ingles britanico a asistentes locales sin depender de servicios en la nube, gracias a su tamano reducido (~0,1 GB) y su formato ONNX.
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede sintetizar mensajes cortos en tiempo real con baja latencia, al no requerir un vocoder separado.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de escritorio, permite convertir texto en audio en ingles britanico de forma local, sin enviar datos a terceros.
- Prototipado rapido de interfaces conversacionales: desarrolladores que necesiten una voz en-GB para pruebas de UX pueden cargar el modelo con phoonnx en pocas lineas de Python y generar muestras sin entrenamiento adicional.
- Aplicaciones web de sintesis de voz: mediante phoonnx.js, el modelo puede ejecutarse en el navegador del cliente, habilitando funcionalidades TTS en paginas web sin backend de inferencia.
- Generacion de contenido educativo o audiovisual: sintesis de narraciones en ingles britanico para cursos, podcasts o videos, con control de pronunciacion a nivel de fonema IPA.
- Testing de pipelines de voz: util como voz de referencia en pruebas automatizadas de sistemas de reconocimiento de voz o de dialog managers, al ser un modelo ligero y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB), es previsible que quepa en menos de 1 GB de memoria, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible. Por el perfil del modelo (VITS ligero en ONNX), es apto para CPU y GPUs de gama baja, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna, aunque no se detalla en la informacion.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante `ovos-tts-plugin-phoonnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.
- Dependencia adicional: es necesario instalar espeak-ng en el sistema (`apt install espeak-ng`) o el extra `phoonnx[espeak]` para la fonemizacion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-en_gb-colin (este) | VITS | en-GB | CC-BY-4.0 | ONNX | Empaquetado para phoonnx, ~0,1 GB |
| Otras voces Piper comunitarias | VITS | Multiples | Variable (segun autor) | ONNX | Mismo origen tecnico (pipertts), distinta voz y calidad |
| VITS de la coleccion Phoonnx | VITS | Multiples | Variable | ONNX | Misma libreria de inferencia, distintas voces empaquetadas |

No se dispone de datos de benchmarks ni de parametros comparables de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo exclusivamente de sintesis de voz: no realiza comprension de texto, razonamiento ni generacion de texto.
- Solo soporta ingles britanico (en-GB); no se ha validado para otros idiomas o acentos.
- Depende de espeak-ng para la fonemizacion; si se usa el port espyak, algunas pronunciaciones pueden diferir de las de espeak-ng y producir errores en ciertas palabras.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento original, por lo que no se puede evaluar su comportamiento en voces, generos o acentos subrepresentados.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones incorrectas o artefactos ante texto anomalo, siglas o neologismos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor original (nardocolin) y respetar los terminos de la licencia.
- No se especifican limitaciones de longitud de texto; el modelo procesa frase a frase, por lo que textos largos deben segmentarse.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requerira adaptar la inferencia ONNX manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-colin
- Modelo upstream (nardocolin-pipertts): https://huggingface.co/nardocolin/nardocolin-pipertts/tree/main/high
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
