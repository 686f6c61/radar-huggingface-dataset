# Yehor/conmamba-mamba2-uk

## Resumen

ConMamba-Mamba2-uk es un modelo de reconocimiento automático del habla (ASR) de 107 millones de parámetros desarrollado por Yehor, diseñado para transcribir audio en ucraniano, ruso e inglés, incluyendo cambios de idioma dentro de una misma locución (code-switching). Está construido con bloques ConMamba: bloques Conformer en los que la autoatención se sustituye por un mezclador Mamba2 bidireccional. Se entrenó desde cero sobre 1313 horas de audio de YouTube.

El modelo funciona con un cabezal CTC y emite etiquetas de idioma explícitas (`<uk>`, `<ru>`, `<en>`) al inicio de cada tramo de idioma, lo que permite detectar y marcar el code-switching. Escribe mayúsculas y puntuación, y puede combinarse con un modelo de lenguaje KenLM para reducir el WER. Es el control de Mamba2 puro frente a Attentive ConMamba (Yehor/conmamba-uk), con los mismos datos, tokenizador y receta de entrenamiento.

Su relevancia radica en que demuestra que un mezclador Mamba2 bidireccional en lugar de autoatención mantiene la precisión de un Conformer en ASR multilingüe con code-switching, mientras reduce el coste de entrenamiento y permite decodificar entradas muy largas (hasta 23 minutos en 12 GB de VRAM). Se distribuye en formato ONNX (fp32 e int8), lo que facilita su despliegue en CPU y GPU sin dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConMamba (Conformer con mezclador Mamba2 bidireccional en lugar de autoatención) |
| Parametros totales | 107.404.732 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); entrenado con clips de hasta 30 s, decodifica hasta ~23 min en 12 GB |
| Tipos de cuantizacion | fp32 y int8 (ONNX) |
| Idiomas soportados | ucraniano (uk), ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (safetensors en metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo emplea bloques ConMamba, una variante del bloque Conformer en la que la autoatención se reemplaza por un mezclador Mamba2 bidireccional con convolución depth-wise causal, compartido entre ambas direcciones. La arquitectura sigue la propuesta de Jiang et al. (ICASSP 2025). El cabezal es CTC con 1804 tokens: blank = 0, ids 1801-1803 corresponden a `<uk>`, `<ru>` y `<en>`. Las características log-mel se calculan dentro del grafo ONNX.

El entrenamiento se realizó desde cero sobre 1313 horas de audio de YouTube (datasets YODAS tinyasr de 50 h, 650 h y 820 h, más FLEURS), con una receta de dos etapas y el mismo tokenizador y etiquetas de idioma que los modelos hermanos Attentive ConMamba y Conformer. Los clips de entrenamiento tienen hasta 30 segundos. No se indica en la información disponible si se aplicó RLHF, DPO u otras técnicas de ajuste por preferencias.

## Capacidades

- Reconocimiento automático del habla en ucraniano, ruso e inglés con un único modelo.
- Detección y marcado de code-switching mediante etiquetas de idioma explícitas (`<uk>`, `<ru>`, `<en>`).
- Transcripción con mayúsculas y puntuación.
- Decodificación CTC greedy y con modelo de lenguaje KenLM (beam 64, alpha 0.3, beta 0).
- Procesamiento de audio de hasta ~23 minutos en una sola pasada en 12 GB de VRAM (aunque con pérdida de precisión en tramos largos).
- Inferencia en ONNX Runtime (fp32 e int8) en CPU y GPU.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de vídeos y podcasts en ucraniano y ruso: el modelo gestiona audio de YouTube con cambios de idioma frecuentes y marca automáticamente los tramos en cada lengua gracias a las etiquetas `<uk>`, `<ru>` y `<en>`, lo que facilita la segmentación posterior.
- Subtitulado multilingüe con detección de idioma: la precisión del 99,8 % en identificación de idioma por locución en FLEURS test permite generar subtítulos con la lengua correcta sin un clasificador externo.
- Atención al cliente en centros de contacto bilingües ucraniano-ruso: el modelo transcribe conversaciones con code-switching y puede combinarse con KenLM para reducir el WER de 21,08 % a 12,84 % en ruso, mejorando la calidad de las transcripciones para análisis posteriores.
- Despliegue en CPU para entornos sin GPU: la versión ONNX int8 alcanza un factor de tiempo real de 0,028 en 8 hilos de CPU, lo que permite transcripción en tiempo casi real en servidores modestos o dispositivos edge.
- Investigación en arquitecturas SSM para ASR: el modelo sirve como referencia reproducible para comparar mezcladores Mamba2 frente a autoatención en tareas de reconocimiento de voz, con código y receta completos en el repositorio del autor.
- Procesamiento de archivos de audio largos en GPU de gama media: con 12 GB de VRAM puede decodificar hasta 23 minutos de audio en una pasada, útil para archivos de reuniones o clases sin segmentación previa (aunque se recomienda cortar en tramos de 1-2 minutos para máxima precisión).
- Integración en pipelines de datos para entrenamiento de modelos de voz: la salida incluye log-probs y longitudes, lo que permite reutilizar el modelo como extractor de características o para alineamiento forzado en la preparación de datasets.

## Benchmarks y rendimiento

Resultados declarados por el autor en FLEURS (WER %, reglas de puntuación de w2v-bert-v6, con y sin KenLM `lm-wiki`, beam 64, alpha 0.3, beta 0):

| Conjunto | uk | ru | en |
|---|---:|---:|---:|
| FLEURS test, greedy | 15,71 | 21,08 | 33,64 |
| FLEURS test + LM | 10,69 | 12,84 | 22,91 |
| FLEURS dev, greedy | 17,91 | 19,69 | 34,61 |
| FLEURS dev + LM | 11,12 | 11,43 | 23,50 |
| YODAS test (vídeos held-out), greedy | 15,09 | 24,85 | 22,15 |

Comparativa con los otros dos encoders entrenados con la misma receta (FLEURS test, WER % uk / ru / en):

| Encoder | Params | Greedy | + LM | YODAS uk | test-cs | Velocidad de entrenamiento (s audio/s) |
|---|---:|---|---|---:|---:|---:|
| ConMamba, Mamba2 (este modelo) | 107M | 15,71 / 21,08 / 33,64 | 10,69 / 12,84 / 22,91 | 15,09 | 21,36 | 1803 |
| Attentive ConMamba | 107M | 16,43 / 21,87 / 33,95 | 10,81 / 13,43 / 22,60 | 15,37 | 21,74 | 1586 |
| Conformer | 103M | 16,52 / 22,00 / 34,02 | 10,45 / 12,72 / 22,72 | 14,70 | 21,89 | 1662 |

Otros datos declarados: ONNX int8 en FLEURS uk obtiene 16,14 greedy en test y 17,89 en dev; con LM ajustado (alpha 0.4, beta 0) alcanza 10,70 en test y 11,30 en dev. Precisión de identificación de idioma: 99,8 % en FLEURS test; en clips YODAS empalmados en 2-3 piezas de idioma de hasta 60 s, la secuencia de etiquetas es exacta en el 96,5 % de las piezas (WER 21,4). Velocidad: factor de tiempo real 0,0013 en RTX 3090 (PyTorch, un clip a la vez); ONNX en 8 hilos de CPU 0,030 (fp32) y 0,028 (int8). Entrada larga (clips consecutivos unidos, greedy, ucraniano): decodifica 23 minutos en 12 GB, con WER de 15,72 en clips individuales, 16,56 a 2 minutos y 16,87 a 15-23 minutos (YODAS: 15,09, 15,74 y 15,95).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 107M parámetros; en fp32 ocupa aproximadamente 430 MB de pesos y en int8 unos 110 MB. El tamaño del repositorio es de 1,0 GB. Para entradas largas, el autor indica que decodifica 23 minutos en 12 GB de VRAM.
- GPU recomendadas: RTX 3090 (factor de tiempo real 0,0013 en PyTorch, un clip a la vez). Cualquier GPU con al menos 2-4 GB de VRAM es suficiente para clips cortos; para audio de varios minutos se recomienda 12 GB o más.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) para clips de hasta un minuto; para entradas muy largas se necesita una GPU con 12 GB o más.
- Opciones de despliegue: ONNX Runtime (fp32 e int8), con el script `transcribe.py` incluido en el repositorio; opcionalmente con KenLM mediante `flashctc==0.7.1` y `camel-kenlm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR.
- Latencia y throughput: factor de tiempo real 0,0013 en RTX 3090 (PyTorch); 0,030 (fp32) y 0,028 (int8) en CPU con 8 hilos. El escaneo dentro del grafo ONNX es cuadrático en longitud, por lo que se recomienda un máximo de ~1 minuto de audio por llamada. Con int8, alimentar una locución a la vez para salida reproducible (las activaciones se cuantizan por batch).

## Comparativa con modelos similares

| Modelo | Params | Idiomas | FLEURS test uk (greedy / +LM) | Licencia | Formato |
|---|---:|---|---|---|---|
| ConMamba-Mamba2-uk (este) | 107M | uk, ru, en | 15,71 / 10,69 | Apache 2.0 | ONNX |
| Attentive ConMamba (Yehor/conmamba-uk) | 107M | uk, ru, en | 16,43 / 10,81 | Apache 2.0 | ONNX |
| Conformer (Yehor/conformer-uk) | 103M | uk, ru, en | 16,52 / 10,45 | Apache 2.0 | ONNX |

Los tres modelos comparten datos de entrenamiento (1313 h), tokenizador, etiquetas de idioma y receta de dos etapas. Con LM, los tres están dentro de 0,4 puntos en ucraniano e inglés; en ruso, este modelo es 0,59 puntos mejor que Attentive ConMamba y está a la par del Conformer. Sin LM, este modelo es el más preciso en ucraniano y ruso, con diferencias estadísticamente significativas según el bootstrap pareado del autor. En velocidad de entrenamiento, este modelo es el más rápido (1803 s de audio por segundo frente a 1586 y 1662). En entradas largas, este modelo decodifica 23 minutos en 12 GB, mientras que el Conformer agota una GPU de 24 GB a partir de ~7 minutos. No se dispone de datos de comparación con modelos ASR externos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento con audio de YouTube puede introducir sesgos de dominio (registro informal, acentos y temáticas propias de la plataforma).
- Riesgo de alucinación: al ser un modelo CTC, no genera texto libre, pero puede producir transcripciones erróneas en audio ruidoso o con acentos no representados; el WER en inglés es notablemente alto (33,64 % greedy en FLEURS test).
- Limitaciones de contexto o idioma: entrenado con clips de hasta 30 s; en entradas largas pierde aproximadamente un punto de WER (15,72 en clips individuales frente a 16,87 a 15-23 minutos). El escaneo ONNX es cuadrático en longitud, por lo que se recomienda cortar en tramos de 1-2 minutos. Solo cubre ucraniano, ruso e inglés; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: con int8, alimentar una locución a la vez para salida reproducible; el modelo con LM requiere descargar el KenLM de w2v-bert-v6 y ajustar alpha/beta (los valores de la tarjeta están elegidos en FLEURS dev y pueden no ser óptimos para otros dominios). Los resultados son de una única ejecución de entrenamiento; los intervalos de bootstrap cubren el conjunto de test, no la variabilidad entre ejecuciones. En FLEURS dev uk este modelo es el más débil de los tres (17,91 frente a 17,28 y 16,97).

## Enlaces

- Hugging Face: https://huggingface.co/Yehor/conmamba-mamba2-uk
- Modelo hermano Attentive ConMamba: https://huggingface.co/Yehor/conmamba-uk
- Modelo hermano Conformer: https://huggingface.co/Yehor/conformer-uk
- Modelo de lenguaje KenLM y reglas de puntuación: https://huggingface.co/speech-uk/w2v-bert-v6
- Código de entrenamiento, logs y receta: https://github.com/PositiveLoss/conmamba-ukrainian
- Paper ConMamba (Jiang et al., ICASSP 2025): https://doi.org/10.1109/ICASSP49660.2025.10889391
