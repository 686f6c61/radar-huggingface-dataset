# rawanai966/RMVPE-singing-pitch-CoreML

## Resumen
RMVPE-singing-pitch-CoreML es una conversion a Core ML del estimador de tono (f0) RMVPE, un modelo neuronal originalmente disenado para el proyecto RVC (Retrieval-based Voice Conversion WebUI) que estima la frecuencia fundamental en voz cantada y musica polifonica. La conversion la ha realizado el usuario de Hugging Face rawanai966 a partir del checkpoint `rmvpe.pt` distribuido por lj1995, y se publica como paquete `.mlpackage` en float32 para iOS 16+ y macOS.

El modelo resuelve un problema concreto de la conversion de voz: obtener un contorno de pitch fiable en voz cantada con vibrato, rangos amplios y ataques aireados, donde estimadores clasicos como CREPE pierden precision. La arquitectura combina una U-Net (DeepU-Net) sobre espectrogramas log-mel con una GRU bidireccional que modela el contexto temporal.

Es relevante para desarrolladores de aplicaciones de audio en el ecosistema Apple porque permite desplegar la estimacion de pitch en el Neural Engine sin depender de servidores. No obstante, la conversion nunca se ha ejecutado en hardware Apple y no existe ningun dato medido de precision, latencia o memoria en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepU-Net (U-Net convolutional) + GRU bidireccional |
| Parametros totales | no disponible (checkpoint `rmvpe.pt` de 181.184.272 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | eje temporal flexible de 32 a 4096 frames de mel (hop 160 a 16 kHz, aprox. 0,32 a 40,96 s por inferencia) |
| Tipos de cuantizacion | ninguno; conversion en float32 sin cuantizar |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT segun el repositorio de pesos (ver advertencia sobre Apache-2.0 en el repo de los autores) |
| Formato de pesos | Core ML `mlpackage` comprimido (`rmvpe_e2e.mlpackage.zip`, float32) |

## Arquitectura y entrenamiento
RMVPE (Robust Model for Vocal Pitch Estimation in Polyphonic Music) es una red end-to-end para estimacion de pitch en musica polifonica. Recibe un espectrograma log-mel de 128 bandas y lo pasa por una U-Net que aplica pooling y upsampleado por factor 2 cinco veces (de ahi que el eje temporal deba ser multiplo de 32), seguida de una GRU bidireccional que integra el contexto temporal a lo largo de la secuencia. La salida es un mapa de saliencia de 360 valores por frame, correspondientes a bins de 20 cents.

El checkpoint original `rmvpe.pt` (181.184.272 bytes, SHA-256 `6d62215f4306e3ca278246188607209f09af3dc77ed4232efdd069798c4ec193`) procede del repositorio `lj1995/VoiceConversionWebUI` en la revision `e6d0c1a17da07c33557852f9dfa2bd44cc75737d`. El trabajo se publico en Interspeech 2023 y su codigo de referencia esta en el repositorio Dream-High/RMVPE. No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento ni sobre si se aplico RLHF u otras tecnicas de ajuste, ya que la model card de esta conversion no los detalla.

La conversion a Core ML mantiene float32 sin cuantizacion y conserva un operador por cada operador de origen. Esa correspondencia es estructural, no numerica: el autor advierte explicitamente que la conversion no se ha ejecutado y que debe validarse en un Mac con `verify_coreml.py` contra `test_vector.npz` antes de utilizarla en produccion, exigiendo un error maximo inferior a 1e-4.

## Capacidades
- Estimacion de frecuencia fundamental (f0) en voz cantada y musica polifonica a partir de un espectrograma log-mel.
- Manejo de vibrato, rangos vocales amplios y ataques aireados, donde CREPE presenta mayor degradacion segun la model card.
- Salida de saliencia por bin de 20 cents (360 bins) con decodificacion a Hz mediante promedio ponderado local sobre los 9 bins alrededor del argmax.
- Deteccion de tramos no sonoros: los frames con saliencia maxima <= 0,03 se tratan como no voceados (f0 = 0).
- Eje temporal flexible entre 32 y 4096 frames, lo que permite procesar fragmentos de distinta duracion con el mismo modelo.
- Sin soporte de tool calling, agentes, vision, texto ni capacidades multilingues: es un modelo exclusivamente de audio a audio.
- Requiere reproducir con exactitud el front-end mel: 16 kHz mono, `n_fft` 1024, hop 160, ventana de 1024, Hann, `center=True`, magnitud STFT, base mel de librosa con 128 bandas, fmin 30, fmax 8000, `htk=True` y `log(clip(x, 1e-5))`.

## Casos de uso
- Conversion de voz (RVC) en dispositivos Apple: el modelo proporciona el contorno de pitch que alimenta el pipeline de voice conversion; su naturaleza float32 y su elegibilidad para Neural Engine permiten ejecutarlo localmente en iOS 16+ o macOS sin enviar audio a la nube.
- Afinacion automatica en apps de canto: al estimar f0 frame a frame con precision de 20 cents, la aplicacion puede detectar desviaciones y aplicar correccion de tono sobre la grabacion antes de exportarla.
- Visualizacion de pitch en tiempo real para formacion vocal: con fragmentos de 32 a 4096 frames, una app puede mostrar el contorno de la voz del usuario y compararlo con una referencia, con el modelo ejecutandose en el Neural Engine.
- Transcripcion melodica y Music Information Retrieval en local: la salida de f0 por frame sirve como entrada a un transcodificador a notas MIDI para apps de aprendizaje de instrumentos o analisis musical offline en macOS.
- Deteccion de voz cantada frente a voz hablada o ruido: el umbral de saliencia de 0,03 permite segmentar tramos voceados y no voceados, util en editores de audio para eliminar silencios o marcar secciones cantadas.
- Analisis de vibrato y ornamentacion en ensayos corales: al disponer de una curva f0 densa, se pueden calcular la frecuencia y amplitud del vibrato, util para evaluacion tecnica en apps de conservatorio o coaching vocal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta conversion no dispone de cifras de precision, latencia ni memoria, porque Core ML no puede ejecutarse en Linux y la conversion no se ha probado en hardware Apple.

## Requisitos de hardware
- VRAM/memoria: no disponible; el paquete `mlpackage` ocupa 278.783.858 bytes en disco y, al ser float32 sin cuantizar, la memoria en ejecucion sera del orden de ese tamano mas los buffers de activacion, pero no hay cifra medida.
- GPU recomendadas: el destino es hardware Apple con Neural Engine (iOS 16+, macOS). El modelo es elegible para Neural Engine pero no esta cuantizado para optimizarlo.
- Cabe en hardware de consumo Apple (iPhone, iPad, Mac con chip de la serie M); no se ha verificado su rendimiento en ninguno de ellos.
- Opciones de despliegue: Core ML (`mlpackage`, compilado por Xcode); requiere descomprimir `rmvpe_e2e.mlpackage.zip`. Alternativas del ecosistema RVC disponibles fuera de este repositorio: ONNX y PyTorch, no incluidas aqui.
- Latencia y throughput: no disponibles; no se ha ejecutado el modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| RMVPE-singing-pitch-CoreML | DeepU-Net + GRU bidireccional (Core ML, float32) | Mel 128 x N frames (32-4096 frames) | MIT segun repo de pesos, con matiz Apache-2.0 en el repo de autores | Hugging Face `rawanai966/RMVPE-singing-pitch-CoreML` | Sin datos medidos |
| RMVPE original (`rmvpe.pt`) | Mismo modelo en checkpoint PyTorch | Mismo front-end mel | MIT declarado por `lj1995/VoiceConversionWebUI` | Hugging Face `lj1995/VoiceConversionWebUI` | Superior a CREPE en voz cantada segun la model card |
| CREPE | Red convolucional de estimacion de pitch | Audio a 16 kHz | MIT | Disponible publicamente | Peor en vibrato, rangos amplios y ataques aireados segun la model card |

## Limitaciones y advertencias
- La conversion a Core ML nunca se ha ejecutado: no existe ninguna garantia numerica de que la salida coincida con la de PyTorch. Es obligatorio pasar `verify_coreml.py` en un Mac con tolerancia de 1e-4 antes de cualquier despliegue.
- El front-end mel debe reproducirse al pie de la letra; cualquier desviacion (ventana, `htk=True`, fmin/fmax, recorte a 1e-5) produce un pitch incorrecto.
- El eje temporal debe rellenarse a un multiplo de 32 frames y recortarse la salida a la longitud real; omitir ese paso desplaza y distorsiona la decodificacion.
- Inconsistencia de licencia: el repositorio de pesos declara MIT, el repositorio de codigo de los autores es Apache-2.0 y ninguna fuente aclara cual rige sobre el fichero de checkpoint. Para uso comercial que exija una unica respuesta, la cuestion queda abierta.
- Sesgos conocidos, riesgo de alucinacion en contexto de audio y cobertura de idiomas: no disponibles en la informacion proporcionada.
- El repositorio no incluye fichero de licencia separado salvo el `LICENSE` copiado del proyecto RVC, sin garantia adicional por parte del autor de la conversion.
- No es un modelo multimodal ni de texto; cualquier expectativa de tool calling o razonamiento linguistico carece de base.

## Enlaces
- Hugging Face: https://huggingface.co/rawanai966/RMVPE-singing-pitch-CoreML
- Checkpoint base: https://huggingface.co/lj1995/VoiceConversionWebUI
- Paper (Interspeech 2023): https://arxiv.org/abs/2306.15412
- Codigo de los autores (Apache-2.0): https://github.com/Dream-High/RMVPE
- Licencia de los autores: https://github.com/Dream-High/RMVPE/blob/main/LICENSE
- Proyecto RVC (MIT): https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Licencia RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/blob/main/LICENSE
