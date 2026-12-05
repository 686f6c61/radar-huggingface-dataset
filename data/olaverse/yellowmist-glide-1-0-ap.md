# olaverse/YellowMIST-Glide-1.0-AP

## Resumen

YellowMIST-Glide-1.0-AP es un modelo de prediccion de siguiente palabra y autocompletado disenado especificamente para teclados y cajas de texto en dispositivos, orientado a lenguas que los teclados de telefonia movil cubren deficientemente. Lo desarrolla olaverse (Olaverse Labs) y forma parte de la familia YellowMIST Glide, donde cada modelo cubre un grupo regional o de escritura; esta variante concreta corresponde al grupo latn-asia-pacific y cubre 111 lenguas.

El modelo resuelve un problema acotado pero practico: sugerir la continuacion de texto mientras el usuario escribe, con una huella minima. Con aproximadamente 15,16 millones de parametros y unos 20 MB en formato int8 ONNX, esta pensado para ejecutarse en el propio dispositivo (CPU, via ONNX Runtime) con una latencia declarada de unos 20 ms por sugerencia.

Tecnicamente es un decoder estilo GPT-2 de 8 capas, dimension 320, 5 cabezas de atencion y una longitud de contexto de 512 tokens, con tokenizador BPE a nivel de byte de 16.384 tokens. Su relevancia actual reside en la cobertura multilingue amplia (muchas lenguas del Pacifico y del sudeste asiatico habitualmente desatendidas) combinada con un coste computacional muy bajo y una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo GPT-2 (transformer), 8 capas, d=320, 5 cabezas |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX); checkpoint PyTorch original |
| Idiomas soportados | 111 lenguas del grupo latn-asia-pacific (ace, ban, ben, ceb, eng, fil, guj, hin, ind, jav, jpn, kan, mal, mar, mri, pan, sun, tam, tel, urd, vie, zsm, entre otras) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx, model.onnx), PyTorch (next.pt), safetensors, tokenizer.json |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de estilo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, sobre un tokenizador BPE a nivel de byte con un vocabulario de 16.384 tokens. La ventana de contexto es de 512 tokens, suficiente para el caso de uso previsto (texto que se esta escribiendo en una caja de entrada). La inferencia se plantea como prediccion del siguiente token a partir de una secuencia que comienza con un token de lenguaje (por ejemplo `ind_Latn`) seguido del texto ya tecleado.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles. El modelo se distribuye con artefactos para inferencia en dispositivo (ONNX int8 y fp32) y un checkpoint PyTorch para continuar el preentrenamiento o hacer fine-tuning mediante un cuaderno publicado por el autor. La libreria `yellowmist` anade logica de postprocesado: finalizacion de la palabra a medio escribir mediante una busqueda beam sobre las piezas que la componen, continuacion mientras el modelo mantiene confianza, respaldo a una lista de palabras y bigramas (`bigram/<label>.tsv.gz`) y ajustes de calibracion por idioma (`calibration.json`).

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto en tiempo real para teclados y cajas de entrada.
- Finalizacion de palabras parcialmente escritas mediante beam search sobre piezas del tokenizador.
- Generacion de sugerencias multi-palabra mientras el modelo mantiene un nivel de confianza suficiente.
- Control de "eagerness" (0-1) para ajustar cuantas sugerencias se muestran; 0.5 usa el valor calibrado por idioma.
- Soporte multilingue amplio: 111 lenguas del grupo latn-asia-pacific, incluyendo indonesio, javanes, sundanes, tagalo, cebuano, vietnamita, malayo, hindi, urdu, tamil, telugu, marati, gujarati, bengali, maori, hawaiano, samoano y otras.
- Ejecucion en dispositivo via ONNX Runtime en CPU, sin dependencia de servidor.
- Fallback a lista de palabras y bigramas cuando el modelo no alcanza confianza suficiente.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; su alcance es exclusivamente la prediccion de texto.

## Casos de uso

- Teclados moviles para lenguas desatendidas: integrar el modelo en el teclado de Android o iOS para ofrecer autocompletado en lenguas del Pacifico y sudeste asiatico que los teclados comerciales no cubren, con ~20 MB de huella y ~20 ms por sugerencia.
- Cajas de texto en aplicaciones web: usar la libreria `yellowmist` en el navegador o en el backend para sugerir continuaciones mientras el usuario escribe, reduciendo pulsaciones en formularios y buscadores.
- Redaccion asistida en dispositivos de gama baja: al ejecutarse en CPU con ONNX Runtime int8, puede desplegarse en telefonos y equipos sin GPU, manteniendo la privacidad del texto tecleado.
- Localizacion de productos para mercados emergentes: incorporar autocompletado en indonesio, javanes, tagalo o vietnamita en aplicaciones de mensajeria o comercio, donde los teclados genericos rinden mal.
- Investigacion en PLN de bajos recursos: servir como punto de partida para fine-tuning sobre corpus propios de lenguas minoritarias, usando el cuaderno de ajuste publicado por el autor.
- Evaluacion comparativa de autocompletado: emplear el arnes YellowMIST-Bench para medir ahorro de pulsaciones y precision de sugerencias frente a lineas base de bigramas en distintos idiomas.
- Sistemas de accesibilidad: ofrecer prediccion de texto a usuarios con dificultades motoras, donde cada pulsacion evitada supone una mejora directa de usabilidad, con la posibilidad de ajustar la eagerness para mostrar mas o menos sugerencias.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (pista de siguiente palabra) sobre texto mecanografiado, medidos como porcentaje de pulsaciones ahorradas con Tab. "Default" corresponde a Glide con umbral fijo de 0,4; "calibrado" usa los ajustes de `calibration.json`; "bigram" es la linea base de lista de palabras mas bigramas.

