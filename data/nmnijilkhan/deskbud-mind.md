# nmnijilkhan/deskbud-mind

## Resumen

Deskbud Mind es un modelo de lenguaje de 2.000 millones de parametros derivado de Qwen/Qwen3.5-2B, publicado por el usuario nmnijilkhan en Hugging Face. Se trata de un fine-tune con LoRA orientado exclusivamente a tareas de asistente de escritorio en Windows dentro del proyecto open source Deskbud, una aplicacion que ejecuta el modelo localmente mediante llama.cpp sobre CPU, sin enviar datos a la nube.

El modelo resuelve la interpretacion de ordenes del usuario para controlar el PC: lee el contexto de la pantalla (ventana activa, pestanas abiertas, botones visibles), el historial reciente de conversacion y las notas aprendidas, y devuelve una secuencia de pasos ejecutables linea a linea, como `tab_close | app=brave | q=gmail`. Tambien cubre automatizaciones encadenadas, ayuda de redaccion sobre texto seleccionado y lectura de imagenes mediante el proyector de vision de su modelo base.

Su relevancia actual radica en que demuestra un caso de uso muy especifico: un modelo pequeno, cuantizado a 4 bits (Q4_K_M) y con un consumo aproximado de 1,3 GB de memoria, capaz de ejecutarse en el CPU de un portatil con una latencia de unos 2 segundos por respuesta. La arquitectura subyacente de Qwen3.5-2B no esta documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, incluye la tabla de palabras en 4 bits); el adaptador LoRA de escritura esta en 8 bits |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA rank 32 en 8 bits para el add-on de escritura |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base Qwen3.5-2B en la informacion proporcionada. El proceso de adaptacion combina varias rondas de fine-tuning: la ronda 9 se entreno desde el modelo base con LoRA (r=128, alpha=128, todas las capas lineales) y la ronda 10 continuo 1 epoca con learning rate 1e-4. La ronda 13 parte de la ronda 10 y anade 3.941 ordenes inventadas nuevas (cambios de opinion a mitad de frase, orden de tareas) mas 5.541 ejemplos anteriores, con LoRA r=32, 1 epoca y learning rate 1e-4, posteriormente fusionado en los pesos. Todo el entrenamiento se realizo en GPUs gratuitas de Kaggle (2x T4). El proyector de vision no se modifico.

Los datos de entrenamiento proceden de situaciones de tareas de PC generadas a partir de patrones escritos a mano, paginas de practica sinteticas y pares de preguntas y parrafos de SQuAD 2.0 (Rajpurkar et al., CC BY-SA 4.0). El add-on de escritura se compone de unos 11.800 ejemplos generados y filtrados por Qwen3-30B-A3B, y las respuestas habladas cortas se generaron con Qwen3-14B sobre textos inventados, descartando respuestas que copiaban el texto, omitian hechos, incluian preambulos o incumplian la longitud. No se empleo audio, captura de pantalla ni texto de usuarios reales. El entrenamiento se realizo con la plantilla de chat del modelo base y con las etiquetas think desactivadas.

## Capacidades

- Control del PC mediante ordenes en lenguaje natural: procesa el estado completo de la pantalla y devuelve pasos estructurados (`tab_close | app=brave | q=gmail`) que la aplicacion ejecuta uno a uno.
- Automatizaciones encadenadas: interpreta reglas expresadas como "when I open Teams, turn the volume down to 30".
- Soporte de tareas de varios pasos con continuacion del objetivo tras una observacion (bandera `long`).
- Ayuda de redaccion sobre texto seleccionado: corregir, reformular, hacer mas corto, hacer mas corto, explicar, resumir o aplicar instrucciones libres del usuario.
- Adaptador de escritura separado (LoRA) activado solo para tareas de escritura; las ordenes se leen con el adaptador desactivado.
- Lectura de imagenes (clasificacion y busqueda de archivos por contenido) mediante el proyector de vision del modelo base, sin modificar.
- Reconocimiento de cambio de intencion a mitad de frase y de orden de tareas.
- Gestion de notas aprendidas del usuario.
- No incluye tool calling generico ni capacidades multilingues: solo ingles.

## Casos de uso

- Automatizacion del escritorio en Windows: el modelo recibe la ventana activa, las pestanas abiertas y los botones visibles, y emite los pasos que Deskbud ejecuta; su consumo de 1,3 GB le permite funcionar en el CPU de cualquier portatil.
- Reglas automatizadas a partir de eventos: el usuario declara "cuando abra Teams, baja el volumen al 30" y el modelo traduce esa instruccion a una automatizacion persistente.
- Edicion de texto seleccionado: el adaptador de escritura aplica correcciones, reformulaciones o resumenes sobre fragmentos seleccionados; corregio correctamente ortografia y gramatica en 132 de 150 textos sinteticos no vistos.
- Organizacion y busqueda de archivos: con el proyector de vision del modelo base, se clasifican imagenes por contenido y se habilita la busqueda semantica de archivos.
- Asistente de voz local: las etiquetas del modelo contemplan voice-assistant; el modelo acepta transcripciones potencialmente erroneas del motor de voz y genera ordenes cortas con latencia de aproximadamente 2 segundos en CPU.
- Atencion de tareas largas encadenadas: casos como "abre X, luego cierra Y, luego busca Z" se resolvieron correctamente en 89 de 120 pruebas, lo que permite encadenar operaciones sin interaccion adicional.

## Benchmarks y rendimiento

