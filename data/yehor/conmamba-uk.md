# Yehor/conmamba-uk

## Resumen

ConMamba-uk es un modelo de reconocimiento automático del habla (ASR) de 107 millones de parámetros desarrollado por el autor Yehor, especializado en ucraniano, ruso e inglés, con soporte explícito de code-switching entre los tres idiomas. Se distribuye como grafo ONNX con cuantización int8 y decodificación CTC, y está entrenado desde cero sobre 1313 horas de audio de YouTube procedente de los corpus YODAS (50 h, 650 h y 820 h).

Su particularidad técnica es la arquitectura "Attentive ConMamba": bloques Conformer en los que la auto-atención se sustituye por un mezclador Mamba bidireccional con atención local por canal (Mamba2 modificado, según Chien et al., Interspeech 2026), compartido entre ambas direcciones. El modelo escribe mayúsculas y puntuación e inserta etiquetas de idioma (`<uk>`, `<ru>`, `<en>`) al inicio de cada tramo lingüístico, lo que permite marcar cambios de idioma dentro de una misma grabación.

Es relevante porque demuestra que a escala de ~100M parámetros un mezclador de estado espacial compite con la atención completa de un Conformer (16,43 % WER greedy en FLEURS ucraniano frente a 16,52 %), con la ventaja de decodificar entradas muy largas (hasta 23 minutos en 12 GB de VRAM) y de ofrecer un modelo compacto de 44 MB en int8 para despliegue en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Attentive ConMamba (bloques Conformer con mezclador Mamba bidireccional + atención local por canal) |
| Parámetros totales | 107.474.620 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; entrenado con clips de hasta 30 s, decodifica entradas de hasta 23 minutos sin agotar memoria |
| Tipos de cuantización | fp32 y int8 (ONNX) |
| Idiomas soportados | ucraniano (uk), ruso (ru), inglés (en), con code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con cuantización int8), safetensors en el repositorio |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Attentive ConMamba, una variante de ConMamba (Jiang et al., ICASSP 2025) en la que el bloque Conformer sustituye su módulo de auto-atención por un mezclador Mamba. Sobre esa base se aplica el mezclador Attentive Mamba de Chien et al. (Interspeech 2026), que añade atención local por canal en lugar de la convolución causal de Mamba2 y se comparte entre las dos direcciones del modelo. La salida es CTC sobre un vocabulario de 1804 símbolos (40 ms por frame, blank = 0, con los ids 1801-1803 reservados para las etiquetas `<uk>`, `<ru>` y `<en>`). Las características log-mel se calculan dentro del propio grafo ONNX.

