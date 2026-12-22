# rootxsu/nara-mini-v1

## Resumen

Nara Mini v1 es un modelo de síntesis de voz (text-to-speech) basado en Kokoro, adaptado para birmano (my) e inglés (en) por el autor rootxsu. El modelo deriva de Kokoro-82M de hexgrad y ofrece cuatro voces predefinidas: Shoon, Thazin, Ko Banyar y Htet Myat. Su propósito es proporcionar síntesis de voz local para birmano, un idioma con escasa cobertura en herramientas TTS open source, con soporte adicional de inglés en el mismo modelo.

El modelo se distribuye en dos formatos: pesos completos en precisión original (safetensors) y una exportación ONNX para dispositivos móviles con un decodificador cuantizado selectivamente a INT8 y un codificador en precisión completa. La salida de audio es mono a 24 kHz. El repositorio ocupa 2,8 GB e incluye paquetes `.nara` con grafos ONNX y metadatos para instalación en la aplicación Nara.

Su relevancia radica en la licencia Apache 2.0, que permite uso comercial y redistribución con atribución, y en la inclusión de reglas de pronunciación birmana, léxico de excepciones, normalización de números en birmano y fonemización inglesa mediante Misaki y eSpeak. Las cuatro voces se desarrollaron con voz sintética generada por VoxCPM2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (basada en StyleTTS2 con BERT, predictor, text encoder y decoder) |
| Parametros totales | no disponible (el modelo base Kokoro-82M tiene 82M, pero el autor no declara el recuento de Nara Mini v1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa pasajes largos en fragmentos más cortos) |
| Tipos de cuantizacion | Pesos completos en safetensors; ONNX con codificador en precisión completa y decodificador cuantizado selectivamente a INT8 |
| Idiomas soportados | Birmano (my) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos), ONNX (exportación móvil), paquetes `.nara` |

## Arquitectura y entrenamiento

Nara Mini v1 se construye sobre Kokoro, un modelo TTS de 82 millones de parámetros con arquitectura basada en StyleTTS2. Los tensores de inferencia se organizan en los módulos `bert`, `bert_encoder`, `predictor`, `text_encoder` y `decoder`, con claves con formato `<module>.<parameter>`. La configuración de arquitectura está en `config.json`, y los vectores de estilo, vocabulario y centros de bins de longitud están en `onnx/<voice>/voice.json`.

Cada una de las cuatro voces utiliza su propia red y su propio voicepack, con metadatos que aportan vocabulario y vectores de estilo. El procesamiento de texto aplica reglas de pronunciación birmana, un léxico de excepciones, fonemización inglesa (Misaki con dependencia de eSpeak) y normalización de números birmanos a palabras habladas antes de la fonemización. Las voces se desarrollaron a partir de voz sintética generada con VoxCPM2. La versión exacta del checkpoint de Kokoro utilizado como punto de partida no está registrada en la documentación de la release. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en birmano e inglés con salida mono a 24 kHz.
- Cuatro voces predefinidas: `shoon` (Shoon), `thazin` (Thazin), `ko-banyar` (Ko Banyar) y `htet-myat` (Htet Myat).
- Normalización de números en birmano a palabras habladas, con opción de desactivarla mediante `--no-normalize-numbers`.
- Fonemización inglesa mediante Misaki y eSpeak.
- Procesamiento de pasajes largos dividiéndolos en fragmentos más cortos.
- Inferencia local en CPU mediante ONNX, con control del número de hilos mediante `--threads`.
- Exportación para móvil con codificador en precisión completa y decodificador INT8.
- Empaquetado en archivos `.nara` con sumas de comprobación para la aplicación Nara.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Accesibilidad para hablantes de birmano: convertir texto en voz sintética local en aplicaciones de lectura de pantalla o lectores de documentos, aprovechando el soporte nativo de pronunciación birmana y la normalización de números.
- Aplicaciones móviles sin conexión: integrar los paquetes `.nara` con grafos ONNX y decodificador INT8 en la app Nara o en apps propias para generar voz en el dispositivo sin depender de la nube.
- Contenido educativo bilingüe birmano-inglés: narrar materiales de aprendizaje que mezclan ambos idiomas, usando la fonemización inglesa y las reglas birmanas en el mismo pipeline.
- Atención al cliente en birmano: generar respuestas de voz pregrabadas o dinámicas para menús telefónicos y asistentes con las cuatro voces disponibles, eligiendo la voz según el contexto.
- Audiolibros y narración de artículos: procesar pasajes largos en fragmentos y concatenar el audio resultante para narraciones de documentos o noticias.
- Prototipado de asistentes de voz: usar la inferencia en CPU con ONNX para validar flujos de voz en entornos de desarrollo sin GPU, ajustando el número de hilos con `--threads`.
- Localización de contenido: doblar o generar pistas de voz en birmano para vídeos y materiales formativos con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Kokoro-82M es de tamaño reducido y la exportación ONNX está pensada para ejecución en CPU y dispositivos móviles.
- GPU recomendadas: no disponible; la documentación del autor describe inferencia en CPU mediante ONNX, no en GPU.
- Cabe en GPU consumer: no disponible; el ejemplo oficial ejecuta el codificador y el decodificador ONNX en CPU.
- Opciones de despliegue: inferencia local con Python 3.10 o superior mediante `synthesize.py` y ONNX Runtime; paquetes `.nara` para la aplicación Nara; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponible; el autor indica que el rendimiento depende del hardware del dispositivo, el formato de exportación y la longitud del pasaje.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nara Mini v1 | no disponible (base Kokoro-82M) | Birmano, inglés | Apache 2.0 | safetensors, ONNX, `.nara` | Cuatro voces, normalización de números birmana |
| Kokoro-82M (hexgrad) | 82M | Múltiples (incluye inglés) | Apache 2.0 | safetensors, ONNX | Modelo base del que deriva Nara Mini v1 |
| VoxCPM2 (openbmb) | no disponible | no disponible | no disponible | no disponible | Usado para generar la voz sintética de las cuatro voces |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La pronunciación y la prosodia pueden variar según el texto y la mezcla de idiomas.
- La normalización de números sigue las reglas de lectura birmanas, incluso en texto con mezcla de idiomas.
- Los pasajes largos se procesan en fragmentos más cortos, lo que puede afectar a la coherencia prosódica entre fragmentos.
- El rendimiento depende del hardware, el formato de exportación y la longitud del pasaje.
- La versión exacta del checkpoint de Kokoro utilizado no está registrada en la documentación de la release.
- La redistribución exige cumplir la sección 4 de Apache 2.0: incluir copia de la licencia, conservar los avisos de atribución de NOTICE (Nara Mini v1, Nara contributors, https://naraaudio.app y los reconocimientos upstream), marcar archivos modificados y mantener avisos de copyright en derivados en forma de código fuente.
- El uso comercial está permitido bajo Apache 2.0 con las obligaciones de atribución indicadas.
- Las dependencias Misaki y eSpeak mantienen sus propias licencias.
- No se han publicado datos de sesgos ni de tasas de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rootxsu/nara-mini-v1
- Repositorio referenciado en la model card: https://huggingface.co/YeeNyunn/nara-mini-v1
- Sitio web del proyecto: https://naraaudio.app
- Kokoro (modelo base): https://huggingface.co/hexgrad/Kokoro-82M
- VoxCPM2 (voz sintética para las voces): https://huggingface.co/openbmb/VoxCPM2
