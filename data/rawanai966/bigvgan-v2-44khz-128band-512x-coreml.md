# rawanai966/BigVGAN-v2-44khz-128band-512x-CoreML

## Resumen

BigVGAN-v2-44khz-128band-512x-CoreML es una conversión a Core ML (`mlpackage`) del generador BigVGAN v2 de NVIDIA, un vocoder neuronal que transforma espectrogramas mel de 128 bandas en audio waveform a 44,1 kHz con un factor de sobremuestreo de 512x. Lo publica el usuario rawanai966 y deriva directamente de los pesos de `nvidia/bigvgan_v2_44khz_128band_512x`, sin reentrenamiento: solo se pliega weight-norm en convoluciones planas, una operación exacta.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para el ecosistema Apple (mlprogram, iOS 17 / macOS 14 o posterior, float16) orientado a pipelines de text-to-speech en dispositivo. El paquete pesa 245.094.507 bytes desempaquetado (227.287.195 comprimido) y contiene 122,2 M de parámetros. El autor advierte explícitamente de que el modelo se convirtió y se verificó estructuralmente, pero nunca se ejecutó en Core ML, por lo que no existen mediciones de latencia ni de precisión en el formato final.

El coste computacional declarado es de 2,01 GMAC por frame mel, lo que a 86,1 frames por segundo de audio a 44,1 kHz equivale a 173 GMAC/s (unos 346 GFLOP/s) para inferencia en tiempo real. La versión ONNX equivalente corre 5,1 veces en tiempo real sobre un núcleo de CPU de escritorio, de modo que el rendimiento en un teléfono con Neural Engine es, como poco, incierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador BigVGAN v2 (red generativa convolucional con upsampling 512x y modulacion periodica anti-aliasing), exportado a Core ML `mlprogram` |
| Parametros totales | 122,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada mel float32 `(1, 128, T)` con T flexible entre 16 y 1024 frames (por defecto 16) |
| Tipos de cuantizacion | float16 (pesos y ejecucion del mlpackage); la precision de referencia en PyTorch es float32 |
| Idiomas soportados | No disponible (el modelo opera sobre audio, no sobre texto; el repo no declara idiomas) |
| Licencia | MIT, Copyright (c) 2024 NVIDIA CORPORATION |
| Formato de pesos | Core ML `mlpackage` (mlprogram); el repo base tambien ofrece ONNX float16 (~247 MB) |
| Tamano del repo | 0,2 GB (234 MiB de pesos float16; 245.094.507 bytes desempaquetado) |
| Salida | `waveform` float32 `(1, 1, 512 * T)`, forma inferida por Core ML |
| Requisitos de plataforma | iOS 17 / macOS 14 o posterior |
| Modelo base | nvidia/bigvgan_v2_44khz_128band_512x |
| Pipeline declarado | text-to-speech / audio-to-audio (vocoder) |

## Arquitectura y entrenamiento

BigVGAN es un vocoder neuronal propuesto por Sang-gil Lee, Wei Ping, Boris Ginsburg, Bryan Catanzaro y Sungroh Yoon en el articulo "BigVGAN: A Universal Neural Vocoder with Large-Scale Training" (arXiv:2206.04658). La arquitectura es un generador convolucional que aplica sucesivos bloques de upsampling sobre un espectrograma mel para reconstruir la forma de onda, con modulacion periodica anti-aliasing para evitar artefactos de aliasing en la salida. La v2 corresponde a la variante 44 kHz con 128 bandas mel y factor de sobremuestreo 512x.

Esta ficha no contiene informacion sobre el numero de tokens, la composicion del dataset, el proceso de RLHF/DPO ni otros detalles de entrenamiento del modelo original; dichos datos pertenecen a la model card de NVIDIA. La unica transformacion realizada en este repositorio es la conversion del grafo de PyTorch (`bigvgan_generator.pt`) a Core ML, con plegado exacto de weight-norm. La cuantizacion a float16 sobre el grafo de PyTorch deja la forma de onda a 59,6 dB SNR (musica) y 64,2 dB (voz) por debajo de la salida float32, con diferencia absoluta maxima inferior a 1e-3; esa medicion aisla la precision de los pesos, no las activaciones float16.

