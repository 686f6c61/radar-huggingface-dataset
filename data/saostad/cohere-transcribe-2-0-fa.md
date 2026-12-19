# saostad/cohere-transcribe-2.0-fa

## Resumen

`saostad/cohere-transcribe-2.0-fa` es un ajuste fino (fine-tune) para reconocimiento automático del habla (ASR) en persa/farsi del modelo `CohereLabs/cohere-transcribe-2.0`. Lo publica el usuario `saostad` y está orientado a transcripción de voz en persa con un modelo de aproximadamente 2.000 millones de parámetros, según indica la propia model card.

El modelo parte de una arquitectura FastConformer (encoder) + Transformer (decoder) bajo licencia Apache 2.0 y ha sido entrenado con unos 134,2 horas de voz persa transcrita por humanos, procedente de unos 3.900+ hablantes de dos datasets: `shekar-ai/Neyshekar` y `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean`. Mantiene el vocabulario original del modelo base, que ya incluye el token `<|fa|>` y un fallback de bytes UTF-8, por lo que no ha requerido redimensionar los embeddings.

Es relevante porque cubre un idioma con relativamente pocos modelos ASR abiertos de calidad y porque soporta dos modos de prompt (`language=None` con `<|unklang|>` y `language="fa"` con `<|fa|>`), lo que permite usar el chunking automático de audio largo que ofrece `transformers` de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Transformer (decoder) |
| Parametros totales | ~2B (según model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona clips <= 35s con etiqueta explícita y chunking para audio largo) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX y safetensors; no se detallan esquemas de cuantización) |
| Idiomas soportados | Persa/farsi (`fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en `CohereLabs/cohere-transcribe-2.0`, que combina un encoder FastConformer con un decoder Transformer, una arquitectura habitual en ASR moderno por su eficiencia en el procesamiento de audio. El ajuste fino se realizó sobre aproximadamente 134,2 horas de voz persa limpia y transcrita por humanos, repartidas entre unos 3.900+ hablantes de `shekar-ai/Neyshekar` (CC0-1.0, persa nativo formal e informal con particiones speaker-disjoint) y `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean` (Mozilla Common Voice v26.0 en persa, limpiado).

Una innovación práctica del ajuste es la compatibilidad total con el tokenizador original: no se redimensionaron embeddings y se aprovechan los tokens `<|fa|>` y `<|unklang|>` ya preasignados, además de un fallback de bytes UTF-8. El modelo se entrenó con ambos prompts (`language=None` y `language="fa"`), de modo que la inferencia estándar con `transformers` funciona sin configuraciones especiales, incluido el chunking automático para audio largo cuando se usa `language=None`. La model card menciona además un adaptador opcional para voz cantada en persa (voces aisladas), aunque la transcripción de habla es el modo por defecto.

## Capacidades

- Reconocimiento automático del habla en persa/farsi, con transcripción de audio a texto.
- Soporte de dos modos de prompt: detección automática de idioma (`language=None`, token `<|unklang|>`) y etiqueta explícita de persa (`language="fa"`).
- Chunking automático de audio largo en `transformers` cuando se usa `language=None`.
- Compatibilidad con el tokenizador original del modelo base, con fallback de bytes UTF-8 para caracteres no cubiertos.
- Transcripción de clips cortos (<= 35s) con etiqueta explícita de idioma.
- Adaptador opcional para transcripción de voz cantada en persa (voces aisladas), según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y llamadas en persa: el modelo puede convertir audio de hasta clips de 35s con etiqueta explícita, o audio más largo mediante el chunking automático de `transformers` con `language=None`, lo que lo hace adecuado para actas y notas de reuniones.
- Subtitulado y accesibilidad de contenido audiovisual en persa: al soportar audio largo con chunking, puede integrarse en pipelines de generación de subtítulos para vídeos y podcasts en farsi.
- Atención al cliente en persa: transcripción de grabaciones de call centers para análisis de calidad, búsqueda de texto en llamadas y generación de transcripciones para agentes humanos.
- Archivado y búsqueda de contenido oral: digitalización de entrevistas, archivos históricos o material educativo en persa para hacerlos buscables por texto.
- Evaluación de modelos ASR en persa: al publicar métricas de WER y CER sobre Neyshekar y Common Voice 26, sirve como referencia para comparar sistemas de reconocimiento de voz en farsi.
- Investigación lingüística y análisis de corpus orales: transcripción de grabaciones para estudios de dialectos, vocabulario o patrones de habla formal e informal en persa.
- Integración en aplicaciones de dictado o asistentes de voz en persa: el modelo puede servir como componente ASR en un pipeline local con `transformers`, siempre que se disponga de GPU para el modelo de ~2B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset / split | Prompt | Norm WER | Norm CER | Raw WER |
|---|---|---|---|---|
| Neyshekar (test, speaker-disjoint) | auto | 6,59 % | 2,00 % | 30,11 % |
| Neyshekar (test, speaker-disjoint) | fa | 6,57 % | 1,98 % | 30,09 % |
| Common Voice 26 Persian Clean (test) | auto | 15,17 % | 3,72 % | 18,35 % |
| Common Voice 26 Persian Clean (test) | fa | 15,17 % | 3,72 % | 18,39 % |

Advertencia de la model card sobre el resultado de Neyshekar: las particiones tienen hablantes distintos pero comparten frases; 1.372 de los 2.149 clips de test (64 %) leen una frase que otro hablante también lee en el split de entrenamiento. Como el modelo se entrenó sobre ese split, la puntuación puede ser ligeramente mejor que en frases nuevas; no se ha vuelto a medir sin esas frases.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de ~2B en safetensors, en FP16 el peso ronda los ~4 GB, más overhead de activaciones y audio; en cuantización de 8 bits o 4 bits sería menor, pero el repo no documenta esquemas de cuantización concretos.
- GPU recomendadas: la model card indica que el modelo de 2B requiere ejecución en GPU (no hay demo en navegador para esta variante); no se especifican modelos concretos de GPU.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; la model card solo señala que la demo en navegador corresponde a la variante Nano de 450M, no a este modelo de 2B.
- Opciones de despliegue: `transformers` (con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`), requiere `transformers` desde `main` o una versión que incluya `cohere_asr_v2` y Python 3.11+. El repo incluye pesos ONNX, lo que abre la puerta a despliegues con ONNX Runtime, aunque no se detallan recetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card menciona dos variantes relacionadas del mismo autor:

