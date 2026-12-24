# xiaoli1234/whisper-cs-asr

## Resumen

Whisper-CS-ASR es un paquete de inferencia para reconocimiento automatico del habla (ASR) en escenarios de cambio de codigo chino-ingles, distribuido por el usuario xiaoli1234 en Hugging Face. Se basa en la arquitectura Whisper de OpenAI y se publica en formato CTranslate2 (CT2) para su carga directa en los runtimes locales CTranslate2 y faster-whisper, asi como en el cliente WhisperFlow.

El paquete esta pensado para conversaciones bilingues zh-en donde los hablantes alternan idiomas dentro de una misma frase, un caso mal cubierto por los modelos Whisper estandar. La unica variante publicada es `v5-turbo-fast`, con 4 capas de decodificador, cuantizacion `int8_float16` y un tamano de 781,1 MB. Segun la model card, reporta un MER_clean del 7,86 % y un Term Recall del 95,29 %.

Su relevancia actual reside en que ofrece un empaquetado ligero (menos de 1 GB) con requisitos de VRAM de 2,0 GB minimos y 4,0 GB recomendados, lo que permite desplegar ASR bilingue en GPU de consumo o entornos locales sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), exportado a CTranslate2; 4 capas de decodificador en la variante publicada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8_float16 (unica variante publicada) |
| Idiomas soportados | chino (zh) e ingles (en), con enfoque en code-switching zh-en |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (CT2), carpeta `models/v5-turbo-int8_fp16` con verificacion SHA256 mediante `manifest.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI, un transformer encoder-decoder orientado a transcripcion de audio. La distribucion publicada corresponde a una conversion a CTranslate2 con cuantizacion `int8_float16` y una configuracion reducida de 4 capas de decodificador, lo que explica el tamano de 781,1 MB y los requisitos de VRAM de 2,0 GB minimos y 4,0 GB recomendados. El repositorio incluye un `manifest.json` que el cliente WhisperFlow consulta para recomendar un nivel segun la VRAM disponible y descargar la carpeta CT2 correspondiente con verificacion SHA256.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa. Las etiquetas del repositorio indican el uso de faster-whisper y CTranslate2 como runtimes de destino.

## Capacidades

- Reconocimiento automatico del habla en chino, ingles y cambio de codigo zh-en dentro de una misma intervencion.
- Transcripcion de audio mediante `faster_whisper.WhisperModel` con `compute_type="int8_float16"` sobre CUDA.
- Ejecucion local en CTranslate2, sin dependencia de servicios en la nube.
- Integracion con el cliente WhisperFlow, que selecciona automaticamente el nivel segun la VRAM y verifica la integridad del paquete con SHA256.
- Soporte de espejos de descarga: `huggingface.co` y `hf-mirror.com`.
- Seleccion de idioma en la llamada de transcripcion (`language="zh"` en el ejemplo de la model card).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo, modo de razonamiento ni traduccion explicita.

## Casos de uso

- Transcripcion de reuniones bilingues zh-en: el modelo esta especializado en cambio de codigo, por lo que es adecuado para equipos donde los participantes alternan chino e ingles en la misma frase, con un consumo de VRAM de 2,0 a 4,0 GB.
- Subtitulado de contenido audiovisual mixto: generacion de subtitulos para videos donde aparecen terminos tecnicos en ingles dentro de discurso en chino, usando el pipeline `automatic-speech-recognition` de faster-whisper.
- Atencion al cliente en centros bilingues: transcripcion de llamadas de soporte con terminologia tecnica en ingles y conversacion en chino, donde el Term Recall reportado del 95,29 % favorece la fidelidad de nombres de producto y terminos clave.
- Despliegue en el borde o en estaciones de trabajo: al requerir solo 2,0 GB de VRAM minima y pesar 781,1 MB, puede ejecutarse en GPU de consumo para prototipos de ASR local sin conexion.
- Integracion en aplicaciones de escritorio mediante WhisperFlow: el cliente descarga el nivel recomendado segun la VRAM y verifica SHA256, lo que simplifica la distribucion a usuarios finales.
- Pipelines de analitica de audio en entornos con espejo de red: el soporte de `hf-mirror.com` permite descargar el paquete en redes donde el acceso a `huggingface.co` es limitado.
- Evaluacion comparativa de ASR code-switching: el paquete proporciona metricas declaradas (MER_clean 7,86 %, Term Recall 95,29 %) utiles como referencia en pruebas internas de transcripcion bilingue.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y corresponden a la variante `v5-turbo-fast`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech o Common Voice) en la informacion disponible.

| Metrica | Valor (v5-turbo-fast) |
|---|---|
| MER_clean | 7,86 % |
| Term Recall | 95,29 % |
| Tamano del paquete | 781,1 MB |
| Capas de decodificador | 4 |
| Cuantizacion | int8_float16 |
| VRAM minima / recomendada | 2,0 GB / 4,0 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,0 GB minimos y 4,0 GB recomendados segun la model card para la variante `v5-turbo-fast` con cuantizacion `int8_float16`.
- GPU recomendadas: no se especifican modelos concretos; la unica referencia es el uso de `device="cuda"` en el ejemplo de faster-whisper.
- GPU de consumo: con 2,0 a 4,0 GB de VRAM, el modelo cabe en GPU de consumo con al menos 4 GB de memoria, aunque la model card no nombra modelos concretos.
- Opciones de despliegue: CTranslate2 y faster-whisper (soporte documentado); cliente WhisperFlow con descarga automatica y verificacion SHA256. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa se limita a los datos declarados por el autor.

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-CS-ASR (v5-turbo-fast) | ASR code-switching zh-en en CT2 | no disponible | no disponible | MIT | Hugging Face, WhisperFlow, faster-whisper |
| Whisper estandar de OpenAI | ASR multilingue general | no disponible en la informacion | no disponible | MIT (segun distribucion original) | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se publica una variante (`v5-turbo-fast`), con 4 capas de decodificador; no hay niveles alternativos de mayor precision en el repositorio.
- Los idiomas declarados son unicamente zh y en; no se documenta soporte para castellano ni otros idiomas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- El autor es un usuario individual (xiaoli1234) y no se documenta el origen del dataset de entrenamiento, el proceso de ajuste ni la procedencia de las metricas MER_clean y Term Recall.
- Riesgo de alucinacion y sesgos: no documentados en la model card.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones documentadas, pero no se detallan condiciones adicionales sobre los datos de entrenamiento.
- Para produccion, la ausencia de datos sobre latencia, throughput, contexto de audio maximo y comportamiento en dominios ruidosos impide estimar prestaciones sin pruebas propias.
- La carga requiere respetar la estructura de carpetas (`models/v5-turbo-int8_fp16/`) y el tipo de computo `int8_float16`; no se documenta compatibilidad con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/xiaoli1234/whisper-cs-asr
- Espejo de Hugging Face: https://hf-mirror.com
- Modelo base de referencia (Whisper de OpenAI): no disponible en la informacion proporcionada
- CTranslate2: no disponible en la informacion proporcionada
- faster-whisper: no disponible en la informacion proporcionada
- WhisperFlow: no disponible en la informacion proporcionada
