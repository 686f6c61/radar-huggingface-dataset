# olaverse/YellowMIST-Glide-1.0-INS

## Resumen

YellowMIST-Glide-1.0-INS es un modelo de prediccion de la siguiente palabra (next-word prediction / autocompletado) desarrollado por Olaverse, pensado especificamente para teclados y cajas de texto en dispositivos moviles. Cubre el grupo de lenguas brahmicas del sur de la India y Sri Lanka: tamil, malayalam, telugu, kannada, sinhala y tulu. El modelo resuelve un problema concreto: los teclados de telefono ofrecen un autocompletado deficiente o inexistente para estas lenguas, y este modelo proporciona sugerencias de texto de forma local, sin conexion y con latencia muy baja.

Tecnicamente es un transformer decoder de estilo GPT-2 con 8 capas, dimension oculta de 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens. Con 15.160.640 parametros totales, se distribuye como ONNX en int8 (unos 20 MB) y fp32, ademas de un checkpoint PyTorch. El objetivo declarado es de aproximadamente 20 ms por sugerencia en CPU, lo que lo hace viable en dispositivos sin GPU.

Su relevancia actual radica en que demuestra que un modelo de 15 millones de parametros, entrenado y calibrado por lengua, puede aportar mejoras medibles en la experiencia de escritura en lenguas infrarrepresentadas, con licencia Apache 2.0 y despliegue on-device. El repositorio original ha sido movido a `olaverse/YellowMIST-Glide-1.0` (carpeta `INS/`), y la mayoria de lenguas cuentan ya con una version 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX) |
| Idiomas soportados | tamil (tam_Taml), malayalam (mal_Mlym), telugu (tel_Telu), kannada (kan_Knda), sinhala (sin_Sinh), tulu (tcy_Knda) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx, model.onnx), PyTorch (next.pt), tokenizer.json (BPE byte-level, 16.384 tokens) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo GPT-2 con 8 capas, dimension de modelo 320 y 5 cabezas de atencion, con una ventana de contexto de 512 tokens. Usa un tokenizer BPE byte-level de 16.384 tokens. La entrada al modelo es una secuencia que comienza con un token de lengua (formateado segun `config.json`, por ejemplo `tam_Taml`) seguido del texto ya escrito; la salida son logits sobre el vocabulario en la ultima posicion, de los que se extrae la siguiente pieza de texto.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta una fase de calibracion por lengua (`calibration.json`) que ajusta el umbral de confianza para mostrar sugerencias, y la libreria `yellowmist` complementa al modelo con busqueda en haz sobre las piezas que completan una palabra a medio escribir, continuacion mientras el modelo mantiene confianza y una lista de palabras con bigramas como respaldo (`bigram/<label>.tsv.gz`). El modelo forma parte de una familia organizada por region o grupo de escritura; esta variante cubre el grupo brahmico del sur.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto para teclados y cajas de texto.
- Completado de palabras a medio escribir mediante busqueda en haz sobre las piezas del tokenizer.
- Sugerencias multi-palabra mientras el modelo mantiene un nivel de confianza suficiente.
- Control de "eagerness" (0-1) para mostrar mas o menos sugerencias; 0.5 usa el ajuste calibrado por lengua.
- Ejecucion on-device en CPU mediante ONNX Runtime, sin necesidad de GPU ni conexion.
- Soporte multilingue para seis lenguas brahmicas del sur.
- Integracion con la libreria `yellowmist` en Python, JavaScript y CLI.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Autocompletado en teclados moviles: el modelo se ejecuta en el dispositivo con ONNX Runtime y ofrece sugerencias en unos 20 ms por token, adecuado para integrarse en el flujo de escritura sin bloquear la interfaz.
- Cajas de texto en aplicaciones web y moviles: mediante la libreria `yellowmist` (Python o JavaScript) se pueden mostrar sugerencias de siguiente palabra en formularios, buscadores o chats para usuarios de tamil, malayalam, telugu, kannada, sinhala o tulu.
- Redaccion asistida en lenguas infrarrepresentadas: el modelo completa palabras y frases mientras el usuario escribe, con un umbral de confianza calibrado por lengua que reduce sugerencias erroneas.
- Aplicaciones sin conexion: al ser un modelo de ~20 MB en int8 y ejecutarse en CPU, es apto para entornos con conectividad limitada o requisitos de privacidad que impiden enviar el texto a un servidor.
- Respaldo con lista de palabras y bigramas: en escenarios donde el modelo no alcanza confianza, la libreria recurre a `bigram/<label>.tsv.gz`, lo que permite mantener sugerencias utiles en dominios con vocabulario especifico.
- Personalizacion por dominio: el notebook de fine-tuning permite continuar el preentrenamiento y ajustar el modelo con texto propio (por ejemplo, vocabulario medico o legal) para mejorar la cobertura en un nicho concreto.
- Evaluacion comparativa de teclados: el harness YellowMIST-Bench permite medir el porcentaje de pulsaciones ahorradas con Tab frente a una linea base de bigramas, util para decidir el despliegue.

