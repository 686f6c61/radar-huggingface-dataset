# OmarAlsaabi/music-gate

## Resumen

Music Gate es un detector de musica a nivel de trama (resolucion de 10 ms) desarrollado por OmarAlsaabi y publicado en Hugging Face bajo licencia Apache-2.0. El modelo parte de FireRedVAD AED (`FireRedTeam/FireRedVAD`) y se ha reentrenado para una unica tarea binaria: decidir si una ventana de audio contiene musica, de modo que las aplicaciones de separacion de fuentes solo se ejecuten cuando realmente hay musica y no en voz pura, recitacion, adhan, nasheed a capella o ambiente natural.

Se distribuye como un unico ONNX de 2,40 MB con la misma arquitectura DFSMN, los mismos tensores de entrada y salida y las mismas estadisticas `cmvn.ark` que el modelo base, por lo que funciona como sustituto directo sin cambios en el pipeline. El autor reporta unos 2.437x de tiempo real en CPU de Apple M4, lo que lo hace apto para ejecucion en dispositivo (movil, escritorio y navegador).

La version `v3.0` se entrena sobre un conjunto de 88 canales y 6,29 horas de audio real en arabe e ingles, con una funcion de perdida de pico sostenido de 250 ms, focal loss por trama, SpecAugment, perturbacion de tono y tempo sobre la forma de onda, EMA de 0,992 y sin destilacion del profesor, dedicando el backbone DFSMN completo de 588K parametros a la deteccion de musica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN (Deep Feedforward Sequential Memory Network), heredada de FireRedVAD AED |
| Parametros totales | 588K (backbone DFSMN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa tramas de 10 ms y ventanas de decision con `min_run` de 25-30 tramas (250-300 ms) y padding de 2 s |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; tamano final de 2,40 MB) |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (entrada `feat` float32 `[batch, time, 80]`; salida `probs` float32 `[batch, time, 3]`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura DFSMN del base FireRedVAD, con entrada de features de 80 bandas Kaldi fbank a 16 kHz (ventana de 25 ms, desplazamiento de 10 ms, `snip_edges=True`, `dither=0`, muestras escaladas a int16) normalizadas con las estadisticas globales de `cmvn.ark`, y salida de tres canales donde `probs[:, 2]` es la probabilidad de musica por cada 10 ms.

El entrenamiento de `v3.0` se realizo sobre 88 canales y 6,29 horas de audio real en arabe e ingles con una perdida de pico sostenido diferenciable de 250 ms (`L_peak`), focal loss por trama con gamma entre 1,5 y 2,0, SpecAugment, perturbacion de tono y tempo sobre la forma de onda, EMA de 0,992 y destilacion cero (`distill = 0.0`). La version publicada es un Model Soup de dos candidatos (`0.65 v3-B + 0.35 v3-C`). Al fijar la destilacion a cero, el backbone queda especializado unicamente en el canal de musica y los canales 0 y 1 dejan de usarse; quien necesite las cabezas de voz y canto destiladas debe recurrir a `v2.0`.

## Capacidades

- Deteccion de musica a nivel de trama con resolucion de 10 ms y decision por ventana.
- Generacion de una probabilidad de musica por trama (`probs[:, 2]`), pensada para actuar como puerta (gate) de etapas posteriores de separacion de fuentes.
- Soporte de dos puntos de operacion documentados: Recall-First (`threshold = 0.50`, `min_run = 25`, padding de 2 s) y Balanced (`threshold = 0.65`, `min_run = 30`, padding de 2 s).
- Capacidad de discriminacion de voz pura, recitacion, adhan, nasheed a capella y ambiente natural frente a musica.
- Ejecucion en dispositivo con ONNX Runtime y `kaldi-native-fbank` (movil, escritorio, navegador).
- Idiomas declarados: arabe e ingles.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Puerta previa a separacion de fuentes: el detector decide por ventana si aplica un separador de voz/musica, evitando gasto de computo en audio sin musica.
- Procesado de audio en movil: con 2,40 MB y unos 2.437x tiempo real en Apple M4, cabe en aplicaciones on-device que necesitan filtrar grabaciones antes de subirlas a la nube.
- Transcripcion y subtitulado: filtrar las secciones musicales de podcasts, entrevistas y videos para que el ASR no consuma tramos sin habla util.
- Moderacion y catalogacion de contenido: clasificar automaticamente clips de audio en arabe o ingles segun contengan musica.
- Edicion de video en navegador: usar el ONNX directamente en el cliente para marcar pistas con musica antes de aplicar efectos o corte.
- Control de calidad en pipelines de grabacion: detectar musica de fondo no deseada en voz pura, recitacion o adhan, alertando antes de la publicacion.
- Investigacion en VAD/AED: punto de partida reentrenable sobre FireRedVAD AED con mismas interfaces y estadisticas CMVN.

## Benchmarks y rendimiento

El autor publica resultados en dos conjuntos. El primero es un benchmark independiente de 91 videos y 5.908 ventanas (sin solapamiento con entrenamiento):

| Punto de operacion | Bypass total (de 5.908) | + edge guard 1,5 s | Speech bypass `both_low` (de 2.689) | Recall `both_high` (de 2.181) | Music captions (de 844) |
|---|---:|---:|---:|---:|---:|
| Base FireRedVAD (`0.65 / 300 ms`) | 49,85% | 47,48% | 95,6% | 99,68% | 97,75% |
| Music Gate v1.0 (`0.65 / 300 ms`) | 39,23% | 36,19% | 78,8% | 99,86% | 98,34% |
| Music Gate v2.0 (`0.65 / 300 ms`) | 40,35% | 37,73% | 82,4% | 99,86% | 98,34% |
| **v3.0 (`0.65 / 300 ms`, Balanced)** | **41,57%** | **38,57%** | **83,7%** | 99,82% | 97,87% |
| v3.0 (`0.50 / 250 ms`, Recall-First) | 29,13% | 25,98% | 60,9% | **100,00%** | **99,05%** |

El segundo es una suite de estres de 400 clips y el conjunto canonico `test_v2_all` (457 ventanas):

| Metrica (`0.50 / 250 ms` \| `0.65 / 300 ms`) | Base FireRedVAD | v1.0 | v2.0 | **v3.0** |
|---|---:|---:|---:|---:|
| Recall global en 400 clips | 55,8% \| 48,8% | 64,0% \| 57,5% | 79,5% \| 67,0% | **86,0% \| 71,0%** |
| Lechos silenciosos `-9..-30 dB` (de 160) | 68,8% \| 64,4% | 78,1% \| 74,4% | 86,9% \| 78,8% | **90,0% \| 79,4%** |
| Cues cortos 2 s `-9..-24 dB` (de 120) | 50,8% \| 43,3% | 60,8% \| 52,5% | 80,0% \| 66,7% | **87,5% \| 64,2%** |
| Cues cortos 1 s `-9..-24 dB` (de 120) | 43,3% \| 33,3% | 48,3% \| 40,0% | 69,2% \| 51,7% | **79,2% \| 57,5%** |
| Falsos positivos con reverb `RT60 = 0,8 / 1,2 s` (0,65) | 28% / 48% | 15% / 15% | 18% / 18% | **15% / 18%** |
| Aciertos en `test_v2_all` fallados | 9 \| 11 | 0 \| 1 | 0 \| 1 | **0 \| 2** (40,7% pass a 0,65) |
| Ancla verificada por humanos (3 clips) R / F1 (0,50) | 0,816 / 0,895 | 0,809 / 0,880 | 0,900 / 0,928 | **0,889 / 0,918** (0 miss, FA=3 a 0,65) |
| Falsos positivos con lluvia y truenos | 0 \| 0 | 0 \| 0 | 0 \| 0 | **0 \| 0** |

## Requisitos de hardware

- Inferencia en CPU: el autor reporta unos 2.437x tiempo real en Apple M4; el modelo ONNX ocupa 2,40 MB.
- VRAM estimada en GPU: no disponible de forma explicita; por tamano (2,40 MB en float32/16) es despreciable frente a cualquier GPU convencional.
- GPU recomendadas: no se documentan en la informacion disponible; dada la carga, cualquier GPU consumer es sobrada.
- Cabe en GPU consumer: si, aunque el punto de diseno es la ejecucion en CPU y en dispositivo.
- Opciones de despliegue: ONNX Runtime con `kaldi-native-fbank` para extraccion de features y `cmvn.ark` para normalizacion; integrable en movil, escritorio y navegador.
- Latencia y throughput: el unico dato publicado es el factor de tiempo real en Apple M4 (CPU), sin valores de latencia por ventana documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Benchmark music-captions (91 videos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireRedVAD AED (base) | 588K | Tramas de 10 ms | 97,75% | Apache-2.0 | Hugging Face (`FireRedTeam/FireRedVAD`) |
| Music Gate v1.0 | 588K | Tramas de 10 ms | 98,34% | Apache-2.0 | Version interna del repo |
| Music Gate v2.0 | 588K | Tramas de 10 ms | 98,34% | Apache-2.0 | Version interna del repo |
| **Music Gate v3.0** | 588K | Tramas de 10 ms | **99,05%** (en punto Recall-First) | Apache-2.0 | `OmarAlsaabi/music-gate` |

En el benchmark de estres de 400 clips, la mejora de v3.0 respecto al base es de 86,0% frente a 55,8% en recall (punto `0.50 / 250 ms`) y de 71,0% frente a 48,8% en el punto `0.65 / 300 ms`. No se han localizado en la informacion disponible otros detectores music/speech comparables en parametros y despliegue on-device.

## Limitaciones y advertencias

- Los canales 0 y 1 de la salida no son utilizables en `v3.0` por `distill = 0.0`; quien los necesite debe usar `v2.0`.
- En el conjunto canonico `test_v2_all` v3.0 tiene 2 fallos a `0.65 / 300 ms`, frente a 0-1 de versiones anteriores; el autor los reporta explicitamente.
- Falsos positivos con reverb: 15-18% a `0.65` en `RT60` de 0,8 y 1,2 s, con degradacion en ambientes reverberantes.
- El benchmark de 91 videos solo evalua audio en arabe e ingles; el comportamiento en otros idiomas no esta documentado.
- Las decisiones dependen de umbral y `min_run`; el autor recomienda reemplazar la logica de `carry` sin limite por un edge guard acotado de 1,5 s para no encadenar ventanas y degradar el bypass.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con sesgos potenciales derivados del conjunto de entrenamiento (88 canales de audio real).
- Existe riesgo de falsos positivos con fuentes musicales extremas o con audio muy silencioso, dependiendo del punto de operacion escogido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmarAlsaabi/music-gate
- Modelo base FireRedVAD: https://huggingface.co/FireRedTeam/FireRedVAD (commit `c30ec49e` citado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
