# TujiaNLP/tujia-ctc-v0.6

## Resumen

tujia-ctc v0.6 es un sistema de reconocimiento automático del habla (ASR) a nivel de sílaba para la lengua tujia (código ISO `tji`), una lengua sinítico-tibetana en peligro de extinción hablada principalmente en la provincia de Hunan (China). Lo desarrolla el grupo TujiaNLP y su particularidad es que no transcribe texto ortográfico, sino secuencias de etiquetas silábicas con marca tonal en notación IPA (por ejemplo `la35`, `tsʰi53`, `ɕie35`), lo que lo convierte en una herramienta de documentación lingüística más que en un transcriptor convencional.

La arquitectura combina un codificador wav2vec2-XLSR-53 ya ajustado (`facebook/wav2vec2-xlsr-53-espeak-cv-ft`, variante interna v03f) con una cabeza propia ligera: LayerNorm, dos capas BiLSTM de 256 unidades y dos cabezales paralelos, uno de 932 clases silábicas sin tono y otro de 4 clases tonales (21, 35, 53, 55). Solo la cabeza es entrenable en este repositorio (~4,69 M parámetros, 18 MB); el codificador se distribuye aparte (~1,26 GB).

Es relevante porque aborda un escenario de recursos muy bajos (16,5 horas de audio, 16.278 clips) con un diseño explícito para tonos léxicos, un aspecto que los ASR estándar basados en caracteres no capturan bien en lenguas tonales. La versión 0.6 corrige el recorte del audio de entrenamiento (silencio de al menos 200 ms en ambos extremos, exclusión de segmentos cantados) y fija un sesgo de blank por defecto de 1,5 orientado a reducir delecciones durante la revisión manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-XLSR-53 (codificador ajustado v03f) + LayerNorm + 2x BiLSTM(256) + cabeza silabica (932 clases + blank) + cabeza tonal (4 clases) |
| Parametros totales | ~4,69 M entrenables en la cabeza (el codificador se distribuye por separado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; frames a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | tujia (`tji`) |
| Licencia | research-use-only (el codigo se libera bajo MIT; los pesos, solo para investigacion) |
| Formato de pesos | `.pt` (PyTorch) para la cabeza; codificador en formato Hugging Face (`config.json` + pesos) |

## Arquitectura y entrenamiento

El modelo parte de un codificador wav2vec2-XLSR-53 ya ajustado a fonética (espeak) y le superpone una cabeza ligera entrenable: LayerNorm, dos capas BiLSTM bidireccionales de 256 unidades y dos cabezales que operan a 50 Hz. El cabezal silábico es una CTC de 932 etiquetas sin tono más blank; el cabezal tonal clasifica cada frame en `{none, 55, 35, 21, 53}`. La combinación se hace a nivel de frame: se toma el argmax tonal en el frame donde la probabilidad de la sílaba principal alcanza su pico, de modo que la secuencia de sílabas y la de tonos permanecen alineadas aunque los dos cabezales discrepen en longitud. La decodificación es CTC voraz, sin modelo de lenguaje ni rescoring con léxico o n-gramas.

Los datos de entrenamiento son 16.278 clips (16,5 horas) recortados con al menos 200 ms de silencio en ambos extremos y sin segmentos cantados; el muestreo balanceado expande a 28.892 filas. La versión publicada corresponde a la época 20 y reutiliza el mismo codificador que v0.4 y v0.3. No se documenta en la información disponible el uso de RLHF, DPO ni datos sintéticos; el ajuste es supervisado sobre transcripciones silábicas con tono. La innovación destacable es el esquema de dos cabezales con alineamiento por pico y el sesgo de blank configurable (por defecto 1,5) para controlar la tendencia de CTC a emitir blank en habla rápida o de baja energía.

## Capacidades

- Reconocimiento de habla a nivel de sílaba con marca tonal en notación IPA, con marcas de tiempo por sílaba y columna de probabilidad.
- Salida estructurada en JSON (`--json`) y selección de formato de impresión (`--format ipa|ye`).
- Decodificación de un tramo concreto del audio mediante `--start` y `--duration`.
- Entrada de audio a 16 kHz mono WAV; remuestreo automático con torchaudio para otras frecuencias y mezcla a mono para multicanal.
- Ajuste del sesgo de blank en inferencia (`--blank-bias`) para priorizar cobertura o fidelidad al decodificado CTC crudo.
- No soporta tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento; es un ASR puro.
- Multilingüe: no; únicamente tujia.

## Casos de uso

- Documentación lingüística de campo: el modelo devuelve sílabas con tono y marcas de tiempo, lo que permite a lingüistas alinear la transcripción con el audio y revisar manualmente las regiones de baja confianza usando la columna `prob`.
- Archivado y anotación de corpus en peligro: con 16,5 horas de entrenamiento y una cabeza de 18 MB, se puede desplegar en portátiles de campo sin GPU dedicada para preanotar grabaciones y acelerar la transcripción posterior.
- Revisión y corrección asistida: el sesgo de blank por defecto (1,5) reduce delecciones (1,01 % frente a 1,33 % con sesgo 0), lo que encaja con flujos de prueba de lectura donde perder sílabas es más costoso que insertar alguna.
- Análisis tonal comparado: la separación entre cabeza silábica y cabeza tonal permite extraer la secuencia de tonos de forma independiente para estudios de tonogénesis o variación dialectal entre áreas de encuesta.
- Extracción de inventario y frecuencia silábica: al emitir etiquetas de un inventario cerrado de 932 sílabas, se pueden agregar estadísticas de uso silábico sobre corpus nuevos con un etiquetado consistente.
- Integración en pipelines de anotación con `tujia-asr`: el paquete complementario añade opciones de rescoring que este checkpoint no incluye, útil cuando se necesita una segunda pasada con léxico sobre la salida CTC voraz.
- Enseñanza y revitalización: generación de material con transcripción silábica y tonal para cursos de tujia, siempre con revisión humana dada la tasa de error silábico (~20 % SER).

## Benchmarks y rendimiento

| Metrica | v0.4 | v0.6 |
|---|---|---|
| SER silabico en test, bias 1.5 | no disponible | 0,2013 (delecciones 1,01 %) |
| SER silabico en test, bias 0 | 0,2132 (sin padding) | 0,1962 (delecciones 1,33 %) |
| SER silabico en test, sin padding | 0,2132 | 0,2174 (delecciones 1,93 %) |
| Epoca publicada | 34 | 20 |
| Padding de inferencia | ninguno | 200 ms a cada lado |

El conjunto de test es el mismo de 840 clips usado en v0.4. La comparación entre versiones es direccional porque v0.4 se midió sin padding. El split es por elemento léxico, no por hablante: todos los hablantes de test aparecen también en entrenamiento, por lo que no es una métrica con hablantes retenidos y el rendimiento real será peor que 0,20. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre corpus externos) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el codificador ocupa ~1,26 GB en punto flotante; la cabeza suma 18 MB. La inferencia completa cabe holgadamente en 2-3 GB de VRAM, y probablemente en CPU para clips cortos.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 4 GB (GTX 1650, RTX 3050, T4) es suficiente. A100/H100 no aportan ventaja relevante por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio incluye `infer.py` como script de inferencia autónomo sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El codificador se descarga con `fetch_encoder.sh` desde Hugging Face o el espejo de ModelScope.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| tujia-ctc v0.6 | ASR CTC con dos cabezales (silaba + tono) | ~4,69 M en cabeza + codificador XLSR-53 | no disponible | research-use-only (codigo MIT) | Especifico para tujia, salida IPA con tono |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | ASR/fonetica multilingue | ~315 M | no disponible | Apache-2.0 | Base del codificador; no produce silabas ni tonos de tujia |
| Whisper (large-v3) | ASR seq2seq multilingue | ~1,55 B | 30 s de audio | MIT (pesos) | No cubre tujia de forma fiable y no emite tonos lexicos |
| MMS (Massively Multilingual Speech) | ASR multilingue | ~1 B (variantes) | no disponible | CC-BY-NC 4.0 | Cobertura amplia de lenguas, pero sin inventario silabico tonal para tujia |