El entrenamiento se realizó desde cero sobre 1313 horas de habla de YouTube, combinando los conjuntos speech-uk/yodas-tinyasr-50h, 650h y 820h, con evaluación en google/fleurs. El autor indica una receta de dos etapas con el mismo tokenizador, etiquetas de idioma y forma de bloque que los modelos de comparación (Conformer y ConMamba con Mamba2 plano), todos evaluados en su último checkpoint (época 20). No se detalla en la información disponible el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Reconocimiento automático del habla en ucraniano, ruso e inglés con un único modelo.
- Detección y marcado de cambios de idioma (code-switching) mediante etiquetas `<uk>`, `<ru>`, `<en>` al inicio de cada tramo; precisión de idioma del 99,9 % en FLEURS test y secuencia de etiquetas exacta en el 96,5 % de los fragmentos empalmados de 2-3 idiomas.
- Salida con mayúsculas y puntuación.
- Decodificación CTC greedy o con modelo de lenguaje KenLM externo (lm-wiki de w2v-bert-v6, beam 64, alpha 0,4, beta 0).
- Procesamiento de audio de 16 kHz en formato float32 con longitudes variables por lote.
- Inferencia en CPU mediante ONNX Runtime (fp32 e int8) y en GPU con PyTorch.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de contenido de YouTube en ucraniano y ruso: el modelo está entrenado sobre 1313 h de habla de YouTube y maneja registros coloquiales y cambios de idioma frecuentes en vídeos reales, con salida puntuada y con mayúsculas lista para publicación.
- Subtitulado automático de vídeos con mezcla de idiomas: las etiquetas `<uk>`, `<ru>` y `<en>` permiten segmentar y asignar idioma a cada tramo, lo que simplifica la generación de pistas de subtítulos separadas por idioma.
- Atención al cliente y transcripción de llamadas en centros bilingües ucraniano-ruso: el modelo marca el cambio de idioma dentro de una misma conversación, útil para enrutar y analizar llamadas mixtas.
- Despliegue en dispositivos sin GPU: la versión int8 de 44 MB con ONNX Runtime alcanza un factor de tiempo real de 0,039 en 8 hilos de CPU, adecuada para transcripción embebida o en servidores sin acelerador.
- Procesado por lotes de archivos largos: al decodificar hasta 23 minutos en 12 GB de VRAM, sirve para transcribir grabaciones completas sin trocear manualmente, aunque el autor recomienda cortes de uno o dos minutos para maximizar la precisión.
- Generación de corpus etiquetados por idioma para entrenamiento de modelos posteriores: la salida con etiquetas de idioma y puntuación facilita la creación de datos de texto alineados con audio en los tres idiomas.
- Evaluación comparativa de arquitecturas de ASR: el repositorio incluye el código de entrenamiento y los modelos de referencia (Conformer, ConMamba con Mamba2) para reproducir la comparativa a escala de ~100M parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, reglas de puntuación de w2v-bert-v6: minúsculas, sin puntuación, ё = е, apóstrofos unificados; LM = lm-wiki de w2v-bert-v6, beam 64, alpha 0,4, beta 0):

| Conjunto | uk | ru | en |
|---|---:|---:|---:|
| FLEURS test, greedy | 16,43 | 21,87 | 33,95 |
| FLEURS test + LM | 10,81 | 13,43 | 22,60 |
| FLEURS dev, greedy | 17,28 | 20,37 | 34,68 |
| FLEURS dev + LM | 11,11 | 12,77 | 23,48 |
| YODAS test (vídeos reservados), greedy | 15,37 | 25,44 | 22,92 |
| ONNX int8 FLEURS uk test / dev | 16,85 / 17,38 greedy; 10,92 / 11,09 con LM | — | — |

Comparativa con otros codificadores entrenados de la misma forma sobre las mismas 1313 h (FLEURS test WER %, uk / ru / en; YODAS y test-cs greedy):

| Codificador | Params | Greedy | + LM | YODAS uk | test-cs | Velocidad de entrenamiento |
|---|---:|---|---|---:|---:|---:|
| Attentive ConMamba (este modelo) | 107M | 16,43 / 21,87 / 33,95 | 10,81 / 13,43 / 22,60 | 15,37 | 21,74 | 1586 s/s |
| Conformer | 103M | 16,52 / 22,00 / 34,02 | 10,45 / 12,72 / 22,72 | 14,70 | 21,89 | 1662 s/s |
| ConMamba, Mamba2 plano | 107M | 15,71 / 21,08 / 33,64 | 10,69 / 12,84 / 22,91 | 15,09 | 21,36 | 1803 s/s |
| Attentive ConMamba sin etiquetas | 107M | 16,47 / 21,40 / 34,27 | 10,84 / 13,02 / 23,02 | 15,42 | 32,17 | 1604 s/s |

