# yossy79/Koyori-TTS-Large

## Resumen
Koyori-TTS Large v2.0 es un modelo de sintesis de voz (text-to-speech) en japones desarrollado por el autor de Hugging Face yossy79. Genera audio WAV mono de 24 kHz y 16 bits a partir de texto japones mediante una voz sintetica unica llamada Koyori (こより).

El sistema combina un analizador linguistico japones (Mecari) que extrae 18 caracteristicas por fonema, una arquitectura acustica MR-Pulse (encoder y decoder ONNX) que predice duracion, tono y timbre, y un vocoder Pulse-DDSP que sintetiza la onda a partir de componentes periodicos y ruido. El modelo acustico tiene aproximadamente 6,78 millones de parametros y se distribuye en dos ficheros ONNX con cuantizacion parcial a INT8.

Su relevancia actual reside en que ofrece sintesis de voz de calidad util para narracion y avisos de aplicacion en un paquete muy ligero (7,79 MB de ONNX), ejecutable solo en CPU a una velocidad de 129,2x en tiempo real medida en un Ryzen 7 8840U, y con una version ejecutable integramente en navegador mediante ONNX Runtime Web sin enviar el texto a ningun servidor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Acustica MR-Pulse (encoder/decoder) + analizador linguistico Mecari + vocoder Pulse-DDSP |
| Parametros totales | ~6,78 millones (modelo acustico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el limite del demo web es de 80 caracteres por entrada) |
| Tipos de cuantizacion | ONNX con cuantizacion parcial a INT8; pesos en ONNX (2 ficheros, 7,79 MB) |
| Idiomas soportados | Japones (ja) |
| Licencia | Koyori Model License 2.0 (license_name: koyori-model-2.0) y Koyori Voice Terms 1.0 |
| Formato de pesos | ONNX (Large-enc.onnx y Large-dec.onnx); paquetes Python en wheel |

## Arquitectura y entrenamiento
El pipeline consta de tres etapas: primero, Mecari realiza el analisis de lectura y acento del japones y produce 18 caracteristicas por fonema. A continuacion, el encoder (Large-enc.onnx) y el decoder (Large-dec.onnx) de la arquitectura MR-Pulse predicen valores de duracion de fonema, altura tonal (F0) y timbre. Finalmente, Pulse-DDSP combina senal periodica y ruido para generar la forma de onda a 24 kHz.

La version Large usa los pesos del paso de entrenamiento 16.000, con cuantizacion parcial a INT8. Los datos de entrenamiento son sinteticos: se tomaron las frases de ROHAN4600 y se locutaron con Irodori-TTS v5 Small. Koyori es un hablante sintetico generado con semilla de diseno de voz 2081. No se detalla si hubo etapas de RLHF o DPO. En la actualizacion 2.0.1 se anadio un suavizado de log-F0 (ventana gaussiana, sigma = 32 ms) inmediatamente antes de la generacion de onda, sin cambiar los pesos de v2.0.

## Capacidades
- Sintesis de voz en japones a partir de texto plano, con salida WAV mono de 24 kHz y 16 bits.
- Unica voz disponible: Koyori; no se documentan otros hablantes en esta ficha.
- Ejecucion local en Python sin GPU (paquete `koyori_tts` 2.0.1, con wheel especifica para Windows x64 que emplea C++ Pulse-DDSP y versin generica con WebAssembly).
- Ejecucion en navegador mediante ONNX Runtime Web (spaces de Hugging Face y version local con `python -m http.server`).
- Sintesis completamente offline cuando se usa `root="."`, sin enviar el texto fuera del dispositivo.
- No se documentan funciones de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Simplificacion de lectura: el autor recomienda reescribir nombres y numeros en hiragana para evitar errores de pronunciacion.

## Casos de uso
- Narracion de video: el modelo convierte guiones en japones en pistas de voz WAV de 24 kHz aptas para locuciones de videos, con la ventaja de una licencia que permite publicar y vender las obras finales.
- Avisos y guias en aplicaciones: el paquete Python de 7,79 MB de ONNX permite integrar avisos de voz en apps de escritorio sin GPU y con tiempos medianos de 22,84 ms por sintesis.
- Demos y paginas web en navegador: la version con ONNX Runtime Web sintetiza en el dispositivo del usuario sin enviar el texto a un servidor, util para privacidad en aplicaciones web de lectura.
- Lectura de textos breves y accesibilidad: el limite de 80 caracteres por entrada del demo web funciona bien para frases cortas y avisos segmentados por signos de puntuacion.
- Prototipado de interfaces de voz: al medir 31,64 ms en P95 sobre Ryzen 7 8840U con num. 1 hilo de ONNX Runtime, permite pruebas rapidas de tono y prosodia en entornos de desarrollo sin GPU.
- Generacion de audio para juegos indie: el autor autoriza expresamente el uso en juegos terminados, con pistas pregrabadas de la voz Koyori.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni evaluaciones ASR/tiempo en la informacion disponible. Los unicos datos publicados son de velocidad y tamano:

