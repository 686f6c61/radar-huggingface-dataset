# olaverse/YellowMIST-Glide-1.0-INN

## Resumen

YellowMIST-Glide-1.0-INN es un modelo de prediccion de la siguiente palabra (autocompletado) disenado especificamente para teclados y cajas de texto en dispositivos moviles. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escrituras; esta variante concreta cubre el grupo "brahmic-north" con 24 idiomas del subcontinente indio escritos en sistemas brahmicos (devanagari, bengali, gujarati, gurmukhi, oriya, etc.).

El modelo resuelve un problema concreto: los teclados de los telefonos ofrecen malas sugerencias en idiomas distintos del ingles, especialmente en lenguas indias de bajos recursos. Con aproximadamente 15,16 millones de parametros y unos 20 MB en formato int8 ONNX, esta pensado para ejecutarse en el propio dispositivo (on-device) con una latencia de unos 20 ms por sugerencia.

Arquitectura tipo GPT-2 decoder con 8 capas, dimension 320, 5 cabezas de atencion y contexto de 512 tokens. Se distribuye bajo licencia Apache 2.0, con pesos en ONNX (int8 y fp32), checkpoint PyTorch y tokenizer BPE byte-level de 16.384 tokens. Es relevante para desarrolladores que construyen teclados o sistemas de autocompletado multilingues en produccion, donde el coste computacional y el tamano del modelo son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX) |
| Idiomas soportados | 24 idiomas brahmicos del norte (anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (.pt), safetensors |
| Capas | 8 |
| Dimension del modelo (d_model) | 320 |
| Cabezas de atencion | 5 |
| Vocabulario | 16.384 tokens (BPE byte-level) |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, lo que da una dimension por cabeza de 64. El tokenizer es un BPE byte-level con un vocabulario de 16.384 tokens. La entrada al modelo consiste en un token especial de idioma seguido del texto ya tecleado, y la salida son logits sobre el vocabulario para predecir la siguiente pieza de texto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo se puede continuar preentrenando y ajustar finamente mediante un notebook especifico, lo que sugiere que el entrenamiento base fue por modelado de lenguaje autorregresivo estandar. El modelo esta optimizado para ONNX Runtime en CPU, con un grafo de optimizacion basico, lo que indica que el objetivo de diseno es la inferencia en dispositivos de bajos recursos.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto en 24 idiomas brahmicos del norte.
- Finalizacion de palabras a medio escribir mediante una busqueda en haz (beam search) sobre las piezas que las componen.
- Generacion de sugerencias con control de "eagerness" (0-1), que regula cuantas sugerencias se muestran.
- Fallback a una lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- Ejecucion on-device con ONNX Runtime en CPU, sin necesidad de GPU.
- Soporte multilingue limitado al grupo brahmico-norte; no cubre otros grupos de escrituras.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Teclados moviles para lenguas indias: el modelo se integra en el teclado para sugerir la siguiente palabra mientras el usuario escribe, con una latencia de unos 20 ms y un tamano de 20 MB en int8, adecuado para telefonos de gama baja.
- Autocompletado en cajas de texto de aplicaciones: cualquier campo de entrada en hindi, bengali, marathi, etc. puede beneficiarse de sugerencias contextuales sin enviar datos a la nube.
- Finalizacion de palabras parciales: cuando el usuario ha tecleado la mitad de una palabra, el modelo completa la palabra mediante beam search sobre las piezas del tokenizer.
- Sistemas de accesibilidad: usuarios con dificultades motoras que escriben despacio se benefician de la reduccion de pulsaciones (hasta un 9,3% en anp_Deva con la configuracion calibrada).
- Aplicaciones sin conectividad: al ejecutarse on-device, funciona en entornos sin red, lo que es relevante en zonas con conectividad limitada.
- Procesamiento de texto multilingue en el borde (edge computing): integracion en pipelines de preprocesamiento de texto para normalizacion o sugerencia en servidores ligeros.
- Investigacion en PLN de bajos recursos: el modelo sirve como base para experimentos de modelado de lenguaje en lenguas indias con recursos limitados, gracias a su licencia Apache 2.0 y a la posibilidad de fine-tuning.

## Benchmarks y rendimiento

Los datos disponibles corresponden a YellowMIST-Bench (next track) sobre texto tecleado, midiendo el porcentaje de pulsaciones ahorradas con Tab. Se comparan la configuracion por defecto (cutoff fijo 0.4), la calibrada (ajustes de calibration.json) y una linea base de bigramas.

| Idioma | default saved | calibrated saved | calibrated right | bigram saved |
|---|---|---|---|---|
| hin_Deva | 3.9% | 7.2% | 54.5% | 1.1% |
| ben_Beng | 2.4% | 7.7% | 44.2% | 2.4% |
| mar_Deva | 1.5% | 5.1% | 49.4% | 1.4% |
| npi_Deva | 2.1% | 6.0% | 48.8% | 1.6% |
| guj_Gujr | 1.1% | 3.5% | 46.7% | 0.7% |
| pan_Guru | 2.6% | 6.8% | 54.0% | 0.9% |
| ory_Orya | 0.5% | 4.2% | 44.4% | 0.9% |
| asm_Beng | 1.5% | 5.6% | 46.3% | 1.5% |
| san_Deva | 0.3% | 1.6% | 26.3% | 0.2% |
| mai_Deva | 2.2% | 6.8% | 50.8% | 1.9% |
| new_Deva | 0.7% | 4.7% | 42.1% | 1.3% |
| bho_Deva | 2.1% | 5.4% | 49.1% | 1.2% |
| ori_Orya | 1.2% | 5.3% | 54.5% | 1.5% |
| hne_Deva | 0.7% | 3.0% | 55.3% | 0.8% |
| anp_Deva | 4.3% | 9.3% | 47.6% | 1.7% |
| gom_Deva | 0.3% | 2.4% | 26.0% | 0.7% |
| mni_Beng | 0.6% | 3.8% | 35.6% | 1.1% |
| brx_Deva | 0.0% | 2.0% | 25.5% | 0.4% |

Nota: gom_Deva se evaluo sobre una muestra pequena (13 parrafos) y mni_Beng sobre FLORES. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo corre en CPU. En int8 ocupa unos 20 MB; en fp32, aproximadamente 60 MB.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en cualquier CPU moderna con ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es su objetivo; tambien cabe en dispositivos moviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria yellowmist (Python y npm), ejecucion directa con el tokenizer y el modelo ONNX.
- Latencia y throughput estimados: aproximadamente 20 ms por sugerencia en el dispositivo, segun la model card.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La familia YellowMIST Glide incluye otras variantes por region o grupo de escrituras (por ejemplo, YellowMIST-Glide-1.1 cubre mas idiomas), pero no se detallan sus especificaciones completas. Se indica "no disponible" para una comparativa formal con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YellowMIST-Glide-1.0-INN | 15,16 M | 512 | Apache 2.0 | Hugging Face (ONNX, PyTorch) |
| YellowMIST-Glide-1.1 | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de autocompletado on-device | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo cubre 24 idiomas del grupo brahmico-norte; no soporta otros idiomas ni escrituras.
- La calidad varia significativamente entre idiomas: el ahorro calibrado va del 1,6% (san_Deva) al 9,3% (anp_Deva), y la precision de sugerencias correctas del 25,5% (brx_Deva) al 55,3% (hne_Deva).
- Idiomas con muestras de evaluacion pequenas (gom_Deva con 13 parrafos) tienen resultados menos fiables.
- Riesgo de alucinacion: como modelo de lenguaje, puede generar sugerencias incorrectas o poco naturales, aunque el mecanismo de fallback a bigramas y el umbral de confianza mitigan este riesgo.
- No es un modelo de proposito general: no soporta tool calling, agentes, vision ni razonamiento multi-paso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datos de entrenamiento originales, no detallados en la informacion disponible.
- El repositorio ha sido movido a olaverse/YellowMIST-Glide-1.0 (carpeta INN/); las versiones nuevas de la libreria cargan desde el nuevo repositorio, por lo que este repo queda para compatibilidad con versiones antiguas.
- La ventana de contexto de 512 tokens limita la cantidad de texto previo que el modelo puede considerar.

## Enlaces

- [Hugging Face: olaverse/YellowMIST-Glide-1.0-INN](https://huggingface.co/olaverse/YellowMIST-Glide-1.0-INN)
- [Nuevo repositorio: olaverse/YellowMIST-Glide-1.0 (carpeta INN)](https://huggingface.co/olaverse/YellowMIST-Glide-1.0/tree/main/INN)
- [YellowMIST-Glide-1.1](https://huggingface.co/olaverse/YellowMIST-Glide-1.1)
- [Documentacion](https://olaverse-labs.github.io/yellowmist/)
- [GitHub: Olaverse-Labs/yellowmist](https://github.com/Olaverse-Labs/yellowmist)
- [Playground](https://huggingface.co/spaces/olaverse/yellowmist-playground)
- [Notebook de fine-tuning](https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb)
- [Notebook en Colab](https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb)
