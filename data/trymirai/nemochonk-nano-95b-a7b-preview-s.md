# trymirai/NemoChonk-Nano-95B-A7B-Preview-S

## Resumen

NemoChonk-Nano-95B-A7B-Preview-S es una cuantizacion de 2 bits del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por trymirai (Mirai Labs). El checkpoint ocupa 29,0 GB y almacena aproximadamente 7.938 millones de parametros en los pesos evaluados, pensado para reducir radicalmente el espacio en disco y la memoria necesaria frente al original. Segun el autor, forma parte de la familia Mirai Small 2.0, que aplica cuantizacion trellis tail-biting de estilo QTIP con rotaciones de Hadamard aleatorias y destilacion consciente de cuantizacion.

La relevancia actual del modelo radica en que conserva el 99 % de la puntuacion media del modelo original en nueve benchmarks (88,9 frente a 89,7 de promedio), con una divergencia KL de 0,028 y un 94,7 % de acuerdo top-1 frente al original. Permite ejecutar en local un modelo de la gama Mistral 5 Nano con calidad casi identica a la original a cambio de 29 GB de pesos en lugar de los pesos de mayor precision.

El checkpoint corresponde a los pesos Preview del 17 de diciembre; el autor indica que esta preparando recuantizaciones sobre la version actualizada de Mistral. El soporte en runtime esta en desarrollo: vLLM esta previsto y la aplicacion y CLI de Mirai todavia no pueden cargar este checkpoint, que tampoco incluye speculator.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral 5 Nano Preview; detalles completos en la model card del original; no disponibles en la fecha de esta ficha) |
| Parametros totales | 7.938.315.167 (en los pesos evaluados; el nombre comercial indica 95B totales / 7B activos, pero esta ficha no dispone del desglose oficial) |
| Parametros activos | no disponible (el nombre del modelo sugiere A7B, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (trellis tail-biting QTIP con rotaciones de Hadamard); embeddings de tokens y cabeza de salida en enteros de 4 bits |
| Idiomas soportados | no disponible (el modelo original soporta multilenguaje segun benchmarks MGSM, pero la lista oficial no se incluye) |
| Licencia | mistral-5-ecosystem-open-weight-license (Mistral 5 Ecosystem Open-Weight License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es la del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, desarrollado por Mistral AI; los detalles finos (atencion, capas, tipo de bloque) no aparecen en la informacion proporcionada y se remiten a la model card original. El checkpoint de Mirai es una cuantizacion post-entrenamiento seguida de destilacion consciente de cuantizacion.

El metodo de Mirai Small 2.0 usa cuantizacion trellis con codigo de trellis tail-biting (estilo QTIP), en el que los estados inicial y final coinciden para no gastar bits en el estado de arranque, con la eleccion de bits de cada experto guiada por la KL medida. Se aplican rotaciones de Hadamard aleatorias para reducir los valores atipicos de los pesos. Los embeddings de tokens y la cabeza de salida se almacenan como enteros de 4 bits. La vision encoder y la cabeza de prediccion multi-token no estan incluidas en este checkpoint, y no se incluye speculator.

## Capacidades

- Generacion de texto autoregresiva y razonamiento complejo, con resultados altos en AIME 2025/2026 (90,0 y 96,7) y GPQA Diamond (85,9).
- Razonamiento matematico de nivel competicion: MATH-500 en 98,6 y MGSM en 92,6.
- Generacion de codigo: LiveCodeBench en 89,3, igual que el modelo original.
- Seguimiento de instrucciones: IFEval 92,6 e IFBench 70,7.
- Conocimiento general y profesional: MMLU-Pro en 83,5 sobre 1.400 preguntas.
- Capacidades multilingues parciales: el modelo obtiene 92,6 en MGSM, aunque la lista oficial de idiomas no esta disponible.
- El modelo original dispone de encoder de vision y cabeza de prediccion multi-token, pero este checkpoint cuantizado no los incluye.
- No se documenta expressamente tool calling, function calling ni soporte de agentes en la informacion disponible; se recomienda consultar la model card original.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24-48 GB: con 29 GB en disco y 2 bits, puede cargarse en una RTX 4090 (24 GB) con offloading parcial o en GPU profesionales de 40-48 GB, manteniendo casi toda la calidad del original.
- Razonamiento matematico y cientifico en entornos sin conexion: los resultados en AIME, GPQA y MATH-500 lo hacen adecuado para asistencia a investigadores que necesiten resolver problemas de alta dificultad sin depender de la nube.
- Generacion de codigo asistida en IDE: LiveCodeBench en 89,3 respalda tareas de autocompletado y explicacion de codigo en pipelines locales, aunque el soporte de tool calling no esta documentado.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el equilibrio entre tamano y calidad (KL de 0,028 y 94,7 % de acuerdo top-1) en experimentos de compresion.
- Investigacion sobre metodos QTIP y trellis: el checkpoint publica el metodo (trellis tail-biting, Hadamard, QAT distillation) y sirve como material reproducible para validar tecnicas de cuantizacion de 2 bits.
- Sistemas de analisis en lote donde la huella en disco y memoria sea critica: escenarios de extraccion estructurada o clasificacion con ventanas largas en los que 29 GB frente a pesos de mayor precision reduce el coste de alojamiento.
- Prototipado de asistentes multilingues en contextos con recursos limitados, apoyandose en los resultados de MGSM siempre que el idioma este entre los soportados por el original.

## Benchmarks y rendimiento

Datos publicados en la model card del checkpoint (una ejecucion por modelo, temperatura 1,0, top-p 1,0, min-p 0,005 y hasta 32k tokens de salida):

| Benchmark | Original | Mirai-S (29,0 GB) | Mirai-XS (20,5 GB) |
|---|---:|---:|---:|
| AIME 2025 | 93,3 | 90,0 | 93,3 |
| AIME 2026 | 93,3 | 96,7 | 96,7 |
| GPQA Diamond | 87,9 | 85,9 | 84,8 |
| MATH-500 | 98,8 | 98,6 | 98,4 |
| MMLU-Pro (1.400 preguntas) | 83,8 | 83,5 | 80,7 |
| IFEval | 94,1 | 92,6 | 92,4 |
| IFBench | 73,3 | 70,7 | 70,3 |
| MGSM | 93,4 | 92,6 | 92,2 |
| LiveCodeBench | 89,3 | 89,3 | 88,1 |
| **Promedio** | 89,7 | 88,9 | 88,6 |

Ademas, la evaluacion KL sobre romakl (20 conversaciones) obtiene 0,028 KL y 94,7 % de acuerdo top-1 frente al original. El autor advierte de que las evaluaciones KL y de benchmarks usaron embeddings y cabeza de salida en precision completa, mientras que el checkpoint almacena ambos en 4 bits, lo que a 359 tokens anade 0,014 KL adicional; en consecuencia, los archivos publicados deberian puntuar algo peor que la KL indicada. Cada evaluacion AIME consta de 30 preguntas, de modo que una pregunta supone 3,3 puntos.

## Requisitos de hardware

- VRAM estimada: pesos en 2 bits de unos 29,0 GB; con cuantizacion de embeddings y cabeza a 4 bits y overhead de runtime, se requiere aproximadamente 30-34 GB de VRAM para inferencia sin offloading.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB o equipos Apple con memoria unificada de 32 GB o mas.
- GPU de consumo: una RTX 4090 (24 GB) no permite cargar los pesos completos en VRAM sin offloading parcial o cuantizacion adicional; queda fuera de una unica 4090 en configuracion estandar.
- Opciones de despliegue: vLLM esta previsto pero aun en desarrollo; la aplicacion y CLI de Mirai no pueden cargar todavia este checkpoint; no se documentan integraciones con llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros en el checkpoint | Tamano en disco | Metodo | Media en benchmarks (9) | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | no disponible | no disponible | Full precision | 89,7 | Mistral 5 Ecosystem Open-Weight License |
| NemoChonk-Nano-95B-A7B-Preview-S (este) | 7.938.315.167 | 29,0 GB | 2-bit trellis QTIP | 88,9 | Mistral 5 Ecosystem Open-Weight License |
| NemoChonk-Nano-95B-A7B-Preview-XS | no disponible | 20,5 GB | Cuantizacion Mirai XS | 88,6 | Mistral 5 Ecosystem Open-Weight License |

Otras alternativas externas no son comparables con datos verificados en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint se construyo sobre los pesos Preview del 17 de diciembre; el autor anuncia que habra nuevas cuantizaciones sobre la version actualizada, lo que puede dejar este como obsoleto.
- Las puntuaciones KL y de benchmarks se midieron con embeddings y cabeza en precision completa, pero los archivos publicados los almacenan a 4 bits, lo que anade 0,014 KL adicional y podria empeorar los resultados reales.
- Este checkpoint no incluye la vision encoder ni la cabeza de prediccion multi-token del original, por lo que las capacidades multimodales no estan disponibles.
- No incluye speculator y el soporte de vLLM esta en desarrollo; la aplicacion y CLI de Mirai no pueden cargarlo todavia.
- Los sesgos y riesgos de alucinacion del original se heredan; no se documentan sesgos concretos en la informacion proporcionada.
- La lista de idiomas soportados no esta disponible; no se debe asumir cobertura de idiomas fuera de los evaluados por el original.
- La licencia es Mistral 5 Ecosystem Open-Weight License, con restricciones para uso comercial que deben revisarse en LICENSE.md y en la model card original.
- Calidad medida con una sola pasada por benchmark y trescientas preguntas AIME; las puntuaciones pueden variar por ruido de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/NemoChonk-Nano-95B-A7B-Preview-S
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Model card del base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/README.md
- Version XS: https://huggingface.co/trymirai/NemoChonk-Nano-95B-A7B-Preview-XS
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Licencia: https://huggingface.co/trymirai/NemoChonk-Nano-95B-A7B-Preview-S/blob/main/LICENSE.md
