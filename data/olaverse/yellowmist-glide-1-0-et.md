# olaverse/YellowMIST-Glide-1.0-ET

## Resumen

YellowMIST-Glide-1.0-ET es un modelo de predicción de siguiente palabra y autocompletado diseñado específicamente para teclados y cajas de texto en dispositivos. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST Glide, donde cada modelo cubre una región o grupo de escrituras; en este caso, el grupo etiópico, con soporte para amhárico (amh_Ethi) y tigriña (tir_Ethi). El objetivo es cubrir lenguas que los teclados de telefonía atienden deficientemente, ejecutándose íntegramente en el dispositivo.

El modelo tiene 15.160.640 parámetros y una arquitectura decoder tipo GPT-2 con 8 capas, dimensión 320, 5 cabezas de atención y una ventana de contexto de 512 tokens. Se distribuye en ONNX int8 (unos 20 MB) y fp32, además de un checkpoint PyTorch, y según el autor produce sugerencias en torno a 20 ms por inferencia en CPU. La licencia es Apache 2.0.

Es relevante porque demuestra que un modelo de menos de 16 millones de parámetros, cuantizado a int8 y ejecutado con ONNX Runtime en CPU, puede aportar autocompletado útil en lenguas de bajos recursos, un nicho que los modelos grandes generalistas no cubren de forma práctica por tamaño y latencia. El repositorio original ha sido movido a `olaverse/YellowMIST-Glide-1.0` (carpeta `ET/`), y la mayoría de idiomas usan ya la versión 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo GPT-2, 8 capas, d=320, 5 cabezas |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX); checkpoint PyTorch en `next.pt` |
| Idiomas soportados | amhárico (`amh_Ethi`) y tigriña (`tir_Ethi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.onnx`), PyTorch (`next.pt`), tokenizer JSON |

## Arquitectura y entrenamiento

El modelo es un decoder transformer autorregresivo de estilo GPT-2 con 8 capas, dimensión de modelo 320 y 5 cabezas de atención, con una ventana de contexto de 512 tokens. El tokenizador es un BPE a nivel de bytes con 16.384 tokens. La inferencia se plantea como predicción de siguiente token: se antepone un token de idioma (formateado como `amh_Ethi` o `tir_Ethi` según `config.json`) al texto ya escrito y se toma la distribución de logits en la última posición para sugerir la continuación.

El modelo está pensado como componente de un sistema mayor: la librería `yellowmist` añade la lógica de completar la palabra a medio escribir mediante una pequeña búsqueda en haz sobre las piezas que la componen, continúa generando mientras el modelo tiene confianza suficiente, recurre a una lista de palabras y bigramas (`bigram/<label>.tsv.gz`) como respaldo y aplica ajustes de calibración por idioma desde `calibration.json`. El parámetro `eagerness` (0-1) controla cuántas sugerencias se muestran, con 0.5 como valor calibrado por defecto. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Sí se indica que el texto de evaluación no se solapa con el de entrenamiento (sin tramos compartidos de 13 palabras) y que existe un cuaderno de ajuste fino para continuar el preentrenamiento y afinar los modelos sobre texto propio.

## Capacidades

- Predicción de siguiente palabra y autocompletado de texto para teclados en amhárico y tigriña.
- Completado de palabras a medio escribir mediante búsqueda en haz sobre piezas del tokenizador.
- Generación de texto corto autorregresiva a nivel de token (pipeline `text-generation`).
- Ejecución en dispositivo (on-device) con ONNX Runtime en CPU, sin dependencia de servidor.
- Ajuste de agresividad de sugerencias mediante el parámetro `eagerness` (0-1).
- Respaldo a lista de palabras y bigramas cuando el modelo no alcanza suficiente confianza.
- Soporte multilingüe limitado a dos lenguas del grupo etiópico.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Teclados móviles para amhárico y tigriña: integración como motor de sugerencias en el teclado mediante la librería `yellowmist`, con inferencia local de unos 20 ms por sugerencia y un modelo int8 de unos 20 MB que no requiere conexión.
- Autocompletado en cajas de texto de aplicaciones: el modelo puede ofrecer continuaciones de palabra o frase mientras el usuario escribe, con el respaldo bigrama para evitar sugerencias erróneas cuando la confianza es baja.
- Aplicaciones de mensajería en regiones etiópicas: reducir pulsaciones en la escritura diaria gracias a la finalización de palabras a medio escribir y a la generación de continuaciones calibradas por idioma.
- Formularios y búsquedas en dispositivos de gama baja: al ejecutarse en CPU con ONNX Runtime y ocupar unos 20 MB, encaja en terminales con recursos limitados donde no caben modelos mayores.
- Accesibilidad y escritura asistida: el ajuste de `eagerness` permite mostrar más o menos sugerencias según el perfil del usuario, útil para personas con dificultades motoras o de escritura.
- Procesamiento de texto offline: al no depender de red, sirve para aplicaciones en entornos con conectividad intermitente o requisitos de privacidad que impiden enviar texto a servidores.
- Base para ajuste fino en otras lenguas o dominios: el cuaderno de fine-tuning permite continuar el preentrenamiento y adaptar el modelo a vocabulario específico (por ejemplo, terminología médica o administrativa) manteniendo el despliegue on-device.

