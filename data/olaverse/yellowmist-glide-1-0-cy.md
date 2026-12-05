# olaverse/YellowMIST-Glide-1.0-CY

## Resumen

YellowMIST-Glide-1.0-CY es un modelo de predicción de la siguiente palabra y autocompletado diseñado específicamente para teclados y cajas de texto en dispositivos. Lo desarrolla olaverse (Olaverse Labs) y forma parte de la familia YellowMIST Glide, en la que cada variante cubre una región o grupo de escrituras; esta versión concreta cubre el grupo cirílico con 55 idiomas. El problema que aborda es la baja calidad de los teclados móviles en lenguas minoritarias o de bajos recursos, para las que los sistemas comerciales apenas ofrecen sugerencias útiles.

El modelo es deliberadamente pequeño: 15.160.640 parámetros totales, un decodificador estilo GPT-2 de 8 capas con dimensión 320, 5 cabezas de atención y una ventana de contexto de 512 tokens. Se distribuye en ONNX (int8 y fp32) y en un checkpoint PyTorch, con un tokenizador BPE a nivel de byte de 16.384 tokens. Su relevancia actual reside en que demuestra que un modelo de ~20 MB en int8 puede ejecutarse en la CPU del propio dispositivo con latencias de aproximadamente 20 ms por sugerencia, sin depender de la nube.

La licencia Apache 2.0 y la inclusión de herramientas de ajuste fino lo hacen apto tanto para integración en productos comerciales como para adaptación a dominios o lenguas específicas. No es un modelo de propósito general ni un asistente conversacional: su tarea es completar texto mientras se escribe, con un mecanismo de calibración por idioma y un respaldo basado en listas de palabras y bigramas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador transformer estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parámetros totales | 15.160.640 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | int8 (ONNX), fp32 (ONNX); checkpoint PyTorch |
| Idiomas soportados | 55 lenguas de escritura cirílica (rus, ukr, bul, srp, kaz, mkd, bel, khk, tgk, uzn, kir, tat, bak, kaa, sah, udm, che, rue, mhr, oss, uig, tyv, chv, entre otras) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx, model.onnx), PyTorch (next.pt), tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura es un decodificador transformer autorregresivo de estilo GPT-2 con 8 capas, dimensión de modelo 320, 5 cabezas de atención y contexto máximo de 512 tokens. El tokenizador es un BPE a nivel de byte con un vocabulario de 16.384 tokens, lo que permite representar cualquier texto de entrada sin tokens desconocidos. El modelo se condiciona mediante un token de idioma (por ejemplo, `rus_Cyrl`) que se antepone al texto tecleado, de modo que una única red cubre las 55 lenguas del grupo cirílico.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona la posibilidad de continuar el preentrenamiento y ajustar el modelo con un cuaderno de Colab, lo que sugiere un pipeline de entrenamiento reproducible. La innovación destacable no está en la arquitectura sino en el sistema de inferencia que la acompaña: la librería yellowmist completa la palabra a medio escribir mediante una búsqueda en haz sobre las piezas que la componen, continúa generando mientras la confianza supera un umbral, recurre a una lista de palabras y bigramas como respaldo y aplica ajustes calibrados por idioma desde `calibration.json`. El parámetro `eagerness` (0-1) controla cuántas sugerencias se muestran.

## Capacidades

- Predicción de la siguiente palabra y autocompletado de texto mientras se escribe, orientado a teclados y cajas de texto.
- Completado de palabras a medio escribir mediante búsqueda en haz sobre los fragmentos que las componen.
- Generación de texto autorregresiva estándar a partir de un prompt con token de idioma.
- Cobertura multilingüe de 55 lenguas cirílicas con un único conjunto de pesos condicionado por token de idioma.
- Ejecución en dispositivo (on-device) sobre CPU mediante ONNX Runtime, sin necesidad de GPU ni de conexión.
- Ajuste fino y continuación de preentrenamiento sobre texto propio mediante cuaderno de Colab.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados móviles para lenguas cirílicas minoritarias: el modelo ofrece sugerencias en ~20 ms por pulsación en la CPU del teléfono, con un peso de ~20 MB en int8, lo que lo hace viable en dispositivos de gama baja donde los teclados comerciales no cubren estas lenguas.
- Autocompletado en cajas de texto de aplicaciones web o de escritorio: la integración vía la librería yellowmist (Python, JavaScript o CLI) permite añadir sugerencias al escribir sin infraestructura de servidor, usando el respaldo de bigramas cuando el modelo no alcanza confianza suficiente.
- Procesamiento de texto en localidades con varias lenguas cirílicas: un único modelo cubre ruso, ucraniano, búlgaro, serbio, kazajo, kirguís, tártaro y otras, lo que simplifica el despliegue en productos multiidioma de la región.
- Asistencia a la escritura en entornos sin conectividad: al ejecutarse íntegramente en el dispositivo, es adecuado para aplicaciones de campo, administración pública o educación en zonas con red limitada.
- Investigación en modelado de lenguaje de bajos recursos: su tamaño reducido y su licencia Apache 2.0 permiten experimentar con ajuste fino sobre corpus pequeños de lenguas infrarrepresentadas y comparar con la línea base de bigramas incluida.
- Filtrado y normalización de texto tecleado en formularios: la calibración por idioma y el umbral de confianza permiten decidir cuándo mostrar una sugerencia y cuándo no, reduciendo falsos positivos en entradas cortas.
- Componente de accesibilidad: la predicción de palabras reduce el número de pulsaciones necesarias, lo que resulta útil en sistemas de entrada asistida o para usuarios con dificultades motoras.

## Benchmarks y rendimiento

