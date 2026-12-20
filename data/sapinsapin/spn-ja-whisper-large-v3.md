# sapinsapin/spn-ja-whisper-large-v3

## Resumen

`sapinsapin/spn-ja-whisper-large-v3` es un ajuste fino en japones del modelo de reconocimiento automatico del habla `openai/whisper-large-v3`, publicado por el usuario sapinsapin. El modelo resuelve la transcripcion de audio en japones y esta orientado a mejorar el rendimiento del Whisper original sobre audio de tipo Common Voice, manteniendo un comportamiento equivalente en otros dominios.

Se trata de un fine-tune completo de los 1.543 millones de parametros de Whisper large-v3 durante 3.946 pasos (unas 97 horas de audio vistas), seguido de una mezcla de pesos con el modelo original mediante WiSE-FT (0,75 x ajustado + 0,25 x original). El resultado se evalua con la tasa de error de caracteres (CER) en japones y muestra una mejora estadisticamente significativa en Common Voice 27 japones (12,62 % frente a 15,05 %), aunque no en FLEURS.

Es relevante como ejemplo de fine-tuning con evaluacion rigurosa y pre-registrada, con intervalos de confianza bootstrap y una regla de aprobacion definida antes de leer los resultados, algo poco habitual en modelos publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; probado en clips de hasta ~20 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3, pensada para transcripcion de audio a texto con ventanas de 30 segundos. El fine-tune fue completo (no LoRA ni adaptadores) durante 3.946 pasos, equivalentes a unas 97 horas de audio vistas, algo menos de una pasada completa sobre los datos. Tras el ajuste, se aplico WiSE-FT: mezcla lineal de los pesos ajustados y los originales con factor 0,75/0,25, elegida exclusivamente sobre conjuntos de desarrollo. La revision del modelo base utilizada fue `06f233fe06e710322aca913c1bc4249a0d71fce1`.

Los datos de entrenamiento proceden de Common Voice 27 japones (Mozilla, licencia CC0), porcion de entrenamiento filtrada de unas 96 horas y unos 3.200 hablantes, y de FLEURS ja_jp train (Google, CC-BY-4.0), que representa aproximadamente el 15 % de los lotes. Las etiquetas conservan la puntuacion de los corpus, por lo que el modelo genera puntuacion de forma similar a Whisper original. La decodificacion evaluada emplea el fallback de temperatura estandar de Whisper (temperaturas 0 a 1,0, umbral de ratio de compresion 1,35, umbral de log-probabilidad -1,0), 200 tokens nuevos y un limite de longitud de ceil(12 x segundos) + 10 tokens de texto.

## Capacidades

- Transcripcion de voz a texto en japones para clips cortos de habla leida (hasta ~20 segundos en las pruebas).
- Generacion de puntuacion heredada del corpus de entrenamiento, similar a Whisper original.
- Decodificacion con fallback de temperatura de Whisper para reducir repeticiones.
- Capacidad multilingue limitada: el modelo esta especializado en japones; no se documenta soporte para otros idiomas.
- No se ha entrenado ni verificado el comportamiento de timestamps.
- No se ha entrenado ni verificado la tarea de traduccion.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de audio de tipo Common Voice para investigacion en ASR japones: el modelo reduce la CER un 2,43 puntos absolutos frente a Whisper large-v3 en el split de test propio, por lo que es adecuado para experimentos que comparen sistemas sobre audio de lectura voluntaria.
- Evaluacion comparativa de sistemas ASR japoneses: sirve como linea base afinada con metricas publicadas e intervalos de confianza, util para calibrar mejoras en pipelines de investigacion.
- Subtitulado o transcripcion de audiolibros de dominio publico: la guarda out-of-domain sobre Kokoro audiobook speech muestra que no empeora (18,35 % frente a 20,49 % de CER), aunque el modelo no fue entrenado para ese dominio.
- Prototipado de asistentes de voz en japones: mediante `transformers` pipeline, se puede integrar en un flujo de captura de audio y transcripcion para aplicaciones de dictado o busqueda por voz.
- Normalizacion de transcripciones para analisis de corpus japoneses: la CER en kana mejora de 8,72 a 7,30, lo que resulta util en tareas donde la grafia kana importa.
- Investigacion sobre WiSE-FT en ASR: el modelo documenta el proceso de mezcla de pesos y los scripts de evaluacion, util como referencia metodologica para fine-tunes de Whisper.

