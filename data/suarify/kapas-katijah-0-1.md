# Suarify/kapas-katijah-0.1

## Resumen

Kapas Katijah 0.1 es un modelo de sintesis de voz (text-to-speech) en bahasa malasia desarrollado por Suarify, disponible en Hugging Face bajo el identificador `Suarify/kapas-katijah-0.1`. Se trata de una voz femenina malaya de tamano extremadamente reducido: 513.131 parametros (513k) y un unico archivo de pesos de 550.383 bytes (unos 0,1 GB de repositorio), lo que lo situa en la categoria de modelos "tiny" orientados a despliegue en entornos con recursos muy limitados.

El modelo sigue el pipeline `text-to-speech` con la libreria `sanotts` y se deriva de `csukuangfj/vits-piper-id_ID-news_tts-medium`, un modelo VITS/piper de indonesio. Kapas adapta esa base a malayo con un presupuesto de parametros minimo, produciendo audio a 22050 Hz a partir de secuencias de IDs de fonemas que genera el frontend externo `phonemizer-ng` con codigo de idioma `ms`. Su relevancia radica en su huella de almacenamiento inferior a 1 MB y su licencia MIT, que lo hacen candidato para sintesis offline en dispositivos embebidos o aplicaciones donde el peso del modelo es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generativa de sintesis de voz (familia VITS/piper, derivada de `csukuangfj/vits-piper-id_ID-news_tts-medium`); decodificador acustico y decoder con cuantizacion int8 por tensor y predictor de duracion en fp16 |
| Parametros totales | 513.131 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa secuencias de IDs de fonemas, sin ventana de contexto definida) |
| Tipos de cuantizacion | Hibrida: duracion en fp16, acustico y decoder en int8 por tensor con factor de escala (`float32 = int8 * scale`) |
| Idiomas soportados | Malayo (bahasa malasia, codigo `ms`) |
| Licencia | MIT (pesos; el runtime y las herramientas tienen sus propias condiciones) |
| Formato de pesos | Formato propietario `roota.raw-mixed.v1` con `manifest.json` (offsets, shapes, dtypes y escalas); el autor no publica pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

Kapas Katijah 0.1 es un modelo TTS derivado de la arquitectura VITS/piper implementada en `csukuangfj/vits-piper-id_ID-news_tts-medium`. El flujo de inferencia recibe secuencias de IDs de fonemas generadas por el frontend externo `phonemizer-ng -v ms` y devuelve una forma de onda a 22050 Hz. Los pesos son hibridos: el predictor de duracion se almacena en fp16 y los tensores del acustico y del decoder en int8 por tensor, dequantizandose como `float32 = int8 * scale` segun los valores de `scale` del `manifest.json`.

El autor indica que es una voz femenina "totalmente entrenada" de 513k parametros, ajustada sobre la base indonesia mencionada. No se proporcionan en la ficha datos sobre el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni la existencia de fases de RLHF o DPO, por lo que estos datos deben considerarse no disponibles. El modelo esta empaquetado en el formato propietario `roota.raw-mixed.v1` con un manifiesto que describe offsets de bytes, shapes, dtypes y valores de escala de cada tensor.

## Capacidades

- Sintesis de voz a partir de texto en malayo (`ms`), con salida de audio a 22050 Hz.
- Reconocimiento de fonemas mediante el frontend externo `phonemizer-ng -v ms` incluido con el modelo.
- Voz unica (femenina, "Katijah"); no admite cambio de hablante ni clonacion de voz.
- Generacion de problemas de audio en formato raw de ondas (formato `roota.raw-mixed.v1`), con manifiesto para reconstruccion.
- Tamano extremadamente reducido (513.131 parametros, 550.383 bytes de pesos) apto para ejecucion offline y en dispositivos con poca memoria.
- No se documenta soporte de tool calling, agentes, vision, audio input ni razonamiento multilingue.

## Casos de uso

