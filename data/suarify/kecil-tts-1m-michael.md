# Suarify/kecil-tts-1m-michael

## Resumen

kecil-tts-1m-michael (v2) es un modelo de síntesis de voz (text-to-speech) en malayo de Malasia desarrollado por Suarify, pensado para generar una voz masculina sintética. Se trata de una versión compacta (en torno a 1 millón de parámetros según el nombre y el tamaño del fichero ONNX de ~990 KB) orientada a ejecución local y a inferencia en el navegador mediante transformers.js. Resuelve el problema de disponer de TTS ligero en malayo con una huella mínima de memoria.

El modelo recibe exclusivamente identificadores de fonemas y un valor de velocidad, y devuelve una onda de audio mono a 24 kHz en float32. La versión v2 sustituye cuatro bloques acústicos por una red convolucional INT8 compacta en la que ya vienen integrados el ajuste de ritmo, tono y énfasis consonántico (ajuste C a 1,6), de modo que el runtime no necesita procesar esos parámetros por separado. Es relevante porque permite integrar TTS en aplicaciones web, móviles o dispositivos con recursos muy limitados sin dependencias pesadas, y funciona sin conexión una vez descargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta INT8 (según model card; sin detalles de capas) |
| Parametros totales | ~1 millón (implícito en el nombre y tamaño del ONNX; no confirmado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo TTS, recibe secuencia de IDs de fonemas) |
| Tipos de cuantizacion | ONNX INT8 (fichero `onnx/model_quantized.onnx`, 990.289 bytes) |
| Idiomas soportados | malayo (ms, bahasa melayu de Malasia) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (transformers.js) |
| Frecuencia de salida | 24 kHz mono float32 |
| Entradas | `input_ids` int64 [1, tokens] y `speed` float32 [1] |
| Modelo base | Suarify/kecil-tts-michael-v0.3.1 |
| SHA-256 | `4fc686510ec277dd73d79fa3dc8f80d17f46d21c69237443a722d90ecbce42c1` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento. Lo que se indica es que la versión v2 reemplaza cuatro bloques acústicos por una red convolucional INT8 compacta, y que el control de ritmo, tono y énfasis consonántico (C a 1,6) está embebido directamente en el grafo del modelo. El presupuesto de parámetros excluye el frontend compartido y el runtime, por lo que el tamaño citado corresponde únicamente al modelo de voz.

No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni sobre técnica de clonación o diseño de la voz. La voz se describe como "sintética" masculina para malayo de Malasia, pero no se detalla el proceso de generación del corpus.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo de Malasia a partir de fonemas.
- Voz masculina con ajuste de énfasis consonántico fijo (C 1,6) integrado en el grafo.
- Salida de audio a 24 kHz, mono, float32.
- Control de velocidad de habla mediante el parámetro `speed`.
- Ejecución offline una vez descargado el modelo.
- Uso en navegador mediante transformers.js y en Python mediante el loader `kecil_tts`.
- No soporta tool calling, razonamiento, agentes ni capacidades multilingües fuera del malayo.

## Casos de uso

- Avisos y locuciones en aplicaciones web en malayo: basta con enviar IDs de fonemas generados por el frontend Kecil (con un cero al inicio y otro al final) para obtener audio; la huella de ~1 MB permite cargarlo casi instantáneamente en el navegador.
- Asistentes de atención al cliente con respuestas pregrabadas: el modelo proporciona una voz sintética coherente para saludos y mensajes fijos (por ejemplo, "Selamat pagi, boleh saya bantu encik hari ini?").
- Aplicaciones móviles o de escritorio con inferencia offline: al funcionar sin red y con requisitos hardware mínimos, encaja en escenarios sin conectividad.
- Lectura de textos cortos en kioscos o puntos de información: el control de `speed` permite ajustar la cadencia al ritmo del aviso.
- Generación de contenido de audio para medios o vídeos en malayo con presupuesto de cómputo bajo.
- Prototipado rápido con el paquete npm `@suarify/kecil-tts-1m`, útil para demos web o pruebas de UX en navegador.
- Sistemas embebidos o dispositivos IoT con memoria limitada, dado que el modelo cuantizado INT8 ronda 1 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: muy baja; el fichero ONNX cuantizado ocupa 990.289 bytes (~1 MB), más el frontend Kecil y el runtime.
- GPU: no necesita GPU dedicada; puede ejecutarse en CPU, en navegador con WebAssembly/WebGPU y en dispositivos móviles.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) pero no es un requisito para el rendimiento.
- Despliegue: transformers.js en navegador, paquete npm `@suarify/kecil-tts-1m`, loader Python `kecil_tts`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un TTS convolucional).
- Latencia y throughput: no disponibles en la model card. Funciona offline una vez descargado.

## Comparativa con modelos similares

No se han encontrado modelos comparables directamente en la información disponible. Referencias internas del propio autor:

| Modelo | Tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| kecil-tts-1m-michael v2 | ~1 MB (ONNX INT8) | ms | CC-BY-4.0 | Voz masculina, C 1,6 embebido |
| kecil-tts-1m-michael v1 | no disponible | ms | CC-BY-4.0 | Revisión anterior, reproducible en enlace |
| kecil-tts-michael-v0.3.1 | no disponible | ms | no disponible | Modelo base declarado |
| kecil-tts-js (original) | ~8 MB | ms | no disponible | Voces originales de mayor tamaño |

## Limitaciones y advertencias

- Es voz sintética: la model card advierte de que debe divulgarse que el habla es generada.
- Riesgo de pronunciación incorrecta en nombres propios, palabrasinglesas y cantidades (donde el modelo recomienda revisar "by ear").
- Solo cubre malayo de Malasia; no hay soporte para otros idiomas ni variantes del malayo.
- La licencia CC-BY-4.0 exige atribución y permite uso comercial, pero el autor descarga toda garantía ("AS IS"); hay que revisar el NOTICE para atribución.
- El modelo no recibe texto directamente, sino IDs de fonemas generados por un frontend externo (Kecil); cualquier error en el frontend (stress, r, diptongos, "final a") afecta a la calidad del audio.
- El recuento de parámetros (~1M) y la arquitectura exacta no están confirmados en la model card; hay que refrescar caché o seleccionar la nueva revisión para obtener la v2.
- No hay benchmarks públicos, por lo que no se puede valorar objetivamente la calidad ni compararla con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-michael
- Demo en Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Versión anterior: https://huggingface.co/Suarify/kecil-tts-1m-michael/tree/fa137ea4a7054c0bc35e3bd18d259f54389f5d39
- GitHub del modelo: https://github.com/suarify/kecil-tts-1m-js
- GitHub de voces originales (8 MB): https://github.com/suarify/kecil-tts-js
- Demo GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
