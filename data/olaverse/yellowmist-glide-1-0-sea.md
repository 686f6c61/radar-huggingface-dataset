# olaverse/YellowMIST-Glide-1.0-SEA

## Resumen

YellowMIST-Glide-1.0-SEA es un modelo de prediccion de la siguiente palabra y autocompletado disenado especificamente para teclados y cajas de texto en dispositivos moviles. Lo desarrolla Olaverse, un laboratorio centrado en herramientas linguisticas para idiomas con escaso soporte en los teclados comerciales. Este checkpoint concreto cubre diez idiomas del sudeste asiatico con escrituras no segmentadas (tailandes, birmano, jemer, lao, tibetano, dzongkha y varias lenguas minoritarias de Myanmar), un grupo para el que los teclados de telefonos ofrecen tradicionalmente una calidad muy baja.

El modelo es deliberadamente diminuto: 15,16 millones de parametros, una arquitectura decoder estilo GPT-2 de 8 capas con dimension 320 y 5 cabezas de atencion, y una ventana de contexto de 512 tokens. Se distribuye principalmente como ONNX int8 de unos 20 MB, lo que permite ejecucion en CPU del propio dispositivo con una latencia de aproximadamente 20 ms por sugerencia. Resuelve el problema de la prediccion de texto en tiempo real sin depender de la nube, algo critico tanto por privacidad como por conectividad en mercados donde el acceso a red es irregular.

Su relevancia actual radica en que aborda idiomas que los grandes modelos multilingues tratan de forma marginal, con un enfoque de producto (libreria `yellowmist`, fallback a listas de palabras y calibracion por idioma) en lugar de un modelo generalista. El repositorio original ha sido movido a `olaverse/YellowMIST-Glide-1.0` (carpeta `SEA/`), y la version 1.1 sustituye a esta en la mayoria de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX) |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch (`next.pt`) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer autorregresivo de estilo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, con un tokenizador BPE a nivel de byte de 16.384 tokens. La entrada se construye anteponiendo un token de idioma (formato `language_token` con etiqueta como `tha_Thai`) al texto ya tecleado, y la salida se toma de la ultima posicion de los logits para predecir el siguiente token. Esta diseno compacto prioriza el coste de inferencia en CPU sobre la capacidad de modelado, coherente con su uso en teclados.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona que el texto de evaluacion nunca solapa con el de entrenamiento (sin rachas compartidas de 13 palabras) y que existe un cuaderno de fine-tuning para continuar el preentrenamiento y ajustar los modelos YellowMIST sobre texto propio. La innovacion practica no esta en la arquitectura sino en el pipeline de inferencia: la libreria completa palabras a medio escribir mediante una busqueda en haz sobre las piezas que las componen, continua generando mientras el modelo tiene confianza, recurre a una lista de palabras y bigramas como fallback y aplica ajustes de calibracion por idioma.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto en tiempo real, orientado a teclados y cajas de entrada.
- Finalizacion de palabras parcialmente escritas mediante busqueda en haz sobre los fragmentos del tokenizador.
- Generacion de texto autorregresiva basica (pipeline `text-generation`), limitada a continuaciones cortas de alta confianza.
- Soporte multilingue para diez idiomas del sudeste asiatico con escrituras no segmentadas.
- Seleccion de idioma mediante token explicito, lo que permite servir varios idiomas con un unico modelo.
- Ejecucion on-device en CPU mediante ONNX Runtime, con variante int8 de aproximadamente 20 MB.
- Fallback integrado a lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados moviles para tailandes, birmano, jemer y lao: el modelo se integra en el teclado del sistema para ofrecer sugerencias de siguiente palabra con unos 20 ms de latencia, sin enviar pulsaciones a la nube. La calibracion por idioma permite ajustar cuantas sugerencias mostrar segun la confianza.
- Autocompletado en cajas de busqueda y formularios: dado el texto parcial, el modelo completa la palabra en curso y propone continuaciones, reduciendo pulsaciones en dispositivos con pantallas pequenas.
- Aplicaciones sin conectividad: al ejecutarse en CPU con un modelo int8 de 20 MB, es viable en entornos rurales o con red intermitente donde un modelo en la nube seria inutilizable.
- Soporte a lenguas minoritarias de Myanmar (shn, mnw, ksw, blk) y tibetanas (bod, dzo): permite ofrecer autocompletado donde los teclados comerciales practicamente no lo hacen, aunque el ahorro de pulsaciones sea modesto en algunos casos.
- Procesamiento con privacidad estricta: sectores como sanidad o administracion pueden desplegar prediccion de texto local sin que el contenido tecleado salga del dispositivo.
- Fine-tuning para dominios concretos: el cuaderno de ajuste permite adaptar el modelo a vocabulario especializado (terminologia medica, juridica o de un producto) manteniendo el coste de inferencia.
- Prototipado de correctores y asistentes de escritura: la API de la libreria (`suggest` con parametro `eagerness`) facilita experimentar con umbrales de sugerencia en aplicaciones de edicion de texto.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (next track) sobre texto tecleado, medidos como porcentaje de pulsaciones ahorradas con Tab. "Default" usa un corte fijo de 0,4; "calibrado" usa los ajustes de `calibration.json`; "bigram" es una linea base de lista de palabras mas bigramas.

