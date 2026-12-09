# olaverse/YellowMIST-Glide-1.0-AMR

## Resumen

YellowMIST-Glide-1.0-AMR es un modelo de prediccion de la siguiente palabra y autocompletado disenado especificamente para teclados y cajas de texto en dispositivos. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escritura; esta variante concreta corresponde al grupo `latn-americas` y cubre 42 idiomas, en su mayoria lenguas indigenas de America con escritura latina (nahuatl, quechua, guaraní, mapudungun, etc.) junto con el ingles y algunas lenguas construidas o criollas.

El modelo resuelve un problema muy concreto: los teclados de movil ofrecen malas sugerencias para lenguas de bajos recursos. Con aproximadamente 15 millones de parametros y unos 20 MB en formato int8 ONNX, Glide esta pensado para ejecutarse en el propio dispositivo (CPU) con una latencia de unos 20 ms por sugerencia, sin necesidad de conexion a red ni de GPU.

Es relevante ahora porque demuestra que un modelo diminuto, entrenado y calibrado por idioma, puede mejorar de forma medible la experiencia de escritura en lenguas que los teclados comerciales practicamente ignoran. La ficha describe la version 1.0-AMR; el autor indica que el modelo se ha movido al repositorio `olaverse/YellowMIST-Glide-1.0` (carpeta `AMR/`) y que la mayoria de idiomas usan ya la version 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo GPT-2 (transformer denso) |
| Parametros totales | 15.160.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX) y checkpoint PyTorch |
| Idiomas soportados | 42: agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (`next.pt`), tokenizer JSON |

Detalles adicionales de arquitectura segun la model card: 8 capas, dimension de modelo 320, 5 cabezas de atencion, vocabulario de 16.384 tokens con tokenizador BPE a nivel de byte.

## Arquitectura y entrenamiento

El modelo es un decoder transformer de estilo GPT-2 con 8 capas, `d=320` y 5 cabezas de atencion, con una ventana de contexto de 512 tokens. El tokenizador es un BPE a nivel de byte con 16.384 tokens. La entrada al modelo es una secuencia que empieza por un token de idioma (por ejemplo `eng_Latn`) seguido del texto ya escrito; la salida son logits sobre el vocabulario, de los que se toma la ultima posicion para predecir el siguiente token.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el proceso de calibracion por idioma (`calibration.json`) y un mecanismo de fallback a una lista de palabras con bigramas (`bigram/<label>.tsv.gz`), asi como un pequeno beam search para completar palabras a medio escribir. El autor publica un cuaderno de fine-tuning para continuar el preentrenamiento y ajustar el modelo con texto propio.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto en 42 idiomas, con enfasis en lenguas latinoamericanas de bajos recursos.
- Completado de palabras a medio escribir mediante un pequeno beam search sobre las piezas que las componen.
- Generacion de multiples tokens de continuacion mientras el modelo mantiene confianza suficiente.
- Ajuste de verbosidad mediante el parametro `eagerness` (0-1), con un valor calibrado por idioma.
- Fallback automatico a una lista de palabras con bigramas cuando el modelo no alcanza el umbral de confianza.
- Ejecucion en dispositivo (on-device) sobre CPU con ONNX Runtime, sin dependencia de red.
- Soporte multilingue por token de idioma explicito en el prompt.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Teclados moviles para lenguas indigenas: integrar el modelo en el motor de sugerencias de un teclado Android o iOS para ofrecer autocompletado en nahuatl, quechua o guaraní, donde los teclados comerciales no ofrecen predicciones utiles, con un coste de ~20 MB y ~20 ms por sugerencia.
- Cajas de texto en aplicaciones de mensajeria: mostrar sugerencias de continuacion en chats y campos de entrada en lenguas minoritarias, usando el fallback a bigramas cuando el modelo no esta seguro.
- Procesamiento de texto en campo (offline): aplicaciones de recogida de datos en zonas sin conectividad, donde el modelo corre en CPU del dispositivo sin enviar texto a servidores externos.
- Accesibilidad y escritura asistida: reducir pulsaciones en usuarios con dificultades motoras mediante la aceptacion de sugerencias con Tab, con metricas de ahorro de pulsaciones documentadas por idioma.
- Investigacion en NLP de bajos recursos: usar el cuaderno de fine-tuning para adaptar Glide a una lengua o dominio concreto y medir el ahorro de pulsaciones con el harness YellowMIST-Bench.
- Prototipado de autocompletado en editores y formularios web: desplegar el modelo int8 via ONNX Runtime en el navegador o en un servicio ligero para sugerencias de bajo coste.
- Normalizacion y ayuda a la escritura en lenguas criollas y construidas (haitiano, papamiento, toki pona, etc.): emplear las sugerencias calibradas por idioma para asistir a hablantes y estudiantes.

## Benchmarks y rendimiento

