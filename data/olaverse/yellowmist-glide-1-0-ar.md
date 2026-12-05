# olaverse/YellowMIST-Glide-1.0-AR

## Resumen

YellowMIST-Glide-1.0-AR es un modelo de predicción de la siguiente palabra y autocompletado de texto diseñado específicamente para teclados y cajas de texto en dispositivos móviles. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST Glide, donde cada variante cubre una región o grupo de escritura concreto; esta versión cubre el grupo de escritura árabe, con 23 idiomas. El problema que aborda es la baja calidad de las sugerencias de teclado en lenguas que los teclados comerciales atienden deficientemente.

Con unos 15,16 millones de parámetros y un tamaño de repositorio de 0,3 GB, el modelo está pensado para ejecutarse en el propio dispositivo. La versión int8 en ONNX ocupa aproximadamente 20 MB y produce una sugerencia en torno a 20 ms. Emplea una arquitectura transformer de tipo GPT-2 con 8 capas, dimensión 320, 5 cabezas de atención y una ventana de contexto de 512 tokens.

Su relevancia actual reside en que ofrece autocompletado multilingüe de calidad para 23 lenguas de escritura árabe bajo licencia Apache 2.0, con un formato ligero y on-device que evita depender de servicios en la nube y preserva la privacidad del texto tecleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo GPT-2, 8 capas, d=320, 5 cabezas |
| Parametros totales | 15.160.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX) |
| Idiomas soportados | 23 lenguas de escritura árabe: acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch checkpoint (`next.pt`), tokenizer JSON |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo GPT-2 con 8 capas, dimensión de modelo 320 y 5 cabezas de atención, con una ventana de contexto de 512 tokens. El tokenizador es un BPE a nivel de byte con 16.384 tokens. La predicción se guía mediante un token de idioma que se antepone al texto tecleado, de modo que un único modelo sirve para las 23 lenguas del grupo de escritura árabe.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí describe el ecosistema de uso: la librería `yellowmist` completa la palabra a medio escribir mediante una búsqueda en haz sobre las piezas que la componen, continúa generando mientras el modelo tiene confianza, recurre a una lista de palabras con bigramas (`bigram/<label>.tsv.gz`) como respaldo y aplica ajustes calibrados por idioma desde `calibration.json`. La inferencia se ejecuta con ONNX Runtime en CPU.

## Capacidades

- Predicción de la siguiente palabra y autocompletado de texto para teclados y cajas de texto.
- Finalización de palabras a medio escribir mediante búsqueda en haz sobre las piezas del tokenizador.
- Generación de sugerencias de continuación mientras el modelo mantiene confianza suficiente.
- Fallback a lista de palabras con bigramas cuando el modelo no es concluyente.
- Control de "eagerness" (0-1) para mostrar más o menos sugerencias; 0.5 usa el ajuste calibrado del idioma.
- Soporte multilingüe de 23 lenguas de escritura árabe con un único modelo.
- Ejecución on-device con ONNX Runtime en CPU, sin dependencia de red.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Teclados móviles en lenguas de escritura árabe: integración del modelo int8 ONNX (~20 MB) en el teclado para ofrecer sugerencias en ~20 ms por pulsación, cubriendo idiomas que los teclados comerciales atienden mal.
- Autocompletado en cajas de texto de aplicaciones: uso de la librería `yellowmist` en Python o JavaScript para sugerir continuaciones mientras el usuario escribe, con fallback a bigramas cuando el modelo no es concluyente.
- Procesamiento local con privacidad: despliegue on-device que evita enviar el texto tecleado a servidores externos, adecuado para aplicaciones sensibles.
- Aplicaciones de escritura asistida en escritorio: integración vía CLI (`yellowmist suggest`) o API para editores y procesadores de texto que necesiten sugerencias en lenguas árabes.
- Ajuste fino para dominios concretos: uso del cuaderno de fine-tuning para continuar el preentrenamiento o adaptar el modelo al vocabulario de un sector (legal, médico, técnico) en alguna de las 23 lenguas.
- Investigación en autocompletado multilingüe: evaluación con el arnés YellowMIST-Bench sobre texto reservado para comparar configuraciones calibradas frente a líneas base de bigramas.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (pista de siguiente palabra, texto tecleado), con el porcentaje de pulsaciones ahorradas con Tab. *Default* = Glide con corte fijo de 0.4; *calibrated* = ajustes enviados en `calibration.json`; *bigram* = línea base de lista de palabras con bigramas.

