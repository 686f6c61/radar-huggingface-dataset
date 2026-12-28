# Yehor/conmamba-uk-37m-radiofree-burn

## Resumen

ConMamba-uk-37M + radiofree for Burn es una conversión al framework Burn (Rust) del modelo de reconocimiento automático de voz (ASR) `Yehor/conmamba-uk-37m-radiofree`, versión 3, desarrollado por el usuario Yehor. El modelo original está orientado a la transcripción de audio en ucraniano, ruso e inglés, y su nombre ("radiofree") hace referencia a que parte de los datos de entrenamiento provienen de emisiones de RFE/RL (Radio Free Europe/Radio Liberty).

La conversión se ha realizado con la herramienta `conmamba-convert` 0.2.0 sobre burn-onnx 0.23.0-pre.4, partiendo del archivo ONNX cuantizado `model.int8w32.onnx` y generando pesos en formato Burnpack (float32, 148 MB). El resultado es un modelo de 37 millones de parámetros con arquitectura híbrida Conformer + Mamba (denominada ConMamba), salida CTC y tokenizador SentencePiece de 1.801 unidades más tres identificadores de idioma.

Su relevancia radica en ofrecer una alternativa ligera y ejecutable íntegramente en Rust para transcripción multilingüe (ucraniano, ruso, inglés) sin dependencias de Python, con un consumo de memoria considerablemente menor que su hermano de 107M (215 MB frente a 537 MB) y una velocidad aproximada 2,3 veces superior en CPU. La licencia es estrictamente de investigación privada, lo que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + Mamba (ConMamba), híbrida, con 6 capas Mamba-2 en forma chunked |
| Parametros totales | 37 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio a 16 kHz; marcos de salida de 40 ms) |
| Tipos de cuantizacion | int8w32 en el ONNX de origen; los pesos convertidos a Burnpack se almacenan en float32 |
| Idiomas soportados | ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | other / research-only (uso privado, solo investigacion) |
| Formato de pesos | Burnpack (`.bpk`, float32, 148 MB); origen ONNX int8w32 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida Conformer + Mamba denominada ConMamba, con 6 capas Mamba. La conversión a Burn reescribe el escaneo (scan) de Mamba a la forma chunked de Mamba-2, siguiendo las mismas transformaciones aplicadas a la versión de 107M. Otras reescrituras del grafo incluyen 50 operaciones `MatMulNBits` convertidas a `MatMul` sobre pesos des-cuantizados a float, 6 `SplitToSequence` dinámicos convertidos a `Split`, la longitud del `DFT`, 6 límites infinitos en `Clip` y 12 sesgos de convolución nulos.

La entrada del modelo es audio WAV en float32 a 16 kHz con longitudes (`wav_lengths`, int64); las características log-mel se calculan internamente. La salida son log-probabilidades (`log_probs`, batch × frames × 1804) con marcos de 40 ms y blank = 0, más las longitudes. El tokenizador es SentencePiece con 1.801 piezas, donde los identificadores 1801-1803 corresponden a `<uk>`, `<ru>` y `<en>`. Parte del audio de entrenamiento proviene de emisiones de RFE/RL, lo que motiva la licencia research-only. No se dispone de información detallada sobre volumen de datos de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) con salida CTC en ucraniano, ruso e inglés.
- Detección del idioma mediante los identificadores especiales del tokenizador (`<uk>`, `<ru>`, `<en>`).
- Procesamiento de audio a 16 kHz con marcos de 40 ms y blank = 0.
- Modelo ligero (37M) apto para ejecución en CPU.
- Ejecución nativa en Rust mediante el crate `conmamba` (v0.3 y posteriores) y el framework Burn.
- Diferenciación automática entre variantes (37M frente a 107M) a partir del archivo de pesos (`Variant::M37`).
- No dispone de tool calling, capacidades de agentes, visión ni audio además de ASR.

## Casos de uso

- Transcripción de informativos y emisiones de radio en ucraniano y ruso: el modelo está entrenado parcialmente con audio de RFE/RL, por lo que resulta adecuado para contenido radiofónico de esas regiones.
- Integración en aplicaciones Rust sin dependencias de Python: el crate `conmamba` carga el modelo con `ConMamba::from_file("conmamba.bpk", &device)` y expone una API nativa adecuada para servicios embebidos.
- Despliegue en dispositivos con recursos limitados: con 215 MB sin LM en CPU, cabe en entornos edge como Raspberry Pi o mini-PC para transcripción en tiempo real de clips cortos.
- Pipeline de subtitulado automático con KenLM: combinado con los modelos de lenguaje KenLM proporcionados por el modelo fuente (`lm/<lang>/`), el WER en ucraniano de Common Voice 10 baja de 12,54 % a 2,84 %, lo que mejora la calidad en tareas de subtitulado.
- Investigación en ASR multilingüe eslava: licencia research-only y soporte para ucraniano, ruso e inglés lo hacen adecuado para estudios académicos sobre transcripción de lenguas eslavas.
- Procesamiento por lotes de alto rendimiento en servidores x86: el modelo procesa 8 clips simultáneamente en CPU (backend flex de Burn) a aproximadamente 2,3 veces la velocidad del modelo de 107M, útil para transcripción masiva.
- Prototipado de conversión ONNX a Burn: sirve como referencia para validar el pipeline `conmamba-convert` frente a ONNX Runtime 1.32.0 (diferencia máxima absoluta de log-probabilidades de 2,8e-4).