La comparación es aproximada: no se dispone de métricas de tujia para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Hablantes vistos: el split de test es por elemento léxico y todos los hablantes de test aparecen en entrenamiento; la puntuación con hablantes retenidos no está disponible y será peor que 0,20 SER.
- Delecciones en habla rápida o de baja energía: el modelo sigue infragenerando en regiones de poca energía; conviene revisar la columna `prob` y el recuento de sílabas.
- Inventario unificado: la tabla de sílabas fusiona variantes de notación entre áreas de encuesta; las sílabas dialectales raras fuera de las 932 etiquetas no se pueden emitir y aparecen como la etiqueta más cercana o como delección.
- Sin modelo de lenguaje: la salida es CTC voraz sin rescoring con léxico ni n-gramas; el paquete `tujia-asr` añade opciones que este checkpoint no incluye.
- Licencia restrictiva: los pesos son research-use-only; el uso comercial requiere permiso expreso del autor. Solo el código se libera bajo MIT.
- Dependencia externa: el codificador no está incluido en el repositorio y debe descargarse aparte (~1,26 GB); en China continental Hugging Face suele requerir proxy o el espejo de ModelScope.
- Padding obligatorio: `infer.py` añade 200 ms de silencio a cada lado; añadir silencio adicional degrada la alineación temporal y los resultados.
- Riesgo de alucinación: como todo ASR, puede producir secuencias plausibles en audio ruidoso o fuera de dominio; la validación humana es necesaria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TujiaNLP/tujia-ctc-v0.6
- Codificador: https://huggingface.co/TujiaNLP/tujia-xlsr53-v03f
- Codificador en ModelScope (espejo): https://modelscope.cn/models/TujiaNLP/tujia-xlsr53-v03f
- Codificador base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Espejo de Hugging Face: https://hf-mirror.com
- Paquete complementario `tujia-asr`: no disponible (referenciado en la model card sin URL)
- Paper, blog o demo: no disponibles en la información proporcionada
