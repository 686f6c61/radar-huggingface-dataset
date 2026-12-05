# olaverse/YellowMIST-Glide-1.0-ESA

## Resumen

YellowMIST-Glide-1.0-ESA es un modelo de prediccion de siguiente palabra (autocompletado) disenado especificamente para teclados y campos de texto en dispositivos, orientado a lenguas africanas centrales, orientales y meridionales que los teclados comerciales suelen cubrir deficientemente. Lo desarrolla olaverse y forma parte de la familia YellowMIST Glide, donde cada modelo cubre un grupo regional o de escritura concreto; este abarca el grupo `latn-africa-central-east-south` con 44 idiomas en escritura latina.

El modelo es deliberadamente pequeno: 15.160.640 parametros totales, unos 20 MB en formato int8 ONNX y aproximadamente 20 ms por sugerencia en CPU. Esto lo hace apto para ejecucion on-device sin GPU. Se distribuye bajo licencia Apache 2.0 y esta pensado para integrarse mediante la libreria `yellowmist` (Python, JavaScript y CLI), que gestiona la descarga del modelo, la seleccion de la region linguistica adecuada, el beam search sobre palabras a medio escribir y un fallback a listas de palabras con bigramas.

Su relevancia actual reside en la cobertura de idiomas de bajos recursos: 44 lenguas africanas que rara vez reciben soporte de autocompletado de calidad, con un modelo lo bastante pequeno como para ejecutarse localmente en moviles y navegadores mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo GPT-2 (transformer denso) |
| Parametros totales | 15.160.640 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX) |
| Idiomas soportados | 44 lenguas africanas en escritura latina: afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), checkpoint PyTorch (`next.pt`) |

Otros datos tecnicos: 8 capas, dimension de modelo 320, 5 cabezas de atencion, tokenizer byte-level BPE con 16.384 tokens, tamano del repositorio 0,3 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso de estilo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion, con una ventana de contexto de 512 tokens. El tokenizer es byte-level BPE con un vocabulario de 16.384 tokens. El modelo se condiciona a idioma mediante un token especial de lenguaje (por ejemplo `swh_Latn`) que se antepone al texto introducido, de modo que un unico conjunto de pesos sirve para los 44 idiomas del grupo regional.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo puede continuar su preentrenamiento y afinarse sobre texto propio mediante un cuaderno de fine-tuning, y la evaluacion se realiza con el harness YellowMIST-Bench sobre texto retenido. La innovacion principal no es arquitectonica sino de producto: un modelo diminuto calibrado por idioma que combina la prediccion neuronal con un fallback a listas de palabras y bigramas para maximizar los aciertos en teclados reales.

## Capacidades

- Prediccion de siguiente palabra y autocompletado para teclados y campos de texto.
- Finalizacion de palabras a medio escribir mediante un pequeno beam search sobre las piezas que las componen.
- Generacion continuada de sugerencias mientras el modelo mantiene confianza, con corte controlado por el parametro `eagerness` (0-1).
- Fallback a listas de palabras y bigramas por idioma cuando el modelo no alcanza el umbral de confianza.
- Soporte multilingue de 44 lenguas africanas en escritura latina con un unico modelo.
- Ejecucion on-device en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion via libreria `yellowmist` en Python, JavaScript y linea de comandos.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Teclados moviles para lenguas africanas: el modelo ofrece autocompletado en 44 idiomas con unos 20 ms por sugerencia y ~20 MB en int8, lo que permite integrarlo en aplicaciones Android o iOS sin depender de la nube.
- Campos de texto en navegador: mediante ONNX Runtime Web o la libreria JavaScript, se puede ofrecer prediccion de siguiente palabra en formularios y editores web para usuarios de estas lenguas, con inferencia local y sin enviar el texto a un servidor.
- Aplicaciones de mensajeria de bajos recursos: al ejecutarse en CPU y ocupar poco espacio, encaja en clientes de chat ligeros donde el ahorro de pulsaciones (hasta un 15,9% en lin_Latn segun la model card) mejora la experiencia de escritura.
- Procesamiento de texto en localidad con conectividad limitada: el modelo no requiere red una vez descargado, lo que resulta adecuado para despliegues en zonas con conectividad intermitente.
- Investigacion linguistica y de accesibilidad: sirve como base para estudiar la prediccion de texto en lenguas de bajos recursos y para experimentar con calibracion por idioma usando el harness YellowMIST-Bench.
- Fine-tuning sobre dominios especificos: el cuaderno de fine-tuning permite adaptar el modelo a vocabulario propio (por ejemplo, terminologia medica o administrativa en una lengua concreta) manteniendo el despliegue on-device.
- Asistentes de escritura en aplicaciones de accesibilidad: la finalizacion de palabras y la sugerencia controlada por `eagerness` pueden ayudar a usuarios con dificultades motoras a reducir pulsaciones.

