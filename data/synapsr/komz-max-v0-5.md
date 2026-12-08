# Synapsr/komz-max-v0.5

## Resumen

Komz Max v0.5 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón y francés, desarrollado por Synapsr dentro de la familia Komz. Se presenta como el modelo insignia de máxima precisión para bretón, cubriendo los cuatro dialectos de la lengua, incluido el gwenedeg (vannetais), y funcionando también como modelo bilingüe bretón/francés. Está pensado como sustituto directo en pipelines de `faster-whisper` y CTranslate2.

El modelo parte de una arquitectura Whisper large-v3-turbo afinada y convertida a CTranslate2, con un peso de repositorio de 2,4 GB y variantes FP16 (1,62 GB) e INT8 (819 MB). Su relevancia radica en que el bretón es una lengua de recursos limitados con escasa cobertura en los sistemas ASR comerciales, y este modelo declara mejoras sustanciales frente a alternativas genéricas y frente a su propia versión anterior (v0.4).

La versión v0.5 se publica como reemplazo directo de la v0.4, con mejoras declaradas de hasta 20 puntos de WER en dialectos como el gwenedeg y de casi 7 puntos en conjuntos de validación rurales, manteniendo compatibilidad con el ecosistema faster-whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipo Whisper, 30 s por segmento) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | Bretón (br, cuatro dialectos incluido gwenedeg) y francés (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper); repo de 2,4 GB |

## Arquitectura y entrenamiento

El modelo se basa en Whisper large-v3-turbo, un transformer encoder-decoder para ASR, afinado sobre datos específicos de bretón y convertido a CTranslate2 para su uso con faster-whisper. La model card indica que el ajuste se realizó sobre manifiestos de entrenamiento Komz verificados con solapamiento cero de hablante, episodio, audio y texto (0/0), lo que sugiere un control estricto de filtrado de datos para evitar contaminación entre entrenamiento y evaluación.

El entrenamiento cubre los cuatro dialectos del bretón, con atención especial al gwenedeg (vannetais), y datos bilingües bretón/francés. La model card menciona que los conjuntos de evaluación incluyen fuentes como BSDB/CRBC (archivos dialectales rurales), Lingua Libre, radios bretonas y Mozilla Common Voice 22.0. No se especifican el número total de tokens de audio ni la composición exacta del dataset de entrenamiento. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un modelo ASR. Una innovación destacable es el uso de `initial_prompt` (por ejemplo, `"Gwenedeg"`) para mejorar la transcripción dialectal, con reducción de WER de 13,28 % a 12,50 % en el conjunto ciego de gwenedeg, y la ausencia declarada de bucles de repetición en los conjuntos de prueba expertos.

## Capacidades

- Transcripción de voz a texto en bretón (todos los dialectos, incluido gwenedeg) y francés.
- Reconocimiento bilingüe bretón/francés en el mismo pipeline.
- Soporte de decodificación con beam search (beam=5 en las métricas principales) y `without_timestamps=True`.
- Uso de `initial_prompt` para condicionar el dialecto o el dominio.
- Compatibilidad nativa con faster-whisper y CTranslate2.
- Ejecución en FP16 e INT8 con degradación mínima declarada (por ejemplo, 14,09 % a 14,42 % WER en el conjunto experto).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de archivos de radio bretona: el modelo está evaluado sobre conjuntos de radio (Selaou-Expert-Clean y Selaou-Gold) con WER en torno al 14 %, lo que lo hace adecuado para digitalizar y buscar contenido de emisoras en bretón.
- Subtitulado de vídeo y audio en bretón: con soporte de faster-whisper y salida de segmentos, puede integrarse en pipelines de generación de subtítulos para contenido audiovisual en lengua bretona.
- Documentación de patrimonio oral: los buenos resultados en archivos dialectales rurales (BSDB/CRBC) lo hacen útil para transcribir entrevistas y grabaciones etnográficas en dialectos minoritarios.
- Asistentes de voz bilingües bretón/francés: al cubrir ambos idiomas, puede alimentar interfaces de voz para servicios públicos o locales en Bretaña.
- Investigación lingüística y dialectología: la mejora específica en gwenedeg con `initial_prompt` permite estudios comparativos de dialectos y análisis fonético a partir de transcripciones.
- Despliegue en entornos con recursos limitados: la variante INT8 (819 MB) permite ejecutar el modelo en CPU o GPU de gama baja con una pérdida de precisión declarada muy pequeña.
- Accesibilidad: transcripción automática de reuniones o clases en bretón para personas con dificultades auditivas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | FP16, beam=5 | INT8, beam=5 |
|---|---|---|---|
| Selaou-Expert-Clean Breton Radio (365 s) | WER / CER | 14,09 % / 7,58 % | 14,42 % / 7,76 % |
| Selaou-Gold v1 Breton Radio (410 s) | WER / CER | 14,11 % / 7,54 % | 14,42 % / 7,72 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s, prompt=Gwenedeg) | WER / CER | 12,50 % / 4,42 % | 12,62 % / 4,50 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 s, sin prompt) | WER / CER | 13,28 % / 4,64 % | no disponible |
| Public Gold Breton Dev (2.725 s) | WER / CER | 37,40 % / 20,09 % | 37,48 % / 20,23 % |
| Mozilla Common Voice 22.0 Breton (2.865 s) | WER / CER | 5,55 % / 1,34 % | 5,37 % / no disponible |
| French Radio 20 Blind Bilingual (20 s) | WER / CER | 11,28 % / 5,32 % | 11,47 % / 5,29 % |

Comparativas declaradas por el autor: en el conjunto Public Gold de 600 segmentos, Komz Max v0.5 obtiene 39,15 % WER frente a 46,03 % de Komz Max v0.4 y 52,21 % de Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton. En el conjunto ciego de gwenedeg, la mejora frente a v0.4 es de 20,27 puntos de WER (12,50 % frente a 32,77 %).

## Requisitos de hardware

- VRAM estimada: la variante FP16 (1,62 GB) requiere aproximadamente 2-3 GB de VRAM en inferencia; la variante INT8 (819 MB) puede ejecutarse con menos de 1 GB en GPU o en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM; también en CPU mediante CTranslate2.
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER declarado (Public Gold 600 segs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.5 | no disponible (Whisper large-v3-turbo) | 30 s por segmento | 39,15 % | MIT | Hugging Face |
| Komz Max v0.4 | no disponible | 30 s por segmento | 46,03 % | MIT (según repo base) | Hugging Face |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | no disponible (Whisper large-v3-turbo) | 30 s por segmento | 52,21 % | no disponible | Hugging Face |

Los datos comparativos proceden de la model card del autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en el conjunto Public Gold (37,40 % WER) es notablemente peor que en radio o Common Voice, lo que indica sensibilidad a la variabilidad dialectal y a la calidad del audio.
- El modelo está limitado a bretón y francés; no cubre otras lenguas.
- La evaluación en francés se basa en un conjunto muy pequeño (20 segmentos), por lo que las cifras para francés son poco robustas.
- El uso de `initial_prompt` mejora el gwenedeg, pero requiere configuración manual; sin prompt el WER sube.
- Riesgo de alucinación y bucles de repetición inherente a los modelos Whisper, aunque el autor declara cero bucles en los conjuntos expertos.
- Licencia MIT, lo que permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes (no documentadas en detalle).
- No se documentan sesgos específicos; al ser un modelo de lengua minoritaria, puede presentar sesgos hacia los dialectos y hablantes mejor representados en los datos.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-max-v0.5
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Modelo base: https://huggingface.co/Synapsr/komz-max-v0.4
- Modelo comparado (Bretagne): https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
- Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
