# Suarify/kecil-tts-1m-firdaus

## Resumen
kecil-tts-1m-firdaus v2 es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por Suarify, orientado a malayo de Malasia (bahasa Melayu). Se trata de una voz masculina sintética, Firdaus, pensada para generar audio de 24 kHz a partir de fonemas. Su archivo principal es un ONNX cuantizado de 991.929 bytes (menos de 1 MB), lo que lo sitúa entre los TTS de menor huella disponibles en el ecosistema abierto.

El problema que resuelve es el despliegue de voz en entornos muy restringidos (navegador, dispositivos embebidos, aplicaciones offline) para un idioma con relativa poca cobertura en TTS abiertos: el malayo de Malasia. La etiqueta `tiny` y el nombre (`1m`, ~1 millón de parámetros) describen su escala. La librería de integración declarada es transformers.js, lo que facilita su uso en JavaScript y en el navegador con ONNX.

Su relevancia actual radica en la combinación de licencia CC BY 4.0 permisiva, tamaño inferior a 1 MB para ejecución offline y una integración lista para producción en cliente mediante npm. La versión v2 sustituye cuatro bloques acústicos por una red convolucional INT8 compacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta INT8 (síntesis acústica; frontend/fonemizador externo compartido) |
| Parametros totales | ~1 millón (según el nombre «1m»; el presupuesto del modelo excluye frontend y runtime) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es una secuencia de IDs de fonemas) |
| Tipos de cuantizacion | INT8 (archivo `onnx/model_quantized.onnx`, 991.929 bytes) |
| Idiomas soportados | Malayo de Malasia (`ms`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX cuantizado (compatible con transformers.js) |
| Entradas | `input_ids` int64 [1, tokens] y `speed` float32 [1] |
| Salida | Onda mono float32 a 24 kHz |
| SHA-256 | `108cded87b350e0d1e353f04f0c58d429ae27075dc7e8d75ff6a0a1b17a94e9c` |
| Modelo base | Suarify/kecil-tts-firdaus-v0.1 |

## Arquitectura y entrenamiento
El modelo es una red convolucional compacta cuantizada a INT8 que sustituye, en la versión v2, cuatro bloques acústicos de la versión anterior. La inferencia requiere únicamente IDs de fonemas (`input_ids`) y un valor de velocidad (`speed`), y devuelve una forma de onda mono float32 a 24 kHz. El model card indica que el ajuste de temporización, tono y énfasis consonántico (ajuste C = 1.6) está incorporado directamente en el grafo de la voz.

No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. El frontend (fonemizador del malayo, «Malay Kecil frontend») es compartido y queda fuera del presupuesto del modelo; según el autor se debe usar con el estrés desactivado, la `r` preservada, diptongos con semivocal y `a` final. La documentación pide proveer IDs de fonemas con un cero en cada extremo.

## Capacidades
- Generación de voz masculina sintética para malayo de Malasia.
- Conversión de texto a audio a 24 kHz mono, con control de velocidad mediante la entrada `speed`.
- Ejecución offline una vez descargado el modelo.
- Uso en navegador mediante transformers.js y ONNX.
- Integración en JavaScript/Node.js mediante el paquete npm `@suarify/kecil-tts-1m` (función `speak` con opción `voice: 'firdaus'`).
- Integración en Python mediante el cargador `kecil_tts` (`KecilTTS.from_pretrained`).
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni capacities multilingües más allá del malayo.
- Enfoque particular en énfasis consonántico reforzado (C 1.6) para mejorar la inteligibilidad.

## Casos de uso
- Atención al cliente telefónica en malayo: el modelo puede sintetizar frases cortas de atención (saludos, confirmaciones, avisos de seguridad) en menos de 1 MB, lo que permite desplegarlo en centralitas o IVR con recursos limitados.
- Anuncios de sistemas de megafonía y mensajería institucional: locuciones en malayo para aplicaciones logísticas o de transporte (por ejemplo, avisos de entrega), con generación offline en dispositivos.
- Accesibilidad en navegador: lectura en voz alta de contenido en malayo dentro de aplicaciones web sin servidor, mediante transformers.js y el paquete npm, sin enviar datos a la nube.
- Contenido audio para apps móviles offline: guiones breves, tutoriales o avisos dentro de apps que no pueden depender de servicios TTS en la nube.
- Prototipado y demos de TTS: al ser un modelo de <1 MB con demo en navegador, es útil para validar pipelines de texto a fonema a voz en entornos con restricciones de cómputo.
- Pruebas de localización para flujos de voz existentes: evaluación rápida de voces sintéticas en malayo para decidir si se amplía a un conjunto mayor de voces o a un modelo de mayor tamaño (el autor referencia otras voces originales de 8 MB).
- Integración en scripts de JS/Node: generación de WAV en procesos automatizados mediante la API `speak` del paquete `@suarify/kecil-tts-1m`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a decenas de MB; el archivo ONNX cuantizado ocupa 991.929 bytes y el presupuesto del modelo excluye frontend y runtime. No disponible una cifra exacta de VRAM.
- GPU recomendadas: no se especifican; por tamaño, puede ejecutarse en CPU, y no requiere GPU dedicada.
- Consumer GPU: cabe en cualquier GPU consumer e incluso en CPU; no disponible la lista exacta de modelos soportados.
- Opciones de despliegue: transformers.js (ONNX), ejecución en navegador con el frontend de malayo, Python mediante `kecil_tts`, paquete npm `@suarify/kecil-tts-1m`, y despliegue offline en cliente. No se documentan vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables a este TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Suarify/kecil-tts-1m-firdaus (v2) | TTS convolucional INT8, ONNX | ~1M, archivo <1 MB | Malayo (ms) | CC BY 4.0 | HF, npm, demo web | Voz masculina, salida 24 kHz |
| Suarify/kecil-tts-firdaus-v0.1 | TTS previo (modelo base) | no disponible | Malayo (ms) | no disponible | HF (versión anterior) | Versión previa a v2 |
| Suarify/kecil-tts-1m (otras voces del demo de 4 voces) | TTS | ~1M | Malayo (ms) | no disponible | HF Space | Colocado en el demo de cuatro voces del autor |
| Suarify/kecil-tts-js (voces originales) | TTS | 8 MB | Malayo (ms) | no disponible | GitHub | Voces originales de referencia citadas por el autor |

No se dispone de modelos comparables de terceros documentados en la información proporcionada; los datos de licencia y tamaño de los modelos alternativos del propio autor no están confirmados más allá de lo citado en el model card.

## Limitaciones y advertencias
- Es una voz sintética de malayo de Malasia; debe divulgarse el uso de voz sintética cuando se utilice, según indica el autor.
- Recomendación explícita de verificar de oído nombres propios, palabras en inglés y cantidades; posible degradación en esos casos.
- Requiere un frontend de fonemización concreto («Malay Kecil frontend») con estrés desactivado, `r` preservada, diptongos con semivocal y `a` final; un uso incorrecto del frontend puede degradar el resultado.
- Las entradas deben ser IDs de fonemas con un cero en cada extremo; la API declara `input_ids` y `speed`, no texto crudo.
- No se documentan sesgos sociales del modelo, pero al ser un TTS entrenado para un único idioma y una única voz, no cubre variantes dialectales ni otras lenguas.
- Licencia CC BY 4.0: exige atribución; el model card remite a NOTICE y LICENSE. El autor declara «AS IS», sin garantía de ningún tipo ni cobertura de responsabilidad.
- El modelo no incluye el frontend ni el runtime en su presupuesto; la integración completa requiere los componentes externos asociados.
- No hay datos de benchmarks, latencia ni throughput publicados; conviene medirlos antes de su uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-firdaus
- Versión anterior (reproducibilidad): https://huggingface.co/Suarify/kecil-tts-1m-firdaus/tree/8a0c61f081b3ea20fadbc90ab8d80f0201cf0c7d
- Demo en Hugging Face Space (cuatro voces): https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub JS: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales (8 MB): https://github.com/suarify/kecil-tts-js
- Muestras de audio en el repositorio: `samples/sample1.wav`, `samples/sample2.wav`, `samples/sample3.wav` (relativas a la raíz del repo HF)
