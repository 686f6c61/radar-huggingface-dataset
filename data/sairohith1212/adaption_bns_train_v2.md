# sairohith1212/adaption_bns_train_v2

## Resumen

Adaption BNS Train v2 es un adaptador LoRA publicado por el usuario sairohith1212 sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es especializar un modelo pequeno de proposito general en la legislacion penal india vigente: el Bharatiya Nyaya Sanhita (BNS), que sustituyo al Indian Penal Code (IPC) el 1 de julio de 2024. El adaptador ensena al modelo a convertir numeros de seccion entre IPC y BNS, a identificar secciones derogadas o inexistentes y a sugerir secciones BNS a partir de descripciones de hechos en ingles o telugu.

El modelo se desarrollo para el Adaptive Intelligence Challenge (Adaption y HackCulture), con datos generados mediante las herramientas Adaptive Data de Adaption y entrenamiento con Adaption AutoScientist. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors con libreria PEFT, no un modelo completo. La relevancia practica es acotada pero clara: demuestra que un LoRA de bajo coste sobre un modelo de 4B puede corregir un fallo sistematico de los modelos generales (citar legislacion derogada) en un dominio juridico concreto y en un idioma de bajos recursos como el telugu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer denso, segun el modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene aproximadamente 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Telugu (script telugu, telugu romanizado y mezcla telugu-ingles) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un modelo denso de aproximadamente 4.000 millones de parametros. No se especifica en la informacion disponible la configuracion exacta del adaptador (rango, modulos objetivo, hiperparametros) ni el regimen de entrenamiento (epocas, tasa de aprendizaje, precision). El autor indica que el adaptador se entreno con Adaption AutoScientist y que los datos se generaron con las herramientas Adaptive Data de Adaption.

Los datos de entrenamiento consisten en 17.172 pares de instruccion y respuesta. Todas las respuestas proceden de una tabla canonica parseada de fuentes oficiales: el BNS tal como se publico en la Gaceta y documentacion gubernamental asociada. El formato de entrenamiento es estricto: una instruccion fija que pide responder solo con la referencia de seccion (nombre de codigo, numero y subseccion entre parentesis, separadas por punto y coma, o NONE si no hay correspondencia), con el modo de razonamiento desactivado (etiquetas think desactivadas). No se menciona el uso de RLHF o DPO; el entrenamiento parece ser de ajuste supervisado sobre pares exactos.

## Capacidades

- Conversion de secciones IPC a BNS y de BNS a IPC con exactitud alta (98,9 % y 93,1 % de coincidencia exacta en el benchmark del autor).
- Identificacion de secciones BNS a partir de su titulo o descripcion (100,0 % de coincidencia exacta en el benchmark).
- Deteccion de secciones derogadas, eliminadas o inexistentes, respondiendo NONE (94,0 % de acierto en la categoria de trampas).
- Sugerencia de secciones BNS aplicables a partir de descripciones de hechos o denuncias redactadas en ingles o telugu.
- Comprension del telugu en tres formas escritas: script telugu, telugu romanizado y mezcla telugu-ingles.
- Generacion de texto en formato conversacional (pipeline text-generation, tag conversational).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; el autor recomienda explicitamente desactivar el razonamiento.

## Casos de uso

- Asistencia a abogados y estudiantes de derecho en la transicion normativa: el modelo convierte rapidamente referencias IPC de expedientes antiguos a su equivalente BNS, util durante la revision de escritos y sentencias que citan el codigo derogado.
- Triaje de denuncias en comisaria: dado un resumen de hechos en ingles o telugu, el modelo propone un conjunto inicial de secciones BNS aplicables, que el agente policial o el fiscal debe verificar contra el texto de la ley.
- Herramientas de acceso a la justicia en telugu: al soportar script telugu, telugu romanizado y mezcla con ingles, permite construir interfaces de consulta para ciudadanos telugu-hablantes que desconocen la nueva numeracion.
- Verificacion de citas legales en documentos: el modelo puede senalar cuando un escrito cita una seccion derogada o inexistente (responde NONE o corrige la referencia), reduciendo errores en escritos judiciales.
- Generacion de material formativo: a partir de titulos de secciones o supuestos practicos, el modelo produce la referencia BNS correcta para guias de estudio y cuestionarios de oposicion.
- Integracion en pipelines de revision documental: como adaptador ligero sobre un modelo de 4B, puede desplegarse en infraestructura modesta para preprocesar grandes volumenes de expedientes y normalizar referencias al BNS antes de una revision humana.
- Prototipado de asistentes juridicos multilingues: sirve como componente de recuperacion de secciones dentro de un sistema mayor que luego recupera el texto legal completo de una base de datos.

## Benchmarks y rendimiento

El autor publica resultados en el repositorio, medidos sobre un benchmark de 641 preguntas con respuesta exacta y sobre 64 denuncias reales extraidas de ordenes de libertad bajo fianza de tribunales superiores (128 prompts, en ingles y telugu).

