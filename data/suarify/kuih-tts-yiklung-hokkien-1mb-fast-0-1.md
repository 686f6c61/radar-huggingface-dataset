# Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1

## Resumen

Kuih TTS Yiklung Hokkien 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado exclusivamente al hokkien (variantes de Malasia y Singapur). El modelo genera audio mono a 24 kHz a partir de texto en hokkien y se distribuye como un grafo ONNX compacto de 987.449 bytes (aproximadamente 1 MB), lo que lo convierte en una opcion extremadamente ligera para despliegue en dispositivos con recursos muy limitados.

Se trata de una revision optimizada ("Fast 0.1") del modelo base Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1. La version Fast conserva los pesos del hablante e introduce cambios en el grafo de inferencia: sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El numero de version de la rama Fast es independiente de la version de entrenamiento.

La relevancia actual del modelo radica en su tamano reducido (sub-1 MB en pesos) combinado con soporte nativo de ONNX, lo que facilita la integracion en entornos sin GPU, navegadores o sistemas embebidos. Ademas, incorpora un frontend de pronunciacion y diccionarios compartidos (que anaden unos 10,53 MB adicionales al despliegue). El proyecto reconoce el uso de MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R) en el pipeline de voz original y el frontend Paradee-Hokkien de Sivasubramanian Ramanathan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | No disponible (pesos ONNX de 987.449 bytes, aproximadamente 1 MB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible (grafo ONNX ya compacto) |
| Idiomas soportados | Hokkien (nan); variantes malasia y Singapur |
| Licencia | No disponible en los metadatos; el frontend Paradee-Hokkien incluye terminos no comerciales de terceros |
| Formato de pesos | ONNX (archivo `kuih-tts-yiklung-hokkien-1mb-fast-0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red de sintesis de voz exportada a formato ONNX. No se dispone de informacion detallada sobre el tipo concreto de arquitectura (por ejemplo, si es un modelo basado en difusion, flow-matching, VITS o similar), el numero de capas ni la composicion del dataset de entrenamiento. La model card no indica el numero de tokens, horas de audio ni si se aplicaron tecnicas de RLHF o DPO, datos que no aplican habitualmente a un TTS pero que tampoco se documentan.

La innovacion tecnica destacable de la variante Fast 0.1 respecto al modelo base compacto (`Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1`) consiste en tres optimizaciones del grafo de inferencia: (1) se reemplaza el banco armonico explicito por una suma en forma cerrada, (2) se precalcula la normalizacion de solapamiento, y (3) se simplifica la interpolacion del limitador. Estas modificaciones buscan reducir el coste computacional manteniendo los pesos del hablante. El modelo incluye control de pitch (en semitonos), rango de pitch y velocidad de lectura. La validacion reportada por el autor consiste en 60 comprobaciones de sintesis que produjeron salidas finitas y no silenciosas por debajo del nivel de escala completo, coincidiendo en longitud con la fuente compacta; el autor aclara que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.

## Capacidades

- Sintesis de voz (text-to-speech) en hokkien, con salida de audio mono a 24 kHz.
- Soporte de variantes de Malasia y Singapur del hokkien (segun las etiquetas del modelo).
- Control de prosodia basico: pitch en semitonos (`--pitch`), escala de movimiento de pitch (`--range`) y velocidad de lectura (`--speed`).
- Inferencia via ONNX, lo que permite ejecucion en entornos sin GPU.
- Frontend de pronunciacion con diccionarios compartidos (Paradee-Hokkien) y diccionarios que anaden aproximadamente 10,53 MB.
- Demo en navegador con gestion de streaming separada.
- No se documentan capacidades de vision, audio de entrada, tool calling, razonamiento multietapa ni agentes, al tratarse de un modelo TTS.

## Casos de uso

- Locucion de frases y menus en hokkien para aplicaciones moviles: el modelo genera audio a 24 kHz a partir de texto hokkien con un grafo de menos de 1 MB, adecuado para apps donde el tamano de instalacion es critico.
- Integracion en asistentes de voz offline para hablantes de hokkien en Malasia y Singapur: al ejecutarse sobre ONNX sin necesidad de GPU, puede desplegarse en ordenadores de bajo coste o en el navegador.
- Pruebas de concepto y prototipado de TTS multilingue: su tamano reducido permite iteraciones rapidas y comparaciones con el modelo compacto base mediante los archivos de validacion incluidos.
- Generacion de avisos o anuncios cortos en comercios y transporte publico en comunidades hokkien-parlantes: el control de velocidad y pitch permite ajustar la locucion a contextos de megafonia.
- Investigacion en sintesis de voz para lenguas de bajos recursos: el modelo sirve como referencia ligera para estudiar la calidad del frontend Paradee-Hokkien y la pronunciacion de variantes regionales.
- Accesibilidad en aplicaciones de lectura: lectura en voz alta de textos en hokkien para personas con dificultades visuales o de lectoescritura en dichas comunidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada por el autor consiste en 60 comprobaciones de sintesis que verifican que las salidas son finitas, no silenciosas y quedan por debajo del nivel de escala completo, con longitudes coincidentes con la fuente compacta. El autor indica explicitamente que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el grafo ONNX ocupa 987.449 bytes y la ejecucion es compatible con CPU segun el entorno ONNX.
- GPU recomendadas: no disponible; no se especifican GPU concretas. La naturaleza ONNX del modelo permite ejecucion en CPU.
- Ejecucion en GPU de consumo: previsiblemente si en cualquier GPU moderna e incluso en CPU, aunque no se aportan datos de latencia ni memoria.
- Opciones de despliegue: ejecucion local mediante Python (`synth.py`) con `requirements.txt`, runtime ONNX, y demo en navegador con streaming gestionado aparte.
- Almacenamiento adicional: los diccionarios compartidos anaden aproximadamente 10,53 MB, y los recursos de runtime y pronunciacion requieren espacio extra no cuantificado.
- Latencia y throughput estimados: no disponibles; el autor senala expresamente que las comprobaciones no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1 | ONNX de 987.449 bytes | No disponible (salida 24 kHz mono) | Hokkien (nan) | No disponible; frontend con terminos no comerciales | Hugging Face (0 descargas, 0 likes) |
| Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1 | Modelo compacto base, tamano no disponible en esta ficha | No disponible | Hokkien (nan) | No disponible | Hugging Face |
| MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS | No disponible en esta ficha | No disponible | Hokkien | No disponible | Hugging Face |

Los modelos comparables son la version compacta base del mismo autor y el modelo MERaLiON-OmniVoice-Hokkien-TTS de A*STAR I2R citado en la model card. No se dispone de datos de parametros, contexto ni rendimiento de estos modelos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el modelo esta restringido a una unica lengua (hokkien) y variantes regionales concretas, lo que limita su aplicabilidad fuera de ese ambito.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero la precision de pronunciacion no ha sido validada; el autor indica que las pruebas no establecen precision de pronunciacion.
- Limitaciones de idioma y contexto: hokkien exclusivamente; las etiquetas `nan` y variantes malasia/Singapur restringen el dominio linguistico.
- Restricciones de licencia: la licencia del modelo no esta indicada en los metadatos; el frontend Paradee-Hokkien incluye terminos no comerciales de terceros que pueden afectar al uso comercial del pipeline completo. Es imprescindible revisar `frontend/vendor/paradee_hokkien/NOTICE` y `LICENSE` antes de produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere un uso muy limitado; la validacion es superficial (60 comprobaciones) y no cubre equivalencia perceptiva ni velocidad por dispositivo; los recursos de runtime y pronunciacion requieren almacenamiento adicional no cuantificado completamente (aproximadamente 10,53 MB de diccionarios mas runtime).
- El numero de version de la rama Fast (0.1) es independiente de la version de entrenamiento, lo que puede confundir al seleccionar variantes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1
- Modelo base compacto: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1/tree/de155a24e9127a997f1424f8de259fee0116eb2e
- MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R): https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Avisos de terceros Paradee-Hokkien: ruta `frontend/vendor/paradee_hokkien/NOTICE` en el repositorio
- Licencia Paradee-Hokkien: ruta `frontend/vendor/paradee_hokkien/LICENSE` en el repositorio
- Demo de audio: rutas `samples/preview.wav` y `samples/comparison.wav` en el repositorio
- Validacion: ruta `validation.json` en el repositorio