Datos adicionales: el modelo hermano Yehor/conmamba-uk-37m obtiene 20,61 % greedy (12,43 % con LM) en FLEURS uk test. Como referencia de escala, speech-uk/w2v-bert-v6 (~600M parámetros, preentrenado auto-supervisado en 4,5M horas) alcanza 8,03 / 6,15 greedy / lm-wiki en FLEURS dev uk. En entradas largas, el WER ucraniano greedy pasa de 16,46 en clips individuales a 17,31 a 2 minutos y 17,67 entre 15 y 23 minutos.

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa unos 430 MB de pesos; la versión int8 ronda los 110 MB. El repositorio completo ocupa 2,0 GB por incluir varios formatos.
- GPU recomendadas: el autor reporta un factor de tiempo real de 0,0014 en una RTX 3090 con PyTorch. Decodifica 23 minutos de audio de una vez en 12 GB de VRAM; un Conformer de tamaño similar agota una GPU de 24 GB a partir de unos 7 minutos.
- GPU de consumo: cabe holgadamente en cualquier GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 3090); no se han publicado mediciones para GPUs por debajo de 12 GB.
- CPU: ONNX Runtime con 8 hilos alcanza un factor de tiempo real de 0,041 en fp32 y 0,039 en int8.
- Opciones de despliegue: ONNX Runtime (vía `transcribe.py` del repositorio), PyTorch, y decodificación con KenLM mediante flashctc 0.7.1 y camel-kenlm. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo CTC de ASR.
- Latencia y throughput: no se han publicado cifras de latencia absoluta ni de throughput en horas de audio por hora de cómputo.

## Comparativa con modelos similares

| Modelo | Params | Idiomas | FLEURS uk (greedy / LM) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Yehor/conmamba-uk | 107M | uk, ru, en | 16,43 / 10,81 | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| Yehor/conformer-uk | 103M | uk, ru, en | 16,52 / 10,45 | no disponible | Hugging Face |
| Yehor/conmamba-mamba2-uk | 107M | uk, ru, en | 15,71 / 10,69 | no disponible | Hugging Face |
| Yehor/conmamba-uk-37m | 37M | uk, ru, en | 20,61 / 12,43 | Apache 2.0 | Hugging Face (44 MB int8) |
| speech-uk/w2v-bert-v6 | ~600M | uk (principalmente) | 8,03 / 6,15 (dev) | no disponible | Hugging Face |

El modelo se sitúa en precisión entre el Conformer y el ConMamba con Mamba2 plano a igualdad de datos y receta, con la ventaja específica de manejar code-switching (21,74 frente a 32,17 de WER en test-cs sin etiquetas) y entradas muy largas en poca VRAM.

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente con habla de YouTube (YODAS) y FLEURS; no se han publicado análisis de sesgo por acento, género o variedad dialectal.
- Alucinación y errores: WER de 33,95 % en inglés greedy y 21,87 % en ruso, sustancialmente peor que en ucraniano; el inglés es el idioma más débil del modelo.
- Entradas largas: aunque decodifica hasta 23 minutos, el entrenamiento con clips de hasta 30 s provoca una pérdida de aproximadamente un punto de WER en piezas de 15-23 minutos; el autor recomienda trocear en segmentos de uno o dos minutos.
- Dependencia del LM: la mejora con KenLM es grande (de 16,43 % a 10,81 % en ucraniano), pero el LM procede de otro repositorio (w2v-bert-v6) y debe descargarse por separado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo de lenguaje KenLM externo y los datasets de entrenamiento tienen sus propias condiciones que deben verificarse.
- Caveat de producción: el modelo solo realiza ASR CTC; no incluye detección de actividad de voz, diarización ni puntuación de hablantes, por lo que un pipeline real necesita componentes adicionales.
- Precisión de las etiquetas de idioma: 96,5 % de secuencias exactas en fragmentos empalmados de 2-3 idiomas, lo que implica un 3,5 % de tramos con etiquetado incorrecto en audio con cambios frecuentes.
- Versión int8: pierde 0,42 puntos de WER en FLEURS uk test (16,85 frente a 16,43) a cambio de velocidad y tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehor/conmamba-uk
- Versión de 37M parámetros: https://huggingface.co/Yehor/conmamba-uk-37m
- Modelo Conformer de comparación: https://huggingface.co/Yehor/conformer-uk
- Modelo ConMamba con Mamba2 plano: https://huggingface.co/Yehor/conmamba-mamba2-uk
- Modelo de referencia y LM: https://huggingface.co/speech-uk/w2v-bert-v6
- Código, logs y receta de entrenamiento: https://github.com/PositiveLoss/conmamba-ukrainian
- Paper ConMamba (Jiang et al., ICASSP 2025): https://doi.org/10.1109/ICASSP49660.2025.10889391
- Paper Attentive Mamba (Chien et al., Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-1708
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