| Idioma | Ahorro default | Ahorro calibrado | Precision calibrada | Ahorro bigram | Uso |
|---|---|---|---|---|---|
| vie_Latn | 1,6% | 2,3% | 53,5% | 0,5% | glide + fallback bigram |
| ind_Latn | 2,2% | 5,1% | 45,8% | 3,6% | glide + fallback bigram |
| zsm_Latn | 2,9% | 6,4% | 53,3% | 4,5% | glide + fallback bigram |
| fil_Latn | 2,6% | 5,0% | 57,7% | 2,2% | glide + fallback bigram |
| uzn_Latn | 9,9% | 19,7% | 53,3% | 8,1% | glide + fallback bigram |
| jav_Latn | 4,0% | 4,0% | 52,1% | 1,5% | solo glide |
| ceb_Latn | 3,6% | 5,6% | 57,5% | 2,1% | glide + fallback bigram |
| bew_Latn | 0,5% | 0,7% | 45,2% | 0,8% | glide + fallback bigram |
| sun_Latn | 1,8% | 4,8% | 40,5% | 3,0% | glide + fallback bigram |
| hin_Latn | 2,5% | 3,7% | 54,3% | 1,8% | glide + fallback bigram |
| mww_Latn | 4,4% | 5,9% | 53,3% | 0,9% | glide + fallback bigram |
| mri_Latn | 1,4% | 2,4% | 38,1% | 0,5% | glide + fallback bigram |
| haw_Latn | 2,4% | 4,4% | 51,0% | 1,3% | glide + fallback bigram |
| hif_Latn | 1,9% | 2,4% | 58,3% | 1,3% | glide + fallback bigram |
| smo_Latn | 2,3% | 4,2% | 51,1% | 1,7% | glide + fallback bigram |
| lus_Latn | 2,4% | 2,3% | 61,8% | 1,1% | glide + fallback bigram |
| nrm_Latn | 22,2% | 23,8% | 49,8% | 5,6% | glide + fallback bigram |
| cnh_Latn | 2,7% | 4,0% | 50,3% | 1,7% | glide + fallback bigram |
| urd_Latn | 0,5% | 1,1% | no disponible | no disponible | glide + fallback bigram |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU. En GPU, el consumo es despreciable (por debajo de 1 GB en int8).
- Huella en disco: aproximadamente 20 MB en int8 ONNX; el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente, pero no aporta ventaja practica frente a CPU.
- Cabe en cualquier dispositivo consumer: telefonos moviles, Raspberry Pi, portatiles de gama baja y navegadores (via ONNX Runtime Web).
- Opciones de despliegue: ONNX Runtime (CPU), libreria `yellowmist` (Python y npm), CLI `yellowmist suggest`; tambien es posible cargar el checkpoint PyTorch `next.pt`.
- Latencia y throughput: aproximadamente 20 ms por sugerencia segun la model card, con cuantizacion int8.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La categoria (autocompletado multilingue en dispositivo para lenguas de bajos recursos) no cuenta con referencias estandar publicas en este contexto. Como referencia interna, la propia model card compara Glide contra una linea base de bigramas por idioma (columna "bigram saved" de la tabla anterior), que es la comparacion mas directa disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YellowMIST-Glide-1.0-AP | 15,16 M | 512 | Apache 2.0 | Hugging Face, ONNX + PyTorch |
| Linea base bigram (por idioma) | no aplica | no aplica | no disponible | incluida en el paquete |
| Otros modelos de autocompletado | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de proposito muy especifico: no es un modelo de chat, razonamiento, codigo ni matematicas; usarlo fuera del autocompletado producira resultados pobres.
- Ventana de contexto limitada a 512 tokens, adecuada para cajas de texto pero insuficiente para documentos largos.
- Cobertura desigual entre idiomas: el ahorro de pulsaciones calibrado varia desde el 0,7% (bew_Latn) hasta el 23,8% (nrm_Latn), y la precision de sugerencias oscila entre el 38,1% y el 61,8%, lo que implica una tasa notable de sugerencias incorrectas en algunas lenguas.
- Riesgo de sugerencias erroneas o inadecuadas que el usuario debe descartar; la eagerness y la calibracion por idioma mitigan pero no eliminan este comportamiento.
- No se documentan en la informacion disponible los sesgos del dataset de entrenamiento ni su composicion, lo que dificulta evaluar riesgos de representacion por lengua o variedad dialectal.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no detalladas en la model card.
- El rendimiento declarado (latencia, ahorro de pulsaciones) procede de mediciones del propio autor; no se han publicado evaluaciones independientes.
- El modelo se apoya en la libreria `yellowmist` para el postprocesado (finalizacion de palabra, fallback a bigramas, calibracion); usarlo directamente via ONNX Runtime sin esa capa ofrece una funcionalidad mas limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-AP
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
