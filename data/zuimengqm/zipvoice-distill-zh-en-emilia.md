# zuimengqm/zipvoice-distill-zh-en-emilia

## Resumen

ZipVoice distill zh-en emilia es un paquete de síntesis de voz (TTS) en formato ONNX derivado de ZipVoice, distribuido por el usuario zuimengqm a partir de los binarios de `k2-fsa/sherpa-onnx`. El repositorio no contiene pesos en formato nativo de entrenamiento, sino dos archivos zip autocontenidos (int8 y fp32) pensados para importarse directamente en una aplicación de escritorio o móvil. El modelo cubre síntesis bilingüe chino-inglés y se apoya en el corpus Emilia, un conjunto de datos multilingüe de habla espontánea y leída.

La arquitectura es la típica de un sistema TTS en dos etapas: un encoder y un decoder acústico en ONNX que predicen representaciones intermedias, y un vocoder neuronal separado (`vocos_24khz.onnx`, 54 MB) que convierte esas representaciones en audio a 24 kHz. La variante int8 reduce el decoder a 124,7 MB y el encoder a 5,6 MB, mientras que la fp32 ocupa 477,5 MB y 17,6 MB respectivamente. El paquete incluye además un léxico de 1,7 MB y un fichero de tokens de 2,6 KB.

La relevancia de este repositorio es práctica: empaqueta un pipeline TTS completo y ligero (186 MB en int8) en archivos listos para desplegar sin dependencias de Python ni de frameworks de deep learning, lo que facilita la integración en apps nativas mediante ONNX Runtime. No obstante, la información publicada es mínima (sin model card técnica, sin benchmarks, sin licencia declarada) y el repositorio no registra descargas ni interacciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: encoder + decoder acústico en ONNX y vocoder neuronal Vocos a 24 kHz |
| Parámetros totales | no disponible (tamaños en bytes de los binarios: decoder int8 124.657.100 B, decoder fp32 477.534.010 B, encoder int8 5.570.211 B, encoder fp32 17.633.735 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 y fp32 |
| Idiomas soportados | chino e inglés (según el nombre del modelo y el corpus Emilia) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`decoder.onnx`, `encoder.onnx`, `vocos_24khz.onnx`) empaquetados en zip |

## Arquitectura y entrenamiento

El sistema sigue un diseño de TTS neuronal en cascada. Un encoder procesa la secuencia de entrada (texto o fonemas derivados del léxico incluido) y un decoder genera representaciones acústicas intermedias; ambas etapas se exportan como grafos ONNX independientes. La síntesis final la realiza Vocos, un vocoder basado en redes convolucionales que opera a 24 kHz y que se distribuye como un tercer grafo ONNX de 54 MB. El paquete incluye `tokens.txt` y `lexicon.txt`, lo que sugiere un frontend basado en léxico y tokens para el mapeo texto-fonema en chino e inglés.

El modelo se presenta como una versión destilada (distill) de ZipVoice entrenada sobre el corpus Emilia para los pares chino-inglés. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas del proceso de destilación. La procedencia declarada es el proyecto `k2-fsa/sherpa-onnx`, del que se han tomado los binarios int8/fp32, se ha eliminado `espeak-ng-data` (obsoleto desde la versión 2.0.0 del proyecto) y los directorios de pruebas y voces, se han renombrado los archivos `*.int8.onnx` a `*.onnx` y se ha añadido el vocoder Vocos.

## Capacidades

- Síntesis de voz (text-to-speech) bilingüe chino-inglés.
- Generación de audio a 24 kHz mediante el vocoder Vocos incluido.
- Ejecución sin Python: los grafos ONNX pueden cargarse con ONNX Runtime en C++, C#, Java, Swift o Kotlin.
- Despliegue offline: el paquete es autocontenido (modelos, tokens, léxico y vocoder en un solo zip).
- Dos niveles de precisión seleccionables (int8 para tamaño reducido, fp32 para mayor fidelidad).
- No se ha documentado soporte de clonación de voz, control de prosodia, tool calling, razonamiento multi-paso ni otras capacidades más allá de la síntesis.