## Benchmarks y rendimiento

Resultados publicados en la model card (CER en porcentaje, tras el mismo normalizador de texto japones; diferencia = candidato menos original, con intervalo bootstrap del 95 %):

| Conjunto | Clips | Whisper large-v3 | Este modelo | Diferencia [95 %] | Veredicto |
|---|---:|---:|---:|---|---|
| Common Voice 27 ja, split de test propio | 6.649 | 15,05 | 12,62 | -2,43 [-2,91, -1,96] | pasa |
| FLEURS ja_jp test | 650 | 4,48 | 4,10 | -0,39 [-0,86, +0,04] | falla (el intervalo incluye 0) |
| Kokoro audiobook speech (out-of-domain) | 4.000 | 20,49 | 18,35 | -2,13 [-2,53, -1,74] | guarda pasada (no peor) |

Notas: la decodificacion greedy simple produce una ganancia menor en Common Voice (-1,42 [-3,67, +1,26]). La CER en kana en Common Voice es de 8,72 para el original y 7,30 para este modelo. El split de test de Common Voice es propio, disjunto por hablante y frase, con mascara de exclusion registrada, por lo que las puntuaciones no son comparables con las de otras model cards.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 1.543 millones de parametros; en fp32 ocupa unos 6,2 GB de pesos. Con cuantizacion a fp16/bf16 se situaria alrededor de 3-4 GB, aunque no se han publicado datos especificos de cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs con al menos 8 GB de VRAM en fp16, pero no se documenta.
- Cabe en GPU de consumo: no confirmado; con 1.543 millones de parametros es plausible en GPUs de 8 GB o mas, pero el autor no lo indica.
- Opciones de despliegue: `transformers` pipeline (documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER Common Voice 27 ja (split propio) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| sapinsapin/spn-ja-whisper-large-v3 | 1.543 M | audio de 30 s (Whisper) | 12,62 | Apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | audio de 30 s (Whisper) | 15,05 | Apache-2.0 | Hugging Face |
| FLEURS ja_jp (referencia) | no disponible | no disponible | 4,10 (FLEURS) frente a 4,48 del original | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparativa directa documentada es contra el modelo base `openai/whisper-large-v3`.

## Limitaciones y advertencias

- Evaluado solo en clips de habla leida de hasta unos 20 segundos, sin timestamps. No se probo en audio largo, conversacional, de difusion o ruidoso.
- El comportamiento de timestamps y traduccion no fue entrenado ni verificado.
- La ganancia no es estadisticamente significativa en FLEURS: el intervalo de confianza incluye cero. El autor indica que la mejora parece especifica de audio de estilo Common Voice.
- El split de test de Common Voice es propio y no oficial, por lo que las metricas no son comparables con las de otras model cards.
- Parte de la ganancia en Common Voice puede deberse a aprender convenciones ortograficas del corpus (kanji frente a kana).
- El entrenamiento ha finalizado y no hay planes de una nueva ronda en japones.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre Common Voice y FLEURS, puede heredar sesgos de esos corpus (hablantes, acentos y dominios limitados).
- Riesgo de alucinacion: no se documenta de forma especifica; Whisper original es conocido por generar texto en silencios o ruido, y este modelo no lo aborda explicitamente.
- Licencia Apache-2.0, igual que el modelo base; no se indican restricciones adicionales para uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (CC0 y CC-BY-4.0) si se redistribuye el modelo.
- Uso en produccion: el modelo es experimental, con 24 descargas y 0 likes en el Hub; no hay evidencia de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sapinsapin/spn-ja-whisper-large-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de FLEURS: Conneau et al., "FLEURS: Few-shot Learning Evaluation of Universal Representations of Speech", 2022
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
