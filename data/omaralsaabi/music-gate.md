# OmarAlsaabi/music-gate

## Resumen

Music Gate es un detector de música a nivel de trama (resolución de 10 ms) desarrollado por OmarAlsaabi como un fine-tune de FireRedVAD AED (FireRedTeam/FireRedVAD, Apache-2.0). Su función es determinar qué ventanas de audio contienen música para que las aplicaciones aguas abajo solo ejecuten separación de fuentes cuando realmente hay música, dejando intactos el habla pura, la recitación coránica, el adhan, los nasheed a cappella y la ambientación natural.

El modelo mantiene exactamente la arquitectura DFSMN, los tensores de entrada y salida y las estadísticas `cmvn.ark` del modelo base, por lo que funciona como un reemplazo directo en formato ONNX de 2,29 MB que alcanza unas 2.377 veces el tiempo real en CPU Apple M4. La versión 1.0 es un Model Soup (promedio de pesos 50/50) de dos fine-tunes de la ronda 3, uno con aumento de datos por ecualización y ganancia y otro que añade negativos sintéticos de ruido de banda ancha, lluvia, océano y viento.

Está orientado a despliegue en dispositivo (móviles, escritorio y navegador) en entornos bilingües árabe-inglés, con una ventana de contexto temporal de 1,52 s hacia el pasado y 1,60 s hacia el futuro por trama, lo que permite trocear audio con 2 s de solapamiento sin perder fidelidad respecto a la inferencia completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN (Deep Feedforward Sequential Memory Network) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto temporal de 1,52 s pasado y 1,60 s futuro por trama (10 ms); chunking con 2 s de solapamiento |
| Tipos de cuantizacion | no disponible (exportado en ONNX de 2,29 MB; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Music Gate reutiliza la arquitectura DFSMN de FireRedVAD AED (`FireRedTeam/FireRedVAD`, commit `c30ec49e`), con idénticos tensores de entrada (`feat`: `float32 [batch, time, 80]`, fbank de 80 bandas Kaldi normalizado con `cmvn.ark`) y de salida (`probs`: `float32 [batch, time, 3]`, probabilidades sigmoideas de `[speech, singing, music]` por trama de 10 ms). El extractor de características usa los valores por defecto de `kaldi-native-fbank`: trama de 25 ms, desplazamiento de 10 ms, `snip_edges=True`, `dither=0` y muestras escaladas a int16 (`audio * 32768.0`) sobre audio mono a 16 kHz.

La versión v1.0 es un Model Soup con promedio de pesos 50/50 entre dos fine-tunes de la ronda 3: `exp_g_r3_aug`, entrenado solo con datos reales y aumento por ecualización/ganancia (`p_aug=0.5`, `pos_weight=1.0`, `distill=0.15`, `lr=8e-5`, paso 350), y `exp_k_r3_noise_aug`, con la misma receta más negativos sintéticos de ruido de banda ancha, lluvia, océano y viento generados en disco (`p_noise=0.12`, paso 400). Se utilizó destilación con un peso de 0,15 y ponderación positiva de 1,0; no se especifica en la documentación disponible el volumen total de tokens o horas de entrenamiento.

La mejora se centra en corregir los modos de fallo del modelo base: recuperación de música de fondo silenciosa (por ejemplo, el documento árabe `ON7V2XiQFrM_01406` pasa de 3 a 0 fallos, con `p_mean` de 0,32 a 0,73) y supresión de falsas alarmas causadas por voces reverberantes y recitación del Corán, corales en capilla, conferencias con reverberación de mezquita y monólogos en árabe.

## Capacidades

- Clasificación de audio a nivel de trama con resolución de 10 ms y tres clases por trama: habla, canto y música.
- Detección de música en ventanas de audio para activar o bloquear etapas posteriores (gating).
- Distinción entre música y voces que podrían confundirse con música: recitación coránica, adhan, nasheed a cappella y ambiente natural.
- Robustez frente a reverberación, voz con eco y ruido de banda ancha (lluvia, truenos, olas del océano, viento) como negativos.
- Soporte bilingüe árabe e inglés en el rango de audio evaluado.
- Inferencia en dispositivo sobre ONNX Runtime, con alta velocidad relativa al tiempo real.
- Compatibilidad como reemplazo directo del modelo base FireRedVAD AED en pipelines existentes.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Gating de separación de fuentes: antes de ejecutar un separador de voz/música en una app de podcast o vídeo, Music Gate decide por tramas si el audio contiene música; gracias a su coste reducido (2,29 MB ONNX y más de 2.000 veces tiempo real) se puede ejecutar siempre y ahorrar el cómputo del separador en tramos solo de voz.
- Transcripción con reconocimiento automático del habla en árabe o inglés: el detector filtra o marca segmentos musicales para que el ASR no procese música instrumental o canciones donde la transcripción no aporta valor.
- Subtitulado y edición automática de vídeo: identificación de bloques musicales para aplicar transiciones, bajar el volumen del diálogo o segmentar capítulos en plataformas de contenido, incluidas las de habla árabe.
- Procesado de contenido religioso: recitación del Corán y adhan deben quedar intactos; en los datos del modelo la recitación (`3f3xpW5oe4o`) reduce falsas alarmas de 29 a 3 y el adhan también se beneficia de los negativos de voz reverberante.
- Aplicaciones móviles y web offline: con un modelo ONNX de 2,29 MB y contexto de 1,52 s pasado y 1,60 s futuro, se puede ejecutar en el navegador o en móvil sin servicios en la nube, útil en apps de grabación o edición de audio.
- Monitorización de emisiones de radio o streaming: detección de bloques musicales para analítica de parrilla, cumplimiento de cuotas de música o generación de metadatos por tramos en canales árabes e ingleses.
- Control de publicidad o inserción dinámica: marcar automáticamente los cortes musicales de una emisión para sustituir cuñas sin cortar contenido musical en directo.
- Preprocesado en centros de datos de voz: una primera pasada de gating reduce el coste total de pipelines como diarización o separación, ya que el modelo base consumía más recursos y producía 158 falsas alarmas frente a las 99 de v1.0 en la misma rejilla de evaluación.

## Benchmarks y rendimiento

Evaluación realizada con `evaluate.py` sobre 26 clips de test no vistos, procedentes de 16 canales únicos en árabe e inglés, sobre una rejilla canónica de 413 ventanas de 11,89 s con 2 s de padding y `min_run` de 300 ms salvo indicación:

| Modelo | Fallos en `test_all` (s/h) | Falsas alarmas `test_all` (de 413) | Pass % `test_all` | F1 de trama `test_all` | FA `test_r3_extra` (de 74) | FA `test_r2` congelado (de 339) |
|---|---:|---:|---:|---:|---:|---:|
| Base FireRedVAD AED (`0.50`, 300 ms) | 8 (172,16 s/h) | 158 | 23,0 % | 0,5451 | 33 | 125 |
| Ganador ronda 2 (`exp_d_low_distill`) | 0 (0,00 s/h) | 128 | 28,3 % | 0,7707 | 46 | 82 |
| Ronda 3 con aumento (`exp_g_r3_aug`) | 0 (0,00 s/h) | 105 | 33,9 % | 0,7804 | 40 | 65 |
| Ronda 3 con negativos de ruido (`exp_k_r3_noise_aug`) | 0 (0,00 s/h) | 102 | 34,6 % | 0,7761 | 31 | 71 |
| v1.0 (`0.50`, 250 ms, safety-first) | 0 (0,00 s/h) | 101 (−36,1 %) | 34,9 % | 0,7798 | 28 | 73 |
| v1.0 (`0.50`, 300 ms) | 0 (0,00 s/h) | 99 (−37,3 %) | 35,4 % | 0,7798 | 28 | 71 |
| v1.0 (`0.65`, 250 ms) | 0 (0,00 s/h) | 78 (−50,6 %) | 40,4 % | 0,7715 | no disponible | no disponible |
| v1.0 (`0.65`, 300 ms) | 1 (24,10 s/h) | 78 (−50,6 %) | 40,7 % | 0,7715 | no disponible | no disponible |

Desglose por idioma en `test_all` con umbral 0,50:

| Idioma | Ventanas | F1 base → v1.0 | Fallos base → v1.0 | FA base → v1.0 | Pass % base → v1.0 |
|---|---:|---|---:|---:|---:|
| Árabe | 224 | 0,5831 → 0,8291 | 3 (150,24 s/h) → 0 | 86 → 43 | 25,4 % → 43,3 % |
| Inglés | 189 | 0,5082 → 0,7358 | 5 (192,51 s/h) → 0 | 72 → 56 | 20,1 % → 25,9 % |

Comprobación con anclas verificadas manualmente (3 clips no tocados en `test_r2`): a `t=0,50`, 0 fallos, precisión 0,9645, recall 0,8094, F1 0,8801, 6 falsas alarmas y passShare 48,5 %; a `t=0,65`, 0 fallos, precisión 0,9784, recall 0,7666, F1 0,8597, 4 falsas alarmas y passShare 51,5 %.

## Requisitos de hardware

- VRAM estimada: muy baja; el artefacto ONNX ocupa 2,29 MB y el modelo corre en CPU, por lo que el consumo de memoria corresponde al de ONNX Runtime y los buffers de audio y características.
- GPU: no se requiere GPU; la documentación indica ejecución en CPU Apple M4 a unas 2.378 veces el tiempo real. No se reportan requisitos de VRAM para GPU.
- Compatibilidad con GPU de consumo: sí cabe en cualquier GPU de consumo (por ejemplo, RTX 4090 u otras), aunque no hay datos de rendimiento en GPU en la información disponible.
- Opciones de despliegue: ONNX Runtime en Python, móviles y navegador; el ejemplo minimal usa `onnxruntime`, `kaldi_native_fbank`, `soundfile` y NumPy. No se mencionan scripts para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la evaluación se describe en ventanas de 11,89 s con 2 s de padding y ejecuciones de 250 o 300 ms de `min_run`; se reporta el factor de tiempo real en CPU Apple M4, pero no latencias absolutas ni throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Music Gate v1.0 (este modelo) | no disponible (ONNX de 2,29 MB) | 1,52 s pasado y 1,60 s futuro por trama (10 ms) | F1 de trama 0,7798 en `test_all` a `t=0,50`, 300 ms; 99 FA de 413 | Apache-2.0 | Hugging Face: `OmarAlsaabi/music-gate` |
| FireRedVAD AED (modelo base) | no disponible | misma arquitectura DFSMN | F1 de trama 0,5451, 158 FA, 8 fallos a `t=0,50`, 300 ms | Apache-2.0 | Hugging Face: `FireRedTeam/FireRedVAD` |
| `exp_d_low_distill` (ronda 2) | no disponible | misma arquitectura | F1 de trama 0,7707, 128 FA, 0 fallos | no disponible | no disponible fuera del proyecto |

No se han encontrado otros modelos comparables de detección de música específica para árabe e inglés en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es pequeño: 26 clips no vistos y 413 ventanas en `test_all`, con solo 16 canales únicos en árabe e inglés; la generalización a otros idiomas, géneros musicales o condiciones acústicas no está demostrada.
- La diferencia entre `t=0,65` y `t=0,50` en `test_all` es notable: a `t=0,65` con 300 ms hay 1 fallo (24,10 s/h) frente a 0 a `t=0,50`; la elección del umbral condiciona el equilibrio entre falsas alarmas y fallos.
- Los datos reportados son autorreportados por el autor del modelo; no se indica que haya sido validado por terceros.
- La documentación menciona que el modelo base tiene una tasa de fallos de 172,16 s/h en `test_all`; si se utiliza como base en producción, conviene revisar la compatibilidad y el envío de tensores, ya que Music Gate depende de las mismas estadísticas `cmvn.ark` y del mismo esquema de entrada.
- El tamaño de repositorio indicado en Hugging Face es de 0,0 GB, por lo que no se puede verificar desde los metadatos el tamaño real de los artefactos.
- No se documentan sesgos explícitos, datos de entrenamiento detallados ni análisis de idiomas distintos del árabe y el inglés.
- La licencia es Apache-2.0, lo que permite uso comercial con atribución y avisos de licencia; conviene revisar también la licencia y las condiciones del modelo base FireRedVAD AED heredadas.
- El modelo está orientado a gating y no a separación de fuentes; no debe usarse como sustituto de un separador de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmarAlsaabi/music-gate
- Modelo base FireRedVAD: https://huggingface.co/FireRedTeam/FireRedVAD
- Repositorio `kaldi-native-fbank`: no disponible (solo mencionado en el ejemplo de la model card)
- Paper, blog, demo o repositorio propio: no disponibles en la información proporcionada
- Gráficas citadas en la model card: `charts/04_before_after_comparison.png`, `charts/07_hard_negative_breakdown.png`, `charts/05_threshold_tradeoff.png`, `charts/06_timeline_case_studies.png` (rutas relativas al repositorio del modelo)
