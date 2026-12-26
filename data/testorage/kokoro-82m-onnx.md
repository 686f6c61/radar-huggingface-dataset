# testorage/kokoro-82m-onnx

## Resumen

`testorage/kokoro-82m-onnx` es una redistribución del build ONNX de **Kokoro-82M v1.0**, un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado originalmente por hexgrad y publicado bajo licencia Apache 2.0. El repositorio lo mantiene el usuario `testorage` para su aplicación Testorage, que descarga los ficheros una sola vez y ejecuta la inferencia en el dispositivo del usuario sin enviar datos a ningún servidor.

El modelo convierte texto en inglés en audio con 55 ficheros de estilo de voz distintos y se distribuye en tres variantes de precisión (fp32, q8 y q4f16), lo que permite elegir entre calidad máxima y tamaño mínimo (desde unos 92 MB en q8 hasta unos 326 MB en fp32). Al estar exportado a ONNX y etiquetado para `transformers.js`, puede ejecutarse tanto en navegador como en Node.js o en runtimes ONNX nativos.

Su relevancia ahora es práctica: ofrece TTS neuronal de calidad razonable con un coste computacional muy bajo, ejecutable en CPU consumer o en el navegador, algo útil para aplicaciones que necesitan lectura en voz alta sin depender de APIs en la nube ni de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS Kokoro-82M v1.0; la model card no detalla la arquitectura interna) |
| Parametros totales | 82 millones (82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (`model.onnx`, ~326 MB), q4f16 (`model_q4f16.onnx`, ~155 MB), q8 (`model_quantized.onnx`, ~92 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con `config.json`, `tokenizer.json`, `tokenizer_config.json` y 55 ficheros de voz `voices/*.bin`) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo: se limita a indicar que es una copia sin modificar del build ONNX de Kokoro-82M v1.0. Como dato objetivo, el modelo tiene 82 millones de parámetros y se distribuye con 55 ficheros de estilo de voz en formato `.bin`, que actúan como condicionamiento de la voz emitida.

El repositorio es una redistribución: los ficheros provienen de `onnx-community/Kokoro-82M-v1.0-ONNX` en la revisión `1939ad2a8e416c0acfeecc08a694d14ef25f2231`, a su vez derivada de `hexgrad/Kokoro-82M`, y se publican sin cambios bajo Apache 2.0. La model card incluye hashes SHA-256 de los tres ficheros ONNX para verificar integridad. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Selección de voz mediante 55 ficheros de estilo (`voices/*.bin`).
- Ejecución local en el dispositivo: la aplicación Testorage descarga los ficheros una vez y no envía datos a un servidor.
- Compatibilidad con `transformers.js`, lo que habilita ejecución en navegador y en Node.js sobre ONNX Runtime.
- Tres niveles de precisión intercambiables (fp32, q4f16, q8) para ajustar calidad frente a tamaño y velocidad.
- No se documentan capacidades de clonación de voz, control de emociones, multilingüismo, tool calling ni agentes.

## Casos de uso

- **Lectura en voz alta dentro de una aplicación web**: con `transformers.js` y el fichero q8 (unos 92 MB), la aplicación puede sintetizar texto en el navegador del usuario sin backend ni coste de API, descargando el modelo una sola vez.
- **Aplicaciones de práctica de idiomas**: Testorage lo usa para leer guiones de práctica en inglés; el modelo es adecuado porque el único idioma soportado es `en` y el coste de inferencia en CPU es bajo.
- **Lectura de contenidos para accesibilidad**: convertir artículos, notas o documentación en audio para usuarios con discapacidad visual, ejecutando la síntesis localmente para no exponer el texto a terceros.
- **Prototipado rápido de interfaces de voz**: integrar TTS en demos o pruebas de concepto en Node.js con ONNX Runtime, sin necesidad de GPU ni de servicios externos.
- **Generación de audiolibros o material formativo offline**: procesar por lotes textos largos con la variante fp32 (326 MB) para maximizar calidad, eligiendo entre las 55 voces disponibles según el tipo de contenido.
- **Asistentes locales con requisito de privacidad**: aplicaciones de escritorio o embebidas que deben funcionar sin conexión y donde no se permite enviar texto a la nube; el modelo cabe en memoria junto al resto de la aplicación.
- **Sistemas de avisos y notificaciones habladas**: generar mensajes de voz cortos en inglés en dispositivos con recursos limitados usando la variante q4f16 (155 MB) o q8 (92 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta tamaños de fichero y hashes SHA-256, sin métricas de calidad (MOS, WER, RTF) ni comparativas.

## Requisitos de hardware

- **VRAM/RAM estimada**: al ser un modelo de 82M parámetros, los requisitos son modestos. Los ficheros pesan aproximadamente 326 MB (fp32), 155 MB (q4f16) y 92 MB (q8); a eso hay que sumar la memoria de trabajo del runtime ONNX y los ficheros de voz.
- **GPU recomendadas**: no se especifican. El modelo está pensado para ejecución en CPU y en navegador; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100 o H100) podría acelerar la inferencia, pero no hay datos publicados que lo confirmen.
- **Consumer GPU**: cabe holgadamente en cualquier GPU consumer e incluso se ejecuta en CPU; no se requiere GPU dedicada.
- **Opciones de despliegue**: `transformers.js` (navegador y Node.js), ONNX Runtime (Python, C++, C#, Java) y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| testorage/kokoro-82m-onnx | 82M | no disponible | en | Apache 2.0 | ONNX (fp32, q8, q4f16) | Redistribución del build ONNX de Kokoro-82M v1.0 con 55 voces |
| hexgrad/Kokoro-82M | 82M | no disponible | en | Apache 2.0 | no disponible | Modelo original del que deriva esta copia |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82M | no disponible | en | Apache 2.0 | ONNX | Conversión ONNX de la que se copian los ficheros |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- **Solo inglés**: el modelo está etiquetado únicamente con `en`; no se documenta soporte para castellano ni otros idiomas.
- **Sesgos**: no se documentan análisis de sesgos en la model card; al ser un modelo de voz entrenado con datos no descritos, pueden existir sesgos en la representación de acentos y voces.
- **Alucinación y errores de pronunciación**: no hay métricas publicadas de fidelidad (WER/MOS); en TTS los errores se manifiestan como pronunciación incorrecta, omisiones o artefactos de audio, especialmente con texto fuera de dominio o nombres propios.
- **Licencia**: Apache 2.0 permite uso comercial y redistribución, pero conviene conservar el aviso de licencia y el fichero `LICENSE`; los ficheros se redistribuyen sin cambios desde `onnx-community/Kokoro-82M-v1.0-ONNX`.
- **Repositorio de terceros**: es una copia mantenida por un usuario individual (`testorage`) con 50 descargas; para producción conviene verificar los hashes SHA-256 publicados o descargar directamente del repositorio original de `onnx-community` o de `hexgrad`.
- **Arquitectura no documentada**: la model card no detalla la arquitectura, los datos de entrenamiento ni las limitaciones técnicas, lo que dificulta evaluar riesgos en producción.
- **Contexto y longitud de entrada**: no se especifica la longitud máxima de texto por síntesis; textos largos probablemente deban trocearse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/testorage/kokoro-82m-onnx
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Conversión ONNX de origen: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Revisión exacta usada como origen: `1939ad2a8e416c0acfeecc08a694d14ef25f2231` en el repositorio anterior
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, demos o repositorios de código).