## Capacidades

- Sintesis de audio waveform a 44,1 kHz a partir de un espectrograma mel de 128 bandas, con sobremuestreo 512x.
- Entrada con longitud flexible: entre 16 y 1024 frames mel, lo que permite sintetizar fragmentos cortos o ventanas largas segun necesidad.
- Uso como etapa final de vocoder en pipelines de text-to-speech o en tareas audio-a-audio, siempre que el sistema previo genere el espectrograma mel.
- Conversion de formato: el modelo admite el mismo papel que su version ONNX en pipelines multiplataforma, pero restringido al runtime de Apple.
- Ejecucion en dispositivo Apple (iOS 17 / macOS 14) mediante mlprogram en float16.
- No dispone de tool calling, generacion de texto, razonamiento, codigo, vision, soporte multilingue ni modo de pensamiento; es exclusivamente un vocoder.

## Casos de uso

- TTS en dispositivo en aplicaciones iOS: integrado como etapa final de un sintetizador que produzca mels de 128 bandas, permite generar audios a 44,1 kHz sin salir del Neural Engine ni depender de la red, con 234 MiB de pesos empaquetados.
- Sintesis de voz de alta calidad en apps de lectura de articulos o accesibilidad: el sobremuestreo 512x y las 128 bandas mel estan pensados para reconstrucciones limpias de espectrogramas, y el tama?o del paquete es compatible con la distribucion de una app.
- Doblaje y locucion offline en macOS: procesar ventanas mel de hasta 1024 frames (unos 11,9 segundos a 86,1 frames/s) permite renderizar frases completas por lotes en un Mac sin GPU dedicada, usando CPU o Neural Engine.
- Prototipado de pipelines TTS propios: al exponer la misma generacion que la version ONNX y de PyTorch, sirve para validar en Xcode el comportamiento del vocoder antes de compilar la app, siempre tras ejecutar `verify_coreml.py`.
- Evaluacion comparativa de formats (ONNX vs Core ML) para un mismo vocoder: el repositorio incluye un vector de prueba (`test_vector.npz`) con un mel real y su waveform float32 de referencia, lo que permite medir SNR en el dispositivo.
- Generacion de audio musical o efectos derivados de espectrogramas: el autor reporta 59,6 dB SNR frente a float32 en material musical, lo que hace viable la conversion de mels generados por modelos de sintesis musical, con la salvedad de que no hay medicion en Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos del repositorio son mediciones del grafo de PyTorch (no de Core ML) y estimaciones de trabajo computacional:

| Metrica | Valor | Ambito |
|---|---|---|
| SNR float16 vs float32 (musica) | 59,6 dB | PyTorch, no Core ML |
| SNR float16 vs float32 (voz) | 64,2 dB | PyTorch, no Core ML |
| Diferencia absoluta maxima | < 1e-3 | PyTorch, no Core ML |
| Coste por frame mel | 2,01 GMAC | funcion |
| Coste en tiempo real (44,1 kHz, 86,1 fps) | 173 GMAC/s (~346 GFLOP/s) | funcion |
| Rendimiento de la version ONNX | 5,1x tiempo real | un nucleo de CPU de escritorio |
| Latencia o salida real en Core ML | No disponible (converted, never executed) | Core ML |

## Requisitos de hardware

