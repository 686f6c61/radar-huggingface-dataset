# Suarify/kecil-tts-1m-firdaus

## Resumen

kecil-tts-1m-firdaus v2 es un modelo de síntesis de voz (text-to-speech) en malayo de Malasia, desarrollado por Suarify, que genera una voz masculina sintética denominada Firdaus. El modelo está empaquetado en ONNX cuantizado con un tamaño de fichero de 991.929 bytes (aproximadamente 1 MB), lo que lo convierte en una opción extremadamente ligera para ejecución en navegador mediante transformers.js o en Python con el cargador Kecil.

La versión v2 sustituye cuatro bloques acústicos del decodificador por una red convolucional compacta en INT8, entrenada sobre los estados ocultos del modelo Firdaus de 1,5 MB. Mantiene el timing, el tono, el generador de forma de onda y el énfasis consonántico del modelo profesor, pero sin necesidad de grabación de referencia, vector de hablante ni profesor en inferencia. El presupuesto de tamaño excluye el frontend compartido y el runtime.

Su relevancia radica en que demuestra que es posible obtener voz sintética inteligible en malayo con menos de 1 MB de pesos, lo que habilita TTS offline en dispositivos con recursos muy limitados y en aplicaciones web sin backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional compacto en INT8 (sustituye cuatro bloques acústicos del modelo base); red neuronal para TTS |
| Parametros totales | no disponible (el fichero ONNX cuantizado ocupa 991.929 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por secuencia de IDs de fonemas con cero al inicio y al final) |
| Tipos de cuantizacion | INT8 (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo de Malasia (`ms`, bahasa-melayu) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js); salida WAV mono float32 a 24 kHz |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de dos etapas en el que el frontend (compartido, fuera del presupuesto de tamaño) convierte texto malayo en IDs de fonemas, y el decodificador genera la forma de onda. En la v2, el decodificador es una red convolucional compacta cuantizada en INT8 que reemplaza cuatro bloques acústicos del modelo original. Se entrenó sobre los estados ocultos del modelo Firdaus de 1,5 MB, reteniendo su timing, tono, generador de onda y énfasis consonántico.

La voz utiliza el ajuste de consonante fuerte C (1,6) integrado directamente en el grafo de la voz. No requiere grabación de referencia, vector de hablante ni modelo profesor durante la inferencia. Las entradas del grafo ONNX son `input_ids` (int64, forma [1, tokens]) y `speed` (float32, forma [1]); la salida es una forma de onda mono float32 a 24 kHz. El frontend malayo Kecil debe configurarse con estrés desactivado, `r` preservada, diptongos con glide y `a` final, y se deben suministrar IDs de fonemas con un cero en cada extremo.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo de Malasia con voz masculina sintética (Firdaus).
- Generación de audio offline una vez descargado el modelo.
- Control de velocidad mediante la entrada `speed`.
- Ejecución en navegador mediante transformers.js y en Python mediante el cargador Kecil.
- Empaquetado como paquete npm (`@suarify/kecil-tts-1m`) con función `speak`.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de modo de pensamiento ni capacidades multilingües más allá del malayo.

## Casos de uso

- **Avisos de voz en aplicaciones web offline**: integrar el paquete npm en una web para leer mensajes en malayo sin conexión a un servicio TTS en la nube, gracias a que el modelo pesa menos de 1 MB y corre en el navegador con transformers.js.
- **Sistemas de megafonía y anuncios en comercios**: generar avisos pregrabados en malayo (por ejemplo, "Selamat pagi, boleh saya bantu encik hari ini?") en dispositivos embebidos con poca memoria, donde un modelo TTS convencional no cabría.
- **Lectura de notificaciones en aplicaciones móviles o de escritorio**: convertir alertas y mensajes de texto en voz para usuarios malayoparlantes, con control de velocidad para adaptar la locución.
- **Prototipado de asistentes de voz en malayo**: usar la voz Firdaus como base sintética en pruebas de interacción por voz antes de invertir en grabaciones profesionales.
- **Accesibilidad para contenido en malayo**: leer en voz alta textos de aplicaciones o documentos para personas con discapacidad visual, ejecutando el modelo localmente sin enviar datos a terceros.
- **Generación de muestras para doblaje y animación**: producir locuciones preliminares en malayo para vídeos o presentaciones, con la advertencia de declarar que la voz es sintética.
- **Avisos telefónicos automatizados**: generar mensajes como "Untuk keselamatan, panggilan ini mungkin dirakam" en sistemas de atención telefónica con requisitos de baja latencia y recursos reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos del modelo (fichero ONNX de 991.929 bytes); el consumo real dependerá del runtime y del frontend compartido, no incluido en el presupuesto.
- GPU recomendadas: no se requiere GPU; el modelo está diseñado para ejecución en CPU y en navegador.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (CPU, móviles, navegadores).
- Opciones de despliegue: transformers.js (navegador), paquete npm `@suarify/kecil-tts-1m`, cargador Python `kecil_tts` (`KecilTTS.from_pretrained`), y ejecución ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecil-tts-1m-firdaus v2 | ~1 MB (ONNX INT8) | no disponible | Malayo (`ms`) | CC BY 4.0 | Hugging Face, npm, GitHub |
| kecil-tts-firdaus-v0.1 (modelo base) | 1,5 MB (referido en la model card) | no disponible | Malayo (`ms`) | no disponible | Hugging Face |
| kecil-tts-js (voces originales de 8 MB) | 8 MB | no disponible | Malayo (`ms`) | no disponible | GitHub |

No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una voz sintética de malayo de Malasia; debe declararse explícitamente que el habla es sintética cuando se utilice.
- Riesgo de errores de pronunciación en nombres propios, palabras en inglés y cantidades; la model card recomienda comprobarlos de oído.
- El modelo solo cubre malayo (`ms`); no soporta otros idiomas.
- La licencia CC BY 4.0 exige atribución; consultar NOTICE y LICENSE del repositorio para los términos exactos.
- El presupuesto de tamaño excluye el frontend compartido y el runtime, por lo que el consumo total en producción será mayor que 1 MB.
- El frontend debe configurarse con parámetros específicos (estrés desactivado, `r` preservada, diptongos con glide, `a` final) y los IDs de fonemas deben llevar un cero en cada extremo; una configuración incorrecta degrada la calidad.
- No se han publicado benchmarks objetivos de calidad (MOS u otros), por lo que la evaluación debe hacerse por escucha.
- La versión anterior está disponible para reproducibilidad; la v2 requiere refrescar la caché o seleccionar la nueva revisión.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-firdaus
- Versión anterior: https://huggingface.co/Suarify/kecil-tts-1m-firdaus/tree/8a0c61f081b3ea20fadbc90ab8d80f0201cf0c7d
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