- Aplicaciones embebidas de lectura en voz alta en malayo: con menos de 1 MB de pesos, el modelo puede integrarse en firmware o aplicaciones moviles para leer texto en pantalla sin dependencia de la nube.
- Asistentes de voz offline en dispositivos IoT: la sintesis local a 22050 Hz permite dar respuestas habladas en bahasa malasia en dispositivos con memoria limitada, reduciendo la latencia de red.
- Lectura de notificaciones y mensajes en aplicaciones Android/iOS: al ejecutarse en el dispositivo, se protege la privacidad de contenidos y no se requiere envio de texto a servidores externos.
- Prototipado y experimentacion con pipelines TTS en `sanotts`: util para validar el flujo `phonemizer-ng` + `roota.raw-mixed.v1` antes de escalar a voces de mayor calidad.
- Sistemas de accesibilidad para personas con discapacidad visual: permite pronunciar menus, articulos y formularios en malayo en entornos sin conexion.
- Demos y juguetes educativos de sintesis de voz: su precio computacional minimo y licencia MIT lo hacen apropiado para pruebas academicas de TTS en bahasa malasia.
- Generacion de audio en entornos restringidos (contenedores minimos, Raspberry Pi o similares): el reducido consumo de memoria facilita el despliegue junto a otras cargas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB. Los pesos ocupan 550.383 bytes (menos de 1 MB), por lo que en la practica el cuello de botella es la memoria del runtime y el frontend de fonemizacion, no los pesos.
- GPU recomendadas: no requiere GPU. Es ejecutable en CPU; en caso de usar GPU, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos embebidos, dada la huella de menos de 1 MB de pesos.
- Opciones de despliegue: runtime `sanotts` (libreria declarada por el autor) junto con `phonemizer-ng -v ms`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este formato TTS propietario.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor advierte que la calidad esta limitada por el presupuesto de 513k parametros y no alcanza naturalidad humana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Kapas Katijah 0.1 | 513.131 (513k) | Secuencias de IDs de fonemas (`phonemizer-ng -v ms`) | Malayo (`ms`) | MIT | `roota.raw-mixed.v1` (runtime `sanotts`) | Hugging Face, 0 descargas, 0 likes en la informacion disponible |
| `csukuangfj/vits-piper-id_ID-news_tts-medium` (base) | No disponible | Texto -> fonemas VITS/piper | Indonesio (`id_ID`) | No disponible | Pesos piper/VITS (no disponible en la informacion) | Hugging Face (referenciada como base) |
| Piper TTS multilingue (familia) | Variable; modelos "tiny"/"medium" de tamano similar | Texto -> fonemas | Varios idiomas (incluye malayo en la familia piper) | Variable segun modelo (MIT en varios) | ONNX / piper | Hugging Face / repositorios de piper |

Nota: no se dispone en la informacion proporcionada de benchmarks ni de parametros numericos de los modelos comparables; la comparativa se limita a datos estructurales y de licencia.

## Limitaciones y advertencias

- Voz unica (femenina) y un solo idioma (malayo); no hay soporte de cambio de hablante ni de otros idiomas.
- El texto largo debe dividirse en frases; no se garantiza coherencia prosodica en parrafos extensos.
- Los numeros y abreviaturas deben escribirse como palabras antes de la sintesis; no se documenta normalizacion automatica de texto.
- La calidad esta limitada por el presupuesto de 513.131 parametros; el propio autor advierte que no alcanza naturalidad humana.
- "Kamarul" es una variante con cambio de tono de los mismos pesos, no un modelo entrenado por separado.
- Riesgo de alucinacion / errores de pronunciacion: no disponible informacion especifica; al ser un modelo TTS, los errores se manifiestan como pronunciaciones incorrectas o artefactos de audio.
- Sesgos conocidos: no se documentan; al tratarse de una unica voz femenina y de entrenamiento sobre una base indonesia, puede haber sesgos de acento y prosodia.
- Licencia MIT para los pesos; el runtime `sanotts` (MIT) y las herramientas auxiliares (por ejemplo, `phonemizer-ng`) tienen sus propias condiciones, que deben revisarse para uso comercial.
- El modelo se ofrece "AS IS", sin garantias ni responsabilidad por parte de Suarify.
- El formato de pesos `roota.raw-mixed.v1` es propietario y requiere el manifiesto `manifest.json` y el runtime `sanotts`; no es directamente compatible con safetensors, GGUF u ONNX.
- El repositorio registra 0 descargas y 0 likes en la informacion disponible, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kapas-katijah-0.1
- Modelo base: https://huggingface.co/csukuangfj/vits-piper-id_ID-news_tts-medium
- Repositorio y paper de la arquitectura base (VITS): no disponible en la informacion proporcionada
- Runtime `sanotts`: no disponible en la informacion proporcionada
- Frontend `phonemizer-ng`: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
