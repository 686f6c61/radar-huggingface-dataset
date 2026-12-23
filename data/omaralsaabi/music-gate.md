# OmarAlsaabi/music-gate

## Resumen

Music Gate es un detector de musica a nivel de trama (resolucion de 10 ms) desarrollado por OmarAlsaabi, afinado a partir del modelo FireRedVAD AED de FireRedTeam. Su proposito es actuar como puerta de entrada para ventanas de audio: identifica que fragmentos contienen musica para que las aplicaciones solo ejecuten separacion de fuentes cuando realmente hay musica, dejando sin tocar voz pura, recitacion coranica, adhan, nasheed a capella y ambiente natural.

El modelo mantiene la arquitectura DFSMN del FireRedVAD original y se distribuye como un ONNX de 2,29 MB con los mismos tensores de entrada y salida y las mismas estadisticas CMVN, lo que lo convierte en un reemplazo directo. La version v1.0 es un Model Soup (promedio 50/50 de pesos) de dos fine-tunes de la ronda 3, uno con aumento de datos EQ/gain y otro que anade negativos sinteticos de ruido de banda ancha, lluvia, oceano y viento.

La relevancia actual reside en su eficiencia: segun el autor, alcanza aproximadamente 2.377 veces el tiempo real en CPU de Apple M4, lo que lo hace apto para inferencia en dispositivo en telefonos, escritorio y navegador, con soporte para arabe e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN (Deep Feedforward Sequential Memory Network), heredada de FireRedVAD AED |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1,52 s de pasado y 1,60 s de futuro por trama de salida; chunking con 2 s de solapamiento y padding |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (2,29 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DFSMN del FireRedVAD AED, con entrada de features `feat` de forma `float32 [batch, time, 80]` (fbank Kaldi de 80 bandas normalizado con CMVN global desde `cmvn.ark`) y salida `probs` de forma `float32 [batch, time, 3]` con probabilidades sigmoid por trama de 10 ms para las clases `[speech, singing, music]`. El pipeline de features usa 16 kHz mono, ventana de 25 ms con desplazamiento de 10 ms, `snip_edges=True`, `dither=0` y muestras escaladas a int16 (`audio * 32768.0`).

El entrenamiento parte del checkpoint `c30ec49e` de FireRedVAD AED y se organiza en rondas de fine-tuning. La ronda 3 combina dos configuraciones: `exp_g_r3_aug`, con datos reales y aumento EQ/gain (`p_aug=0.5`, `pos_weight=1.0`, `distill=0.15`, `lr=8e-5`, paso 350), y `exp_k_r3_noise_aug`, con la misma receta mas negativos sinteticos generados sin disco de ruido de banda ancha, lluvia, oceano y viento (`p_noise=0.12`, paso 400). La version v1.0 es un promedio de pesos 50/50 de ambos modelos. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Deteccion de musica a nivel de trama con resolucion de 10 ms, con tres clases: habla, canto y musica.
- Salida de probabilidades sigmoid por trama que permite ajustar el punto de operacion mediante umbral y duracion minima de activacion (`min_run`).
- Soporte multilingue para arabe e ingles, con evaluacion separada por idioma en la model card.
- Inferencia en dispositivo mediante ONNX Runtime, con latencia muy baja (aproximadamente 2.377x tiempo real en Apple M4 CPU).
- Reemplazo directo de FireRedVAD AED: mismos tensores de entrada y salida y mismas estadisticas CMVN.
- Capacidad de suprimir falsas alarmas en voz reverberante, recitacion coranica, canto de capilla con eco, conferencias con reverberacion de mezquita y comedia en arabe.
- Capacidad de recuperar musica de fondo silenciosa en documentales, bandas sonoras de videojuegos y videos explicativos.
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Puerta de activacion para separacion de fuentes: el modelo procesa ventanas de audio y solo activa el separador cuando detecta musica, evitando coste computacional en segmentos de voz pura, recitacion o ambiente. Es adecuado porque ofrece resolucion de 10 ms y un punto de operacion configurable con `threshold=0.65` y `min_run=30`.
- Aplicaciones de transcripcion y subtitulado: filtrar segmentos musicales antes de enviar audio a un ASR permite evitar transcripciones erroneas de letras de canciones o recitaciones. La ventana de contexto de 1,52 s de pasado y 1,60 s de futuro ayuda a no cortar transiciones.
- Procesamiento en dispositivo en telefonos y navegadores: el ONNX de 2,29 MB y la velocidad de aproximadamente 2.377x tiempo real en CPU de Apple M4 permiten ejecutar la deteccion localmente sin enviar audio a la nube.
- Monitorizacion de contenido de radio y television: clasificar emisiones en arabe e ingles para distinguir bloques musicales de bloques hablados, con evaluacion por idioma que reporta F1 de 0,8291 en arabe y 0,7358 en ingles en `test_all`.
- Control de calidad en pipelines de audio: detectar musica de fondo silenciosa en documentales o bandas sonoras de videojuegos, un modo de fallo que la model card reporta como recuperado respecto al modelo base.
- Filtrado de falsas alarmas en entornos reverberantes: suprimir activaciones espurias en recitacion coranica, canto con eco o conferencias en mezquitas, donde el modelo base generaba entre 11 y 29 falsas alarmas por clip y v1.0 las reduce a 2 o 3.
- Segmentacion previa a indexacion de archivos multimedia: generar marcas temporales de musica para catalogar bibliotecas de audio en arabe e ingles antes de un pipeline de recuperacion.

## Benchmarks y rendimiento

Datos de la model card sobre 26 clips de test no vistos (16 canales unicos en arabe e ingles), evaluados con `evaluate.py` en ventanas de 12 s con 2 s de padding y disparo por defecto de 110 ms salvo indicacion:

| Modelo | `test_all` Missed (s/h) | `test_all` FA (de 413) | `test_all` Pass% | `test_all` Frame F1 | `test_r3_extra` FA (de 74) | Frozen `test_r2` FA (de 339) |
|---|---:|---:|---:|---:|---:|---:|
| Base FireRedVAD AED | 8 (172,16 s/h) | 158 | 23,0% | 0,5451 | 33 | 125 |
| Round 2 Winner (`exp_d_low_distill`) | 0 (0,00 s/h) | 128 | 28,3% | 0,7707 | 46 | 82 |
| Round 3 Aug (`exp_g_r3_aug`) | 0 (0,00 s/h) | 105 | 33,9% | 0,7804 | 40 | 65 |
| Round 3 + Noise Neg (`exp_k_r3_noise_aug`) | 0 (0,00 s/h) | 102 | 34,6% | 0,7761 | 31 | 71 |
| v1.0 (`threshold=0.50`) | 0 (0,00 s/h) | 99 (-37,3%) | 35,4% | 0,7798 | 28 | 71 |
| v1.0 (`threshold=0.65, min_run=30`) | 0 (0,00 s/h) | 74 (-53,2%) | 40,8% | 0,7715 | no disponible | no disponible |

Desglose por idioma en `test_all` con `threshold=0.50`:

| Idioma | Ventanas | F1 base | F1 v1.0 | Missed base | Missed v1.0 | FA base | FA v1.0 | PassShare base | PassShare v1.0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Arabe | 224 | 0,5831 | 0,8291 | 3 (150,24 s/h) | 0 (0,00 s/h) | 86 | 43 | 25,4% | 43,3% |
| Ingles | 189 | 0,5082 | 0,7358 | 5 (192,51 s/h) | 0 (0,00 s/h) | 72 | 56 | 20,1% | 25,9% |

Comprobacion con anclas verificadas por humanos (3 clips no tocados en `test_r2`):

| Punto de operacion | Missed | Precision | Recall | F1 | FA | PassShare |
|---|---:|---:|---:|---:|---:|---:|
| v1.0 `t=0.50` | 0 | 0,9645 | 0,8094 | 0,8801 | 6 | 48,5% |
| v1.0 `t=0.65` | 0 | 0,9784 | 0,7666 | 0,8597 | 4 | 51,5% |
| Base FireRedVAD | 0 | 0,9911 | 0,8156 | 0,8948 | 0 | 57,4% |

## Requisitos de hardware

- El artefacto ONNX ocupa 2,29 MB, por lo que la huella de memoria del modelo es minima y cabe en cualquier dispositivo con CPU moderna.
- El autor reporta aproximadamente 2.377x tiempo real en CPU de Apple M4, lo que indica que la inferencia en CPU es completamente viable para audio en streaming.
- No se especifican requisitos de VRAM ni GPU recomendadas; el modelo esta disenado para ejecucion en CPU con ONNX Runtime.
- Cabe en GPU de consumo y en telefonos y navegadores, segun la model card.
- Opciones de despliegue: ONNX Runtime (ejemplo en Python con `onnxruntime` y `kaldi_native_fbank`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de clasificacion de audio.
- Latencia y throughput: aproximadamente 2.377x tiempo real en CPU de Apple M4; no se detallan otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Music Gate v1.0 (este modelo) | no disponible (ONNX de 2,29 MB) | 1,52 s pasado / 1,60 s futuro por trama | F1 0,7798 en `test_all`; 0 missed; 99 FA a `t=0.50`, 74 FA a `t=0.65` | Apache 2.0 | Hugging Face (OmarAlsaabi/music-gate) |
| FireRedVAD AED (modelo base) | no disponible | no disponible en esta ficha | F1 0,5451 en `test_all`; 8 missed; 158 FA | Apache 2.0 | Hugging Face (FireRedTeam/FireRedVAD) |
| Round 2 Winner (`exp_d_low_distill`) | no disponible | no disponible | F1 0,7707 en `test_all`; 0 missed; 128 FA | no disponible | no disponible publicamente en la informacion proporcionada |

No se dispone de datos de otros detectores de musica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se evalua sobre 26 clips de test y 16 canales unicos en arabe e ingles; el tamano de la evaluacion es reducido y puede no representar otros dominios o acentos.
- La evaluacion se centra en arabe e ingles; el comportamiento en otros idiomas no esta documentado.
- El modelo base FireRedVAD obtiene mejor precision y F1 en las 3 anclas verificadas por humanos (Precision 0,9911, F1 0,8948, 0 FA) que Music Gate v1.0 (Precision 0,9645, F1 0,8801, 6 FA a `t=0.50`), por lo que en escenarios donde las falsas alarmas sean criticas conviene revisar el punto de operacion.
- El punto de operacion recomendado (`threshold=0.65`, `min_run=30`) prioriza reducir falsas alarmas a costa de un F1 de trama ligeramente inferior (0,7715 frente a 0,7798).
- El modelo esta disenado como puerta de deteccion, no como clasificador fino de generos musicales ni como separador de fuentes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o la metadata no refleja el contenido real; conviene verificar la disponibilidad de `music_gate.onnx` y `cmvn.ark` antes de integrarlo.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin restricciones adicionales, pero el modelo base FireRedVAD tambien es Apache 2.0 y debe respetarse su atribucion.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica al ser un clasificador, pero si riesgos de falsos positivos y falsos negativos en dominios no vistos).

## Enlaces

- Hugging Face: https://huggingface.co/OmarAlsaabi/music-gate
- Modelo base: https://huggingface.co/FireRedTeam/FireRedVAD
- Repositorio de referencia de features mencionado en la model card: `ml/musicdet/features.py` (no se proporciona URL)
- Script de evaluacion mencionado en la model card: `evaluate.py` (no se proporciona URL)
- Graficas de progresion y analisis: `charts/04_before_after_comparison.png`, `charts/07_hard_negative_breakdown.png`, `charts/05_threshold_tradeoff.png`, `charts/06_timeline_case_studies.png` (no se proporcionan URL)
