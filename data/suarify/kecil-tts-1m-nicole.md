# Suarify/kecil-tts-1m-nicole

## Resumen

kecil-tts-1m-nicole es un modelo de síntesis de voz (text-to-speech) en formato ONNX cuantizado, desarrollado por Suarify, que genera una voz femenina sintética para malayo de Malasia (bahasa Melayu). El modelo deriva de Suarify/kecil-tts-nicole-v0.2 y se distribuye a través de transformers.js, lo que permite su ejecución en navegador y en entornos JavaScript/Node.js sin dependencias de servidor.

Su rasgo más distintivo es el tamano: el fichero `onnx/model_quantized.onnx` ocupa 993.584 bytes (aproximadamente 1 MB), lo que lo convierte en una opción extremadamente ligera para TTS offline. El modelo produce una onda mono a 24 kHz en float32 y acepta como entrada IDs de fonemas (`input_ids` int64) y un parámetro de velocidad (`speed` float32). No requiere grabación de referencia, vector de hablante ni modelo profesor en inferencia.

Es relevante porque demuestra que es viable ofrecer síntesis de voz de calidad aceptable para una lengua de bajos recursos como el malayo en un presupuesto de 1 MB, ejecutable íntegramente en el cliente. La versión v2 sustituye cuatro bloques acústicos por una red convolucional INT8 compacta, manteniendo el timing, el tono y el generador de onda del modelo profesor de 1,5 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta INT8 (decodificador) sobre estados ocultos del modelo profesor; frontend fonético compartido |
| Parametros totales | No disponible (presupuesto del modelo: ~1 MB en fichero cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por secuencia de IDs de fonemas) |
| Tipos de cuantizacion | INT8 (fichero `onnx/model_quantized.onnx`, 993.584 bytes) |
| Idiomas soportados | Malayo de Malasia (ms) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (cuantizado) |
| Frecuencia de salida | 24 kHz mono float32 |
| Entradas | `input_ids` int64 [1, tokens], `speed` float32 [1] |
| SHA-256 | `3c79a78976cbd0012b30e4935ff3d7e755039ea07d91ee6ca7c0d4db237da30b` |
| Libreria | transformers.js |
| Modelo base | Suarify/kecil-tts-nicole-v0.2 |

## Arquitectura y entrenamiento

El modelo es un TTS neuronal de dos etapas. El frontend (compartido con el resto de la familia Kecil, no incluido en el presupuesto de 1 MB) convierte el texto malayo en IDs de fonemas, con ajustes específicos: estrés desactivado, r preservada, diptongos con glide y vocal final a. El decodificador, que sí forma parte del modelo, es una red convolucional compacta cuantizada a INT8 que transforma los estados ocultos en una onda de 24 kHz.

Según la model card, la versión v2 del decodificador se entrenó sobre estados ocultos del modelo Nicole de 1,5 MB. Una red convolucional INT8 compacta reemplaza cuatro bloques acústicos del modelo original, conservando el timing, el tono, el generador de onda y el énfasis consonántico del profesor. La voz utiliza el ajuste de consonante fuerte C (1.6) integrado directamente en el grafo de la voz. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo de Malasia con voz femenina sintética.
- Generación de onda mono a 24 kHz en float32.
- Control de velocidad mediante el parámetro `speed` (float32).
- Ejecución offline una vez descargado el modelo.
- Ejecución en navegador y en Node.js mediante transformers.js y el paquete npm `@suarify/kecil-tts-1m`.
- Integración con el frontend Kecil (Python y JavaScript) para conversión de texto a fonemas.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atención al cliente en malayo: el modelo puede generar respuestas habladas para saludos y frases de soporte típicas ("Selamat pagi, boleh saya bantu encik hari ini?") en aplicaciones web o de escritorio, con la ventaja de ejecutarse en el cliente sin enviar texto a un servidor.
- Sistemas de megafonía y avisos en comercios: frases cortas como avisos de seguridad ("Untuk keselamatan, panggilan ini mungkin dirakam") pueden sintetizarse en tiempo real en dispositivos de bajo consumo o navegadores.
- Asistentes de voz embebidos en aplicaciones móviles o web para el mercado malasio: el tamano de ~1 MB permite incluirlo en el bundle de una aplicación sin penalizar el tiempo de carga.
- Lectura de notificaciones y mensajes en aplicaciones de reparto o logística: frases como "Rider kami tak jumpa rumah puan" se generan localmente, lo que reduce costes de infraestructura y latencia.
- Prototipado de interfaces conversacionales en malayo: desarrolladores que necesitan una voz sintética rápida para demos o pruebas de UX pueden integrarla vía npm en minutos.
- Accesibilidad web: lectura en voz alta de contenido en malayo para usuarios con discapacidad visual, ejecutándose íntegramente en el navegador con transformers.js.
- Generación de audio para contenidos educativos o de e-learning en malayo, siempre que se verifiquen nombres propios y cifras por oído.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el fichero del modelo ocupa 993.584 bytes y la onda de salida es de 24 kHz mono float32.
- GPU recomendadas: no requiere GPU; está pensado para ejecución en CPU y en navegador.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU de gama baja.
- Opciones de despliegue: transformers.js (navegador y Node.js), paquete npm `@suarify/kecil-tts-1m`, loader Python `kecil_tts` (`KecilTTS.from_pretrained`), y ejecución directa de ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kecil-tts-1m-nicole (este) | ~1 MB (cuantizado) | Malayo (ms) | ONNX INT8 | CC BY 4.0 | Voz femenina sintética, ejecución en navegador |
| Suarify/kecil-tts-nicole-v0.2 | No disponible (modelo base) | Malayo (ms) | No disponible | No disponible | Modelo profesor del que deriva v2 |
| kecil-tts-js (voces originales de 8 MB) | ~8 MB | Malayo (ms) | No disponible | No disponible | Versión previa de mayor tamano del mismo proyecto |

No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Es voz sintética: la model card exige divulgar que el audio es generado sintéticamente cuando se utilice.
- La pronunciación de nombres propios, palabras en inglés y cantidades debe verificarse por oído; no hay garantía de precisión en esos casos.
- Solo soporta malayo de Malasia (ms); no hay soporte multilingüe.
- El presupuesto de 1 MB excluye el frontend fonético compartido y el runtime, por lo que el despliegue completo requiere esos componentes adicionales.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario consultar NOTICE y LICENSE del repositorio para los términos exactos de atribución.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni benchmarks en la información disponible.
- El modelo está pensado para frases cortas y avisos; no hay datos sobre estabilidad en textos largos o conversaciones multi-turno.
- La versión anterior del repositorio se conserva para reproducibilidad, pero la v2 cambia el decodificador y puede alterar resultados respecto a v1.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-nicole
- Modelo base: https://huggingface.co/Suarify/kecil-tts-nicole-v0.2
- Versión anterior (reproducibilidad): https://huggingface.co/Suarify/kecil-tts-1m-nicole/tree/6b403311d1bfdf3f5b77c9f1a7cdf88b7692a17e
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