Evaluacion de las rondas 9, 10 y 13 en archivos de 4 bits sobre situaciones no vistas durante el entrenamiento, puntuadas por significado:

| Test | Ronda 9 | Ronda 10 | Ronda 13 |
|---|---|---|---|
| Frases completas, escritas o habladas | 84/160 | 136/160 | 134/160 |
| Automatizaciones ("when X, do Y") | 15/150 | 137/150 | 134/150 |
| Peticiones cotidianas dificiles | 117/180 | 139/180 | 137/180 |
| Tareas largas, paso a paso | 31/120 | 90/120 | 89/120 |
| Contenido ensenado por el usuario | 21/21 | 20/21 | 20/21 |
| Cambio de opinion, orden de tareas y casos similares | no probado | 14/38 | 29/38 |

En las frases completas, cuando la ronda 13 tenia al menos un 80% de confianza acerto 127 de 139 veces. Sus puntos mas debiles fueron preguntas de conocimiento general (7 de 15) y sobre lo que hay en pantalla (9 de 15). La ronda 10 llego a estar segura (80%+) pero equivocada en 14 ordenes; la ronda 13, en 3. El ultimo test se escribio a mano con un modelo de lenguaje con una redaccion distinta a la de los datos de practica.

Rendimiento del adaptador de escritura frente a la ronda 10, evaluado por dos lectores independientes sin conocer el origen de cada respuesta (ganado / perdido / empate):

| Tarea | Ganado | Perdido | Empate |
|---|---|---|---|
| Redactar un mensaje | 10 | 1 | 1 |
| Tono educado | 8 | 1 | 1 |
| Reformular | 6 | 2 | 0 |
| Acortar | 9 | 8 | 8 |
| Resumir | 11 | 13 | 1 |

En correccion de ortografia y gramatica, la ronda 13 fue exacta en 132 de 150 textos sinteticos no vistos y no modifico ninguno de los 13 textos que ya eran correctos. En comparacion, Qwen3.5-4B obtuvo mejor redaccion (22-16 y 27-16 con los mismos lectores).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,3 GB de memoria en ejecucion segun la model card; el archivo principal `deskbud-mind-r13.gguf` ocupa 1,15 GB y el adaptador de escritura 33 MB; el repositorio completo pesa 4,4 GB.
- Ejecucion en CPU: disenado para correr en el CPU de un portatil, con una latencia aproximada de 2 segundos por respuesta.
- GPU: no se especifican GPU recomendadas; el modelo se entreno en 2x Tesla T4, pero la inferencia documentada es en CPU. Cabe en cualquier GPU consumer moderna, incluso en modelos con 4-6 GB de VRAM.
- Despliegue: llama.cpp es la via principal; tambien es compatible con clientes que lean GGUF. El formato GGUF admite otros backends compatibles (Ollama, vLLM con soporte GGUF), aunque no estan documentados oficialmente para este modelo.
- Dependencia adicional: el proyector de vision `deskbud-mind-mmproj-F16.gguf` proviene de unsloth/Qwen3.5-2B-GGUF y es necesario para la lectura de imagenes.
- Integracion: Deskbud descarga el modelo automaticamente con una revision fijada y verifica el SHA-256 de los archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Deskbud Mind (ronda 13) | 2B (no verificado) | no disponible | Apache-2.0 | Asistente de escritorio local, ingles | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B | 2B (no verificado) | no disponible | Apache-2.0 | Modelo base generalista | Hugging Face |
| Qwen3.5-4B | 4B (no verificado) | no disponible | no disponible | Generalista, mejor redaccion en las comparaciones del autor | no disponible |

Deskbud Mind sacrifica generalidad a cambio de precision en tareas de control de escritorio: en el test de automatizaciones paso de 15/150 en la ronda 9 a 134/150 en la ronda 13, mientras que el modelo base no fue evaluado en esas tareas. La comparacion de redaccion frente a Qwen3.5-4B indica que este ultimo es superior en calidad textual. No hay datos de contexto ni de parametros exactos para hacer una comparativa mas detallada.

## Limitaciones y advertencias

- Es un modelo de 2B: se equivoca con frecuencia y puede responder con seguridad cuando esta equivocado. Deskbud solo actua por si mismo cuando el modelo supera el umbral de confianza del 80%.
- Solo ingles: no soporta castellano ni otros idiomas.
- No es un chatbot general ni un modelo de conocimiento: se entreno solo para las tareas del asistente y responde mal a preguntas generales (7 de 15 en conocimiento general).
- Las pruebas se hicieron con situaciones inventadas de forma similar a los datos de entrenamiento, por lo que el rendimiento en uso real sera inferior.
- Las ordenes requieren el adaptador de escritura desactivado; el add-on de escritura solo debe activarse en tareas de redaccion.
- La aplicacion anfitriona valida cada paso antes de ejecutarlo y pide confirmacion antes de eliminar, enviar, pagar o apagar el PC; el modelo por si solo no tiene garantias de seguridad.
- No se han publicado datos de sesgos, contexto maximo ni requisitos minimos de cuantizacion alternativos.
- La licencia Apache-2.0 permite uso comercial, pero los datos de SQuAD 2.0 estan bajo CC BY-SA 4.0, lo que puede afectar a la reutilizacion de los datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nmnijilkhan/deskbud-mind
- Repositorio Deskbud: https://github.com/nijil71/Deskbud
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyector de vision unsloth/Qwen3.5-2B-GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Modelo profesor Qwen3-30B-A3B: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Modelo profesor Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
