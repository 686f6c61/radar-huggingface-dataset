# Phoonnx/vits-en_gb-cori-medium

## Resumen

vits-en_gb-cori-medium es un modelo de sintesis de voz (text-to-speech) de la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria ONNX de TTS, phoonnx. El modelo genera audio a partir de texto en ingles britanico (en-GB) y se distribuye como un artefacto ONNX listo para inferencia, lo que permite ejecutarlo en Python, en el asistente OVOS o en el navegador mediante phoonnx.js.

Se trata de una voz de tamano medio (repo de 0,1 GB) que trabaja sobre fonemas espeak-ng en alfabeto IPA como entrada, en lugar de texto crudo. Esto implica que el pipeline de sintesis debe incluir una fase de normalizacion y fonemizacion previa, que Phoonnx resuelve con su libreria scriptconv. Es relevante para desarrolladores que necesitan una voz ligera, offline y con licencia MIT para asistentes de voz, lectura de texto o interfaces conversacionales en entornos con recursos limitados.

Cabe senalar que este repositorio ha sido sustituido por una version retrenada sobre los modelos base de Piper 1.5 (Phoonnx/vits-en_gb-cori-medium-espeak-v2), por lo que para nuevos despliegues conviene evaluar esa variante. La ficha se centra en el modelo aqui descrito, con los datos disponibles en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta, con alineamiento monotono aprendido. En lugar de depender de un vocoder externo, VITS genera la forma de onda directamente, lo que reduce la latencia del pipeline y simplifica el despliegue. En este caso, el modelo consume fonemas espeak-ng en IPA y produce audio en ingles britanico.

El modelo original fue entrenado por Rhasspy como parte de Piper y empaquetado por Phoonnx para su runtime ONNX. La model card indica que el autor upstream retreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo por otra parte poco habitual en modelos TTS.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico (en-GB).
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite un control fino de la pronunciacion si se generan los fonemas manualmente.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el asistente OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- Inferencia offline sobre ONNX, sin dependencia de servicios en la nube.
- No soporta tool calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz para OVOS: el modelo se integra como plugin TTS nativo (`ovos-tts-plugin-phoonnx`) y permite dotar de voz a un asistente domestico en ingles britanico sin conexion a internet, gracias a su formato ONNX y su tamano reducido.
- Lectura de texto en aplicaciones de accesibilidad: se puede usar para convertir articulos, noticias o documentos en audio para usuarios con discapacidad visual, con la ventaja de que la inferencia local evita enviar contenido privado a terceros.
- Interfaces conversacionales en dispositivos embebidos: su tamano de repositorio de 0,1 GB y la ausencia de vocoder externo lo hacen adecuado para Raspberry Pi y otros equipos de bajos recursos que necesitan sintesis en tiempo real.
- Generacion de audiolibros y podcasts automatizados: la salida WAV permite encadenar fragmentos y posprocesar el audio; el control por fonemas IPA ayuda a corregir pronunciaciones de nombres propios o terminos tecnicos.
- Prototipado de demos web: mediante phoonnx.js se puede ofrecer sintesis en el navegador con la demo publica de TigreGotico, util para validar una voz antes de integrarla en un producto.
- Pruebas de regresion en pipelines de TTS: al ser un modelo pequeno y determinista en su entrada fonetica, sirve como referencia para comparar cambios en la normalizacion de texto o en la fonemizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno, puede ejecutarse en CPU y en GPUs de gama baja.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU; no se dispone de cifras oficiales.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phoonnx/vits-en_gb-cori-medium | VITS | en-GB | ONNX | MIT | Objeto de esta ficha; sustituido por la version v2 |
| Phoonnx/vits-en_gb-cori-medium-espeak-v2 | VITS | en-GB | ONNX | MIT | Version retrenada sobre Piper 1.5 que reemplaza a este repositorio |
| Otras voces de rhasspy/piper-voices | VITS | multi-idioma | ONNX | MIT (segun upstream) | Coleccion upstream de voces Piper; misma familia tecnologica |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sustituido: la model card indica que la version v2 retrenada sobre Piper 1.5 reemplaza a este repositorio; usar la version antigua puede implicar menor calidad de voz.
- Dependencia de espeak-ng: los fonemas deben generarse con espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Un solo idioma: solo soporta ingles britanico (en-GB); no es multilingue.
- Entrada fonetica: no acepta texto crudo directamente sin una fase de normalizacion y fonemizacion previa (scriptconv), lo que anade complejidad al pipeline.
- Sin datos de evaluacion: no hay benchmarks publicados que permitan estimar calidad subjetiva (MOS) ni comparaciones objetivas.
- Riesgo de alucinacion acustica: como todo modelo generativo de voz, puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio, especialmente con nombres propios o terminos tecnicos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del upstream rhasspy/piper-voices y de espeak-ng, que se distribuye bajo GPL y puede condicionar la redistribucion del pipeline completo.
- Sin soporte de funciones de agente ni razonamiento: no debe confundirse con un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-cori-medium
- Version v2 que reemplaza a este repositorio: https://huggingface.co/Phoonnx/vits-en_gb-cori-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/cori/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
