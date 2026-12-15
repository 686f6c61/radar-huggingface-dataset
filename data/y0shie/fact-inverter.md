# Y0shie/fact-inverter

## Resumen

Fact Inverter es un modelo de generacion de texto secuencia-a-secuencia derivado de `google/flan-t5-base` que reescribe titulares de noticias y frases para invertir su significado, reformulando la historia en lugar de limitarse a sustituir una palabra por su antonimo. Lo desarrolla Y0shie (Yoshitsugu Kosaka) como parte del proyecto artistico Fact Inverter Pro, exhibido en el KIKK Festival 2024, y se distribuye con licencia MIT y pesos ONNX cuantizados en int8 para ejecutarse directamente en el navegador mediante Transformers.js.

El modelo resuelve un problema concreto de generacion de contradicciones controladas: dado un titular, produce una version coherente y gramaticalmente correcta que afirma lo contrario manteniendo el tema. Con aproximadamente 275 MB en su version cuantizada, esta pensado para despliegue en cliente (extension de Chrome, demos web) sin infraestructura de servidor. Su relevancia practica radica en que sirve como generador de pares de contradiccion para investigacion en NLP, deteccion de desinformacion y aplicaciones de satira.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), base `google/flan-t5-base` |
| Parametros totales | No disponible (el modelo base flan-t5-base tiene ~250 M; el repo ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamica por canal (ONNX); pesos en precision completa tambien evaluados |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (Transformers.js); safetensors no disponible |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-base`, un transformer encoder-decoder con atencion completa, y se afina mediante supervised fine-tuning sobre pares de frases y titulares invertidos. El conjunto de entrenamiento combina aproximadamente 3.000 inversiones de titulares escritas a mano que reformulan la historia completa (por ejemplo, "Stocks Hit All-Time High as Tech Rally Continues" pasa a "Markets Tumble to Yearly Low as Tech Sell-Off Deepens") y unas 6.100 inversiones de frases ordinarias filtradas con `roberta-large-mnli` para conservar unicamente contradicciones reales. Cada par se usa tambien en orden inverso y los titulares se sobremuestrean 2x.

El entrenamiento se realizo durante 4 epocas con tasa de aprendizaje 3e-4 y tamano de lote 16, seleccionando el mejor checkpoint por perdida de validacion (epoca 2). La exportacion se hizo con Optimum aplicando cuantizacion int8 dinamica por canal. El modelo usa dos prefijos de prompt: `flip headline: ` para titulares (reencuadra la historia) e `invert: ` para frases comunes (edicion minima). La decodificacion por muestreo produce una inversion distinta en cada llamada, mientras que la busqueda por haz (`num_beams: 4`) genera inversiones mas literales y seguras.

## Capacidades

- Generacion de texto secuencia-a-secuencia en ingles con dos modos: reescritura de titulares (`flip headline: `) e inversion de frases (`invert: `).
- Generacion de contradicciones controladas: el modelo produce afirmaciones que contradicen la entrada manteniendo el tema.
- Decodificacion configurable: muestreo (temperatura 0,8, top_p 0,9) para variabilidad o busqueda por haz para mayor literalidad.
- Ejecucion en navegador mediante Transformers.js con pesos ONNX int8 (~275 MB).
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento explicito, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de pares de contradiccion para investigacion en NLP: el modelo produce ejemplos etiquetados de contradiccion que pueden alimentar entrenamiento o evaluacion de clasificadores de NLI y detectores de desinformacion, con una tasa de exito del 85-94% segun el conjunto de prueba.
- Satira y arte generativo: integrado en instalaciones interactivas o demos web (como Fact Inverter Pro) que muestran al publico como se puede reescribir un titular para invertir su significado, ejecutandose en el navegador sin servidor.
- Extension de navegador para contraste critico de noticias: la extension de Chrome del proyecto puede invertir titulares en tiempo real para ilustrar sesgo o manipulacion informativa en un contexto educativo.
- Aumento de datos para deteccion de fake news: generar titulares falsos controlados a partir de titulares reales permite construir conjuntos balanceados de noticias verdaderas y falsas para entrenar clasificadores.
- Pruebas de robustez de sistemas de verificacion de hechos: alimentar verificadores con titulares invertidos mide su sensibilidad a cambios de polaridad manteniendo el tema.
- Educacion en alfabetizacion mediatica: herramientas que muestran al usuario una version invertida de un titular para discutir como se construye el encuadre de una noticia.

## Benchmarks y rendimiento

La evaluacion del autor define exito como que `roberta-large-mnli` juzgue la salida como contradiccion de la entrada, que la salida no sea una copia y que mantenga el tema. "Palabras nuevas" es la proporcion de palabras de la salida que no aparecen en la entrada.

| Conjunto de prueba (no visto en entrenamiento) | Exito | Palabras nuevas |
|---|---|---|
| 60 titulares, modelo de navegador (int8, muestreo) | 85% | 44% |
| 60 titulares, precision completa (muestreo) | 88-92% | 40-42% |
| 120 frases, precision completa (haz) | 86% | No disponible |
| 200 filas retenidas del dataset, precision completa (haz) | 94% | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~275 MB en int8 ONNX (modelo de navegador); aproximadamente 1 GB en precision completa (fp32) para el modelo base de ~250 M de parametros.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en navegador. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia en precision completa.
- Cabe en cualquier GPU consumer y en CPU; el despliegue principal es en navegador via Transformers.js.
- Opciones de despliegue: Transformers.js (navegador, dtype q8), Optimum/ONNX Runtime, y despliegue estandar de transformers para el checkpoint en precision completa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fact Inverter (Y0shie) | ~250 M (base flan-t5-base) | No disponible | Inversion de titulares y frases | MIT | Hugging Face, ONNX para navegador |
| google/flan-t5-base | ~250 M | 512 tokens (estandar T5) | Instrucciones generales | Apache 2.0 | Hugging Face |
| google/flan-t5-large | ~780 M | 512 tokens (estandar T5) | Instrucciones generales | Apache 2.0 | Hugging Face |

No se dispone de modelos directamente comparables especializados en inversion de significado de titulares en la informacion proporcionada. Fact Inverter se distingue de sus modelos base por el afinado especifico para generar contradicciones y por su exportacion a ONNX int8 para ejecucion en cliente.

## Limitaciones y advertencias

- Las salidas son falsas por diseno: el modelo esta destinado a satira, juegos e investigacion en NLP (generacion de ejemplos de contradiccion), no a producir desinformacion.
- Aproximadamente 1 de cada 8 inversiones de titulares por muestreo resulta corrupta o agramatical; volver a muestrear suele corregirlo.
- Solo soporta ingles; no hay capacidad multilingue.
- El modo de muestreo introduce variabilidad; para resultados mas literales y estables se recomienda busqueda por haz.
- La evaluacion se basa en un juez automatico (`roberta-large-mnli`) y conjuntos de prueba pequenos (60-200 ejemplos), por lo que las cifras de exito deben interpretarse con cautela.
- La licencia MIT permite uso comercial, pero el uso previsto declarado por el autor excluye la generacion de desinformacion.
- El modelo base flan-t5-base tiene una ventana de contexto limitada (512 tokens en la arquitectura T5 estandar), lo que restringe la longitud de las entradas.

## Enlaces

- Hugging Face: https://huggingface.co/Y0shie/fact-inverter
- Caso de estudio y demo en vivo: https://www.yoshitsugukosaka.com/Fact_Inverter_Pro/case_study/
- Codigo de entrenamiento y extension de Chrome: https://github.com/Yoshie026/fact-inverter
- Sitio del autor: https://www.yoshitsugukosaka.com/
- Modelo base: https://huggingface.co/google/flan-t5-base