## Casos de uso

- Lectura por voz en aplicaciones móviles: el paquete int8 de 186 MB puede embeberse en una app Android o iOS y ejecutarse con ONNX Runtime Mobile para leer textos de interfaz o contenido, sin conexión a red.
- Asistentes de voz embebidos: integración del encoder/decoder ONNX en un asistente local que convierta respuestas de texto en audio a 24 kHz, con latencia baja al no requerir servicios en la nube.
- Accesibilidad para personas con discapacidad visual: conversión de documentos y notificaciones a voz en chino e inglés dentro de lectores de pantalla o aplicaciones de escritorio.
- Generación de audio para contenido educativo: narración automática de materiales bilingües en plataformas de e-learning que necesiten voces sintéticas sin depender de APIs externas.
- Sistemas de anuncios y megafonía: síntesis dinámica de mensajes en comercios, transporte o industria con un binario ligero desplegable en dispositivos de bajo consumo.
- Pruebas y prototipado de pipelines TTS: uso del paquete fp32 como referencia de calidad y del int8 como variante de producción para comparar fidelidad y rendimiento en entornos controlados.
- Integración en aplicaciones de escritorio multiplataforma: carga de los grafos ONNX desde C# o Java para añadir lectura de texto en herramientas de productividad sin incorporar un runtime de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño de los binarios, la variante int8 (186 MB en total) cabe holgadamente en cualquier GPU con 1-2 GB de memoria libre, y la fp32 (551 MB) en torno a 2 GB.
- GPU recomendadas: no disponibles; al ser un modelo pequeño, cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) o incluso CPU puede ejecutarlo.
- Compatibilidad con GPU consumer: sí, tanto int8 como fp32 por su reducido tamaño.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, NNAPI), sherpa-onnx, y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ZipVoice distill zh-en emilia | no disponible (decoder fp32 ~477 MB) | no disponible | chino, inglés | no disponible | ONNX |
| Piper (rhasspy/piper) | no disponible (modelos de decenas de MB) | no disponible | multilingüe | MIT (habitual) | ONNX |
| Coqui TTS (XTTS v2) | no disponible | no disponible | multilingüe | no comercial (CPML) | PyTorch |
| Kokoro | no disponible (82M) | no disponible | varios | Apache 2.0 | ONNX/PyTorch |

La comparación cuantitativa no es posible con la información disponible; los datos de los modelos alternativos proceden del conocimiento general y deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- La model card no documenta licencia, por lo que el uso comercial no está garantizado y requiere contactar con el autor o con el proyecto `k2-fsa/sherpa-onnx` original.
- No hay información sobre sesgos, calidad de voz por acento, ni comportamiento en dominios específicos (números, siglas, nombres propios).
- Riesgo de alucinación o pronunciación incorrecta en texto fuera de dominio, especialmente en palabras no cubiertas por el léxico incluido.
- Solo se declaran chino e inglés; no hay soporte documentado para otras lenguas.
- El repositorio no registra descargas ni validación de la comunidad, lo que reduce la confianza en la reproducibilidad del paquete.
- Al ser una versión destilada, la calidad puede ser inferior a la del modelo ZipVoice original; no se aportan métricas que lo cuantifiquen.
- El paquete elimina `espeak-ng-data`, por lo que el frontend de texto a fonemas depende del léxico incluido y puede no cubrir todos los casos.
- No se especifican requisitos de versión de ONNX Runtime ni compatibilidad con opsets concretos, lo que puede provocar fallos de carga en runtimes antiguos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zuimengqm/zipvoice-distill-zh-en-emilia
- Proyecto sherpa-onnx (origen de los binarios): https://github.com/k2-fsa/sherpa-onnx
- Corpus Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Vocoder Vocos: https://github.com/gemelo-ai/vocos
- ONNX Runtime: https://onnxruntime.ai/
