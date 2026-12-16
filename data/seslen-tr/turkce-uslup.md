# seslen-tr/turkce-uslup

## Resumen

`turkce-uslup` es un clasificador de texto en turco desarrollado por el proyecto seslen-tr. Se trata de un BERTurk (`dbmdz/bert-base-turkish-cased`) afinado para identificar el genero o registro de una frase turca entre seis categorias: noticia, informativo, instrucciones, ensayo, narrativa y conversacion. Su proposito practico es alimentar el paquete `turkce-uslup`, que traduce esa clasificacion en ajustes de lectura para sintesis de voz (velocidad, rango de tono, pausas).

El modelo se distribuye en formato ONNX (fp32, ~443 MB) y esta pensado para inferencia en CPU, con un coste de aproximadamente 10-25 ms por frase. El repositorio ocupa 0,4 GB e incluye el tokenizador y el fichero de etiquetas. La relevancia actual radica en que resuelve un problema poco cubierto: adaptar la prosodia de un TTS turco al tipo de texto que se va a leer, usando un clasificador ligero que corre sin GPU.

La licencia de los pesos es CC BY-SA 4.0, derivada de los corpus de entrenamiento (BOUN y Wikipedia turca), mientras que el codigo del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERTurk, `dbmdz/bert-base-turkish-cased`) |
| Parametros totales | no disponible (BERT base, del orden de 110 M segun el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el paquete trunca a 96 tokens |
| Tipos de cuantizacion | ONNX fp32 (~443 MB); se menciona int8 con 0,5 puntos de perdida en validacion |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (codigo del paquete) |
| Formato de pesos | ONNX (`uslup.onnx`), acompanado de `tokenizer.json` y `etiquetas.json` |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-cased`, un encoder BERT en turco con vocabulario cased, y se afina como clasificador de secuencia para seis etiquetas de registro. La entrada esperada por el grafo ONNX son `input_ids`, `attention_mask` y `token_type_ids`, y el paquete recorta las secuencias a 96 piezas.

Los datos de entrenamiento provienen de cuatro fuentes: UD Turkish-BOUN (noticia, instruccion, ensayo y parte de informativo, CC BY-SA 4.0), Wikipedia turca (informativo, CC BY-SA 4.0), el corpus de frases de Common Voice turco (narrativa, CC0) y subtitulos turcos de XED (conversacion, CC BY 4.0). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta por clase ni si se aplico RLHF o DPO; al ser una tarea de clasificacion, lo habitual seria un ajuste supervisado con entropia cruzada, pero no se confirma en la model card.

Una innovacion destacable no esta en la red sino en el envoltorio: el paquete `turkce-uslup` aplica reglas explicitas antes de consultar al modelo (por ejemplo, detectar formulas de cuento como "bir varmis bir yokmus", imperativos encadenados de receta o vocativos de programa de radio). Estas reglas no cambian la precision en los conjuntos de evaluacion de 1, 3 y 5 frases, pero capturan casos reales que el modelo pierde, como cuentos e instrucciones. Si el modelo ONNX no esta presente, el paquete cae a un TF-IDF interno de 1,3 MB.

## Capacidades

- Clasificacion de genero o registro de frases en turco en seis clases: noticia, informativo, instruccion, ensayo, narrativa y conversacion.
- Salida de probabilidades por clase (`olasiliklar`) y de etiqueta final (`uslup`).
- Inferencia en CPU con latencias de 10-25 ms por frase.
- Integracion directa con el paquete `turkce-uslup` para derivar ajustes de TTS (velocidad, rango de tono, pausas).
- Clasificacion de textos de varias frases con precision creciente segun la longitud (hasta 10 frases).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto; es un modelo exclusivamente de clasificacion.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Lectura automatica de noticias en TTS: el modelo etiqueta el texto como "haber" y el paquete aplica un ritmo y una entonacion informativos, adecuados para boletines o resumenes de prensa.
- Locucion de recetas y manuales: las frases con imperativos encadenados se clasifican como "talimat" (con apoyo de reglas), de modo que el TTS introduce pausas y velocidad propias de una lectura de instrucciones.
- Audiolibros y narracion de cuentos: las formulas de cuento y la narrativa se detectan para aplicar una prosodia mas lenta y expresiva; el modelo base por si solo no tiene datos de cuento, pero las reglas del paquete cubren ese hueco.
- Asistentes de voz conversacionales: las frases de dialogo se etiquetan como "sohbet" y se leen con un tono mas natural y pausas mas cortas, mejorando la percepcion de naturalidad en respuestas habladas.
- Accesibilidad y lectura de articulos enciclopedicos: el registro "bilgi" permite ajustar la lectura de textos de Wikipedia o fichas tecnicas a un ritmo neutro y constante.
- Enrutado previo en pipelines de TTS: antes de sintetizar, el modelo decide el registro de cada parrafo y selecciona la configuracion de voz correspondiente, sin necesidad de GPU ni de servicios externos.
- Evaluacion de calidad de corpus: al clasificar frases por registro, puede usarse para auditar mezclas de datos o detectar inconsistencias de estilo en conjuntos turcos.

## Benchmarks y rendimiento

Resultados en conjunto de prueba separado de 1.604 frases y 6 clases (azar: 17 %):

| Escenario | Este modelo | TF-IDF |
|---|---|---|
| Frase unica | 68,5 % | 52,5 % |
| Texto de 3 frases | 89,9 % | 71,2 % |
| Texto de 5 frases | 96,1 % | 77,0 % |
| Texto de 10 frases | 99,7 % | 90,6 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores son metricas propias del autor sobre su tarea de clasificacion de registro.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX fp32 (~443 MB) esta disenado para CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo y en equipos sin GPU; no hay requisito de VRAM.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU, a traves del paquete `turkce-uslup` (`pip install "turkce-uslup[bert]"`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador BERT.
- Latencia y throughput: aproximadamente 10-25 ms por frase en CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `seslen-tr/turkce-uslup` | BERT base (~110 M, no confirmado) | 96 tokens (truncado por el paquete) | Clasificacion de registro en turco (6 clases) | CC BY-SA 4.0 | Hugging Face + pip |
| `dbmdz/bert-base-turkish-cased` | BERT base (~110 M) | 512 tokens (BERT estandar) | Modelo base turco, sin cabeza de clasificacion | MIT | Hugging Face |
| TF-IDF interno de `turkce-uslup` | no aplica (bolsa de palabras) | sin limite practico | Clasificacion de registro en turco | MIT (codigo) | Incluido en el paquete |

No se dispone de datos de otros clasificadores de registro en turco comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo aprende tambien el estilo de escritura de la fuente: en la clase "bilgi", las frases de Wikipedia se aciertan al 99 % mientras que las biografias de BOUN solo al 37 %. Esto indica dependencia del dominio de origen.
- En frases sueltas la precision cae al 68,5 %; el modelo es fiable solo con textos de varias frases (a partir de 5 frases supera el 96 %).
- No hay datos de cuento en el entrenamiento; esa clase se cubre con reglas del paquete, no con el modelo.
- La licencia CC BY-SA 4.0 de los pesos obliga a compartir bajo la misma licencia las obras derivadas y exige atribucion; es un caveat importante para uso comercial.
- El truncado a 96 tokens del paquete limita el analisis de textos largos si no se trocean en frases.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en frases ambiguas o muy cortas.
- Solo turco; no hay soporte multilingue.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/seslen-tr/turkce-uslup
- Repositorio de codigo: https://github.com/seslen-tr/turkce-uslup
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
