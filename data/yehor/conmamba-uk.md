# Yehor/conmamba-uk

## Resumen

ConMamba-uk es un modelo de reconocimiento automático del habla (ASR) de 107,5 millones de parámetros desarrollado por Yehor, diseñado para transcribir audio en ucraniano, ruso e inglés, incluyendo casos de cambio de idioma dentro de una misma intervención (code-switching). Su arquitectura parte de bloques Conformer en los que la autoatención se sustituye por un mezclador Mamba bidireccional con atención local por canal (Attentive Mamba2, según Chien et al., Interspeech 2026), lo que reduce el coste computacional frente a la atención completa manteniendo la precisión en secuencias largas.

El modelo se entrena desde cero sobre 1313 horas de audio de YouTube (869.105 clips: 547 h en ucraniano, 507 h en ruso y 259 h en inglés) procedentes de los conjuntos YODAS de speech-uk. Genera texto con mayúsculas y puntuación, y antepone etiquetas de idioma (`<uk>`, `<ru>`, `<en>`) al inicio de cada tramo, lo que permite detectar y marcar cambios de lengua. Se distribuye en formato ONNX (fp32 e int8) y safetensors, con licencia Apache 2.0, y está pensado para despliegues ligeros en CPU o GPU de gama media.

Su relevancia actual radica en que cubre un nicho poco atendido —ASR multilingüe ucraniano-ruso-inglés con code-switching— con un modelo compacto (125 MB en int8) que alcanza un WER del 11,36 % en FLEURS uk con modelo de lenguaje KenLM, y con un factor de tiempo real de 0,0014 en una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con mezclador Attentive Mamba2 bidireccional (6 bloques, d_model 768, FFN x4, conv kernel 31 con LayerNorm; estado 64, expand 2, ventana de atención local 4) |
| Parametros totales | 107.474.620 (107,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio recomendada de hasta ~1 minuto por llamada; el scan interno es cuadrático en longitud) |
| Tipos de cuantizacion | fp32 y int8 (pesos lineales en int8) |
| Idiomas soportados | Ucraniano (uk), ruso (ru), inglés (en); con etiquetas de idioma y soporte de code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32 e int8), safetensors (PyTorch), SentencePiece (tokenizer.model) |

## Arquitectura y entrenamiento

El modelo aplica un subsampling Conv2d (4x) sobre 80 características log-mel, seguido de 6 bloques Conformer con `d_model` 768, FFN de factor 4 y convolución de kernel 31 con LayerNorm. La innovación principal es que la autoatención se reemplaza por un mezclador Attentive Mamba2 (estado 64, expand 2, ventana de atención local 4) que se ejecuta hacia delante y sobre la secuencia invertida con pesos compartidos. La salida utiliza el tokenizador SentencePiece de 1801 piezas de w2v-bert-v6 (con mayúsculas y puntuación) más tres etiquetas de idioma, para un total de 1804 clases CTC (blank = 0; ids 1801-1803 son `<uk>`, `<ru>`, `<en>`).

El entrenamiento se realizó en dos fases sobre 869.105 clips (1313 h) de los datasets yodas-tinyasr-50h, -650h y -820h, con particiones de vídeo por hash (2 % dev y 2 % test retenidos). La fase 1 consistió en 2000 pasos en ucraniano con un BPE temporal de 256 piezas; la fase 2 entrenó la mezcla completa con una nueva capa de salida, con un 10 % de clips iniciados con piezas sintéticas de code-switching de 2-3 clips. Se usó AdamW, lr pico 4e-4, decaimiento coseno, bf16 y 1200 s de audio por paso durante 20 épocas (83.460 pasos, unas 17 horas en dos RTX 3090). El mejor checkpoint según WER de FLEURS dev uk fue la época 16 (paso 66.768).

## Capacidades

- Reconocimiento automático del habla en ucraniano, ruso e inglés con salida CTC.
- Transcripción con mayúsculas y puntuación (tokenizador cased y punctuated).
- Detección y marcado de idioma por tramo mediante etiquetas `<uk>`, `<ru>` e `<en>`; precisión del 99,9 % en FLEURS test y secuencia de etiquetas exacta en el 95,7 % de piezas con code-switching (clips YODAS empalmados en 2-3 idiomas de hasta 60 s).
- Soporte de code-switching dentro de una misma intervención, entrenado con piezas sintéticas multilingües.
- Decodificación con modelo de lenguaje externo KenLM (beam 64, alpha 0.2, beta -1) para reducir el WER.
- Inferencia en ONNX Runtime (fp32 e int8) y en PyTorch con kernels mamba-ssm (CUDA).
- Cálculo de características log-mel dentro del grafo ONNX.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de contenido de YouTube en ucraniano, ruso e inglés: el modelo está entrenado sobre audio de YouTube y produce texto puntuado y con mayúsculas, adecuado para generar subtítulos automáticos de vídeos con mezcla de idiomas.
- Atención al cliente en mercados de Europa del Este: permite transcribir llamadas o mensajes de voz donde el usuario alterna ucraniano y ruso, marcando cada tramo con su etiqueta de idioma para derivar la conversación al agente adecuado.
- Subtitulado y archivado de medios informativos: con un factor de tiempo real de 0,0014 en RTX 3090 y 0,041 en CPU de 8 hilos (ONNX fp32), es viable procesar grandes volúmenes de grabaciones en lotes.
- Despliegue en dispositivos con recursos limitados: la versión int8 de 125 MB cabe en CPU y en GPUs de gama media, lo que permite transcripción local sin depender de la nube.
- Análisis de code-switching en investigación lingüística: las etiquetas de idioma y la precisión del 95,7 % en secuencias empalmadas lo hacen útil para estudiar alternancia de lenguas en corpus reales.
- Integración en pipelines de accesibilidad: transcripción en tiempo casi real de reuniones o clases multilingües en ucraniano, ruso e inglés, con la opción de usar KenLM para mejorar la precisión en dominios con vocabulario conocido.
- Preprocesado para sistemas de búsqueda o indexación de audio: la salida CTC con marcas de idioma facilita segmentar y etiquetar grabaciones antes de indexarlas.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, reglas de puntuación de w2v-bert-v6: minúsculas, sin puntuación, ё = е, apóstrofos unificados). LM: `lm-wiki/` de w2v-bert-v6, beam 64, alpha 0.2, beta -1.