- VRAM/memoria: 234 MiB de pesos float16; 245.094.507 bytes de paquete desempaquetado, 227.287.195 comprimido.
- GPU recomendadas: no aplica en el sentido tradicional; el runtime objetivo es el Apple Neural Engine y la CPU de Apple. La version ONNX de referencia se midio en un nucleo de CPU de escritorio a 5,1x tiempo real.
- Compatibilidad con consumer GPU: no aplica; el mlpackage no se ejecuta en CUDA ni en Linux (Core ML solo esta disponible en macOS, iOS o similares).
- Opciones de despliegue: Core ML (`mlpackage`/mlprogram) en iOS 17 o macOS 14 o posterior; para otros entornos debe usarse la version ONNX del mismo autor o el modelo original de NVIDIA en PyTorch.
- Latencia y throughput: no medidos en Core ML. Como referencia teorica, la inferencia en tiempo real requiere 173 GMAC/s (346 GFLOP/s), lo que situa a un telefono en el entorno de tiempo real en el mejor de los casos sobre Neural Engine.
- Verificacion previa: el repositorio incluye `verify_coreml.py` y `test_vector.npz`, y recomienda ejecutarlos en Mac antes de usar el paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Naturaleza | Formato | Licencia | Estado de publicacion |
|---|---|---|---|---|---|
| BigVGAN-v2-44khz-128band-512x-CoreML (este repo) | 122,2 M | Vocoder BigVGAN v2 44 kHz, 128 bandas, 512x | Core ML mlpackage float16 | MIT | Convertido y verificado estructuralmente; nunca ejecutado en Core ML |
| rawanai966/BigVGAN-v2-44khz-128band-512x-ONNX | 122,2 M (mismo generador) | Mismo vocoder | ONNX float16 (~247 MB) | MIT | 5,1x tiempo real en un nucleo de CPU de escritorio |
| nvidia/bigvgan_v2_44khz_128band_512x | 122,2 M (origen) | Mismo vocoder, referencia | Pesos PyTorch (`bigvgan_generator.pt`) | MIT | Modelo base; sin datos de rendimiento en esta ficha |

Las tres entradas comparten arquitectura, parametros y licencia; la diferencia practica es el formato de ejecucion y el runtime soportado. No hay disponibles comparaciones con otros vocoders (como HiFi-GAN o modelos basados en difusion) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no se ha ejecutado nunca en Core ML: no hay latencia, salida ni precision medidas en el formato final. Debe ejecutarse `verify_coreml.py` en Mac contra `test_vector.npz` antes de cualquier uso.
- La precision de 59,6 y 64,2 dB SNR procede de redondear pesos a float16 en el grafo de PyTorch; las activaciones float16 anadiran algo de error adicional, no cuantificado.
- El rendimiento en dispositivo es incierto: con 173 GMAC/s necesarios, un telefono puede quedarse en tiempo real o por debajo en Neural Engine, y no hay medicion al respecto.
- El formato no aporta ventaja de tamano: 234 MiB float16 frente a unos 247 MB del ONNX float16.
- Core ML no funciona en Linux; cualquier despliegue en servidor o en Windows requiere la version ONNX o el modelo original.
- Al ser un vocoder, hereda las limitaciones del sistema que produce los mels: no corrige artefactos, sesgos ni errores foneticos del modelo de texto-a-mel previo.
- No se declara soporte de idiomas; la calidad del audio dependera del generador mel y del idioma de los datos con los que se entreno el modelo original.
- Licencia MIT con copyright de NVIDIA; no se indican restricciones adicionales, pero debe conservarse el aviso de licencia y la atribucion recogidos en `LICENSE` y `SOURCE.txt`.
- El repositorio tiene 0 descargas y 0 likes: no hay comunidad ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rawanai966/BigVGAN-v2-44khz-128band-512x-CoreML
- Version ONNX del mismo autor: https://huggingface.co/rawanai966/BigVGAN-v2-44khz-128band-512x-ONNX
- Modelo base en Hugging Face: https://huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x
- Articulo (arXiv): https://arxiv.org/abs/2206.04658
- Codigo de NVIDIA: https://github.com/NVIDIA/BigVGAN