La model card incluye resultados del harness YellowMIST-Bench (pista de texto tecleado), medidos como porcentaje de pulsaciones ahorradas con Tab sobre texto reservado. Se comparan el ajuste por defecto (Glide con umbral fijo 0.4), el ajuste calibrado y una linea base de lista de palabras con bigramas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Acierto calibrado | Ahorro bigrama | Notas |
|---|---|---|---|---|---|
| hat_Latn | 1.8% | 3.2% | 51.7% | 1.8% | glide + fallback bigrama |
| pap_Latn | 5.2% | 7.0% | 58.4% | 3.3% | glide + fallback bigrama |
| kal_Latn | 1.3% | 2.4% | 49.3% | 3.0% | solo glide |
| gug_Latn | 4.6% | 7.1% | 37.7% | 3.2% | glide + fallback bigrama |
| yua_Latn | 3.2% | 6.8% | 47.9% | 4.3% | glide + fallback bigrama |
| tlh_Latn | 2.3% | 6.4% | 41.5% | 4.0% | glide + fallback bigrama |
| ayr_Latn | 0.7% | 2.7% | 23.9% | 1.8% | muestra pequena (11 parrafos) |
| lfn_Latn | 1.1% | 2.0% | 32.4% | 1.0% | glide + fallback bigrama |
| quc_Latn | 4.4% | 8.6% | 55.8% | 5.7% | web (GlotCC) |
| gcf_Latn | 0.1% | 0.1% | 100.0% | 0.7% | solo glide |
| arn_Latn | 0.4% | 1.7% | 20.4% | 0.9% | glide + fallback bigrama |
| qub_Latn | 0.7% | 5.7% | 26.8% | 4.1% | web (GlotCC) |
| avk_Latn | 0.4% | 3.6% | 40.4% | 2.5% | Wikipedia |
| emp_Latn | 0.3% | 3.4% | 27.9% | 1.6% | web (GlotCC) |
| quy_Latn | 0.4% | 0.6% | 56.5% | 0.6% | solo glide |
| dak_Latn | 0.8% | 3.4% | 30.3% | 2.6% | web (GlotCC) |
| nah_Latn | 0.5% | 2.2% | 23% (truncado en la fuente) | no disponible | datos parciales |

No se han publicado resultados en la informacion disponible para benchmarks estandar de NLP (MMLU, HumanEval, GSM8K, etc.); el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa unos 20 MB y el fp32 aproximadamente el doble, ejecutandose en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU, una RTX 4090 o A100 estarian sobredimensionadas para este modelo.
- Cabe en cualquier dispositivo consumer, incluidos moviles y navegadores, con el runtime ONNX adecuado.
- Opciones de despliegue: ONNX Runtime (recomendado, con `graph_optimization_level=ORT_ENABLE_BASIC`), libreria `yellowmist` (Python, JavaScript y CLI), o PyTorch con el checkpoint `next.pt`.
- Latencia y throughput: aproximadamente 20 ms por sugerencia en dispositivo segun el autor; el throughput no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-AMR | ~15 M | 512 tokens | Autocompletado on-device, 42 idiomas | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| YellowMIST-Glide-1.1 | no disponible | no disponible | Version posterior para la mayoria de idiomas | no disponible | Hugging Face (`olaverse/YellowMIST-Glide-1.1`) |
| Modelos GPT-2 pequenos | 124 M | 1024 tokens | Generacion de texto general | MIT (segun variante) | Hugging Face |
| Teclados comerciales (Gboard, SwiftKey) | propietario | no disponible | Prediccion integrada en teclado | propietario | Solo como producto |

La comparacion con modelos de generacion general no es directa: Glide esta especializado en prediccion de siguiente token para teclado y calibrado por idioma, mientras que un GPT-2 pequeno es mas grande (8 veces mas parametros) y no esta optimizado para latencia on-device ni para lenguas de bajos recursos. No se dispone de datos publicos comparables de los teclados comerciales.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para prediccion de siguiente palabra y autocompletado; no es adecuado para generacion de texto libre, razonamiento, codigo ni tareas de agente.
- Riesgo de sugerencias sesgadas o inapropiadas en contextos sensibles; la calibracion por idioma reduce pero no elimina este riesgo.
- Cobertura desigual entre idiomas: el ahorro de pulsaciones calibrado varia entre 0.1% (gcf_Latn) y 8.6% (quc_Latn), y el acierto calibrado entre 20.4% (arn_Latn) y 100% en muestras muy pequenas.
- Algunos idiomas cuentan con muestras de evaluacion muy reducidas (por ejemplo, ayr_Latn con 11 parrafos), por lo que las metricas deben interpretarse con cautela.
- La ventana de contexto de 512 tokens limita la cantidad de texto previo que el modelo puede considerar.
- El repositorio esta marcado como movido: las versiones nuevas de la libreria cargan desde `olaverse/YellowMIST-Glide-1.0` (carpeta `AMR/`), y la mayoria de idiomas usan ya la version 1.1; conviene verificar cual es la version activa antes de integrar.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos de los datasets de entrenamiento subyacentes, no detallados en la model card.
- El modelo no incluye mecanismos de seguridad o filtrado de contenido; en produccion conviene anadir capas de moderacion si el texto del usuario es sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-AMR
- Repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
