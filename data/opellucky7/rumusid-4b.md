# opellucky7/RumusID-4B

## Resumen

RumusID-4B es un adaptador LoRA entrenado sobre Qwen/Qwen3-4B-Base, desarrollado por el usuario opellucky7, que convierte descripciones en indonesio de tareas de hoja de calculo (junto con el layout de la tabla) en una unica formula de hoja de calculo con sintaxis de Google Sheets (separador de argumentos coma, decimal con punto), siempre precedida de `=`.

El modelo resuelve un problema muy acotado: la generacion de formulas de hoja de calculo a partir de lenguaje natural en indonesio, con precision estricta sobre referencias de celda y rangos. Se entreno mediante SFT con AutoScientist en la plataforma Adaption para el Adaptive Intelligence Challenge (Adaption x HackCulture), y su relevancia radica en que demuestra un flujo de trabajo de adaptacion de bajo coste (140 creditos) sobre un modelo base de 4B con datos sinteticos 100% programaticos.

Es importante senalar que se trata de un adaptador PEFT/LoRA, no de un modelo completo: el repositorio pesa 0.0 GB porque solo contiene los pesos del adaptador, y requiere cargar el modelo base Qwen/Qwen3-4B-Base para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con adaptador LoRA (r32 / alpha 64) |
| Parametros totales | No disponible (modelo base Qwen3-4B-Base; el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (libreria `peft`); requiere el modelo base Qwen/Qwen3-4B-Base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen/Qwen3-4B-Base. El entrenamiento se realizo mediante SFT (supervised fine-tuning) gestionado por AutoScientist en la plataforma Adaption, durante 3 epocas (390 pasos), con un `eval_loss` final de 1,0479 y un coste de 140 creditos Adaption. El entrenamiento finalizo el 12 de diciembre de 2026.

El dataset es 100% sintetico y se genero con plantillas programaticas (no con generacion por parte de un modelo). El seed inicial constaba de 3.000 filas construidas a partir de 16 familias de formulas (SUM, AVERAGE, COUNT/COUNTA, MIN/MAX, IF con umbral, IF de texto, COUNTIF, SUMIF/AVERAGEIF, VLOOKUP, XLOOKUP, ROUND(AVERAGE), aritmetica por fila, IF+AND/OR, SUMIFS/COUNTIFS, funciones de texto, y calculo de beneficio y margen), con vocabulario indonesio aleatorio y entre 3 y 5 variantes de fraseo por familia. El ground truth fue verificado con 0 fallos de validacion sobre las 3.000 filas seed mas 209 casos de evaluacion held-out. En el lanzamiento del entrenamiento se usaron 19.950 filas de `train`, mientras que el portal muestra una version aumentada de 28.822 filas. El flujo declarado es Adaptive Data (Expand) seguido de AutoScientist.

## Capacidades

- Generacion de una unica formula de hoja de calculo estilo Google Sheets a partir de una descripcion en indonesio y un layout de tabla descrito en texto.
- Cobertura de 16 familias de formulas: agregaciones (SUM, AVERAGE, COUNT/COUNTA, MIN/MAX), condicionales (IF con umbral, IF de texto, IF+AND/OR), agregaciones condicionales (COUNTIF, SUMIF, AVERAGEIF, SUMIFS, COUNTIFS), busquedas (VLOOKUP, XLOOKUP), redondeo (ROUND sobre AVERAGE), aritmetica por fila, funciones de texto y calculo de beneficio y margen.
- Respuesta restringida al formato de formula: la salida empieza por `=` y usa separador de argumentos coma y decimal con punto.
- Comprension de referencias de celda y rangos descritos en el prompt (por ejemplo, "columna B, filas 3 a 10").
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio segun la informacion disponible.
- Multilingue limitado: entrenado y orientado a indonesio; no se declaran otros idiomas.

## Casos de uso

- Generacion asistida de formulas en hojas de calculo para usuarios no tecnicos: el modelo traduce una peticion en indonesio como "suma total de costes de la columna B entre las filas 3 y 10" a `=SUM(B3:B10)`, evitando que el usuario tenga que conocer la sintaxis de las funciones.
- Integracion en asistentes de productividad o complementos de Google Sheets: al recibir la descripcion de la tarea y el layout de la tabla, el adaptador devuelve la formula lista para insertar en la celda, con un coste de inferencia bajo al ejecutarse sobre un modelo base de 4B.
- Automatizacion de plantillas de informes financieros: las familias de beneficio y margen, SUMIF/SUMIFS y ROUND(AVERAGE) permiten generar formulas de agregacion condicional a partir de descripciones de columnas y rangos en indonesio.
- Generacion masiva de formulas para datasets de entrenamiento o validacion: el propio enfoque de plantillas programaticas del autor puede reproducirse con el adaptador para producir pares descripcion-formula etiquetados en indonesio.
- Soporte a usuarios en localizaciones de Google Sheets en indonesio: el modelo respeta la convencion de coma como separador de argumentos, adecuada para el locale de Google Sheets, y puede servir como capa de traduccion entre peticiones en lenguaje natural y formulas ejecutables.
- Prototipado rapido de funciones de busqueda: para tareas de VLOOKUP o XLOOKUP descritas en texto (columna de busqueda, rango de tabla, columna de retorno), el modelo produce la formula con las referencias de celda indicadas en el layout.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Win rate en el portal Adaption (adapted vs base, comprobado el 15 de diciembre de 2026) | 76% adapted vs 24% base (el panel informa de una ganancia del 76,3%) |
| Harness de execution accuracy (209 casos held-out, seed distinto) | No medido de forma independiente; el autor no reclama puntuacion. Sanity check del harness: predicciones gold 209/209, baseline vacio 0/209 |
| eval_loss final (SFT) | 1,0479 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de rendimiento declarada es el win rate del portal Adaption, que compara el modelo adaptado con su base en la plataforma y no es una evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al ejecutarse sobre Qwen/Qwen3-4B-Base, la huella depende del modelo base y de la cuantizacion elegida; el adaptador LoRA anade una sobrecarga pequena.
- GPU recomendadas: no disponible. Por el tamano del modelo base (4B), cabria esperar ejecucion en GPU de consumo con cuantizacion, pero el autor no publica requisitos ni pruebas.
- Cabe en GPU de consumo: no confirmado por el autor; no se declaran pruebas en RTX 4090 ni en tarjetas similares.
- Opciones de despliegue: no disponible. El repositorio usa la libreria `peft`, por lo que el flujo natural es cargar Qwen/Qwen3-4B-Base y aplicar el adaptador con PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. El autor no cita alternativas de la misma categoria (generacion de formulas de hoja de calculo en indonesio mediante LoRA sobre un modelo de 4B), y no se dispone de datos de otros adaptadores o modelos especializados en esta tarea para establecer una comparativa con parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Entrenado sobre una distribucion de plantillas: las descripciones que caigan fuera de las 16 familias de formulas cubiertas no tienen garantia de ser tratadas correctamente.
- Convencion de salida de Google Sheets (separador coma): para Excel con locale de Indonesia (separador punto y coma) es necesaria una conversion posterior.
- El modelo solo genera la formula a partir del layout descrito en el prompt; no lee el contenido real de las celdas, por lo que no puede validar valores ni detectar errores en los datos.
- Riesgo de alucinacion en referencias de celda y rangos si el layout descrito es ambiguo o incompleto; el modelo no tiene acceso a la hoja real para comprobarlo.
- Evaluacion limitada: la unica metrica declarada es el win rate del portal Adaption (adapted 76% vs base 24%); la execution accuracy sobre los 209 casos held-out no se ha medido de forma independiente y el autor no la reclama.
- Es un adaptador LoRA, no un modelo completo: el repositorio no contiene los pesos base y su uso exige descargar Qwen/Qwen3-4B-Base y aplicar el adaptador con PEFT.
- Licencia Apache-2.0 heredada del modelo base; el dataset seed es sintetico y de creacion propia del autor, sin restricciones adicionales declaradas.
- Idioma: solo indonesio; no se declara soporte para castellano ni otros idiomas.
- Datos de despliegue ausentes: no se publican requisitos de VRAM, latencia, throughput ni integraciones con servidores de inferencia, lo que dificulta planificar su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opellucky7/RumusID-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios de codigo o demos.