| Idioma | Default ahorrado | Calibrado ahorrado | Calibrado correcto | Bigram ahorrado | Uso |
|---|---|---|---|---|---|
| tha_Thai | 2,1% | 11,1% | 46,6% | 6,9% | glide + fallback bigram |
| mya_Mymr | 0,5% | 15,6% | 58,1% | 12,5% | glide + fallback bigram |
| khm_Khmr | 0,2% | 0,7% | 58,1% | 7,6% | solo glide |
| lao_Laoo | 1,7% | 6,3% | 41,6% | 2,1% | glide + fallback bigram |
| bod_Tibt | 0,0% | 0,1% | 27,3% | 0,9% | solo glide |
| dzo_Tibt | 0,0% | 0,0% | 50,0% | 0,1% | solo glide |
| shn_Mymr | 2,8% | 4,3% | 39,3% | 14,9% | solo glide (muestra de 11 parrafos) |
| mnw_Mymr | 0,3% | 0,7% | 34,7% | 4,8% | solo glide (Wikipedia) |
| ksw_Mymr | 0,2% | 0,4% | 50,0% | 177,7% | solo glide (web, GlotCC) |
| blk_Mymr | 0,0% | 0,6% | 31,8% | 0,8% | solo glide (Wikipedia) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa unos 20 MB y puede ejecutarse en CPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja frente a CPU para este tamano.
- Cabe holgadamente en cualquier GPU de consumo e incluso en telefonos de gama media.
- Opciones de despliegue: ONNX Runtime (via principal, con `graph_optimization_level` basico), libreria `yellowmist` en Python, JavaScript o CLI, y el checkpoint PyTorch `next.pt` para fine-tuning.
- Latencia estimada: aproximadamente 20 ms por sugerencia en el dispositivo segun el autor. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-SEA | 15,2 M | 512 | Prediccion de siguiente palabra on-device, 10 idiomas SEA | Apache 2.0 | Hugging Face (movido a `YellowMIST-Glide-1.0`, carpeta `SEA/`; sucesor 1.1) |
| YellowMIST-Glide-1.1 | no disponible | no disponible | Version sucesora, cubre la mayoria de idiomas | no disponible en la informacion | Hugging Face |
| Modelos de teclado comerciales (Gboard, SwiftKey) | no disponible | no disponible | Prediccion integrada en teclado, idiomas mayoritarios | propietaria | Solo como producto |
| Modelos multilingues pequenos de proposito general (p. ej. familia Qwen o Gemma en variantes minimas) | cientos de millones a varios miles de millones | miles de tokens | Generacion general | variable | Hugging Face |

La comparacion directa con modelos de proposito general no es homogenea: YellowMIST-Glide esta especializado en una tarea estrecha y en idiomas que esos modelos cubren de forma deficiente, a costa de no ofrecer razonamiento, codigo ni instrucciones complejas.

## Limitaciones y advertencias

- Modelo muy pequeno (15 M de parametros): no es adecuado para generacion de texto libre, razonamiento, codigo ni tareas de instrucciones.
- El ahorro de pulsaciones es bajo en varios idiomas: en bod, dzo, khm, ksw y blk el porcentaje calibrado no supera el 1%, y en algunos casos la linea base de bigramas rinde mejor (ksw con 177,7% en una muestra web).
- Las evaluaciones de shn, mnw, ksw y blk se basan en muestras pequenas o fuentes limitadas (Wikipedia, web, 11 parrafos), por lo que la fiabilidad de las cifras es reducida.
- Riesgo de sugerencias erroneas: la metrica "calibrado correcto" muestra tasas de acierto entre el 27,3% y el 58,1%, de modo que una parte relevante de las sugerencias aceptadas no coincide con el texto esperado.
- Cobertura linguistica limitada a diez idiomas; no soporta castellano ni otras lenguas fuera de la lista.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta auditar comportamientos discriminatorios o de dominio.
- El repositorio esta marcado como movido: nuevas versiones de la libreria cargan desde `olaverse/YellowMIST-Glide-1.0` y la mayoria de idiomas usan ya la version 1.1, por lo que este checkpoint puede quedar sin mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-SEA
- Repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0 (carpeta `SEA/`: https://huggingface.co/olaverse/YellowMIST-Glide-1.0/tree/main/SEA)
- Version sucesora: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
