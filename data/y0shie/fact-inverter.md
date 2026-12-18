# Y0shie/fact-inverter

## Resumen

Fact Inverter es un modelo de generacion de texto secuencia a secuencia derivado de `google/flan-t5-base` que reescribe titulares de noticias y frases para invertir su significado, reformulando la historia en lugar de limitarse a sustituir una palabra. Lo desarrolla Yoshitsugu Kosaka (usuario Y0shie) como parte de "Fact Inverter Pro", un proyecto artistico exhibido en el KIKK Festival 2024, y se distribuye tambien como extension de Chrome con el modelo incluido.

El modelo se ofrece en formato ONNX cuantizado a 8 bits (aproximadamente 275 MB) para ejecutarse integramente en el navegador mediante Transformers.js, lo que lo hace adecuado para aplicaciones cliente sin backend. Su base es un T5 de arquitectura encoder-decoder con unas 250 millones de parametros, ajustado especificamente para la tarea de inversion semantica mediante pares de titulares y frases contradictorias filtrados con un clasificador NLI.

Su relevancia actual es acotada pero clara: es un ejemplo practico de ajuste fino pequeno, ligero y desplegable en navegador, util para investigacion en generacion de contradicciones, deteccion de misinformation y aplicaciones de satira o juegos, no para produccion informativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), base `google/flan-t5-base` |
| Parametros totales | No disponible de forma explicita; el modelo base flan-t5-base tiene ~250 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 dinamica por canal (ONNX); pesos completos disponibles para exportacion |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (modelo principal, ~275 MB en int8); exportable con Optimum |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-base`, un transformer encoder-decoder de la familia T5 con atencion completa y alrededor de 250 millones de parametros. El ajuste fino se realizo sobre un conjunto propio de aproximadamente 3.000 titulares reescritos manualmente para reformular la historia (por ejemplo, "Stocks Hit All-Time High as Tech Rally Continues" a "Markets Tumble to Yearly Low as Tech Sell-Off Deepens") y unas 6.100 frases invertidas filtradas con `roberta-large-mnli` para conservar unicamente contradicciones reales.

Cada par se utilizo tambien en orden inverso y los titulares se sobremuestrearon 2x. El entrenamiento fue de 4 epocas con tasa de aprendizaje 3e-4 y tamano de lote 16, seleccionando el mejor checkpoint por perdida de validacion (epoca 2). La exportacion se hizo con Optimum y cuantizacion int8 dinamica por canal. El modelo admite dos prefijos de instruccion: `flip headline: ` para titulares (reencuadre de la historia) e `invert: ` para frases ordinarias (edicion minima).

## Capacidades

- Generacion de texto secuencia a secuencia en ingles con reescritura de titulares y frases.
- Inversion semantica: produce contradicciones plausibles del texto de entrada.
- Dos modos de operacion mediante prefijos: reencuadre de titulares y edicion minima de frases.
- Decodificacion configurable: muestreo (`do_sample`, `temperature`, `top_p`) para variar el resultado o busqueda por haz (`num_beams: 4`) para salidas mas literales.
- Ejecucion en navegador via Transformers.js con pesos ONNX int8.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de ejemplos de contradiccion para investigacion en NLP: el modelo produce pares etiquetados de forma implicita (entrada y salida contradictorias) utiles para entrenar o evaluar clasificadores NLI y detectores de misinformation.
- Satira y contenido editorial: redaccion de titulares humoristicos o parodicos en medios y boletines, aprovechando el prefijo `flip headline: ` para reencuadrar la historia.
- Juegos y experiencias interactivas: mecanica de "invierte el titular" en aplicaciones web o moviles, ejecutandose en el cliente sin coste de servidor gracias al modelo ONNX de 275 MB.
- Extension de navegador: demostracion practica de reescritura de titulares en paginas de noticias, tal como se distribuye en la extension de Chrome del proyecto.
- Filtrado y auditoria de contenidos: generacion de variantes contradictorias de un titular para comprobar si un sistema de moderacion o verificacion las detecta correctamente.
- Educacion y divulgacion sobre desinformacion: mostrar de forma tangible como una reformulacion breve puede alterar el significado de un titular, en talleres y materiales didacticos.
- Prototipado de pipelines de generacion en navegador: ejemplo de referencia para integrar modelos T5 cuantizados con Transformers.js en aplicaciones web sin backend.

## Benchmarks y rendimiento

La evaluacion propia del autor define exito como que `roberta-large-mnli` juzgue la salida como contradiccion de la entrada, que la salida no sea una copia y que se mantenga en el tema. "Palabras nuevas" es la proporcion de palabras de la salida que no aparecen en la entrada.

| Conjunto de prueba (no visto en entrenamiento) | Exito | Palabras nuevas |
|---|---|---|
| 60 titulares, modelo de navegador (int8, muestreo) | 85% | 44% |
| 60 titulares, precision completa (muestreo) | 88-92% | 40-42% |
| 120 frases, precision completa (haz) | 86% | No disponible |
| 200 filas reservadas del dataset, precision completa (haz) | 94% | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8 (pesos de ~275 MB); aproximadamente 1 GB en precision completa (float32) para el modelo base de ~250 M de parametros.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en el navegador. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: Transformers.js (navegador, via ONNX), Optimum/ONNX Runtime, y exportacion a otros formatos desde el modelo base con las herramientas de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fact Inverter (Y0shie/fact-inverter) | ~250 M (base flan-t5-base) | No disponible | Inversion semantica de titulares y frases | MIT | Hugging Face, ONNX, extension de Chrome |
| google/flan-t5-base | ~250 M | 512 tokens (modelo base) | Instrucciones generales en texto | Apache 2.0 | Hugging Face |
| google/flan-t5-small | ~80 M | 512 tokens (modelo base) | Instrucciones generales en texto | Apache 2.0 | Hugging Face |
| Modelos NLI como roberta-large-mnli | ~355 M | 512 tokens | Clasificacion de contradiccion | MIT | Hugging Face |

Fact Inverter se diferencia de flan-t5-base por el ajuste fino especifico para inversion semantica y por su empaquetado ONNX int8 para navegador; frente a un clasificador NLI, genera texto en lugar de etiquetar relaciones. No se dispone de comparativas de rendimiento publicadas frente a otros modelos de reescritura.

## Limitaciones y advertencias

- Las salidas son falsas por diseno: el modelo esta pensado para satira, juegos e investigacion en NLP (generacion de ejemplos de contradiccion), no para producir desinformacion.
- Aproximadamente 1 de cada 8 titulares invertidos por muestreo resulta incoherente o agramatical; volver a muestrear suele corregirlo.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- La evaluacion se basa en un juez NLI (`roberta-large-mnli`) y conjuntos de prueba pequenos (60 a 200 elementos), por lo que las cifras de exito deben interpretarse con cautela.
- La cuantizacion int8 reduce ligeramente la calidad frente a precision completa (85% frente a 88-92% en titulares).
- Licencia MIT: permite uso comercial, pero el uso responsable recae en el desarrollador dado que el modelo genera afirmaciones falsas de forma deliberada.
- No incluye mecanismos de seguridad frente a usos malintencionados; en produccion conviene acompanarlo de filtros y avisos claros al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Y0shie/fact-inverter
- Caso de estudio y demo en vivo: https://www.yoshitsugukosaka.com/Fact_Inverter_Pro/case_study/
- Web del autor: https://www.yoshitsugukosaka.com/
- Repositorio y codigo de entrenamiento: https://github.com/Yoshie026/fact-inverter
- Descarga de la extension de Chrome: https://github.com/Yoshie026/fact-inverter/releases/latest/download/fact-inverter-extension.zip
- Modelo base: https://huggingface.co/google/flan-t5-base