| Conjunto | uk | ru | en |
|---|---:|---:|---:|
| FLEURS test, greedy | 17,15 | 22,53 | 34,77 |
| FLEURS test + LM | 11,36 | 14,14 | 24,36 |
| FLEURS dev, greedy | 17,17 | 21,23 | 35,66 |
| FLEURS dev + LM | 11,74 | 12,72 | 25,26 |
| YODAS test (vídeos retenidos), greedy | 15,95 | 25,94 | 24,22 |

- ONNX int8 (FLEURS uk): test 17,52 greedy y 11,16 con LM; dev 17,29 y 11,65 (con su propio alpha 0.4, beta 1).
- Idioma por intervención: 99,9 % correcto en FLEURS test. En clips YODAS empalmados en 2-3 piezas de hasta 60 s, la secuencia de etiquetas es exacta en el 95,7 % de las piezas (WER 23,0).
- Referencia de escala: speech-uk/w2v-bert-v6 (~600 M parámetros, autosupervisado en 4,5 M de horas) alcanza 8,03 / 6,15 (greedy / `lm-wiki/`) en FLEURS dev uk.
- Velocidad: factor de tiempo real 0,0014 en RTX 3090 (PyTorch); ONNX en 8 hilos de CPU 0,041 (fp32) y 0,039 (int8).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fp32 ocupa 438 MB en disco y el int8 125 MB; en GPU, la VRAM necesaria es inferior a 2 GB para audio de hasta un minuto, incluyendo activaciones.
- GPU recomendadas: RTX 3090 (factor de tiempo real 0,0014 en PyTorch), cualquier GPU NVIDIA con soporte CUDA para los kernels mamba-ssm; en CPU no requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~2 GB de VRAM; en CPU funciona con ONNX Runtime (8 hilos: RTF 0,041 fp32 y 0,039 int8).
- Opciones de despliegue: ONNX Runtime (script `transcribe.py` incluido), PyTorch con `attentive_mamba` y kernels mamba-ssm (CUDA), decodificación con KenLM mediante `flashctc==0.7.1` y `camel-kenlm`.
- Latencia y throughput: RTF 0,0014 en RTX 3090 (PyTorch); RTF 0,041 en CPU de 8 hilos con ONNX fp32 y 0,039 con int8. El scan interno es cuadrático en longitud, por lo que se recomienda procesar como máximo ~1 minuto de audio por llamada y trocear grabaciones más largas. Con int8, alimentar una intervención cada vez para obtener salidas reproducibles (las activaciones se cuantizan por lote).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | FLEURS dev uk (greedy / +LM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConMamba-uk (este modelo) | 107,5 M | uk, ru, en | 17,17 / 11,74 | Apache 2.0 | ONNX fp32/int8, safetensors |
| speech-uk/w2v-bert-v6 | ~600 M | uk (referencia) | 8,03 / 6,15 | Apache 2.0 (según model card citada) | Hugging Face |
| Otros modelos ASR multilingües de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

ConMamba-uk sacrifica precisión frente a w2v-bert-v6 (que es unas 5,6 veces más grande y se preentrena con 4,5 M de horas autosupervisadas) a cambio de un tamaño mucho menor, soporte de tres idiomas con code-switching y despliegue en CPU. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre YouTube con transcripciones seleccionadas automáticamente (YODAS vía tinyasr): el ruido en las etiquetas limita la precisión.
- El inglés es el idioma con menos datos (259 h de 1313 h) y presenta el peor WER (34,77 greedy en FLEURS test), por lo que su uso en producción en inglés es menos fiable que en ucraniano o ruso.
- El scan interno del grafo ONNX es cuadrático en longitud: no se recomiendan llamadas con más de ~1 minuto de audio; hay que trocear grabaciones largas.
- Con cuantización int8, las activaciones se cuantizan por lote, por lo que la salida puede variar según el batch; se recomienda procesar una intervención cada vez para resultados reproducibles.
- La decodificación con KenLM requiere descargar el modelo de lenguaje `lm-wiki/` de w2v-bert-v6 y ajustar alpha y beta según el dominio (los valores publicados se eligieron en FLEURS dev).
- Riesgo de alucinación en pasajes con ruido, música o habla solapada, propio de los modelos CTC entrenados con transcripciones automáticas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se entrenó con datos de YouTube cuyos términos de uso pueden imponer restricciones adicionales sobre el contenido generado.
- No se han publicado resultados de benchmarks en la información disponible más allá de los WER de FLEURS y YODAS declarados por el autor (marcados como no verificados en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehor/conmamba-uk
- Código de entrenamiento y receta completa: https://github.com/PositiveLoss/conmamba-ukrainian
- Modelo de referencia y LM: https://huggingface.co/speech-uk/w2v-bert-v6
- Dataset yodas-tinyasr-50h: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- Dataset yodas-tinyasr-650h: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-650h
- Dataset yodas-tinyasr-820h: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-820h
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