## Benchmarks y rendimiento

La model card publica resultados de YellowMIST-Bench (pista de siguiente palabra) sobre texto retenido, medidos como porcentaje de pulsaciones ahorradas con Tab. Se comparan el modo por defecto (corte fijo 0,4), el modo calibrado (ajustes de `calibration.json`) y una linea base de lista de palabras con bigramas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Acierto calibrado | Ahorro bigrama |
|---|---|---|---|---|
| afr_Latn | 1,7% | 3,7% | 48,0% | 2,2% |
| swh_Latn | 2,7% | 3,4% | 52,8% | 2,5% |
| som_Latn | 4,7% | 7,8% | 48,8% | 4,1% |
| plt_Latn | 3,7% | 7,8% | 56,2% | 4,1% |
| kin_Latn | 5,4% | 9,1% | 54,0% | 4,8% |
| xho_Latn | 1,7% | 3,4% | 67,0% | 3,9% |
| zul_Latn | 1,5% | 6,0% | 45,2% | 4,3% |
| nya_Latn | 3,3% | 7,2% | 48,7% | 4,4% |
| sna_Latn | 2,0% | 4,6% | 54,0% | 3,3% |
| sot_Latn | 3,1% | 5,4% | 42,7% | 1,8% |
| gaz_Latn | 2,1% | 3,7% | 38,2% | 2,8% |
| lug_Latn | 2,9% | 4,9% | 59,5% | 3,9% |
| run_Latn | 4,5% | 7,6% | 44,8% | 3,7% |
| crs_Latn | 1,1% | 2,7% | 30,5% | 1,3% |
| lin_Latn | 12,4% | 15,9% | 60,3% | 2,7% |
| tso_Latn | 1,4% | 3,9% | 53,8% | 2,9% |
| nde_Latn | 0,3% | 2,5% | 25,5% | 2,0% |
| mfe_Latn | 0,8% | 2,9% | 41,9% | 1,8% |
| tsn_Latn | 1,5% | 3,2% | 52,2% | 1,8% |
| ndo_Latn | 1,2% | 4,7% | 41,9% | 3,5% |
| rcf_Latn | 0,1% | 0,7% | 22,9% | 0,3% |
| ven_Latn | 0,7% | 1,0% | 38,6% | 0,9% |
| nso_Latn | 1,5% | 1,9% | 46,9% | 1,2% |

Los resultados del resto de idiomas del grupo no aparecen completos en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, algo esperable dado que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa aproximadamente 20 MB y el fp32 en torno a 60 MB.
- GPU recomendadas: no aplica; la inferencia esta pensada para CPU mediante ONNX Runtime.
- GPU de consumo: irrelevante para este modelo; cualquier CPU moderna es suficiente.
- Opciones de despliegue: ONNX Runtime (CPU) directamente, o la libreria `yellowmist` en Python, JavaScript y CLI, que gestiona descarga, seleccion de region y calibracion.
- Latencia y throughput: aproximadamente 20 ms por sugerencia en CPU segun la model card; el throughput exacto no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-ESA | 15,2 M | 512 | Autocompletado multilingue on-device (44 lenguas africanas) | Apache 2.0 | Hugging Face, ONNX |
| Otros modelos de la familia YellowMIST Glide (otras regiones) | ~15 M | 512 | Autocompletado por grupo regional | Apache 2.0 | Hugging Face |
| Modelos de autocompletado de teclados comerciales | No disponible | No disponible | Prediccion de texto propietaria | Propietaria | Solo en sus productos |

No se dispone de datos publicos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para prediccion de siguiente palabra y autocompletado; no es un modelo de chat, razonamiento ni generacion larga de texto.
- La ventana de contexto es de 512 tokens, suficiente para autocompletado pero no para documentos largos.
- Los ahorros de pulsaciones son modestos en varios idiomas (por ejemplo, rcf_Latn con 0,7% calibrado o ven_Latn con 1,0%), y el acierto calibrado baja hasta el 22,9% en rcf_Latn, lo que limita la utilidad en esas lenguas.
- Puede producir sugerencias incorrectas o inapropiadas; el mecanismo de confianza y el fallback a bigramas mitigan pero no eliminan este riesgo.
- La cobertura se limita a 44 lenguas africanas en escritura latina; no cubre otras escrituras ni idiomas fuera de ese grupo.
- No se documentan sesgos especificos ni evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento, no detalladas.
- El rendimiento depende de la calibracion por idioma; usar el modo por defecto con corte fijo 0,4 reduce el ahorro frente al modo calibrado.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-ESA
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