## Benchmarks y rendimiento

Resultados publicados en la model card con YellowMIST-Bench (pista de siguiente palabra), sobre texto reservado. "Default" es Glide con corte fijo de 0.4; "calibrated" son los ajustes de `calibration.json`; "bigram" es la línea base de lista de palabras más bigramas. La métrica "saved" es la proporción de pulsaciones ahorradas con Tab; "right" es la proporción de sugerencias correctas.

| Idioma | default saved | calibrated saved | calibrated right | bigram saved | Uso |
|---|---|---|---|---|---|
| `amh_Ethi` | 1,3 % | 3,1 % | 60,7 % | 0,2 % | solo glide |
| `tir_Ethi` | 0,6 % | 2,4 % | 51,2 % | 0,4 % | glide + respaldo bigrama |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso típico, ya que la inferencia recomendada es en CPU con ONNX Runtime; el modelo int8 ocupa unos 20 MB en disco y una huella de memoria del orden de decenas de MB.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU. En GPU podría ejecutarse con ONNX Runtime, pero no se documentan requisitos.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y sistemas embebidos por su tamaño.
- Opciones de despliegue: ONNX Runtime (recomendado), librería `yellowmist` en Python (`pip install yellowmist`), paquete npm `yellowmist` y CLI `yellowmist suggest`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor indica aproximadamente 20 ms por sugerencia en el dispositivo; no se publican cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, los modelos de autocompletado on-device suelen ser de tamaño muy reducido (decenas de millones de parámetros o menos) y están especializados por lengua o script; este modelo se sitúa en ese rango con 15,16 M de parámetros, contexto de 512 tokens y licencia Apache 2.0, pero no se aportan métricas de terceros para una comparación numérica.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| YellowMIST-Glide-1.0-ET | 15,16 M | 512 | Apache 2.0 | ONNX, PyTorch |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura lingüística muy limitada: solo amhárico y tigriña; no es un modelo generalista.
- Contexto corto (512 tokens), adecuado para autocompletado pero no para documentos largos.
- Rendimiento modesto en términos absolutos: 3,1 % de pulsaciones ahorradas en amhárico y 2,4 % en tigriña con calibración, con una tasa de acierto del 60,7 % y 51,2 % respectivamente.
- Riesgo de sugerencias incorrectas o poco naturales; el sistema mitiga con umbral de confianza y respaldo bigrama, pero no lo elimina.
- No se documentan sesgos específicos; al entrenarse sobre texto de dominio general, puede reflejar sesgos presentes en los corpus utilizados.
- Riesgo de alucinación a nivel de token: puede proponer continuaciones plausibles pero incorrectas, especialmente en dominios especializados.
- Repositorio movido: este ID se mantiene por compatibilidad con versiones antiguas de la librería; las versiones nuevas cargan desde `olaverse/YellowMIST-Glide-1.0` y la mayoría de idiomas usan ya `olaverse/YellowMIST-Glide-1.1`.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, no detalladas en la información disponible.
- No apto para tareas de razonamiento, código, matemáticas o agentes; su función es exclusivamente la predicción de siguiente palabra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-ET
- Repositorio actualizado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0 (carpeta `ET/`)
- Versión 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentación: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