| Metrica | Large | Lite |
|---|---:|---:|
| Parametros del modelo acustico | ~6,78 M | ~2,09 M |
| ONNX (2 ficheros) | 7,79 MB | 3,04 MB |
| Primera carga del demo web | ~36,7 MB | ~32,0 MB |
| Tiempo mediano (Python Windows) | 22,84 ms | 20,29 ms |
| Percentil 95 | 31,64 ms | 26,36 ms |
| Factor de tiempo real | 129,2x | 147,4x |

Las cifras de tiempo corresponden a la version Python 2.0.0 (antes del suavizado), medidas sobre 16 frases comunes en Ryzen 7 8840U, CPU, Python 3.12, ONNX Runtime 1.32.0 con un hilo de calculo y C++ Pulse-DDSP. El factor de tiempo real se calcula como duracion total de audio dividida por tiempo total de generacion. Hay 96 registros de Large enlazados en el repositorio.

## Requisitos de hardware
- VRAM: no aplica; la inferencia es exclusivamente en CPU en las configuraciones documentadas.
- GPU recomendadas: no se requieren; el paquete Python indica explicitamente que no necesita Node.js ni GPU.
- Ejecucion en GPU de consumo: no se documenta soporte GPU en esta ficha.
- Despliegue: paquete `koyori_tts` 2.0.1 (wheel Windows x64 con C++ o wheel generica con WebAssembly), ONNX Runtime 1.32.0, ONNX Runtime Web para navegador (Edge o Chrome) y servidor HTTP estatico local.
- Latencia y throughput: en Ryzen 7 8840U con Python 3.12, mediana de 22,84 ms y P95 de 31,64 ms por sintesis; factor de tiempo real de 129,2x. En el navegador y en otros entornos no se publican cifras; el autor advierte de que pueden variar.
- Requisitos de entorno: Python 3.10 o superior en 64 bits; Linux y macOS no estan verificados.

## Comparativa con modelos similares
| Modelo | Parametros | Idiomas | Formato | Licencia | Observaciones |
|---|---:|---|---|---|---|
| Koyori-TTS Large (este) | ~6,78 M | ja | ONNX (INT8 parcial) | Koyori Model License 2.0 | CPU-only, 129,2x en tiempo real, voz unica Koyori |
| Koyori-TTS Lite | ~2,09 M | ja | ONNX | Koyori Model License 2.0 | Variante del mismo autor; 3,04 MB, 147,4x |
| Irodori-TTS v5 Small | No disponible | ja | No disponible | No disponible | Usado por el autor como fuente de los datos de entrenamiento; no se dispone de mas datos en esta ficha |
| Alternativas genericas de TTS en japones | no disponible | ja | no disponible | no disponible | No hay datos comparativos publicados en la informacion disponible |

## Limitaciones y advertencias
- Una sola voz: Koyori, procedente de la semilla de diseno de voz 2081; no se documenta soporte de otros hablantes.
- Solo japones; no hay informacion sobre soporte de otros idiomas.
- Errores de lectura frecuentes en nombres propios y numeros; el autor sugiere convertir esas partes a hiragana.
- Limite de 80 caracteres por entrada en el demo web; las frases largas pueden detener la sintesis aunque esten dentro del limite, por lo que se recomienda dividir por puntos.
- El modelo acustico esta parcialmente cuantizado a INT8 y usa los pesos del paso 16.000, sin indicacion publicada de convergencia final del entrenamiento.
- Datos de entrenamiento sinteticos: las locuciones provienen de Irodori-TTS v5 Small sobre ROHAN4600, lo que puede condicionar sesgos prosodicos.
- Plataformas verificadas solo en Windows x64; Linux y macOS no han sido comprobados.
- Restricciones de licencia: las obras finales (videos, juegos, lecturas) pueden publicarse y venderse, pero se prohibe la distribucion o venta del audio como material de voz y cualquier uso que permita a terceros reutilizar la voz de Koyori; tambien se prohiben suplantacion y fraude. La redistribucion del modelo requiere incluir la licencia y los avisos de terceros y declarar cambios.
- El suavizado de log-F0 (2.0.1) solo existe en la version Python y navegador actualizadas; los pesos son los mismos que en v2.0.
- Las cifras de velocidad corresponden a la version 2.0.0 y no incluyen el suavizado posterior.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yossy79/Koyori-TTS-Large
- Demo en navegador: https://huggingface.co/spaces/yossy79/Koyori-TTS
- Model card de Lite: https://huggingface.co/yossy79/Koyori-TTS-Lite
- Version anterior Large v1.0: https://huggingface.co/yossy79/Koyori-TTS-Large-v1/tree/c3d3ce2c7d9e93eb644e5c6e144152b5de004a6a
- Licencia del modelo: https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/LICENSE-model.md
- Condiciones de la voz: speakers/koyori/NOTICE.md
- Condiciones de codigo y terceros: LICENSING.md
- Avisos de terceros y origen de datos: THIRD_PARTY_NOTICES.md
- Conjunto de frases de entrenamiento: https://github.com/mmorise/rohan4600
- Fuente de las locuciones sinteticas: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Muestra de audio: https://huggingface.co/yossy79/Koyori-TTS-Large/resolve/main/samples/koyori.wav
- Codigos de verificacion: SHA256SUMS
- Datos de velocidad: benchmarks/times.csv y benchmarks/texts.txt