## Benchmarks y rendimiento

WER % medido en `taras-bot` (clips completos sin VAD, puntuación con w2v-bert-v6, KenLM del modelo fuente, beam 256, alpha/beta del model card), comparado con el modelo de 107M en la misma configuración:

| | 37M greedy | 37M + LM | 107M + LM |
|---|---|---|---|
| YODAS test (uk) | 15,12 | 12,21 | 10,79 |
| Common Voice 10 test (uk) | 12,54 | 2,84 | 3,27 |

La comparación de log-probabilidades frente a ONNX Runtime 1.32.0 (con `accuracy_level` 0) sobre tres clips de Common Voice 10 y un clip de YODAS arroja una diferencia máxima absoluta de 2,8e-4, con argmax por marco idéntico en el 100 % de los marcos. Con `accuracy_level` 4 (cómputo int8), la diferencia frente a float puede alcanzar hasta 1,8.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el archivo Burnpack ocupa 148 MB y el modelo consume 215 MB en CPU sin LMs (frente a 537 MB del 107M).
- GPU recomendadas: no se especifican; el backend probado es flex CPU.
- Compatibilidad con GPU de consumo: no hay datos publicados, pero el tamaño (37M) sugiere que cabría en cualquier GPU doméstica; no obstante, no disponible confirmado.
- Opciones de despliegue: crate `conmamba` (Rust), framework Burn, backend flex de CPU; también disponible el ONNX original ejecutable con ONNX Runtime 1.32.0.
- Latencia y throughput: en CPU x86 con 8 clips simultáneos, aproximadamente 2,3 veces más rápido que el modelo de 107M; valor de throughput absoluto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER YODAS uk + LM) | Licencia | Formato |
|---|---|---|---|---|---|
| ConMamba-uk-37M radiofree (este) | 37M | no disponible | 12,21 % | research-only | Burnpack, ONNX |
| ConMamba-uk-107M long | ~107M | no disponible | 10,79 % | research-only | Burnpack, ONNX (variante no disponible) |
| Whisper de OpenAI | no disponible en la informacion | no disponible | no disponible | MIT (mayoría de modelos) | safetensors, GGUF, ONNX |
| w2v-bert-v6 (usado para puntuar) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

El modelo de 107M de la misma familia obtiene mejor WER en YODAS (10,79 % frente a 12,21 %) pero es más lento y consume más memoria; en Common Voice 10 con LM, el 37M incluso obtiene mejor resultado (2,84 % frente a 3,27 %), aunque la fuente advierte que esta cifra es optimista por el solapamiento con la Wikipedia del LM. No se ofrecen datos cuantitativos de Whisper u otros modelos comparables en la información disponible, así que la comparación con terceros queda como no disponible.

## Limitaciones y advertencias

- Licencia research-only: uso comercial prohibido, uso válido únicamente para investigación privada. Parte del audio de entrenamiento procede de emisiones de RFE/RL, lo que condiciona la licencia.
- Cobertura lingüística limitada: solo ucraniano, ruso e inglés; no se garantizan resultados fuera de estos idiomas.
- Riesgo de alucinación o errores de transcripción: el WER sin LM en YODAS uk es del 15,12 %, lo que supone un volumen apreciable de errores; se recomienda el uso con KenLM y beam 256.
- Cifras de Common Voice con LM optimistas: el LM de Wikipedia conoce muchas de las frases de ese corpus, por lo que el 2,84 % no debe extrapolarse a otros dominios.
- Rendimiento inferior al modelo de la misma familia de 107M en YODAS (12,21 % frente a 10,79 %), aunque mejor en velocidad y memoria.
- Diferencias numéricas por `accuracy_level`: el ONNX original solicita `accuracy_level` 4 (int8) y su salida puede diferir hasta 1,8 respecto a float; la conversión a Burn opera en float32.
- Sin datos sobre sesgos, idiomas más allá de los declarados, ni resultados en benchmarks estándar como MMLU o similares (son modelos de ASR).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; ecosistema de uso muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehor/conmamba-uk-37m-radiofree-burn
- Modelo base: https://huggingface.co/Yehor/conmamba-uk-37m-radiofree
- Commit del ONNX de origen: https://huggingface.co/Yehor/conmamba-uk-37m-radiofree/commit/c50dcd05f86e3163df27be620fcfd108a916785c
- Framework Burn: https://burn.dev
- Crate `conmamba`: https://github.com/RustedBytes/conmamba
- Proyecto `taras-bot`: https://github.com/RustedBytes/taras-bot
- Modelo relacionado (107M): https://huggingface.co/Yehor/conmamba-uk-107m-long-burn