| Modelo | Parametros | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|
| `saostad/cohere-transcribe-2.0-fa` (este) | ~2B | ASR persa, requiere GPU | Apache 2.0 | Hugging Face |
| `saostad/cohere-transcribe-2.0-nano-fa` | ~450M | ASR persa, con demo en navegador | no disponible en la información | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0` (base) | no disponible en la información | ASR multilingüe (base) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; en ASR el riesgo típico es la generación de texto plausible en audio ruidoso o silencioso, pero no hay datos específicos para este modelo.
- Limitaciones de contexto o idioma: el modelo está ajustado únicamente para persa/farsi; no se garantiza su rendimiento en otros idiomas. Los clips con etiqueta explícita `language="fa"` están pensados para audio de hasta 35 segundos; para audio más largo debe usarse `language=None` con chunking.
- Tokenización: el tokenizador base convierte el medio espacio persa (ZWNJ) en espacio regular, por lo que el modelo escribe `می دهد` en lugar de `می‌دهد`; la model card recomienda restaurarlos tras la decodificación con la librería `shekar` (MIT).
- Evaluación: los resultados de Neyshekar pueden estar inflados por solapamiento de frases entre train y test (64 % de los clips de test comparten frase con el entrenamiento); no se han remedido sin ese solapamiento.
- Recuento de parámetros no verificado: la información de Hugging Face advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (`shekar-ai/Neyshekar` es CC0-1.0; Common Voice tiene sus propias condiciones).
- Producción: no hay datos de latencia, throughput ni cuantizaciones probadas; el modelo de 2B no tiene demo en navegador y requiere GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/cohere-transcribe-2.0-fa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano de 450M: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa
- Demo en navegador (solo Nano): https://huggingface.co/spaces/saostad/cohere-transcribe-2.0-nano-fa
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Common Voice 26 Persian Clean: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Librería `shekar` (restauración de medios espacios): https://pypi.org/project/shekar/
- Repositorio de `transformers`: https://github.com/huggingface/transformers