Los datos publicados corresponden a YellowMIST-Bench (pista de siguiente palabra) sobre texto reservado, midiendo el porcentaje de pulsaciones ahorradas con Tab. La columna "calibrado" refleja los ajustes de `calibration.json`; "por defecto" usa un corte fijo de 0,4; "bigram" es la línea base de lista de palabras más bigramas.

| Idioma | Por defecto (ahorro) | Calibrado (ahorro) | Calibrado (acierto) | Bigram (ahorro) | Configuración |
|---|---|---|---|---|---|
| rus_Cyrl | 1,0% | 2,3% | 35,8% | 1,3% | glide + respaldo bigram |
| ukr_Cyrl | 1,0% | 1,0% | 62,1% | 3,0% | solo glide |
| bul_Cyrl | 1,2% | 1,7% | 58,1% | 1,5% | solo glide |
| srp_Cyrl | 0,5% | 2,3% | 45,8% | 1,8% | glide + respaldo bigram |
| kaz_Cyrl | 2,0% | 5,6% | 53,6% | 3,3% | glide + respaldo bigram |
| mkd_Cyrl | 1,4% | 2,0% | 60,0% | 2,1% | glide + respaldo bigram |
| bel_Cyrl | 1,2% | 2,9% | 43,0% | 2,2% | glide + respaldo bigram |
| khk_Cyrl | 0,8% | 0,6% | 63,6% | 2,1% | solo glide |
| tgk_Cyrl | 2,1% | 2,7% | 61,8% | 2,2% | solo glide |
| uzn_Cyrl | 2,4% | 6,7% | 43,8% | 4,2% | glide + respaldo bigram |
| kir_Cyrl | 2,2% | 5,2% | 51,6% | 3,8% | glide + respaldo bigram |
| tat_Cyrl | 1,7% | 2,2% | 71,2% | 2,4% | solo glide |
| bak_Cyrl | 1,4% | 2,3% | 51,5% | 2,1% | glide + respaldo bigram |
| kaa_Cyrl | 1,4% | 3,6% | 36,8% | 2,4% | glide + respaldo bigram |
| sah_Cyrl | 5,8% | 7,4% | 48,4% | 2,7% | glide + respaldo bigram |
| udm_Cyrl | 0,6% | 4,7% | 47,3% | 2,9% | glide + respaldo bigram |
| che_Cyrl | 0,2% | 1,3% | 48,3% | 1,4% | solo bigram |
| rue_Cyrl | 0,6% | 2,2% | 35,1% | 2,0% | glide + respaldo bigram |
| mhr_Cyrl | 0,2% | 3,8% | 54,3% | 3,8% | glide + respaldo bigram |
| oss_Cyrl | 1,2% | 3,2% | 46,0% | 2,8% | glide + respaldo bigram |
| uig_Cyrl | 0,6% | 0,6% | 30,8% | 2,9% | solo glide (muestra pequeña, 10 párrafos) |
| tyv_Cyrl | 2,3% | 8,8% | 48,0% | 5,6% | glide + respaldo bigram |
| chv_Cyrl | 1,1% | 1,1% | 65,6% | 2,8% | solo glide |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa aproximadamente 20 MB y el fp32 en torno a 60 MB, ejecutándose en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica; el diseño es para inferencia en CPU en dispositivo.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores y teléfonos de gama baja; no necesita aceleración dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado), librería yellowmist (Python, JavaScript y CLI), checkpoint PyTorch para ajuste fino; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 20 ms por sugerencia en CPU según la model card; el throughput no se especifica, pero la ventana de 512 tokens y el tamaño reducido permiten procesar prompts cortos de forma interactiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-CY | 15,2 M | 512 | Predicción de siguiente palabra / autocompletado | Apache 2.0 | Hugging Face |
| YellowMIST Glide (otras variantes regionales) | ~15 M (por variante) | 512 | Igual, otros grupos de escritura | Apache 2.0 | Hugging Face |
| Línea base bigram (incluida en yellowmist) | No aplica | No aplica | Autocompletado por lista de palabras y bigramas | Apache 2.0 | Incluida en la librería |

No se dispone en la información proporcionada de datos de otros modelos comparables de predicción de teclado con los que contrastar parámetros, contexto y rendimiento; la comparación cuantitativa se limita a la línea base de bigramas publicada en YellowMIST-Bench.

## Limitaciones y advertencias

- El modelo está especializado en autocompletado y predicción de la siguiente palabra; no es adecuado como modelo de propósito general, razonamiento, código ni matemáticas.
- La ventana de contexto es de solo 512 tokens, suficiente para texto tecleado pero insuficiente para documentos largos o conversaciones extensas.
- El rendimiento es muy desigual entre lenguas: el ahorro calibrado oscila entre el 0,6% (khk_Cyrl, uig_Cyrl) y el 8,8% (tyv_Cyrl), y en che_Cyrl el sistema recurre únicamente a bigramas por falta de confianza del modelo.
- Algunos idiomas cuentan con muestras de evaluación pequeñas (uig_Cyrl con 10 párrafos), por lo que sus métricas tienen alta incertidumbre.
- Riesgo de sugerencias incorrectas o inapropiadas: el acierto calibrado se sitúa entre el 30,8% y el 71,2% según la lengua, de modo que una parte relevante de las sugerencias mostradas no coincide con lo que el usuario iba a escribir.
- No se han documentado en la información disponible sesgos específicos ni la composición del corpus de entrenamiento, lo que dificulta auditar sesgos de género, dialectales o políticos.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero no se ofrecen garantías ni soporte; conviene validar el comportamiento en cada lengua antes de producción.
- La integración recomendada depende de la librería yellowmist y de los archivos de calibración y bigramas; usar solo el ONNX sin ese sistema reduce la calidad de las sugerencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-CY
- Documentación: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