Benchmark de 641 preguntas:

| Metrica | Qwen 3.5 4B sin ajustar | Este modelo |
|---|---|---|
| Puntuacion principal (media de las cuatro filas siguientes) | 5,3 % | 89,1 % |
| Supuestos de hecho: ejemplos no vistos de la ley | 0,0 % | 67,7 % |
| Trampas: secciones derogadas, eliminadas o inexistentes (respuesta NONE) | 13,9 % | 94,0 % |
| Preguntas en telugu, las tres formas escritas | 7,3 % | 98,3 % |
| Mapeo IPC/BNS en ingles y titulos de seccion | 0,0 % | 96,4 % |
| Cita el codigo derogado cuando se pide el BNS | 42,9 % | 0,0 % |
| Inventa una seccion inexistente | 20,9 % | 0,0 % |

Por tarea, coincidencia exacta: IPC a BNS 98,9 %, BNS a IPC 93,1 %, titulo de seccion a BNS 100,0 %, trampas 94,0 %, supuestos de hecho 59,6 % exacto y 67,7 % a nivel de seccion. La formula de la puntuacion principal se fijo antes del entrenamiento.

Casos reales (64 denuncias, 128 prompts):

| Metrica | Qwen 3.5 4B sin ajustar | Este modelo |
|---|---|---|
| Al menos una seccion correcta | 3,9 % | 33,6 % |
| Precision / recall / F1 a nivel de seccion | 0,8 % / 2,1 % / 1,1 % | 28,9 % / 19,2 % / 23,1 % |
| Cita el codigo derogado | 27,3 % | 0,0 % |
| Inventa una seccion | 39,8 % | 0,8 % |
| Ingles / telugu: al menos una seccion correcta | 4,7 % / 3,1 % | 28,1 % / 39,1 % |

El propio autor advierte que la eleccion de secciones para una denuncia real es mucho mas dificil y que el modelo acierta al menos una seccion en aproximadamente un caso de cada tres. Los resumenes en telugu de este test fueron redactados por maquina y no han sido revisados linea por linea por un hablante nativo, por lo que la mitad en telugu es provisional.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en safetensors; el modelo base Qwen3.5-4B en bfloat16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB (estimacion a partir del tamano del modelo base; no se proporcionan cifras oficiales).
- El autor ejecuto la inferencia en dos GPU T4 en Kaggle con transformers 5.x, lo que indica que el modelo cabe en GPUs de gama media con 16 GB de VRAM combinada.
- Cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en bfloat16 o en cuantizacion de 8/4 bits; en GPUs de 8 GB seria necesario cuantizar el modelo base.
- Opciones de despliegue: transformers con PEFT (ruta documentada por el autor, con `merge_and_unload`), y previsiblemente vLLM, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, aunque estas rutas no estan documentadas en la informacion disponible.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaption BNS Train v2 (este modelo) | Adaptador sobre base de ~4B | No disponible | Conversion y sugerencia de secciones BNS/IPC en ingles y telugu | Apache 2.0 | Hugging Face (40 descargas) |
| Qwen/Qwen3.5-4B sin ajustar | ~4B | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| Modelos juridicos indios generalistas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos comparables especializados en BNS/IPC o en telugu juridico en la informacion proporcionada. La comparacion mas directa es con el propio modelo base sin ajustar, cuyos resultados se incluyen en la seccion de benchmarks.

## Limitaciones y advertencias

- No es asesoramiento legal: el autor lo describe explicitamente como una ayuda de consulta y recomienda verificar siempre la seccion sugerida contra el texto de la ley.
- En denuncias reales solo encuentra al menos una seccion correcta en el 33,6 % de los casos, con un F1 de 23,1 % a nivel de seccion; debe usarse como primera sugerencia, nunca como respuesta definitiva.
- El modelo puede alucinar secciones: aunque la tasa baja al 0,8 % en el test de casos reales, no es cero.
- Los resumenes en telugu del benchmark de casos reales fueron generados por maquina y no han sido validados por un hablante nativo, por lo que la evaluacion en telugu es provisional.
- El adaptador requiere una instruccion fija y el modo de razonamiento desactivado; usarlo con otro formato de prompt o con razonamiento activado puede degradar el rendimiento.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base Qwen3.5-4B para uso comercial.
- El ambito es exclusivamente el derecho penal indio (BNS e IPC); no cubre otras ramas del derecho ni otras jurisdicciones.
- El repositorio tiene un historial minimo (40 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- No se documentan sesgos especificos, pero al depender de una tabla canonica y de datos sinteticos, la cobertura de supuestos de hecho complejos es limitada (59,6 % de coincidencia exacta en supuestos de hecho).

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/sairohith1212/adaption_bns_train_v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo, constructores de datos, benchmark y evaluadores: https://github.com/sairohiththammana/bns-section-finder
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/sairohith1212/bns-section-finder-data
- Notebook de demostracion en Kaggle: https://www.kaggle.com/code/sairohith/bns-section-finder-demo
