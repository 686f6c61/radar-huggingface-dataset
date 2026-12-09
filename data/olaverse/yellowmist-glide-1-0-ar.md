# olaverse/YellowMIST-Glide-1.0-AR

## Resumen

YellowMIST-Glide-1.0-AR es un modelo de prediccion de siguiente palabra (autocompletado) de tamano muy reducido, desarrollado por Olaverse Labs y publicado bajo licencia Apache 2.0. Forma parte de la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escritura concreto; en este caso, el grupo de escritura arabe, que abarca 23 idiomas (arabe estandar, persa, urdu, kurdo sorani, sindhi, uigur, azeri meridional, entre otros). El modelo esta disenado para ejecutarse en el propio dispositivo (on-device), con unos 15 millones de parametros y un tamano de aproximadamente 20 MB en formato int8 ONNX, con una latencia declarada de unos 20 ms por sugerencia.

El problema que resuelve es la baja calidad del autocompletado en teclados de movil para idiomas con pocos recursos o con escritura no latina, donde los teclados comerciales ofrecen predicciones pobres o inexistentes. YellowMIST Glide se integra mediante la libreria `yellowmist` (Python, JavaScript y CLI), que descarga el modelo adecuado, selecciona la region correcta para cada idioma y ejecuta la inferencia con ONNX Runtime en CPU.

Es relevante ahora porque demuestra que un modelo de 15M de parametros, cuantizado a int8 y ejecutable en CPU, puede aportar valor real en un nicho desatendido (autocompletado multilingue en escritura arabe) sin necesidad de GPU ni de conexion a la nube. La model card advierte de que este repositorio se ha movido al repositorio `olaverse/YellowMIST-Glide-1.0` (carpeta `AR/`) y que la mayoria de idiomas usan ahora la version 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo GPT-2 (transformer denso) |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX); checkpoint PyTorch fp32 |
| Idiomas soportados | 23 idiomas en escritura arabe: acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (`.pt`), tokenizer JSON (BPE byte-level, 16.384 tokens) |
| Capas | 8 |
| Dimension del modelo (d) | 320 |
| Cabezas de atencion | 5 |
| Tamano del vocabulario | 16.384 tokens |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de estilo GPT-2 con 8 capas, dimension de modelo 320 y 5 cabezas de atencion, lo que da un total de 15,16 millones de parametros. Usa un tokenizer BPE byte-level con un vocabulario de 16.384 tokens. La longitud de contexto es de 512 tokens, suficiente para el caso de uso previsto: predecir la siguiente palabra a partir del texto ya tecleado en un cuadro de texto o teclado. El prompt se construye anteponiendo un token de idioma (por ejemplo, `arb_Arab`) al texto introducido, lo que permite que un unico modelo cubra los 23 idiomas del grupo de escritura arabe.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el proceso de ajuste fino: existe un cuaderno de Colab para continuar el preentrenamiento y ajustar los modelos YellowMIST sobre texto propio. La libreria `yellowmist` anade capas de post-procesado sobre la salida cruda del modelo: busqueda en haz (beam search) para completar palabras a medio teclear, continuacion mientras el modelo mantiene confianza, respaldo a una lista de palabras con bigramas (`bigram/<label>.tsv.gz`) y ajustes de calibracion por idioma (`calibration.json`).

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto para teclados y cuadros de texto.
- Finalizacion de palabras a medio teclear mediante busqueda en haz sobre las piezas que las componen.
- Generacion de texto corto condicionada por un token de idioma (multilingue en escritura arabe, 23 idiomas).
- Ejecucion on-device en CPU con ONNX Runtime, sin necesidad de GPU ni de conexion a la nube.
- Control de "eagerness" (0-1) para mostrar mas o menos sugerencias segun la calibracion de cada idioma.
- Respaldo a lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido; su alcance es exclusivamente la prediccion de texto corto.

## Casos de uso

- Autocompletado en teclados de movil para idiomas de escritura arabe: el modelo se integra en la logica del teclado y sugiere la siguiente palabra o completa la palabra en curso con unos 20 ms de latencia, lo que permite mostrarla sin bloquear la escritura.
- Cuadros de busqueda y formularios web: la libreria `yellowmist` puede sugerir continuaciones mientras el usuario teclea, con respaldo a bigramas cuando el modelo no es concluyente, mejorando la experiencia en idiomas como persa o urdu.
- Aplicaciones de mensajeria sin conexion: al ejecutarse en CPU con un modelo int8 de ~20 MB, puede empaquetarse en aplicaciones de escritorio o moviles que funcionan offline.
- Procesamiento por lotes de texto para completar campos: el checkpoint PyTorch (`next.pt`) y el ONNX fp32 permiten generar sugerencias en servidor para pre-rellenar formularios o etiquetas en idiomas con pocos recursos.
- Ajuste fino para dominios concretos: mediante el cuaderno de Colab se puede continuar el preentrenamiento sobre vocabulario especializado (medico, legal, tecnico) en cualquiera de los 23 idiomas cubiertos.
- Evaluacion de teclados y sistemas de entrada: el arnes YellowMIST-Bench permite medir el porcentaje de pulsaciones ahorradas con Tab y comparar configuraciones de calibracion por idioma.
- Prototipado e investigacion en PLN de bajos recursos: el modelo sirve como linea base ligera para experimentos de prediccion de texto en lenguas como baluchi, glk o mzn, donde los modelos grandes no estan disponibles.