## Benchmarks y rendimiento

La model card publica resultados de YellowMIST-Bench (next track) sobre texto escrito, midiendo el porcentaje de pulsaciones ahorradas con Tab. La columna "calibrated saved" corresponde a los ajustes enviados en `calibration.json`; "default" usa un corte fijo de 0.4; "bigram" es la linea base de lista de palabras mas bigramas.

| Lengua | default saved | calibrated saved | calibrated right | bigram saved | Usos |
|---|---|---|---|---|---|
| tam_Taml | 1,4 % | 5,2 % | 48,7 % | 2,2 % | glide + respaldo bigram |
| mal_Mlym | 0,6 % | 1,9 % | 50,9 % | 1,3 % | solo glide |
| tel_Telu | 1,7 % | 6,4 % | 47,8 % | 3,1 % | glide + respaldo bigram |
| kan_Knda | 0,7 % | 3,2 % | 47,0 % | 0,9 % | glide + respaldo bigram |
| sin_Sinh | 1,4 % | 5,9 % | 43,9 % | 1,4 % | glide + respaldo bigram |
| tcy_Knda | 0,5 % | 2,5 % | 44,9 % | 0,8 % | glide + respaldo bigram |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso on-device; el modelo corre en CPU. En GPU, el modelo int8 ocupa unos 20 MB de memoria y el fp32 alrededor de 60 MB, mas el overhead del runtime.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime es suficiente por el tamano del modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado, con `graph_optimization_level = ORT_ENABLE_BASIC`), libreria `yellowmist` (Python, JavaScript o CLI), y carga directa del checkpoint PyTorch (`next.pt`).
- Latencia y throughput: aproximadamente 20 ms por sugerencia segun la model card; el throughput depende del hardware y del numero de sugerencias solicitadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-INS | 15,2 M | 512 | Next-word on-device, 6 lenguas brahmicas | Apache 2.0 | Hugging Face (repo movido a YellowMIST-Glide-1.0/INS) |
| YellowMIST-Glide-1.1 | no disponible | no disponible | Version posterior para la mayoria de lenguas | no disponible | Hugging Face |
| YellowMIST-Glide-1.0 (repo principal) | 15,2 M (misma carpeta INS) | 512 | Mismos ficheros que este repositorio | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a las variantes de la propia familia YellowMIST.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en prediccion de siguiente palabra y autocompletado; no es adecuado para generacion libre, razonamiento, codigo ni dialogos complejos.
- Ventana de contexto limitada a 512 tokens, suficiente para autocompletado pero no para documentos largos.
- Cobertura linguistica restringida a seis lenguas brahmicas del sur; no soporta castellano ni otras lenguas.
- Las metricas de acierto calibrado se situan entre el 43,9 % y el 50,9 %, por lo que una parte relevante de las sugerencias mostradas puede no ser la esperada; el umbral de confianza y el respaldo bigram mitigan el problema.
- El rendimiento varia notablemente por lengua: telugu y sinhala alcanzan mayores ahorros (6,4 % y 5,9 %) que malayalam (1,9 %).
- El repositorio ha sido movido a `olaverse/YellowMIST-Glide-1.0` (carpeta `INS/`); se mantiene por compatibilidad con versiones antiguas de la libreria, pero las nuevas versiones cargan desde el repositorio nuevo.
- La model card no documenta sesgos, composicion del dataset ni proceso de filtrado; no es posible evaluar riesgos de sesgo con la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no detalladas.
- Riesgo de alucinacion acotado por la naturaleza de la tarea (sugerencias cortas), pero las sugerencias pueden ser gramaticalmente incorrectas o inadecuadas al contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-INS
- Repositorio principal (movido): https://huggingface.co/olaverse/YellowMIST-Glide-1.0
- Carpeta INS en el repositorio principal: https://huggingface.co/olaverse/YellowMIST-Glide-1.0/tree/main/INS
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