| Idioma | default ahorrado | calibrated ahorrado | calibrated aciertos | bigram ahorrado | Uso | Texto de prueba |
|---|---|---|---|---|---|---|
| pes_Arab | 12,9% | 16,1% | 55,0% | 0,8% | glide + bigram | no disponible |
| arb_Arab | 1,5% | 2,1% | 45,3% | 1,0% | glide + bigram | no disponible |
| urd_Arab | 2,9% | 4,4% | 47,4% | 0,4% | glide + bigram | no disponible |
| arz_Arab | 8,9% | 10,6% | 51,0% | 1,0% | glide only | no disponible |
| ary_Arab | 0,9% | 0,9% | 52,8% | 1,0% | glide only | no disponible |
| ckb_Arab | 1,0% | 1,3% | 64,7% | 1,3% | glide only | no disponible |
| pbt_Arab | 1,9% | 1,6% | 52,5% | 0,8% | glide + bigram | no disponible |
| snd_Arab | 1,9% | 2,6% | 53,5% | 0,6% | glide + bigram | no disponible |
| uig_Arab | 1,1% | 2,1% | 44,4% | 2,0% | glide only | no disponible |
| ars_Arab | 0,3% | 0,3% | 87,5% | 0,3% | glide only | no disponible |
| azb_Arab | 0,9% | 0,9% | 76,9% | 0,8% | glide only | no disponible |
| sdh_Arab | 1,1% | 1,2% | 60,4% | 1,3% | glide only | no disponible |
| pnb_Arab | 0,7% | 0,4% | 60,0% | 0,4% | glide only | no disponible |
| aeb_Arab | 0,1% | 0,1% | 50,0% | 0,2% | glide only | no disponible |
| apc_Arab | 0,3% | 0,2% | 66,7% | 0,5% | glide only | no disponible |
| uzs_Arab | 2,6% | 3,8% | 37,9% | 1,5% | glide + bigram | no disponible |
| hac_Arab | 0,2% | 13,0% | 41,6% | 12,3% | glide + bigram | no disponible |
| brh_Arab | 0,1% | 0,0% | 0,0% | 0,1% | glide only | SMOL |
| glk_Arab | 1,7% | 1,0% | 62,5% | 0,9% | glide only | no disponible |
| acm_Arab | 0,1% | 0,4% | 45,5% | 0,1% | glide only | no disponible |
| mzn_Arab | 1,1% | 1,1% | 100,0% | 0,0% | glide only | muestra pequeña (6 párrafos) |
| bjn_Arab | 0,7% | 0,9% | 62,5% | 0,9% | glide only | no disponible |
| skr_Arab | 0,8% | 0,5% | 54,2% | 0,5% | glide only | Wikipedia |

Tres idiomas se evaluaron sobre otro texto reservado (FLORES, Wikipedia, SMOL o web) o sobre una muestra pequeña. El resto no dispone de texto reservado que supere las comprobaciones del arnés. No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 20 MB en int8 ONNX; el modelo fp32 ocupa aproximadamente 60 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; está diseñado para CPU mediante ONNX Runtime. Funciona en CPU de móvil, portátil o servidor sin aceleración.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no es su objetivo.
- Opciones de despliegue: ONNX Runtime (recomendado), librería `yellowmist` en Python, JavaScript o CLI, y uso directo del checkpoint PyTorch `next.pt` con `ymkit.next`.
- Latencia y throughput: aproximadamente 20 ms por sugerencia según la model card; el throughput no se detalla en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, la línea base incluida en la propia model card es el autocompletado por lista de palabras con bigramas, cuyos resultados se recogen en la tabla de benchmarks anterior; el modelo Glide supera a esa línea base en la mayoría de idiomas con los ajustes calibrados. No se dispone de comparación con otros modelos de autocompletado on-device de la misma categoría.

## Limitaciones y advertencias

- Modelo de propósito específico: predice la siguiente palabra y completa texto; no es un modelo de razonamiento, código, matemáticas ni conocimiento general.
- Contexto limitado a 512 tokens, suficiente para autocompletado pero no para conversaciones largas.
- Rendimiento muy desigual entre idiomas: el ahorro calibrado va del 0,0% al 16,1% según la lengua, y algunos idiomas (brh, aeb, apc, acm) muestran resultados marginales.
- Riesgo de sugerencias incorrectas o inapropiadas; la model card indica que la librería devuelve cadena vacía cuando ninguna sugerencia supera el umbral de confianza.
- Idiomas con muestra de evaluación pequeña (mzn con 6 párrafos) o con texto reservado limitado, lo que reduce la fiabilidad de sus métricas.
- No se detallan en la información disponible los sesgos conocidos ni la composición del corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, no detalladas.
- Para producción, es necesario aplicar la calibración por idioma (`calibration.json`) y, en muchos casos, el fallback a bigramas para obtener resultados útiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-AR
- Documentación: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