## Benchmarks y rendimiento

La model card incluye resultados de YellowMIST-Bench (pista de siguiente palabra) sobre texto reservado. Se mide el porcentaje de pulsaciones ahorradas con Tab, con tres configuraciones: por defecto (Glide con umbral fijo de 0,4), calibrada (ajustes de `calibration.json`) y bigrama (linea base de lista de palabras + bigramas). La columna "calibrated right" indica el porcentaje de sugerencias calibradas correctas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Correctas calibrado | Ahorro bigrama |
|---|---|---|---|---|
| pes_Arab | 12,9% | 16,1% | 55,0% | 0,8% |
| arb_Arab | 1,5% | 2,1% | 45,3% | 1,0% |
| urd_Arab | 2,9% | 4,4% | 47,4% | 0,4% |
| arz_Arab | 8,9% | 10,6% | 51,0% | 1,0% |
| ary_Arab | 0,9% | 0,9% | 52,8% | 1,0% |
| ckb_Arab | 1,0% | 1,3% | 64,7% | 1,3% |
| pbt_Arab | 1,9% | 1,6% | 52,5% | 0,8% |
| snd_Arab | 1,9% | 2,6% | 53,5% | 0,6% |
| uig_Arab | 1,1% | 2,1% | 44,4% | 2,0% |
| ars_Arab | 0,3% | 0,3% | 87,5% | 0,3% |
| azb_Arab | 0,9% | 0,9% | 76,9% | 0,8% |
| sdh_Arab | 1,1% | 1,2% | 60,4% | 1,3% |
| pnb_Arab | 0,7% | 0,4% | 60,0% | 0,4% |
| aeb_Arab | 0,1% | 0,1% | 50,0% | 0,2% |
| apc_Arab | 0,3% | 0,2% | 66,7% | 0,5% |
| uzs_Arab | 2,6% | 3,8% | 37,9% | 1,5% |
| hac_Arab | 0,2% | 13,0% | 41,6% | 12,3% |
| brh_Arab | 0,1% | 0,0% | 0,0% | 0,1% |
| glk_Arab | 1,7% | 1,0% | 62,5% | 0,9% |
| acm_Arab | 0,1% | 0,4% | 45,5% | 0,1% |
| mzn_Arab | 1,1% | 1,1% | 100% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; se ejecuta en CPU. El modelo int8 ocupa aproximadamente 20 MB.
- GPU recomendadas: no aplica para el caso de uso on-device; cualquier CPU moderna es suficiente.
- Cabe en cualquier dispositivo consumer: telefonos moviles, navegadores y equipos de escritorio de gama baja, dado su tamano de ~20 MB en int8.
- Opciones de despliegue: ONNX Runtime (recomendado para on-device), libreria `yellowmist` (Python, npm y CLI), checkpoint PyTorch (`next.pt`) para ajuste fino o inferencia en servidor.
- Latencia y throughput: la model card declara aproximadamente 20 ms por sugerencia en el dispositivo objetivo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. A modo de referencia estructural, la propia familia YellowMIST Glide incluye otros modelos por grupo de escritura (por ejemplo, la version 1.1 para la mayoria de idiomas), pero no se detallan sus especificaciones en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YellowMIST-Glide-1.0-AR | 15,16M | 512 | Apache 2.0 | Hugging Face (este repo) |
| YellowMIST-Glide-1.0 (carpeta AR) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| YellowMIST-Glide-1.1 | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de nicho: solo predice texto corto en 23 idiomas de escritura arabe; no es un modelo de proposito general ni sirve para razonamiento, codigo o matematicas.
- El repositorio esta marcado como movido: las versiones nuevas de la libreria `yellowmist` cargan desde `olaverse/YellowMIST-Glide-1.0` (carpeta `AR/`) y la mayoria de idiomas usan `YellowMIST-Glide-1.1`; este repo se mantiene solo por compatibilidad.
- Rendimiento muy desigual entre idiomas: el ahorro calibrado va del 0,0% (brh_Arab) al 16,1% (pes_Arab), y para varios idiomas (arb, ary, ckb, aeb, apc) el ahorro es inferior al 2,5%.
- Riesgo de alucinacion y sugerencias incorrectas: aunque el modelo descarta sugerencias por debajo del umbral de confianza, las predicciones calibradas correctas oscilan entre el 0,0% y el 100% segun el idioma, por lo que no debe usarse como sustituto de correccion ortografica o gramatical.
- Limitacion de contexto de 512 tokens: no adecuado para documentos largos ni para mantener coherencia mas alla de unas pocas frases.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento, no detallada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-AR
- Repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0
- Carpeta AR del repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0/tree/main/AR
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
