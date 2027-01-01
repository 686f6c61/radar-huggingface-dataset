# yashimosh/sorani-asr-far3000

## Resumen

`yashimosh/sorani-asr-far3000` es un modelo de reconocimiento automático del habla (ASR) para kurdo sorani (kurdo central, código ISO `ckb`), publicado por el usuario `yashimosh`. Se trata de un ajuste fino del modelo Meta Omnilingual CTC 300M, orientado a transcripción de conversación, cine, noticias y audio con reverberación. El repositorio ocupa 1,3 GB y los pesos se distribuyen en `model.pt`, sin formatos alternativos como GGUF o safetensors.

El modelo resuelve un problema concreto: la escasez de sistemas ASR decentes para sorani, una lengua con pocos recursos y con transcripciones de calidad limitada. Según la model card, sobre 870 clips de evaluación no usados en entrenamiento obtiene 43,3 palabras erróneas por cada 100 (WER aproximado del 43,3 %), frente a 51,3 del modelo de referencia `RawaHazhar/sorani-asr`; el sistema completo que combina este modelo con un modelo de lenguaje de 5 gramos baja a 36,7.

Es relevante ahora porque demuestra que un ajuste fino sobre un backbone multilingüe de 300 M de parámetros puede superar a un modelo específico previo en sorani con datos limitados (116 horas), aunque con una licencia CC BY-SA 4.0 que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre backbone Meta Omnilingual ASR CTC 300M (arquitectura interna no detallada en la model card) |
| Parametros totales | 300 M (heredados del backbone Omnilingual CTC 300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (unico artefacto publicado: `model.pt` de 1,3 GB) |
| Idiomas soportados | kurdo sorani / kurdo central (`ckb`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `model.pt` (PyTorch), cargable con `omnilingual-asr` y la tarjeta `finetune/cards/sorani_far3000.yaml` |

## Arquitectura y entrenamiento

El modelo es un sistema CTC (Connectionist Temporal Classification) construido sobre Meta Omnilingual ASR en su variante CTC de 300 M de parámetros. La model card no detalla la arquitectura interna del backbone (tipo de encoder, profundidad, mecanismo de atención), por lo que ese dato queda como no disponible. La salida es texto sin puntuación y el decodificado se apoya opcionalmente en un modelo de lenguaje de 5 gramos externo (`RawaHazhar/sorani-asr`) para mejorar las tasas de error.

El entrenamiento usó 116 horas de audio transcrito manualmente: diálogo de cine de CORDI (82 h, CC BY-SA 4.0), el corpus Zainab Sorani Kurdish Speech Corpus (24 h, CC BY 4.0) y el split de entrenamiento de FLEURS `ckb_iq` (10 h, CC BY 4.0). Un 60 % de los clips fueron alterados con reverberación simulada, distancia y sonido real de sala (este último procedente de grabaciones privadas no publicadas). No se menciona uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en kurdo sorani (kurdo central).
- Reconocimiento robusto en condiciones degradadas: reverberación, distancia de micrófono y ruido de sala, gracias al 60 % de datos aumentados.
- Decodificado CTC con soporte opcional de modelo de lenguaje de 5 gramos para reducir errores.
- Evaluado específicamente en cinco dominios: conversación, sala, eco, noticias y cine.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso (es un modelo puramente ASR).
- No genera puntuación; las palabras extranjeras se transcriben en grafía kurda.

## Casos de uso

- Subtitulado de cine y series en sorani: el modelo fue entrenado con 82 h de diálogo de CORDI y es el que mejor rinde en el dominio de películas (62,3 palabras erróneas por 100, frente a 74,4 del modelo original).
- Transcripción de noticias y boletines informativos: es su mejor dominio (25,9 palabras erróneas por 100), adecuado para archivo y búsqueda de contenido audiovisual.
- Archivado de entrevistas y conversación grabada: con 34,7 errores por 100 en conversación, sirve como primera pasada que luego revisa un humano.
- Reconocimiento en condiciones de sala o micrófono lejano: el aumento con reverberación y sonido real de sala lo hace apropiado para grabaciones de reuniones o aulas.
- Integración en un pipeline híbrido con modelo de lenguaje: combinado con el 5-gram de `RawaHazhar/sorani-asr` y el sistema del repositorio `sorani-asr-bakeoff` baja el promedio a 36,7 errores por 100, útil para producción con revisión humana.
- Investigación en ASR de bajos recursos: base reproducible para comparar ajustes finos sobre Omnilingual en lenguas con pocos datos.

## Benchmarks y rendimiento

Evaluación sobre 870 clips no usados en entrenamiento. Métrica: palabras erróneas por cada 100 (menor es mejor). Los resultados del modelo usan el 5-gram de `RawaHazhar/sorani-asr`.

| Sistema | Conversación | Sala | Eco | Noticias | Cine | Promedio |
|---|---|---|---|---|---|---|
| Este modelo | 34,7 | 38,3 | 55,4 | 25,9 | 62,3 | 43,3 |
| RawaHazhar/sorani-asr (original) | 45,2 | 49,0 | 65,3 | 22,5 | 74,4 | 51,3 |
| Sistema completo | 32,6 | 33,8 | 43,6 | 17,1 | 56,6 | 36,7 |

Advertencia del autor: los clips de conversación, sala y eco provienen del mismo corpus y de los mismos transcriptores que parte de los datos de entrenamiento, por lo que esas cifras favorecen a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 1,3 GB en `model.pt`; en fp32 un modelo de 300 M ocupa unos 1,2 GB de pesos, más activaciones y buffers de audio (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también es viable en CPU para uso por lotes.
- Opciones de despliegue: `omnilingual-asr` con la tarjeta `finetune/cards/sorani_far3000.yaml`; no se publican pesos GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (promedio, errores/100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yashimosh/sorani-asr-far3000 | 300 M | no disponible | 43,3 (36,7 con sistema completo) | CC BY-SA 4.0 | Hugging Face |
| RawaHazhar/sorani-asr | no disponible | no disponible | 51,3 | no disponible | Hugging Face |
| Meta Omnilingual ASR CTC 300M (base) | 300 M | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparativas con otros modelos ASR para sorani en la información disponible.

## Limitaciones y advertencias

- Las métricas de conversación, sala y eco están sesgadas a favor del modelo por solapamiento de corpus y transcriptores con el entrenamiento.
- No genera puntuación; las palabras extranjeras aparecen en grafía kurda y los nombres propios fallan con frecuencia.
- Es texto generado por máquina: debe revisarse antes de publicar o actuar sobre él.
- Licencia CC BY-SA 4.0: obliga a atribuir las fuentes (CORDI, Zainab Sorani Kurdish Speech Corpus, FLEURS y el modelo base) y a compartir las obras derivadas bajo la misma licencia.
- Los derechos de las películas de CORDI pertenecen a terceros; el autor advierte de que debe comprobarse antes de cualquier uso comercial.
- Los datos de sonido de sala provienen de grabaciones privadas no publicadas, lo que limita la reproducibilidad completa del entrenamiento.
- Solo cubre kurdo sorani (`ckb`); no hay soporte para otros dialectos kurdos ni otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashimosh/sorani-asr-far3000
- Repositorio de código, resultados y pipeline: https://github.com/yashimosh/sorani-asr-bakeoff
- Modelo de referencia y 5-gram: https://huggingface.co/RawaHazhar/sorani-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
